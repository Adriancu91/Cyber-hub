"""The TUF simulation bench (#90): a small byte-level GPT, one idea at a time against a control run.

Written from scratch for the lab. Ideas only, no code taken, from public descriptions:
- the nanoGPT speedrun records (modded-nanogpt, MIT);
- llm.c (MIT);
- papers on WSD schedules and multi-token prediction.

Measure: bits per byte on a held-out validation set (date/val.bin), the same fixed batches every run.
Heat guard: GPU temperature read every 5 s. At >= 80 C the run pauses until 70 C; at >= 85 C it stops.

  venv/bin/python banc.py --nume martor --seed 1 [--sched wsd] [--mtp 2] [--curriculum] [--dedupe]
                          [--value-embed] [--unet] [--softcap 15] [--qknorm]
"""
import argparse
import json
import math
import subprocess
import threading
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

ROOT = Path(__file__).parent
DATA = ROOT / "date"
OUT = ROOT / "rezultate"


# ---------------------------------------------------------------- heat guard
class HeatGuard:
    PAUSE, RESUME, STOP = 80, 70, 85

    def __init__(self):
        self.temp = 0
        self.max_temp = 0
        self.paused_s = 0.0
        self.stop = False
        threading.Thread(target=self._loop, daemon=True).start()

    def _read(self):
        try:
            out = subprocess.run(
                ["nvidia-smi", "--query-gpu=temperature.gpu", "--format=csv,noheader,nounits"],
                capture_output=True, text=True, timeout=10,
            ).stdout
            return float(out.strip().splitlines()[0])
        except Exception:
            return 0

    def _loop(self):
        while True:
            self.temp = self._read()
            self.max_temp = max(self.max_temp, self.temp)
            if self.temp >= self.STOP:
                self.stop = True
            time.sleep(5)

    def check(self):
        """Called between steps: waits while too hot; returns False when the run must stop."""
        if self.stop:
            return False
        if self.temp >= self.PAUSE:
            t0 = time.time()
            while self.temp > self.RESUME and not self.stop:
                time.sleep(2)
            self.paused_s += time.time() - t0
        return not self.stop


