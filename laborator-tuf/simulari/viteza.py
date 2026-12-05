"""#92: speed ideas on the TUF card (RTX 3060 Laptop, Ampere), measured against plain PyTorch on the same work.

Written from scratch for the lab. The ideas come only from public descriptions:
- NVIDIA's documentation for 2:4 sparsity and for L2 persistence (CUDA programming guide);
- PyTorch's documentation for CUDA graphs.

Each measure: warm-up, then the median of several timed repeats (torch.cuda.Event). Results are added to
rezultate/viteza.jsonl. Heat guard as in banc.py (pause at 80 C, stop at 85 C).

  venv/bin/python -I viteza.py v1|v2|v3|v4|toate
"""
import ctypes
import json
import statistics
import sys
import time
from pathlib import Path

import torch
import torch.nn.functional as F

sys.path.insert(0, str(Path(__file__).parent))
import banc  # noqa: E402  (the model and the heat guard)

OUT = Path(__file__).parent / "rezultate" / "viteza.jsonl"
GUARD = None


def timed(fn, reps=30, warm=10):
    for _ in range(warm):
        fn()
    torch.cuda.synchronize()
    ts = []
    for _ in range(reps):
        GUARD.check()
        a, b = torch.cuda.Event(enable_timing=True), torch.cuda.Event(enable_timing=True)
        a.record()
        fn()
        b.record()
        torch.cuda.synchronize()
        ts.append(a.elapsed_time(b))
    return statistics.median(ts), (max(ts) - min(ts)) / 2


