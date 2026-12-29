"""cantar_gpu: the shelf-scale run (C-217 (B), test 4, step 1) on the laptop GPU.

Written from scratch by the lab. Same procedure as cantar_mic (Rust, CPU), which stays as the
gradient-checked reference: byte-level model 4 x 256, context 128, equal mix of shelves
(each window picks its shelf uniformly at random), one shelf shuffled inside every window,
a fixed compass batch per block of 50 steps, compass loss before and after every step.

Log line: pas, rata, busola_inainte, busola_dupa, n_<shelf_1>, ..., n_<shelf_R>

Heat guard (lab rule for the GPU): read every 5 s; >= 80 C pause until 70 C; >= 85 C stop.

Usage:
  venv/bin/python cantar_gpu.py --date DIR --rafturi a,b,c --martor NAME --busola FILE.bin \
      --samanta S --pasi N --lot B --lot-busola BB --jurnal OUT.csv
"""
import argparse
import math
import subprocess
import sys
import threading
import time

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


class Guard:
    def __init__(self):
        self.temp = 0.0
        self.stop = False
        t = threading.Thread(target=self.loop, daemon=True)
        t.start()

    def read(self):
        try:
            out = subprocess.run(
                ["nvidia-smi", "--query-gpu=temperature.gpu", "--format=csv,noheader,nounits"],
                capture_output=True, text=True, timeout=10).stdout
            return float(out.strip().splitlines()[0])
        except Exception:
            return 0.0

    def loop(self):
        while True:
            self.temp = self.read()
            if self.temp >= 85:
                self.stop = True
            time.sleep(5)

    def wait_if_hot(self):
        paused = False
        if self.temp >= 80:
            paused = True
            while self.temp > 70 and not self.stop:
                time.sleep(5)
        return paused


