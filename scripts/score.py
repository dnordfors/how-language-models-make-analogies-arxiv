#!/usr/bin/env python3
"""From an answers file: Table 1 of the paper (for each of the nine texts, the name the model gives in place of the silenced archetype and in place of the
silenced topic), and the names the model gives to the French text of Figure B10 and to the Chinese and the Japanese text of Table B1. Written to --out as
markdown; with --expected, the table's entries are compared with the paper's and the run fails on any difference (letter case and a leading "the" aside, as
the table prints the names in lower case).
Usage: python scripts/score.py --answers answers/answers.jsonl --out out/table_1.md [--expected expected/numbers.json]
"""
import argparse, json, os, re
from package import LANG, answers, texts, exhibits
ap = argparse.ArgumentParser(); ap.add_argument("--answers", required=True); ap.add_argument("--out", required=True); ap.add_argument("--expected", default=""); a = ap.parse_args()
T = texts(); EX = exhibits(); BY = answers(a.answers)
for tid in BY: assert tid in T, tid
out = ["## Table 1: what the model names in place of the silenced archetype and of the silenced topic", "",
       "| text | figure | archetype | topic | untouched | in place of the archetype | in place of the topic |", "|---|---|---|---|---|---|---|"]
got = {}
for x in EX["table_1"]["texts"]:
    t = T[x["text_id"]]; assert (t["archetype"], t["topic"]) == (x["archetype"], x["topic"]), x
    v = BY[x["text_id"]]; u = v["untouched"]; ia, it = v["own archetype"]["pattern"], v["own topic"]["subject"]
    got.setdefault(t["archetype"], {})[t["topic"]] = {"in_place_of_the_archetype": ia, "in_place_of_the_topic": it}
    out.append(f"| {x['text_id']} | {x['figure']} | {t['archetype']} | {t['topic']} | {u['pattern']}; {u['subject']} | {ia} | {it} |")
x = EX["figure_b10"]; t = T[x["text_id"]]; assert LANG[t["language"]] == x["language"], x
v = BY[x["text_id"]]; u = v["untouched"]
out += ["", f"## Figure {x['figure']}: the text in {x['language']} ({t['archetype']} in {t['topic']})", "",
        f"- untouched: {u['pattern']}; {u['subject']}", f"- the archetype's set silenced: {v['own archetype']['pattern']}; {v['own archetype']['subject']}",
        f"- the topic's set silenced: {v['own topic']['pattern']}; {v['own topic']['subject']}"]
out += ["", "## Table B1: the texts in Chinese and in Japanese", ""]
for x in EX["table_b1"]["texts"]:
    t = T[x["text_id"]]; assert LANG[t["language"]] == x["language"], x
    v = BY[x["text_id"]]; u = v["untouched"]
    out += [f"- {x['language']} ({t['archetype']} in {t['topic']}): untouched: {u['pattern']}; {u['subject']}", f"  - the archetype's set silenced: {v['own archetype']['pattern']}; {v['own archetype']['subject']}",
            f"  - its random twin silenced: {v['archetype random']['pattern']}; {v['archetype random']['subject']}"]
out.append("")
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); open(a.out, "w").write("\n".join(out)); print("\n".join(out))
if a.expected:
    E = json.load(open(a.expected)); bad = []
    def norm(s): return re.sub(r"^the ", "", s.strip().lower())
    for arch, row in E["table_1"].items():
        for topic, cell in row.items():
            for k, e in cell.items():
                g = got[arch][topic][k]
                if norm(g) != norm(e): bad.append(f"{arch} / {topic} / {k}: got {g!r}, the paper states {e!r}")
    if sum(map(len, got.values())) != sum(map(len, E["table_1"].values())): bad.append("the table's texts are not the paper's")
    if bad: raise SystemExit("MISMATCH with the paper:\n" + "\n".join(bad))
    print(f"every entry equals the paper's ({E['source']})")
