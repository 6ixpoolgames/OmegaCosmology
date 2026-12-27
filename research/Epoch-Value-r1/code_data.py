"""Local, reproducible pretraining corpus from installed open-source Python packages.
All derived data stay on the training machine. No package code is executed here.
"""
import os, hashlib, re, time, json, random, subprocess, sys, argparse
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from tokenizers import Tokenizer, models, pre_tokenizers, trainers

ROOT = Path(__file__).resolve().parent
SEED = 40911
OUT = ROOT/"code_data"
D = "torch torchvision transformers diffusers torchmetrics accelerate lightning".split()
G = ("aiohttp click fastapi fsspec gradio httpx huggingface_hub jedi jinja2 networkx numba numpy "
     "onnx openai packaging pandas PIL pydantic pygments requests rich scipy setuptools sklearn "
     "sqlalchemy starlette sympy yaml").split()


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def files():
    root = Path(subprocess.check_output(["uv","cache","dir"], text=True).strip())
    pkg_roots = defaultdict(list)
    for p in root.glob("archive-*/*/*.dist-info"):
        if not (p.parent/"torch").is_dir() and not any((p.parent/k).is_dir() for k in D+G):
            continue
        for k in D+G:
            if (p.parent/k).is_dir():
                pkg_roots[k].append((tuple(int(v) for v in re.findall(r"\d+",p.name.split("-")[1])),p))
    for name in D+G:
        if name not in pkg_roots:
            continue
        meta = max(pkg_roots[name],key=lambda x:(x[0],x[1].name))[1]
        packages[name] = meta.name.removesuffix(".dist-info")
        d = meta.parent/name
        for p in sorted(d.rglob("*.py")):
            if "__pycache__" in p.parts or "vendor" in str(p.relative_to(d)).lower():
                continue
            if 1500 <= p.stat().st_size <= 500000:
                yield int(name in G), p.relative_to(d.parent).as_posix(), p


def tokenize():
    rng = random.Random(SEED)
    docs = list(files())
    rng.shuffle(docs)
    seen, held, texts, stats = set(), [], [], Counter()
    for i, (kind, label, file) in enumerate(docs):
        b = file.read_bytes()
        key = hashlib.sha256(b).hexdigest()
        if key in seen:
            stats["exact_duplicates"] += 1
            continue
        seen.add(key)
        if i % 50 == 0:
            texts.append(b.decode("utf8", errors="replace"))
        else:
            held.append((kind,label,file,key))
    print("Source files",len(docs),"tokenizer files",len(texts),flush=True)
    tok = Tokenizer(models.BPE(unk_token="[UNK]"))
    tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False, use_regex=True)
    tok.train_from_iterator(texts, trainer=trainers.BpeTrainer(vocab_size=8192, min_frequency=2,
        special_tokens=["[END]","[UNK]"], initial_alphabet=pre_tokenizers.ByteLevel.alphabet(),
        show_progress=False))
    assert tok.get_vocab_size()==8192
    tok.save(str(OUT/"tokenizer.json"))
    # Find duplicate chunks using content-defined anchors. For each 64-token span
    # choose a rolling hash minimum over windows of 32 adjacent starts.
    # A common 95-token substring must contain one identical selected anchor.
    masks=set()
    lookup = defaultdict(list)
    summary = Counter()
    def encode(b):
        return b.decode("utf8", errors="replace")
    for base in range(0,len(held),64):
        part = held[base:base+64]
        ids = tok.encode_batch([encode(p.read_bytes()) for _,_,p,_ in part])
        for (kind, label, _, key), obj in zip(part, ids):
            a = np.asarray(obj.ids,dtype=np.uint16)
            rows = np.lib.stride_tricks.sliding_window_view(a,513)[::512] if len(a)>=513 else []
            if not len(rows):
                continue
            summary[kind] += len(rows)
            # Four token offsets cheaply choose anchors, then verify full 64-token content.
            x = rows.astype(np.uint32)
            h = ((x[:,:450]*np.uint32(2654435761)) ^ (x[:,13:463]*np.uint32(1597334677)) ^
                 (x[:,35:485]*np.uint32(3812015801)) ^ (x[:,63:]*np.uint32(95868937)))
            win = np.lib.stride_tricks.sliding_window_view(h,32,axis=1)
            minima = win.min(axis=2)
            # Gather a minimum from every sliding window, with ties broken to the left.
            chosen = np.zeros(h.shape,dtype=bool)
            loc = win.argmin(axis=2) + np.arange(win.shape[1])[None,:]
            chosen[np.arange(len(rows))[:,None],loc] = True
            keep = []
            for row, flag in zip(rows,chosen):
                raw = row.tobytes()
                tags = {hash(raw[2*i:2*i+128]) for i in np.flatnonzero(flag)}
                if tags.isdisjoint(masks):
                    keep.append(row)
                    masks.update(tags)
            if keep:
                pool[key]=np.stack(keep)
                # Package and first subpackage. Pairing uses provenance only.
                topic = "/".join(label.split("/")[:min(2,len(label.split("/"))-1)])
                lookup[(kind,topic)].append(key)
            stats["discarded_rows"] += len(rows)-len(keep)
        if base % 2048 == 0:
            print("Encoded", base, "files in",round(time.monotonic()-t0,1), "seconds",flush=True)
    print("Original rows",dict(summary), "filter",dict(stats),flush=True)
    return lookup, stats


