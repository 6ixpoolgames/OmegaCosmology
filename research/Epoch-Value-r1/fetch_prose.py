"""Fetch only the official two training partitions and verify against published digests."""
from pathlib import Path
from hashlib import file_digest
import requests, json, time

root = Path(__file__).resolve().parent/"raw"
root.mkdir(exist_ok=True)
api = "https://huggingface.co/api/datasets/Salesforce/wikitext"
project = "https://huggingface.co/datasets/Salesforce/wikitext"
meta = requests.get(api,params={"blobs":"true"},timeout=45)
meta.raise_for_status()
card = meta.json()
revision = card["sha"]
selected = [row for row in card["siblings"] if row["rfilename"].startswith("wikitext-103-raw-v1/train-")]
assert len(selected)==2
(root/"source.json").write_text(json.dumps(dict(revision=revision,project=project,files=selected),indent=2))
for item in selected:
    name=item["rfilename"]
    target=root/Path(name).name
    if not target.exists():
        for attempt in range(3):
            try:
                url=project+"/resolve/"+revision+"/"+name
                with requests.get(url,params={"download":"true"},timeout=(20,90),stream=True) as response:
                    if response.status_code != 200:
                        raise RuntimeError(f"HTTP {response.status_code} for {name}")
                    path=target.with_suffix(f".part{time.time_ns()}")
                    with path.open("xb") as f:
                        for data in response.iter_content(chunk_size=1024*1024):
                            f.write(data)
                with path.open("rb") as f:
                    assert file_digest(f,"sha256").hexdigest()==item["lfs"]["sha256"]
                path.rename(target)
                break
            except Exception as ex:
                print(type(ex).__name__, "attempt",attempt+1,flush=True)
                if attempt==2:
                    raise SystemExit("Transfer failed for "+name) from None
                time.sleep(3)
    with target.open("rb") as f:
        assert file_digest(f,"sha256").hexdigest()==item["lfs"]["sha256"]
    print(target.name,target.stat().st_size,"verified",flush=True)

