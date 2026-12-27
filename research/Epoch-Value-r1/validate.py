"""Independent run integrity checks. No GPU or model needed."""
import json, hashlib, sys
from pathlib import Path
import numpy as np


def digest(p):
    with p.open("rb") as fp:
        return hashlib.file_digest(fp, "sha256").hexdigest()


def validate(root, run=None):
    code = root.name == "code_data"
    meta = json.loads((root / "manifest.json").read_text())
    assert digest(root/"tokenizer.json") == meta["tokenizer"]
    preprocessor = "code_data.py" if code else "prepare27.py" if meta.get("domain_percent")==27 else "prepare.py"
    assert digest(Path(preprocessor)) == meta["script"]
    steps = meta.get("steps",256)
    expected = {"A":1,"B":1,"G1":1,"G2":1,"G4":1,"G8":1,"warm":8}
    shapes = {k:(v*steps*16,513) for k,v in expected.items()}
    shapes.update(panel=(64,513),blind=(512 if code else 1024,513))
    seen, hashes = set(), set()
    docs = []
    for f,info in enumerate(meta["families"]):
        assert info["family"] == f
        if code:
            files = [entry[0] for role in info["files"].values() for entry in role]
            for key in ["panel0","panel1"]:
                t = [item[3] for item in info["files"][key]]
                assert t[::2] == t[1::2] and len(set(t)) == 16
        else:
            files = [i for role in info["article_ids"].values() for pool in role for i in pool]
        assert len(files)==len(set(files)) and seen.isdisjoint(files)
        docs.append(len(files))
        seen.update(files)
        p = root / f"family{f}.npz"
        assert digest(p)==info["sha256"]
        with np.load(p) as arr:
            assert set(arr.files)==set(shapes)
            for k,shape in shapes.items():
                a=arr[k]
                assert a.dtype==np.uint16 and a.shape==shape and a.max()<8192
                keys={hashlib.sha256(row.tobytes()).digest() for row in a}
                assert len(keys)==len(a), ("identical sequence in role", k,f)
                assert hashes.isdisjoint(keys), ("identical sequence across roles",k,f)
                hashes.update(keys)
    result=dict(family_files=docs,distinct_files=len(seen),distinct_windows=len(hashes),steps=steps)
    assert len(seen)==meta.get("distinct_files",meta.get("used_articles"))
    if run:
        rows = [json.loads(s) for s in (run/"paired.jsonl").read_text().splitlines()]
        log = [json.loads(s) for s in (run/"log.jsonl").read_text().splitlines()]
        assert len(rows)==24 and len(log)==6
        for f in range(3):
            start,end=log[2*f:2*f+2]
            assert start["family"] == end["family"] == f
            assert start["script"] == digest(Path("pilot.py"))
            assert start["protocol"] == digest(Path("Protocol-r2.md"))
            assert start["data"] == meta["families"][f]["sha256"]
            assert start["seed"] == 40913+701*f
            assert end["train_tokens"] == 42*steps*8192
            for s in "AB":
                rr = [r for r in rows if r["family"]==f and r["stream"]==s]
                assert [r["epoch"] for r in rr]==[1,2,4,8]
                # A replay after pass one is exactly the parent state after pass two.
                for key in ("domain","general"):
                    assert abs(rr[0]["R"][key]-rr[1]["parent"][key])<1e-6
                assert np.allclose(rr[0]["calEndR"],rr[1]["cal0"],atol=1e-6,rtol=0)
                for r in rr:
                    for arm in "RG":
                        b = np.array(r["cal8"+arm])
                        c = np.array(r["calEnd"+arm])
                        a = np.array(r["cal0"])
                        assert all(x.shape == (64,) and np.all(np.isfinite(x)&(x>0)) for x in (a,b,c))
                        assert np.isfinite(r["align"+arm])
                        assert np.isfinite(r["terminal_train"+arm])
                        for part, key in zip(np.split(b,2),("domain","general")):
                            assert abs(part.mean()-r["probe"+arm][key])<1e-10
        result.update(complete=True,verified_replay_transitions=6,paired_decisions=len(rows),
                      labels_sha256=digest(run/"paired.jsonl"))
        (run/"integrity.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))


if __name__=="__main__":
    validate(*map(Path,sys.argv[1:]))

