"""Convert local WikiText-103 raw train files into disjoint family arrays."""
from pathlib import Path
import re, json, hashlib, math, random, time
from collections import Counter
import os
os.environ["RAYON_NUM_THREADS"] = "7"
import numpy as np
import pyarrow.parquet as pq
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "prose27"
SEED = 948723
N = 512
M = 4096
SPLIT = ["D","G"]
WORDS = re.compile("[a-z]+")
TERMS = set("""
species genus family population habitat breeding bird forest plants plant flowers leaf leaves
fossil bone bones animal animals fish predator prey insect birds specimens specimen eggs
energy science scientific research system systems theory equation equations model models
data information computer software hardware network transmission technology technical memory
programming code algorithm algorithms mathematics mathematical number numbers function functions
engine engines engineering power electric electrical motor turbine design designed development
aircraft flight air wing speed range radar fuel rocket satellite spacecraft mission launch
bridge railway line construction built passenger passengers train trains transport road route
physics quantum particle particles motion force field magnetic mass light gas water solar
surface temperature pressure volume chemical chemistry acid reaction molecule molecular oxygen
dna genes gene protein cell cells body studies treatment medical disease health cancer
island islands ocean sea river mountain mountains volcano rock rocks ice weather wind rainfall
storm hurricane tropical climate geology earth space planet star stars universe orbit
""".split())


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def paragraphs(files):
    for path in files:
        for part in pq.ParquetFile(path).iter_batches(batch_size=8192, columns=["text"]):
            for text in part.column(0).to_pylist():
                yield text.strip()


def documents(files, diagnostics):
    # Remove repeated prose before assignment, keeping the first occurrence.
    seen, titles = set(), set()
    current = []
    active = False
    for line in paragraphs(files):
        if not line:
            continue
        if re.fullmatch(r"= [^=].*? [=]", line) and not line.endswith(" = ="):
            if active and current:
                yield "\n".join(current)
            title = line.casefold()
            active = title not in titles
            if not active:
                diagnostics["duplicate_titles"] += 1
            titles.add(title)
            current = [line]
        elif active:
            if len(line) >= 110:
                w = WORDS.findall(line.lower())
                if len(w) >= 20:
                    # Shared prefix, suffix or middle of a paragraph prevents reuse.
                    keys = [hashlib.blake2b(" ".join(s).encode(), digest_size=12).digest()
                            for s in [w[:18], w[-18:], w[(len(w)-18)//2:(len(w)-18)//2+18]]]
                    if any(k in seen for k in keys):
                        diagnostics["removed_paragraphs"] += 1
                        continue
                    seen.update(keys)
            current.append(line)
    if active and current:
        yield "\n".join(current)


def classify(s):
    w = WORDS.findall(s.lower())
    return sum(t in TERMS for t in w) / max(1, len(w))


def prep():
    tic = time.monotonic()
    paths = sorted((ROOT/"raw").glob("train-*.parquet"))
    assert len(paths) == 2
    DATA.mkdir(exist_ok=True)
    if (DATA/"manifest.json").exists():
        raise FileExistsError("Input set already prepared")
    stats = Counter()
    docs = [x for x in documents(paths,stats) if len(x) >= 2500]
    assert len(docs)>10000, len(docs)
    rng = random.Random(SEED)
    rng.shuffle(docs)
    print(len(docs), "articles retained", stats, flush=True)
    tokenizer = Tokenizer(models.BPE(unk_token="[UNK]"))
    tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    trainer = trainers.BpeTrainer(vocab_size=8192, min_frequency=2, special_tokens=["[END]", "[UNK]"],
                initial_alphabet=pre_tokenizers.ByteLevel.alphabet(), show_progress=False)
    # A separate pool is used once to fit a shared tokenizer.
    tokenizer.train_from_iterator(iter(docs[:900]), trainer=trainer)
    tokenizer.save(str(DATA/"tokenizer.json"))
    docs = docs[900:]
    scores = [classify(s) for s in docs]
    rank = sorted(range(len(docs)), key=lambda i:-scores[i])
    cut = len(rank)*27//100
    groups = [rank[:cut], rank[cut:]]
    for ids in groups:
        rng.shuffle(ids)
    print("Domain threshold", scores[rank[cut-1]], "seconds", time.monotonic()-tic, flush=True)
    info = dict(source="Salesforce/wikitext wikitext-103-raw-v1 train",
        source_files={p.name:sha(p) for p in paths}, script=sha(Path(__file__)), seed=SEED, domain_percent=27,
        tokenizer=sha(DATA/"tokenizer.json"), vocabulary=tokenizer.get_vocab_size(),
        domains=[len(g) for g in groups], threshold=scores[rank[cut-1]], stats=dict(stats), families=[])
    used = set()
    cached = []
    for off in range(0,len(docs),64):
        enc = tokenizer.encode_batch(docs[off:off+64])
        cached.extend(np.asarray(v.ids,dtype=np.uint16) for v in enc)
        if not off%8192:
            print("Encoded",off,"articles",flush=True)

    def take(ids, role, count):
        chosen, batches = [], []
        have = 0
        while have < count:
            idx = ids.pop()
            assert idx not in used
            used.add(idx)
            chosen.append(idx)
            a = cached[idx]
            if len(a)<N+1:
                continue
            # Subsample a single complete excerpt for each calibration document.
            if role=="panel":
                k = rng.randrange(len(a)-N)
                rows = a[k:k+N+1].reshape(1, N+1)
            else:
                rows = np.lib.stride_tricks.sliding_window_view(a,N+1)[::N]
            batches.append(rows[:count-have])
            have += len(batches[-1])
        splits[role].append(chosen)
        return np.concatenate(batches)

    def pair(rows):
        # Lexical overlap of BPE trigrams, computed without any model scores.
        sets = [set(map(tuple, np.lib.stride_tricks.sliding_window_view(row,3).tolist())) for row in rows]
        pairs, sims = [], []
        pool = list(range(len(rows)))
        while len(pairs)<32:
            i = pool.pop(0)
            def sim(j):
                return len(sets[i]&sets[j])/math.sqrt(len(sets[i])*len(sets[j]))
            j = max(pool,key=sim)
            pairs.extend([i,j])
            sims.append(sim(j))
            pool.remove(j)
        panel_quality.append(float(np.mean(sims)))
        return rows[pairs]

    for f in range(3):
        splits = {k:[] for k in ["panel","blind","warm","A","B","G1","G2","G4","G8"]}
        panel_quality = []
        arrays = {}
        arrays["panel"] = np.concatenate([pair(take(g,"panel",128)) for g in groups])
        arrays["blind"] = np.concatenate([take(g,"blind",512) for g in groups])
        arrays["warm"] = np.concatenate([take(groups[0],"warm",2*M),take(groups[1],"warm",6*M)])
        for k in ("A","B","G1","G2","G4","G8"):
            arrays[k] = take(groups[int(k[0]=="G")],k,M)
        out = DATA/f"family{f}.npz"
        np.savez(out,**arrays)
        meta = dict(family=f,sha256=sha(out),panel_similarity=panel_quality,article_ids=splits,
                    shapes={k:v.shape for k,v in arrays.items()})
        info["families"].append(meta)
        print("Family",f, "packed", "remaining articles",list(map(len,groups)),
              "seconds", time.monotonic()-tic, flush=True)
    info["used_articles"] = len(used)
    (DATA/"manifest.json").write_text(json.dumps(info,indent=1),encoding="utf8")


if __name__=="__main__":
    prep()


