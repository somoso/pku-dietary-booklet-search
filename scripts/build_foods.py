#!/usr/bin/env python3
"""Step 2: data/raw.json + curation.py -> src/data/foods.json

Fails if any printed row is not accounted for, or any override is unused.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

import curation as c

ROOT = Path(__file__).resolve().parent.parent


def slug(name):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def notes(pairs):
    out = []
    for text, page in pairs:
        if text not in [n["text"] for n in out]:
            out.append(dict(text=text, page=page))
    return out


def repair(raw):
    """Apply JOIN and SPLIT, recording each as a correction."""
    rows, corrections, joins, i = [], [], list(c.JOIN), 0
    while i < len(raw):
        r = raw[i]
        nxt = raw[i + 1] if i + 1 < len(raw) else {}
        join = next((j for j in joins if j[0] == r["page"] == nxt.get("page")
                     and j[1] == (r["text"], nxt.get("text"))), None)
        if join:
            joins.remove(join)
            rows.append({**r, "text": join[2]})
            corrections.append(dict(page=r["page"], printed=f"“{r['text']}” and “{nxt['text']}” on separate lines",
                                    shown=join[2], reason="One food split across two lines."))
            i += 2
            continue
        parts = c.SPLIT.get((r["page"], r["text"]))
        if parts:
            rows += [{**r, "text": p} for p in parts]
            corrections.append(dict(page=r["page"], printed=r["text"],
                                    shown=" / ".join(p.split(" – NOT")[0] for p in parts),
                                    reason="Two foods run together on one line."))
        else:
            rows.append(r)
        i += 1
    assert not joins, f"unused JOIN: {joins}"
    return rows, corrections + c.OTHER_CORRECTIONS


def main():
    raw = json.loads((ROOT / "data" / "raw.json").read_text())
    rows, corrections = repair(raw)
    foods, used = [], set()
    covered = {k for e in c.EXTRA for k in e["rows"]}

    for r in rows:
        key, sect = (r["page"], r["text"]), (r["page"], r["section"])
        if key in covered:
            used.add(key)
            continue
        if r["text"].startswith("Fresh, frozen, tinned"):
            assert sect in c.SECTION_NOTES
            continue
        o = c.FOOD.get(key, {})
        used.add(key)
        name = o.get("name", r["text"])
        if "name" not in o and re.search(r"[–*]| - |/|\(", name):
            sys.exit(f"needs a curated name: {key}")
        food = dict(id=slug(name), name=name, light=r["light"],
                    category=o.get("category", c.SECTION_CATEGORY[sect]))
        if r["light"] == "amber":
            food["exchange"] = dict(type="measured", amount=r["amount"], unit=r["unit"], state=o.get("state"))
        section_notes = [] if o.get("drop_section_notes") else c.SECTION_NOTES.get(sect, [])
        food["notes"] = notes([*o.get("notes", []), *section_notes])
        food["aliases"] = o.get("aliases", [])
        food["page"] = r["page"]
        if o.get("conditional"):
            food["conditional"] = True
        if o.get("flag"):
            food["flag"] = o["flag"]
        foods.append(food)

    for e in c.EXTRA:
        food = dict(id=slug(e["name"]), name=e["name"], light=e["light"], category=e["category"])
        if "exchange" in e:
            food["exchange"] = e["exchange"]
        food.update(notes=notes(e["notes"]), aliases=e["aliases"], page=e["page"])
        if e.get("conditional"):
            food["conditional"] = True
        if e.get("flag"):
            food["flag"] = e["flag"]
        foods.append(food)

    unused = (set(c.FOOD) | covered) - used
    assert not unused, f"curation entries matching nothing: {unused}"
    ids = [f["id"] for f in foods]
    dupes = {i for i in ids if ids.count(i) > 1}
    assert not dupes, f"duplicate ids: {dupes}"

    foods.sort(key=lambda f: slug(f["name"]))
    corrections.sort(key=lambda x: x["page"])
    out = ROOT / "src" / "data" / "foods.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(dict(
        source=dict(title="Dietary Information Booklet", publisher="NSPKU", edition="2026 (042026)",
                    url="https://www.nspku.org",
                    audience="People with PKU prescribed up to 15 g protein a day"),
        exchangeDefinition="1 exchange = 1 g protein or 50 mg phenylalanine",
        foods=foods,
        guidance=[dict(title=t, text=x, pages=p) for t, x, p in c.GUIDANCE],
        corrections=corrections), ensure_ascii=False, indent=2) + "\n")
    count = {l: sum(f["light"] == l for f in foods) for l in ("red", "amber", "green")}
    print(f"{len(foods)} foods {count} -> {out}")


if __name__ == "__main__":
    main()
