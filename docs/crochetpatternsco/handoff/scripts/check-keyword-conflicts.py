#!/usr/bin/env python3
"""Find keyword cannibalisation between pages (published, draft or planned).

Usage:
  python3 check-keyword-conflicts.py ../content-inventory.csv [../pdf-keyword-map.csv ...]

Accepted columns (any CSV, header row required):
  id or wp_id or pdf_file          identifies the page
  primary_keyword                  the one keyword the page owns
  secondary_keywords               other keywords, separated by ; or ,
  rank_math_focus_keywords         comma list; first item is the primary (content-inventory.csv)
  url_path (optional), status (optional)
Rules (the page that owns a keyword is the only one allowed to use it as a PRIMARY):
  ERROR  two pages share the same primary keyword
  ERROR  one page's primary is another page's secondary
  WARN   two primaries have the same significant words (word order and plurals ignored)
  WARN   any keyword of one page has the same significant words as any keyword of another
  WARN   two primaries share the same pattern item (for example "bunny") unless a modifier differs
  REVIEW two pages share 2 or more significant words (possible same topic)
Rows in a map file whose status starts with 'published' are skipped (live pages come from content-inventory.csv).
Exit code 1 if there is any ERROR.
"""
import csv, re, sys, itertools

GENERIC = {"crochet","pattern","patterns","free","easy","how","to","a","the","and","of","for","pdf","amigurumi","tutorial","guide","simple","beginner","beginners","with","in","your","best","diy","make"}
KNOWN_ITEMS = ["bunny","rabbit","koala","sheep","lamb","elf","santa","snowman","teddy","bear","cat","dog","duck","frog","octopus","dragon","unicorn","penguin","owl","fox","turtle","whale","heart","rose","flower","pumpkin","snowflake","ornament","christmas","blanket","hat","beanie","scarf","bag","headband","cardigan","sweater","shawl","top","dress","skirt","washcloth","dishcloth","doll","van","camper","granny","square","stitch","border","chart","gauge","hook","yarn"]

# words that mean the same search: they must live on ONE page
SYN = {"rabbit":"bunny","bunnies":"bunny","jumper":"sweater","jersey":"sweater","kitten":"cat","puppy":"dog","purse":"bag","tote":"bag","dishcloth":"washcloth","lamb":"sheep","toque":"beanie","xmas":"christmas","camper":"van","caravan":"van","crocheted":"crochet","amigurumi":"amigurumi","circle":"ring","magic":"magic","mitt":"mittens","mitten":"mittens","teddy":"bear","dish":"washcloth","wash":"washcloth","cloth":"washcloth"}

def norm_word(w):
    w = w.lower()
    if w in SYN: return SYN[w]
    if len(w) > 3 and w.endswith("ies"): return w[:-3] + "y"
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"): return w[:-1]
    return w

def sig(k):
    return frozenset(norm_word(w) for w in re.findall(r"[a-z0-9]+", k.lower()) if w not in GENERIC)

def split(s):
    return [x.strip().lower() for x in re.split(r"[;,|]", s or "") if x.strip()]

def load(paths):
    pages = []
    for p in paths:
        with open(p, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                pid = r.get("id") or r.get("wp_id") or r.get("pdf_file") or r.get("url_path") or "?"
                status = (r.get("status") or "").lower()
                if status in ("trash",): continue
                if status.startswith("published") and "content-inventory" not in p: continue  # live pages come from content-inventory.csv
                if r.get("rank_math_focus_keywords") is not None:
                    kws = split(r["rank_math_focus_keywords"])
                    prim, sec = (kws[0] if kws else ""), kws[1:]
                else:
                    prim = (r.get("primary_keyword") or "").strip().lower()
                    sec = split(r.get("secondary_keywords"))
                if prim:
                    pages.append({"id": f"{pid}", "src": p.split('/')[-1], "primary": prim, "secondary": sec, "status": status, "path": r.get("url_path", "")})
    return pages

def main(paths):
    pages = load(paths)
    for p in pages:
        p["all"] = [p["primary"]] + p["secondary"]
        p["sigs"] = [sig(k) for k in p["all"]]
    errors, warns, reviews = [], [], []
    for a, b in itertools.combinations(pages, 2):
        label = f"[{a['src']}:{a['id']}] '{a['primary']}'  vs  [{b['src']}:{b['id']}] '{b['primary']}'"
        if a["primary"] == b["primary"]:
            errors.append("SAME PRIMARY  " + label); continue
        if a["primary"] in b["secondary"] or b["primary"] in a["secondary"]:
            errors.append("PRIMARY USED AS SECONDARY  " + label); continue
        sa, sb = a["sigs"][0], b["sigs"][0]
        if sa and sa == sb:
            warns.append("SAME WORDS IN PRIMARIES  " + label); continue
        # any keyword of A with the same significant words as any keyword of B
        hit = next(((x, y) for x, sx in zip(a["all"], a["sigs"]) for y, sy in zip(b["all"], b["sigs"]) if sx and sx == sy), None)
        if hit:
            warns.append(f"SAME WORDS ('{hit[0]}' / '{hit[1]}')  " + label); continue
        items_a = {w for w in sa if w in KNOWN_ITEMS}; items_b = {w for w in sb if w in KNOWN_ITEMS}
        if items_a and items_a == items_b and (sa - items_a) == (sb - items_b):
            warns.append("SAME ITEM, NO DIFFERENT MODIFIER  " + label); continue
        # same topic: two or more shared significant words between any two keywords
        best = max(((len(sx & sy), x, y) for x, sx in zip(a["all"], a["sigs"]) for y, sy in zip(b["all"], b["sigs"])), default=(0, "", ""))
        if best[0] >= 2:
            reviews.append(f"SHARED WORDS ('{best[1]}' / '{best[2]}'): check the two pages answer different questions  " + label)
    print(f"{len(pages)} pages checked: {len(errors)} errors, {len(warns)} warnings, {len(reviews)} to review")
    for e in errors: print("ERROR ", e)
    for w in warns: print("WARN  ", w)
    for r in reviews: print("REVIEW", r)
    return 1 if errors else 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
