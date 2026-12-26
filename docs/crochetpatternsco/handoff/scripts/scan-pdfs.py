#!/usr/bin/env python3
"""Scan a folder of crochet pattern PDFs and write a first-draft keyword map.

Usage:  python3 scan-pdfs.py /path/to/pdf_folder pdf-keyword-map.csv
Needs poppler-utils (pdftotext, pdfinfo). Works on a laptop, no internet needed.

For every PDF it records: pages, size, the title guess, the pattern item guess, hook size, terms (US/UK),
language, and RIGHTS FLAGS (credits, copyright, no-sharing clauses, other people's handles, advert stamps).
It then proposes ONE primary keyword per file ("crochet <item> pattern"). When several files share the same item,
the proposal gets a numbered placeholder in the column `needs_modifier`: a human or AI must give each of those a
different modifier (size, style, skill, season, with-clothes...) or merge them into one page, so no two pages fight
for the same keyword. Then run check-keyword-conflicts.py on the finished map.
"""
import csv, os, re, subprocess, sys, collections

ITEMS = ["bunny","rabbit","koala","sheep","lamb","elf","santa","snowman","reindeer","teddy bear","bear","cat","kitten","dog","puppy","duck","frog","octopus","dragon","unicorn","penguin","owl","fox","turtle","whale","elephant","giraffe","lion","tiger","monkey","panda","mouse","pig","cow","horse","bee","butterfly","ladybug","strawberry","heart","rose","flower","sunflower","pumpkin","snowflake","ornament","christmas tree","wreath","stocking","blanket","baby blanket","hat","beanie","bonnet","scarf","cowl","mittens","gloves","socks","slippers","bag","purse","tote","headband","cardigan","sweater","jumper","shawl","poncho","top","dress","skirt","vest","washcloth","dishcloth","coaster","basket","rug","pillow","cushion","granny square","doll","mermaid","fairy","angel","van","camper","house","car","plant","cactus","mushroom","ghost","skeleton","bat","spider","cupcake","donut","keychain","bookmark","applique"]
RIGHTS = [r"all rights reserved", r"not for (re)?sale", r"(no|not) (sharing|resell|redistribut|reproduc)", r"prohibited", r"strictly", r"copyright", r"©", r"designed by", r"pattern by", r"design(er)?:", r"photos? by", r"@\w{3,}", r"instagram", r"ravelry", r"etsy", r"leaked", r"personal use only", r"for personal use"]

GROUP = {"rabbit":"bunny","kitten":"cat","puppy":"dog","lamb":"sheep","jumper":"sweater","purse":"bag","tote":"bag","dishcloth":"washcloth","teddy bear":"bear","baby blanket":"blanket","granny square":"granny square","christmas tree":"christmas tree"}

def run(cmd):
    try: return subprocess.run(cmd, capture_output=True, text=True, timeout=60).stdout
    except Exception: return ""

def text(pdf, first=None, last=None):
    c = ["pdftotext", "-layout"]
    if first: c += ["-f", str(first)]
    if last: c += ["-l", str(last)]
    return run(c + [pdf, "-"])

def scan(path):
    info = run(["pdfinfo", path]); m = re.search(r"Pages:\s+(\d+)", info); pages = int(m.group(1)) if m else 0
    head = text(path, 1, min(2, pages or 1)); tail = text(path, max(1, pages), pages) if pages > 2 else ""
    body = text(path, 1, min(pages, 6)) if pages else ""
    alltxt = (head + "\n" + tail).lower()
    lines = [l.strip() for l in head.splitlines() if len(l.strip()) > 3 and not re.search(r"crochetpatternsco|www\.|\.com|page \d", l.lower())]
    title = " ".join(lines[:2])[:90]
    low = (os.path.basename(path) + " " + body).lower().replace("_", " ").replace("-", " ")
    found = [(low.count(i), i) for i in ITEMS if re.search(r"\b" + re.escape(i) + r"s?\b", low)]
    fname = os.path.basename(path).lower().replace("_", " ").replace("-", " ")
    item = next((i for _, i in sorted(found, reverse=True) if re.search(r"\b" + re.escape(i) + r"s?\b", fname)), (sorted(found, reverse=True)[0][1] if found else ""))
    hook = re.search(r"(\d(?:[.,]\d)?)\s*mm", body.lower()); hook = hook.group(1).replace(",", ".") + " mm" if hook else ""
    terms = "UK" if re.search(r"\buk (crochet )?terms\b|treble|double crochet \(dc\).*uk", low) else ("US" if re.search(r"\bus (crochet )?terms\b|\bsc\b.*single crochet", low) else "")
    cyr = len(re.findall(r"[\u0400-\u04FF]", body)); lang = "ru?" if cyr > 20 else ("non-ascii" if len(re.findall(r"[^\x00-\x7F]", body)) > 80 else "en")
    flags = sorted({re.sub(r"\\.*", "", r) if False else r for r in RIGHTS if re.search(r, alltxt)})
    return {"pdf_file": os.path.basename(path), "pages": pages, "size_mb": round(os.path.getsize(path) / 1e6, 1), "title_guess": title, "item": item, "hook": hook, "terms": terms, "language": lang, "rights_flags": "; ".join(flags), "photos_in_pdf": "yes" if run(["pdfimages", "-list", path]).count("\n") > 3 else "no"}

def main(folder, out):
    rows = []
    for root, _, files in os.walk(folder):
        for f in sorted(files):
            if f.lower().endswith(".pdf"): rows.append(scan(os.path.join(root, f)))
    for r in rows: r["item_group"] = GROUP.get(r["item"], r["item"])
    by_item = collections.Counter(r["item_group"] for r in rows if r["item_group"])
    seen = collections.Counter()
    for r in rows:
        it = r["item_group"]
        r["primary_keyword"] = f"crochet {it} pattern" if it else ""
        if it: seen[it] += 1
        r["needs_modifier"] = f"{by_item[it]} files share item '{it}': give this one a different modifier or merge ({seen[it]}/{by_item[it]})" if it and by_item[it] > 1 else ""
        r["secondary_keywords"] = ""
        r["suggested_slug"] = re.sub(r"[^a-z0-9]+", "-", (r["primary_keyword"] or os.path.splitext(r["pdf_file"])[0]).lower()).strip("-")
        r["status"] = "needs review" if r["rights_flags"] or r["language"] != "en" or not it else "draft"
    cols = ["pdf_file","pages","size_mb","title_guess","item","item_group","hook","terms","language","photos_in_pdf","rights_flags","primary_keyword","secondary_keywords","needs_modifier","suggested_slug","status"]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    flagged = sum(1 for r in rows if r["rights_flags"])
    print(f"{len(rows)} PDFs scanned. {flagged} have rights flags (read them before publishing). {sum(1 for r in rows if r['needs_modifier'])} share an item with another file. Wrote {out}")

if __name__ == "__main__":
    if len(sys.argv) != 3: print(__doc__); sys.exit(2)
    main(sys.argv[1], sys.argv[2])