def pack(lookup, stats):
    rng = random.Random(SEED+1)
    # Each source file can supply at most one role in one family.
    plans=[defaultdict(list) for _ in range(3)]
    pieces=[{} for _ in plans]
    for kind in (0,1):
        topics = {t:ids.copy() for (k,t),ids in lookup.items() if k==kind}
        for ids in topics.values():
            rng.shuffle(ids)
        print("Usable rows",kind,sum(len(pool[k]) for ids in topics.values() for k in ids),flush=True)
        for f in range(3):
            eligible=[t for t,ids in topics.items() if len(ids)>=2]
            assert len(eligible)>=16
            for t in rng.sample(eligible,16):
                for _ in range(2):
                    key=topics[t].pop()
                    plans[f]["panel"+str(kind)].append([key,rng.randrange(len(pool[key])),1,t])
        left=[k for ids in topics.values() for k in ids]
        rng.shuffle(left)
        for f in range(3):
            n=256
            while n:
                k=left.pop()
                count=min(n,len(pool[k]))
                plans[f]["blind"+str(kind)].append([k,0,count])
                n-=count
        remaining[kind] = left
    budgets = [sum(len(pool[k]) for k in ids) for ids in remaining]
    print("Remaining training rows",budgets,flush=True)
    # Select the largest common budget supported by the pre-outcome inventory.
    steps=next(n for n in [256,192,128,96,64,48,32]
               if all(b>=(3*ratio*n*16)*1.04 for b,ratio in zip(budgets,[4,10])))
    print("Optimizer steps per block",steps,flush=True)
    for f in range(3):
        for tag,kind,copies in [("warm0",0,2),("warm1",1,6),("A",0,1),("B",0,1),
                               ("G1",1,1),("G2",1,1),("G4",1,1),("G8",1,1)]:
            n=steps*16*copies
            while n:
                k=remaining[kind].pop()
                count=min(n,len(pool[k]))
                plans[f][tag].append([k,0,count])
                n-=count
    used=set()
    meta = dict(source="Local public Python library code", sources=packages, steps=steps,
                train_rows_available=budgets,script=sha(Path(__file__)),seed=SEED,
                filter=dict(stats),tokenizer=sha(OUT/"tokenizer.json"),families=[])
    for f, plan in enumerate(plans):
        arrays = defaultdict(list)
        for tag, rows in plan.items():
            role=tag[:-1] if tag[:-1] in ("warm","blind","panel") else tag
            for k,start,count,*_ in rows:
                assert k not in used
                used.add(k)
                arrays[role].append(pool[k][start:start+count])
        arr={k:np.concatenate(v) for k,v in arrays.items()}
        target=OUT/f"family{f}.npz"
        np.savez(target,**arr)
        meta["families"].append(dict(sha256=sha(target),family=f,files=plan,shapes={k:v.shape for k,v in arr.items()}))
    meta["distinct_files"]=len(used)
    (OUT/"manifest.json").write_text(json.dumps(meta,indent=1),encoding="utf8")
    print("Packed",len(used),"disjoint source files in",round(time.monotonic()-t0,1),"seconds",flush=True)


if __name__=="__main__":
    t0=time.monotonic()
    packages, pool, remaining = {}, {}, [None,None]
    OUT.mkdir(exist_ok=False)
    pack(*tokenize())