class Block(nn.Module):
    def __init__(self, d, h, f):
        super().__init__()
        self.h = h
        self.ln1 = nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3 * d)
        self.proj = nn.Linear(d, d)
        self.ln2 = nn.LayerNorm(d)
        self.fc1 = nn.Linear(d, f)
        self.fc2 = nn.Linear(f, d)

    def forward(self, x):
        b, t, d = x.shape
        q, k, v = self.qkv(self.ln1(x)).split(d, dim=2)
        q = q.view(b, t, self.h, d // self.h).transpose(1, 2)
        k = k.view(b, t, self.h, d // self.h).transpose(1, 2)
        v = v.view(b, t, self.h, d // self.h).transpose(1, 2)
        att = (q @ k.transpose(-2, -1)) / math.sqrt(d // self.h)
        mask = torch.ones(t, t, device=x.device, dtype=torch.bool).tril()
        att = att.masked_fill(~mask, float("-inf")).softmax(dim=-1)
        y = (att @ v).transpose(1, 2).reshape(b, t, d)
        x = x + self.proj(y)
        x = x + self.fc2(F.gelu(self.fc1(self.ln2(x)), approximate="tanh"))
        return x


class Model(nn.Module):
    def __init__(self, v=256, t=128, d=256, h=4, f=1024, l=4):
        super().__init__()
        self.wte = nn.Embedding(v, d)
        self.wpe = nn.Embedding(t, d)
        self.blocks = nn.ModuleList([Block(d, h, f) for _ in range(l)])
        self.lnf = nn.LayerNorm(d)
        self.head = nn.Linear(d, v, bias=False)
        for n, p in self.named_parameters():
            if p.dim() >= 2:
                std = 0.02 / math.sqrt(2 * l) if n.endswith("proj.weight") or n.endswith("fc2.weight") else 0.02
                nn.init.normal_(p, 0.0, std)
            elif n.endswith("bias"):
                nn.init.zeros_(p)

    def forward(self, idx, tgt):
        b, t = idx.shape
        x = self.wte(idx) + self.wpe(torch.arange(t, device=idx.device))[None]
        for blk in self.blocks:
            x = blk(x)
        logits = self.head(self.lnf(x))
        return F.cross_entropy(logits.reshape(-1, logits.size(-1)), tgt.reshape(-1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--rafturi", required=True)
    ap.add_argument("--martor", required=True)
    ap.add_argument("--busola", required=True)
    ap.add_argument("--samanta", type=int, required=True)
    ap.add_argument("--pasi", type=int, required=True)
    ap.add_argument("--lot", type=int, default=24)
    ap.add_argument("--lot-busola", type=int, default=16)
    ap.add_argument("--jurnal", required=True)
    a = ap.parse_args()
    T, LR, WARM, BLOCK = 128, 1e-3, 50, 50
    names = a.rafturi.split(",")
    mi = names.index(a.martor)
    shelves = [np.frombuffer(open(f"{a.date}/{n}.bin", "rb").read(), dtype=np.uint8) for n in names]
    busola = np.frombuffer(open(a.busola, "rb").read(), dtype=np.uint8)
    dev = "cuda"
    torch.manual_seed(a.samanta * 1000003 + 1)
    model = Model().to(dev)
    opt = torch.optim.Adam(model.parameters(), lr=LR, betas=(0.9, 0.95), eps=1e-8)
    rng_win = np.random.default_rng(a.samanta * 1000003 + 2)
    rng_bus = np.random.default_rng(7777)  # same compass batches for every seed
    guard = Guard()
    nparams = sum(p.numel() for p in model.parameters())
    print(f"cantar_gpu 0.1.0: 4 x 256, T {T}, params {nparams}, lot {a.lot}, lot busola {a.lot_busola}, "
          f"pasi {a.pasi}, samanta {a.samanta}", file=sys.stderr)
    for n, s in zip(names, shelves):
        print(f"  raft {n}: {len(s)} octeti{' (martor amestecat)' if n == a.martor else ''}", file=sys.stderr)

    def win(data, rng):
        s = int(rng.integers(0, len(data) - T - 1))
        return data[s:s + T + 1].astype(np.int64)

    def compass_loss(bi, bt):
        model.eval()
        with torch.no_grad():
            v = model(bi, bt).item()
        model.train()
        return v

    lines, pauses, t0 = [], 0, time.time()
    win_counter = 0
    for step in range(a.pasi):
        if guard.stop:
            print(f"OPRIT: placa la {guard.temp} C (>= 85) la pasul {step}", file=sys.stderr)
            break
        if guard.wait_if_hot():
            pauses += 1
        if step % BLOCK == 0:
            ws = np.stack([win(busola, rng_bus) for _ in range(a.lot_busola)])
            bi = torch.from_numpy(ws[:, :T]).to(dev)
            bt = torch.from_numpy(ws[:, 1:]).to(dev)
        if step < WARM:
            lr = LR * (step + 1) / WARM
        else:
            pr = (step - WARM) / max(1, a.pasi - WARM)
            lr = LR * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * pr)))
        for g in opt.param_groups:
            g["lr"] = lr
        before = compass_loss(bi, bt)
        counts = [0] * len(names)
        batch = []
        for _ in range(a.lot):
            r = int(rng_win.integers(0, len(names)))
            counts[r] += 1
            w = win(shelves[r], rng_win)
            win_counter += 1
            if r == mi:
                pr_rng = np.random.default_rng([a.samanta, win_counter])
                w = w[pr_rng.permutation(len(w))]
            batch.append(w)
        wb = torch.from_numpy(np.stack(batch)).to(dev)
        loss = model(wb[:, :T], wb[:, 1:])
        opt.zero_grad(set_to_none=True)
        loss.backward()
        gn = torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0).item()
        opt.step()
        after = compass_loss(bi, bt)
        lines.append(f"{step},{lr:.6e},{before:.7f},{after:.7f}," + ",".join(str(c) for c in counts))
        if step % 100 == 0 or step + 1 == a.pasi:
            open(a.jurnal, "w").write("\n".join(lines) + "\n")
            print(f"pas {step}: antrenare {loss.item():.4f}, busola {before:.4f} -> {after:.4f}, norma {gn:.3f}, "
                  f"{time.time() - t0:.0f} s, placa {guard.temp:.0f} C, pauze {pauses}", file=sys.stderr)
    open(a.jurnal, "w").write("\n".join(lines) + "\n")
    print(f"gata: {len(lines)} pasi in {time.time() - t0:.0f} s, pauze termice {pauses}", file=sys.stderr)


if __name__ == "__main__":
    main()