def save(rec):
    rec["gpu"] = torch.cuda.get_device_name(0)
    rec["max_temp"] = GUARD.max_temp
    OUT.parent.mkdir(exist_ok=True)
    with open(OUT, "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(json.dumps(rec))


# ---------------------------------------------------------------- V1: 2:4 sparsity on the tensor cores
def v1():
    from torch.sparse import to_sparse_semi_structured

    for (m, k, n) in [(16384, 512, 2048), (16384, 2048, 512), (16384, 2048, 8192), (16384, 8192, 2048)]:
        x = torch.randn(m, k, device="cuda", dtype=torch.float16)
        w = torch.randn(n, k, device="cuda", dtype=torch.float16)
        mask = torch.tensor([1, 1, 0, 0], device="cuda", dtype=torch.float16).repeat(n, k // 4)
        w24 = w * mask
        ws = to_sparse_semi_structured(w24)
        dense, nd = timed(lambda: F.linear(x, w24))
        sparse, ns = timed(lambda: F.linear(x, ws))
        err = (F.linear(x, w24) - F.linear(x, ws)).abs().max().item()
        save({"idee": "V1-2din4", "forma": [m, k, n], "dens_ms": round(dense, 3), "rar_ms": round(sparse, 3),
              "zgomot_ms": round(max(nd, ns), 3), "castig": round(dense / sparse, 3), "eroare_max": err})


# ---------------------------------------------------------------- V2: the whole step recorded once (CUDA graph)
def make_model(a):
    torch.manual_seed(1)
    m = banc.GPT(a).cuda()
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, betas=(0.9, 0.95), weight_decay=0.1, fused=True, capturable=True)
    return m, opt


def args(**kw):
    import argparse

    a = argparse.Namespace(d=512, layers=6, heads=8, seq=512, batch=32, mtp=1, value_embed=False, unet=False,
                           softcap=0.0, qknorm=False)
    for k, v in kw.items():
        setattr(a, k, v)
    return a


def v2():
    for batch, d in [(32, 512), (8, 512), (8, 256)]:  # small steps are where launch overhead shows
        a = args(batch=batch, d=d)
        x = torch.randint(0, 256, (a.batch, a.seq), device="cuda")
        y = torch.randint(0, 256, (a.batch, a.seq), device="cuda")

        m, opt = make_model(a)

        def step():
            opt.zero_grad(set_to_none=False)
            with torch.autocast("cuda", dtype=torch.bfloat16):
                loss = m(x, y)[0]
            loss.backward()
            opt.step()

        eager, ne = timed(step)

        m, opt = make_model(a)
        s = torch.cuda.Stream()
        s.wait_stream(torch.cuda.current_stream())
        with torch.cuda.stream(s):
            for _ in range(3):
                opt.zero_grad(set_to_none=False)
                with torch.autocast("cuda", dtype=torch.bfloat16):
                    loss = m(x, y)[0]
                loss.backward()
                opt.step()
        torch.cuda.current_stream().wait_stream(s)
        g = torch.cuda.CUDAGraph()
        opt.zero_grad(set_to_none=False)
        with torch.cuda.graph(g):
            with torch.autocast("cuda", dtype=torch.bfloat16):
                loss = m(x, y)[0]
            loss.backward()
            opt.step()
        graph, ng = timed(g.replay)
        save({"idee": "V2-pas-inregistrat", "batch": batch, "d": d, "obisnuit_ms": round(eager, 3),
              "graf_ms": round(graph, 3), "zgomot_ms": round(max(ne, ng), 3), "castig": round(eager / graph, 3)})


# ---------------------------------------------------------------- V3: fewer, bigger kernels (torch.compile)
def v3():
    """A true persistent "megakernel" is hand-written CUDA (weeks). The measurable step here: fusing the step into
    fewer kernels with torch.compile (default, then max-autotune with its own CUDA graphs), against plain PyTorch."""
    a = args()
    x = torch.randint(0, 256, (a.batch, a.seq), device="cuda")
    y = torch.randint(0, 256, (a.batch, a.seq), device="cuda")
    res = {}
    for mode in [None, "default", "max-autotune"]:
        m, opt = make_model(a)
        fwd = m if mode is None else torch.compile(m, mode=mode)

        def step():
            opt.zero_grad(set_to_none=True)
            with torch.autocast("cuda", dtype=torch.bfloat16):
                loss = fwd(x, y)[0]
            loss.backward()
            opt.step()

        t0 = time.time()
        ms, noise = timed(step, warm=15)
        res[mode or "obisnuit"] = (round(ms, 3), round(noise, 3), round(time.time() - t0, 1))
    base = res["obisnuit"][0]
    save({"idee": "V3-mai-putine-nuclee", "rezultate_ms_zgomot_compilare_s": res,
          "castig_default": round(base / res["default"][0], 3),
          "castig_max_autotune": round(base / res["max-autotune"][0], 3)})


# ---------------------------------------------------------------- V4: hot data kept in L2 (3 MB on this card)
class AccessPolicyWindow(ctypes.Structure):
    _fields_ = [("base_ptr", ctypes.c_void_p), ("num_bytes", ctypes.c_size_t), ("hitRatio", ctypes.c_float),
                ("hitProp", ctypes.c_int), ("missProp", ctypes.c_int)]


class StreamAttrValue(ctypes.Union):
    _fields_ = [("accessPolicyWindow", AccessPolicyWindow), ("pad", ctypes.c_char * 64)]


def v4():
    import glob

    libs = sorted(glob.glob(str(Path(torch.__file__).parent.parent / "nvidia/cuda_runtime/lib/libcudart.so*")))
    rt = ctypes.CDLL(libs[0])
    limit_persisting_l2 = 0x06  # cudaLimitPersistingL2CacheSize
    attr_access_policy = 1  # cudaStreamAttributeAccessPolicyWindow
    persisting, streaming = 2, 1  # cudaAccessPropertyPersisting / Streaming

    l2 = torch.cuda.get_device_properties(0).L2_cache_size
    # the hot tensor: a 2 MB weight read again and again, while a big stream of other data goes through the cache
    hot = torch.randn(1024, 1024, device="cuda", dtype=torch.float16)
    cold = torch.randn(64, 1024, 1024, device="cuda", dtype=torch.float16)  # 128 MB passing through
    xs = torch.randn(256, 1024, device="cuda", dtype=torch.float16)

    def work():
        for i in range(64):
            _ = cold[i].sum()  # evicts the cache
            _ = xs @ hot  # wants `hot` in L2

    before, nb = timed(work, reps=20)
    rc = rt.cudaDeviceSetLimit(limit_persisting_l2, ctypes.c_size_t(min(l2 * 3 // 4, hot.numel() * 2)))
    v = StreamAttrValue()
    v.accessPolicyWindow = AccessPolicyWindow(hot.data_ptr(), hot.numel() * 2, 1.0, persisting, streaming)
    stream = torch.cuda.current_stream().cuda_stream
    rc2 = rt.cudaStreamSetAttribute(ctypes.c_void_p(stream), attr_access_policy, ctypes.byref(v))
    after, na = timed(work, reps=20)
    v.accessPolicyWindow = AccessPolicyWindow(0, 0, 0.0, streaming, streaming)
    rt.cudaStreamSetAttribute(ctypes.c_void_p(stream), attr_access_policy, ctypes.byref(v))
    rt.cudaCtxResetPersistingL2Cache()
    save({"idee": "V4-L2", "l2_MB": round(l2 / 2**20, 2), "fara_ms": round(before, 3), "cu_ms": round(after, 3),
          "zgomot_ms": round(max(nb, na), 3), "castig": round(before / after, 3), "cod_cuda": [rc, rc2]})


if __name__ == "__main__":
    GUARD = banc.HeatGuard()
    time.sleep(6)
    which = sys.argv[1] if len(sys.argv) > 1 else "toate"
    for name, fn in [("v1", v1), ("v2", v2), ("v3", v3), ("v4", v4)]:
        if which in (name, "toate"):
            fn()