# ---------------------------------------------------------------- model
class Block(nn.Module):
    def __init__(self, d, heads, qknorm, attn_gate=False, mlp=True):
        super().__init__()
        self.heads = heads
        self.mlp = mlp
        self.attn_gate = attn_gate
        if attn_gate:  # one sigmoid gate per head, fed by the first 12 numbers of the residual stream
            self.gate = nn.Linear(12, heads)
            nn.init.zeros_(self.gate.weight)
            nn.init.constant_(self.gate.bias, 3.0)  # starts open (~0.95)
        self.ln1 = nn.RMSNorm(d)
        self.qkv = nn.Linear(d, 3 * d, bias=False)
        self.proj = nn.Linear(d, d, bias=False)
        self.ln2 = nn.RMSNorm(d)
        self.up = nn.Linear(d, 4 * d, bias=False)
        self.down = nn.Linear(4 * d, d, bias=False)
        self.qknorm = qknorm
        if qknorm:
            self.qn = nn.RMSNorm(d // heads)
            self.kn = nn.RMSNorm(d // heads)
        nn.init.zeros_(self.proj.weight)
        nn.init.zeros_(self.down.weight)

    def forward(self, x, ve=None, mask=None):
        b, t, d = x.shape
        q, k, v = self.qkv(self.ln1(x)).split(d, dim=2)
        if ve is not None:  # value embeddings: a second token embedding mixed into v
            v = v + ve
        q, k, v = (z.view(b, t, self.heads, d // self.heads).transpose(1, 2) for z in (q, k, v))
        if self.qknorm:
            q, k = self.qn(q), self.kn(k)
        if mask is None:
            y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        else:
            y = F.scaled_dot_product_attention(q, k, v, attn_mask=mask)
        if self.attn_gate:
            y = y * torch.sigmoid(self.gate(x[..., :12])).transpose(1, 2).unsqueeze(-1)
        x = x + self.proj(y.transpose(1, 2).reshape(b, t, d))
        if self.mlp:
            x = x + self.down(F.gelu(self.up(self.ln2(x))))
        return x


class GPT(nn.Module):
    def __init__(self, a):
        super().__init__()
        d = a.d
        self.a = a
        self.emb = nn.Embedding(256, d)
        self.pos = nn.Embedding(a.seq, d)
        self.blocks = nn.ModuleList(
            Block(d, a.heads, a.qknorm, getattr(a, "attn_gate", False), not (i == 0 and getattr(a, "no_first_mlp", False)))
            for i in range(a.layers)
        )
        if getattr(a, "smear", False):  # mix a little of the previous byte's embedding in, through a learned gate
            self.smear = nn.Linear(12, 1)
            nn.init.zeros_(self.smear.weight)
            nn.init.constant_(self.smear.bias, -3.0)  # starts at ~0.05
        if getattr(a, "bigram", 0):  # a second table for the pair (previous byte, this byte), hashed into `bigram` rows
            self.bg = nn.Embedding(a.bigram, d)
            nn.init.normal_(self.bg.weight, std=0.02)
        self.ln = nn.RMSNorm(d)
        self.heads_out = nn.ModuleList(nn.Linear(d, 256, bias=False) for _ in range(a.mtp))
        if a.value_embed:
            self.ve = nn.Embedding(256, d)
        if a.unet:  # skip links: layer i's output goes into layer L-1-i
            self.skip_w = nn.Parameter(torch.ones(a.layers // 2))

    def forward(self, idx, targets, heads=None, window=None):
        b, t = idx.shape
        x = self.emb(idx)
        if getattr(self.a, "bigram", 0):
            prev = torch.cat([torch.zeros_like(idx[:, :1]), idx[:, :-1]], dim=1)
            x = x + self.bg((prev * 257 + idx) % self.a.bigram)
        if getattr(self.a, "smear", False):
            g = torch.sigmoid(self.smear(x[:, 1:, :12]))
            x = torch.cat([x[:, :1], x[:, 1:] + g * x[:, :-1]], dim=1)
        x = x + self.pos(torch.arange(t, device=idx.device))
        mask = None
        if window is not None and window < t:  # sliding window: each byte sees only the last `window` bytes
            i = torch.arange(t, device=idx.device)
            mask = (i[None, :] <= i[:, None]) & (i[:, None] - i[None, :] < window)
        ve = self.ve(idx) if self.a.value_embed else None
        saved = []
        half = len(self.blocks) // 2
        for i, blk in enumerate(self.blocks):
            if self.a.unet and i >= len(self.blocks) - half:
                x = x + self.skip_w[len(self.blocks) - 1 - i] * saved.pop()
            # value embeddings only in the first and last layers, as in the speedrun records
            x = blk(x, ve if (ve is not None and (i == 0 or i == len(self.blocks) - 1)) else None, mask)
            if self.a.unet and i < half:
                saved.append(x)
        x = self.ln(x)
        losses = []
        for j, head in enumerate(self.heads_out[: heads or len(self.heads_out)]):  # head j: the byte j+1 ahead
            logits = head(x).float()
            if self.a.softcap:
                logits = self.a.softcap * torch.tanh(logits / self.a.softcap)
            losses.append(F.cross_entropy(logits.reshape(-1, 256), targets[:, j : j + t].reshape(-1)))
        return losses


# ---------------------------------------------------------------- data
class Data:
    def __init__(self, a):
        self.train = np.memmap(DATA / "train.bin", dtype=np.uint8, mode="r")
        self.val = np.memmap(DATA / "val.bin", dtype=np.uint8, mode="r")
        self.rng = np.random.default_rng(a.seed)
        self.a = a
        self.allowed = None
        if a.dedupe:
            self.allowed = dedupe_ranges(self.train)
        self.doc_starts = None
        if getattr(a, "doc_align", False):  # windows start where a document starts
            st = np.load(DATA / "docs-train.npy")[:-1]
            self.doc_starts = st[st < len(self.train) - 2 * a.seq]
        if getattr(a, "doc_tile", False):  # R1b: windows tile each document from its start (every seq bytes)
            st = np.load(DATA / "docs-train.npy")
            tiles = [np.arange(b0, b1, a.seq) for b0, b1 in zip(st[:-1], st[1:])]
            t = np.concatenate(tiles)
            self.doc_starts = t[t < len(self.train) - 2 * a.seq]

    def batch(self, seq, bs=None):
        a = self.a
        extra = a.mtp
        bs = bs or a.batch
        if self.doc_starts is not None:
            ix = self.rng.choice(self.doc_starts, bs)
        elif self.allowed is None:
            ix = self.rng.integers(0, len(self.train) - seq - extra - 1, bs)
        else:
            starts, ends, w = self.allowed
            doc = self.rng.choice(len(starts), bs, p=w)
            ix = [self.rng.integers(starts[k], max(starts[k] + 1, ends[k] - seq - extra - 1)) for k in doc]
        chunk = np.stack([self.train[i : i + seq + extra] for i in ix]).astype(np.int64)
        x = torch.from_numpy(chunk[:, :seq])
        y = torch.from_numpy(chunk[:, 1 : seq + extra])
        return x.cuda(non_blocking=True), y.cuda(non_blocking=True)

    def val_batches(self, seq, n=48, bs=32):
        rng = np.random.default_rng(999)  # the same validation windows in every run
        for _ in range(n):
            ix = rng.integers(0, len(self.val) - seq - 1, bs)
            chunk = np.stack([self.val[i : i + seq + 1] for i in ix]).astype(np.int64)
            yield torch.from_numpy(chunk[:, :seq]).cuda(), torch.from_numpy(chunk[:, 1:]).cuda()


def dedupe_ranges(train):
    """L4: drop exact duplicate documents and weak ones (very short, or mostly non-letters); sample by length."""
    starts_all = np.load(DATA / "docs-train.npy")
    import hashlib

    seen = set()
    s, e = [], []
    for a, b in zip(starts_all[:-1], starts_all[1:]):
        doc = bytes(train[a : b - 1])
        h = hashlib.blake2b(doc, digest_size=16).digest()
        if h in seen or len(doc) < 1200:
            continue
        letters = sum(c.isalpha() or c == 32 for c in doc[:4000].decode("utf-8", "ignore"))
        if letters < 0.6 * min(len(doc), 4000):
            continue
        seen.add(h)
        s.append(a)
        e.append(b)
    s, e = np.array(s), np.array(e)
    w = (e - s).astype(np.float64)
    return s, e, w / w.sum()


# ---------------------------------------------------------------- schedule
def lr_at(a, step):
    if step < a.warmup:
        return a.lr * (step + 1) / a.warmup
    floor = 0.1 if a.sched in ("cos", "wsd10") else 0.0  # cos / wsd10 end at 10 % of the rate, cos0 / wsd at 0
    if a.sched.startswith("wsd"):  # constant, then a straight fall over the last 20 %
        decay_start = int(a.steps * 0.8)
        if step < decay_start:
            return a.lr
        p = (step - decay_start) / (a.steps - decay_start)
        return a.lr * (1 - (1 - floor) * min(1.0, p))
    p = (step - a.warmup) / max(1, a.steps - a.warmup)
    return a.lr * (floor + (1 - floor) * 0.5 * (1 + math.cos(math.pi * p)))


def batch_at(a, step):
    """Batch size schedule: 16 -> 32 -> 48 windows over the thirds of the run (same bytes in total as 32 throughout)."""
    if not getattr(a, "batch_sched", False):
        return a.batch
    p = step / a.steps
    return a.batch // 2 if p < 1 / 3 else a.batch if p < 2 / 3 else a.batch * 3 // 2


def window_at(a, step):
    """Attention window that grows: 128 -> 256 -> the whole 512 over the thirds of the run."""
    if not getattr(a, "window_grow", False):
        return None
    p = step / a.steps
    return a.seq // 4 if p < 1 / 3 else a.seq // 2 if p < 2 / 3 else None


def seq_at(a, step):
    if not a.curriculum:
        return a.seq
    # L3: 128 -> 256 -> 512 bytes over the first 60 % of the steps, same bytes per step
    p = step / a.steps
    return a.seq // 4 if p < 0.2 else a.seq // 2 if p < 0.6 else a.seq


# ---------------------------------------------------------------- run
@torch.no_grad()
def evaluate(model, data, a):
    model.eval()
    tot = 0.0
    n = 0
    for x, y in data.val_batches(a.seq):
        with torch.autocast("cuda", dtype=torch.bfloat16):
            loss = model(x, y, heads=1)[0]
        tot += loss.item()
        n += 1
    model.train()
    return tot / n / math.log(2)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--nume", required=True)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--steps", type=int, default=3000)
    p.add_argument("--batch", type=int, default=32)
    p.add_argument("--seq", type=int, default=512)
    p.add_argument("--d", type=int, default=512)
    p.add_argument("--layers", type=int, default=6)
    p.add_argument("--heads", type=int, default=8)
    p.add_argument("--lr", type=float, default=1.5e-3)
    p.add_argument("--warmup", type=int, default=150)
    p.add_argument("--sched", choices=["cos", "cos0", "wsd", "wsd10"], default="cos")
    p.add_argument("--mtp", type=int, default=1, help="L2: predict this many bytes ahead (1 = normal)")
    p.add_argument("--mtp-w", type=float, default=0.3, help="L2: weight of the extra heads")
    p.add_argument("--curriculum", action="store_true", help="L3: short windows first")
    p.add_argument("--dedupe", action="store_true", help="L4: drop duplicates and weak documents")
    p.add_argument("--value-embed", action="store_true")
    p.add_argument("--unet", action="store_true")
    p.add_argument("--softcap", type=float, default=0.0)
    p.add_argument("--qknorm", action="store_true")
    p.add_argument("--doc-align", action="store_true", help="R: windows start at a document start")
    p.add_argument("--doc-tile", action="store_true", help="R1b: windows at a document start + k*seq")
    p.add_argument("--window-grow", action="store_true", help="R: attention window 128 -> 256 -> 512")
    p.add_argument("--batch-sched", action="store_true", help="R: batch 16 -> 32 -> 48")
    p.add_argument("--smear", action="store_true", help="R: a gated bit of the previous byte's embedding")
    p.add_argument("--attn-gate", action="store_true", help="R: a sigmoid gate per attention head")
    p.add_argument("--no-first-mlp", action="store_true", help="R: layer 0 has no MLP")
    p.add_argument("--bigram", type=int, default=0, help="#93: hashed table for byte pairs, this many rows")
    p.add_argument("--compile", action="store_true")
    a = p.parse_args()

    torch.manual_seed(a.seed)
    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.allow_tf32 = True
    guard = HeatGuard()
    data = Data(a)
    model = GPT(a).cuda()
    nparams = sum(x.numel() for x in model.parameters())
    fwd = torch.compile(model) if a.compile else model
    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, betas=(0.9, 0.95), weight_decay=0.1, fused=True)

    t0 = time.time()
    curve = []
    stopped = False
    for step in range(a.steps):
        if not guard.check():
            stopped = True
            break
        for g in opt.param_groups:
            g["lr"] = lr_at(a, step)
        seq = seq_at(a, step)
        mult = a.seq // seq  # same bytes per step when the window is shorter
        opt.zero_grad(set_to_none=True)
        xs, ys = zip(*(data.batch(seq, batch_at(a, step)) for _ in range(mult)))
        x, y = torch.cat(xs), torch.cat(ys)
        with torch.autocast("cuda", dtype=torch.bfloat16):
            losses = fwd(x, y, window=window_at(a, step))
            loss = losses[0] + a.mtp_w * sum(losses[1:]) / max(1, len(losses) - 1)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        if step % 500 == 0 or step == a.steps - 1:
            curve.append((step, round(losses[0].item() / math.log(2), 4)))
    torch.cuda.synchronize()
    train_s = time.time() - t0 - guard.paused_s
    bpb = evaluate(model, data, a)
    res = {
        "nume": a.nume, "seed": a.seed, "val_bpb": round(bpb, 4), "params_M": round(nparams / 1e6, 2),
        "steps": step + 1, "train_s": round(train_s, 1), "paused_s": round(guard.paused_s, 1),
        "max_temp": guard.max_temp, "stopped_hot": stopped, "curve": curve,
        "args": {k: v for k, v in vars(a).items() if k not in ("nume", "seed")},
        "torch": torch.__version__, "gpu": torch.cuda.get_device_name(0),
    }
    OUT.mkdir(exist_ok=True)
    with open(OUT / "rulari.jsonl", "a") as f:
        f.write(json.dumps(res) + "\n")
    print(json.dumps(res))


if __name__ == "__main__":
    main()
