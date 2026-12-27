"""Paired, one-block LM interventions. No model weights or network access needed."""
import argparse
import hashlib
import json
import math
import time
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as F
from torch import nn

ROOT = Path(__file__).resolve().parent
D = 512
V = 8192
N = 512
BS = 16
STEPS = 256
LR = 0.0006
EXPOSURES = (1, 2, 4, 8)
LN2 = math.log(2)
DEVICE = "cuda"


def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()


def record(path, row):
    with path.open("a", encoding="utf8") as out:
        out.write(json.dumps(row, allow_nan=False) + "\n")


def tick():
    torch.cuda.synchronize()
    return time.perf_counter()


class Block(nn.Module):
    def __init__(self):
        super().__init__()
        self.n1 = nn.LayerNorm(D)
        self.n2 = nn.LayerNorm(D)
        self.qkv = nn.Linear(D, 3*D, bias=False)
        self.proj = nn.Linear(D, D, bias=False)
        self.up = nn.Linear(D, 4*D, bias=False)
        self.down = nn.Linear(4*D, D, bias=False)

    def forward(self, x):
        B, T, _ = x.shape
        q, k, v = self.qkv(self.n1(x)).view(B, T, 3, 8, D//8).permute(2, 0, 3, 1, 4).unbind()
        att = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.proj(att.transpose(1, 2).reshape(B, T, D))
        return x + self.down(F.gelu(self.up(self.n2(x)), approximate="tanh"))


class Model(nn.Module):
    def __init__(self):
        super().__init__()
        self.emb = nn.Embedding(V, D)
        self.pos = nn.Parameter(torch.randn(N, D) * .01)
        self.layers = nn.Sequential(*[Block() for _ in range(6)], nn.LayerNorm(D))
        for layer in self.modules():
            if isinstance(layer, (nn.Linear, nn.Embedding)):
                nn.init.normal_(layer.weight, std=.02)
        for block in self.layers[:-1]:
            for proj in [block.proj, block.down]:
                nn.init.normal_(proj.weight, std=.02 / math.sqrt(12))

    def forward(self, batch):
        x = self.emb(batch[:, :-1]) + self.pos
        h = self.layers(x)
        return F.linear(h, self.emb.weight)


def loss(model, x, per_seq=False):
    with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
        z = model(x)
        out = F.cross_entropy(z.flatten(0, 1), x[:, 1:].reshape(-1),
                              reduction="none" if per_seq else "mean")
    return out.view(-1, N).mean(1) / LN2 if per_seq else out


def copy_state(tensors):
    return [p.detach().clone() for p in tensors]


@torch.no_grad()
def restore(tensors, state):
    assert len(tensors) == len(state)
    for p, s in zip(tensors, state):
        p.copy_(s)


class Engine:
    def __init__(self, seed, graphs=True):
        torch.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
        self.m = Model().cuda()
        self.params = list(self.m.parameters())
        self.lr = torch.tensor(LR, device=DEVICE)
        self.opt = torch.optim.AdamW(self.params, lr=self.lr, betas=(.9, .95),
                                     weight_decay=.1, fused=True, capturable=True)
        self.buf = torch.randint(0, V, (BS, N+1), device=DEVICE)
        self.graph = None
        init = copy_state(self.params)
        stream = torch.cuda.Stream()
        stream.wait_stream(torch.cuda.current_stream())
        with torch.cuda.stream(stream):
            for _ in range(4):
                self.one_step()
        torch.cuda.current_stream().wait_stream(stream)
        if graphs:
            self.graph = torch.cuda.CUDAGraph()
            with torch.cuda.graph(self.graph):
                self.one_step()
        self.state = self.params + [v for p in self.params for v in self.opt.state[p].values()]
        assert all(isinstance(s, torch.Tensor) and s.is_cuda for s in self.state)
        restore(self.params, init)
        for s in self.state[len(self.params):]:
            s.zero_()

    def one_step(self):
        self.opt.zero_grad(set_to_none=True)
        objective = loss(self.m, self.buf)
        objective.backward()
        self.last = objective.detach()
        nn.utils.clip_grad_norm_(self.params, 1.)
        self.opt.step()

    def train(self, batches, warm=False):
        for j, rows in enumerate(batches):
            if warm and j < 64:
                self.lr.fill_(LR * (j+1)/64)
            self.buf.copy_(rows)
            if self.graph is None:
                self.one_step()
            else:
                self.graph.replay()

    @torch.no_grad()
    def evaluate(self, rows):
        v = torch.cat([loss(self.m, part, True) for part in rows.split(BS)])
        return v.cpu().double().numpy()

    def gradient(self, panel):
        # autograd.grad leaves the training buffers and AdamW state intact.
        total = [torch.zeros_like(p) for p in self.params]
        for part in panel.split(BS):
            obj = loss(self.m, part) * (len(part) / (len(panel) * LN2))
            grad = torch.autograd.grad(obj, self.params)
            torch._foreach_add_(total, grad)
        return total

    def score_alignment(self, state, grad):
        with torch.no_grad():
            return torch.stack([((start - p) * g).sum()
                                for start, p, g in zip(state, self.params, grad)]).sum().item()


def means(val):
    assert np.isfinite(val).all() and len(val) % 2 == 0
    a, b = np.split(val, 2)
    return dict(domain=float(a.mean()), general=float(b.mean()))


def order(rows, seed):
    rng = np.random.default_rng(seed)
    idx = torch.as_tensor(rng.permutation(len(rows)), device=DEVICE)
    return rows.index_select(0, idx).view(-1, BS, N+1)


def benchmark(engine, output):
    m = engine
    x = torch.randint(0, V, (100, BS, N+1), device=DEVICE)
    t = tick()
    m.train(x)
    secs = tick()-t
    t = tick()
    parent = copy_state(m.state)
    snapshot_s = tick()-t
    t = tick()
    panel = x[10:14].flatten(0, 1)
    m.evaluate(panel)
    eval_s = tick()-t
    m.train(x[:12])
    end = copy_state(m.state)
    t = tick()
    restore(m.state, parent)
    restore_s = tick()-t
    # A full decision includes a gradient measurement, evaluations and branch copies.
    grad = m.gradient(panel)
    m.train(x[:1])
    m.score_alignment(parent, grad)
    m.train(x[1:8])
    m.evaluate(panel)
    trial = copy_state(m.state)
    m.train(x[12:16])
    restore(m.state, trial)
    m.train(x[8:12])
    err = max(torch.stack([(s-r).abs().amax() for s, r in zip(m.state, end)]).tolist())
    data = dict(device=torch.cuda.get_device_name(), torch=torch.__version__,
                cuda=torch.version.cuda, graphs=m.graph is not None,
                parameters=sum(p.numel() for p in m.params), seconds_100=secs,
                tokens_s=100*BS*N/secs, snapshot_s=snapshot_s, restore_s=restore_s,
                calibration_s=eval_s, resume_max_abs_error=err,
                peak_mib=torch.cuda.max_memory_allocated()/2**20,
                last_loss=float(m.last.item()), steps=int(m.opt.state[m.params[0]]['step'].item()))
    print(json.dumps(data), flush=True)
    record(output/"benchmark.jsonl", data)
    assert err < 1e-5 and data["steps"] == 112 and math.isfinite(data["last_loss"])


def run(family, output, source, graphs):
    seed = 40913 + 701 * family
    datafile = source/f"family{family}.npz"
    info = json.loads((source/"manifest.json").read_text(encoding="utf8"))
    steps = int(info.get("steps", STEPS))
    assert info["families"][family]["sha256"] == digest(datafile)
    def get(rows):
        assert rows.max() < V and rows.min() >= 0 and rows.shape[-1] == N+1
        return torch.as_tensor(rows.astype(np.int64), device=DEVICE)
    with np.load(datafile) as src:
        data = {k:get(src[k]) for k in src.files}
    panel, blind = data["panel"], data["blind"]
    assert len(panel) == 64 and len(blind) % (BS*2) == 0
    m = Engine(seed, graphs)
    torch.cuda.reset_peak_memory_stats()
    t0 = tick()
    record(output/"log.jsonl", dict(family=family, seed=seed, script=digest(Path(__file__)),
           data=digest(datafile), gpu=torch.cuda.get_device_name(), torch=torch.__version__,
           graph=graphs, protocol=digest(ROOT/"Protocol-r2.md"), steps=steps))
    bg = order(data["warm"], seed)
    assert len(bg) == steps*8
    m.train(bg, True)
    warm = copy_state(m.state)
    warm_seconds = tick()-t0
    print(f"Family {family} initial training {warm_seconds:.1f}s", flush=True)
    for stream, other in (("A","B"), ("B","A")):
        restore(m.state, warm)
        for epoch in range(1,10):
            tokens = order(data[stream], seed + epoch)
            assert len(tokens) == steps
            if epoch-1 not in EXPOSURES:
                m.train(tokens)
                continue
            e = epoch-1
            timer = {}
            row = dict(family=family, stream=stream, epoch=e, seconds=timer)
            row["parent"] = means(m.evaluate(blind))
            t = tick()
            state = copy_state(m.state)
            timer["copy"] = tick()-t
            t = tick()
            v0 = m.evaluate(panel)
            row["cal0"] = v0.tolist()
            timer["eval0"] = tick()-t
            t = tick()
            grad = m.gradient(panel)
            timer["gradient"] = tick()-t
            for name, rows in [("F",order(data[other], seed+epoch)),
                               ("G",order(data[f"G{e}"], seed+epoch)), ("R",tokens)]:
                t = tick()
                restore(m.state, state)
                timer[name+"restore"] = tick()-t
                assert len(rows) == steps
                if name != "F":
                    t = tick()
                    m.train(rows[:1])
                    timer[name+"first"] = tick()-t
                    t = tick()
                    row["align"+name] = m.score_alignment(state, grad)
                    timer[name+"align"] = tick()-t
                    t = tick()
                    m.train(rows[1:8])
                    timer[name+"next7"] = tick()-t
                    t = tick()
                    short = m.evaluate(panel)
                    timer[name+"eval"] = tick()-t
                    row["probe"+name] = means(short)
                    row["cal8"+name] = short.tolist()
                t = tick()
                m.train(rows[8:] if name != "F" else rows)
                timer[name+"rest"] = tick()-t
                assert int(m.opt.state[m.params[0]]["step"].item()) == (8+epoch)*steps
                if name != "F":
                    row["calEnd"+name] = m.evaluate(panel).tolist()
                row[name] = means(m.evaluate(blind))
                row["terminal_train"+name] = m.last.item()/LN2
            del state, grad
            row["elapsed"] = tick()-t0
            record(output/"paired.jsonl", row)
            print(f"Family {family}, stream {stream}, after pass {e}: recorded at {row['elapsed']:.1f}s", flush=True)
    record(output/"log.jsonl", dict(family=family, seconds=tick()-t0, warm_seconds=warm_seconds,
        train_tokens=42*steps*BS*N, peak_mib=torch.cuda.max_memory_allocated()/2**20))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", action="store_true")
    ap.add_argument("--eager",action="store_true")
    ap.add_argument("--output",type=Path,default=ROOT/"run")
    ap.add_argument("--data",type=Path,default=ROOT/"data")
    ap.add_argument("--families",nargs="+",type=int,default=[0,1,2])
    args = ap.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(2)
    if args.bench:
        benchmark(Engine(17, not args.eager), args.output)
    else:
        out = args.output/"paired.jsonl"
        if out.exists():
            done = {json.loads(s)["family"] for s in out.read_text().splitlines()}
            if done.intersection(args.families):
                raise SystemExit("Existing family found. Use a separate output path.")
        for family in args.families:
            run(family, args.output, args.data, not args.eager)

