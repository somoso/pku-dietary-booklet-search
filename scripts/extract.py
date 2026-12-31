#!/usr/bin/env python3
"""Step 1: read the food lists out of the NSPKU booklet, exactly as printed.

    python3 scripts/extract.py path/to/booklet.pdf      -> data/raw.json

Nothing is corrected here. Typesetting mistakes in the booklet are dealt with
in curation.py, so that every departure from the printed text is on record.
"""
import json
import re
import sys
from pathlib import Path

import pdfplumber

ROOT = Path(__file__).resolve().parent.parent

# How each list page is laid out (PDF points).
#   columns: left edge of each column of foods
#   y:       vertical extent of the list (excludes titles and advice boxes)
#   flow:    True  = a section carries on from the foot of one column to the next
#            False = headings span the page, with the columns underneath them
#   skip:    (x0, top, bottom) advice boxes sitting inside the list area
PAGES = {
    9: dict(light="red", columns=(45, 230), y=(170, 530), flow=True),
    10: dict(light="amber", columns=(45, 230), y=(170, 550), flow=True),
    11: dict(light="amber", columns=(45, 230), y=(50, 190), flow=False),
    12: dict(light="green", columns=(45, 168, 291), y=(135, 560), flow=False),
    13: dict(light="green", columns=(45, 168, 291), y=(30, 555), flow=False,
             skip=[(290, 400, 445), (290, 503, 545)]),
    14: dict(light="green", columns=(45, 230), y=(130, 500), flow=True),
    15: dict(light="green", columns=(45, 230), y=(50, 310), flow=True),
    16: dict(light="green", columns=(45, 230), y=(155, 365), flow=False),
}
AMOUNT = re.compile(r"^(\d+)\s*(g|ml)$")
WRAP_GAP = 13  # lines closer together than this belong to the same entry


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def page_rows(page, number, cfg):
    words = page.extract_words(
        extra_attrs=["size", "fontname"], keep_blank_chars=True, x_tolerance=2)
    cols = cfg["columns"]
    lines = {}
    for w in words:
        text = clean(w["text"])
        if not text or not cfg["y"][0] <= w["top"] <= cfg["y"][1]:
            continue
        if any(w["x0"] >= x and a <= w["top"] <= b for x, a, b in cfg.get("skip", [])):
            continue
        col = max((i for i, x in enumerate(cols) if w["x0"] >= x - 6), default=0)
        lines.setdefault((col, round(w["top"])), []).append((w["x0"], text, w))

    parsed = []
    for (col, top), parts in lines.items():
        parts.sort(key=lambda p: p[0])
        heading = parts[0][2]["size"] > 9.2 and "Bold" in parts[0][2]["fontname"]
        amount = next((m for p in parts if (m := AMOUNT.match(p[1]))), None)
        text = clean(" ".join(p[1] for p in parts if not AMOUNT.match(p[1])))
        parsed.append(dict(col=col, top=top, heading=heading, text=text, amount=amount))

    if cfg["flow"]:
        parsed.sort(key=lambda l: (l["col"], l["top"]))
    else:
        bands = sorted(l["top"] for l in parsed if l["heading"])
        parsed.sort(key=lambda l: (
            sum(b <= l["top"] for b in bands), not l["heading"], l["col"], l["top"]))

    rows, section, previous = [], None, None
    for line in parsed:
        wraps = (previous and line["col"] == previous["col"]
                 and previous["heading"] == line["heading"]
                 and 0 < line["top"] - previous["top"] <= WRAP_GAP + (2 if line["heading"] else 0))
        if line["heading"]:
            section = f"{section} {line['text']}" if wraps else line["text"]
            # A heading with nothing under it is itself the food (e.g. TOFU).
            if not wraps or not rows or rows[-1]["text"]:
                rows.append(dict(page=number, light=cfg["light"], section=section, text=""))
            else:
                rows[-1]["section"] = section
        else:
            dash = re.match(r"^[–-]\s", line["text"]) or line["text"].startswith("(*")
            if (wraps or dash) and rows and rows[-1]["text"]:
                rows[-1]["text"] += " " + line["text"]
            elif rows and not rows[-1]["text"] and rows[-1]["section"] == section:
                rows[-1]["text"] = line["text"]
            else:
                rows.append(dict(page=number, light=cfg["light"], section=section, text=line["text"]))
            if line["amount"]:
                rows[-1]["amount"] = int(line["amount"][1])
                rows[-1]["unit"] = line["amount"][2]
        previous = line
    return rows


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with pdfplumber.open(sys.argv[1]) as pdf:
        rows = [r for n, cfg in PAGES.items() for r in page_rows(pdf.pages[n - 1], n, cfg)]
    out = ROOT / "data" / "raw.json"
    out.write_text("[\n" + ",\n".join(
        "  " + json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
    print(f"{len(rows)} rows -> {out}")


if __name__ == "__main__":
    main()
