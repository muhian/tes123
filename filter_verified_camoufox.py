"""Filter verified_camoufox.csv to accessible links and write a single submit txt."""
import csv
from pathlib import Path

BASE = Path(__file__).parent
INP = BASE / "verified_camoufox.csv"
OUT = BASE / "final" / "submit_ready_verified_camoufox.txt"

rows = []
if not INP.exists():
    print(f"Not found: {INP}")
else:
    with open(INP, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            # consider accessible if status_code is 200 and no fatal error
            sc = (r.get("status_code") or "").strip()
            err = (r.get("error") or "").strip()
            verdict = (r.get("verdict") or "").strip().lower()
            if sc == "200" and not err and verdict in ("high", "medium", "spam"):
                key = r.get("normalized_key") or r.get("raw_url") or ""
                if key.startswith("http://") or key.startswith("https://"):
                    url = key
                else:
                    url = "https://" + key
                rows.append(url)
    # dedupe
    seen = set()
    uniq = []
    for u in rows:
        if u not in seen:
            seen.add(u)
            uniq.append(u)
    OUT.parent.mkdir(exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        for u in uniq:
            f.write(u + "\n")
    print(f"Wrote {len(uniq)} links to {OUT}")
