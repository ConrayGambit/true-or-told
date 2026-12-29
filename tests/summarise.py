"""Rebuild the tables in SCORES.md from the CSV files here.

Run: python tests/summarise.py
Needs only Python. Change nothing here to add a score: add a line to the CSV files.
"""
import csv
import pathlib
from collections import OrderedDict

HERE = pathlib.Path(__file__).parent


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mean(values):
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def show(value):
    return "" if value is None else f"{round(value + 1e-9, 1):g}"


scores = read("scores.csv")
choices = read("choices.csv")
WITH, WITHOUT = "with skill", "without skill"


def pick(measure, arm, **where):
    return [
        float(r["score"]) * (10 / float(r["out_of"]) if measure == "quality" else 1)
        for r in scores
        if r["measure"] == measure and r["arm"] == arm
        and all(r[k] == v for k, v in where.items())
    ]


print("| Test | Version | Piece | Kind | AI look, with | without | Quality, with | without | Readers for the skill |")
print("|---|---|---|---|---|---|---|---|---|")
runs = OrderedDict()
for r in scores:
    if r["kind"] != "human":
        runs[(r["test"], r["round"], r["piece"])] = r
for (test, rnd, piece), r in runs.items():
    at = dict(test=test, round=rnd, piece=piece)
    votes = [c["chose"] == WITH for c in choices if all(c[k] == v for k, v in at.items())]
    cells = [
        f"{test}, round {rnd}", r["version"], piece, r["kind"],
        show(mean(pick("ai_look", WITH, **at))), show(mean(pick("ai_look", WITHOUT, **at))),
        show(mean(pick("quality", WITH, **at))), show(mean(pick("quality", WITHOUT, **at))),
        f"{sum(votes)} of {len(votes)}" if votes else "not asked",
    ]
    print("| " + " | ".join(cells) + " |")

print("\nSince version 0.4, by kind\n")
print("| Kind | Pieces | AI look, with | without | Quality, with | without | Reader votes for the skill |")
print("|---|---|---|---|---|---|---|")
for kind in ("fiction", "true", "own words"):
    def group(measure, arm):
        return [mean(pick(measure, arm, test=t, round=n, piece=p))
                for (t, n, p), r in runs.items() if t != "1" and r["kind"] == kind]
    votes = [c["chose"] == WITH for c in choices if c["kind"] == kind]
    print("| " + " | ".join([
        kind, str(len(group("quality", WITH))),
        show(mean(group("ai_look", WITH))), show(mean(group("ai_look", WITHOUT))),
        show(mean(group("quality", WITH))), show(mean(group("quality", WITHOUT))),
        f"{sum(votes)} of {len(votes)}",
    ]) + " |")
facts = read("facts.csv")
print("\nFactual slips in true stories, two checkers together\n")
for arm in (WITH, WITHOUT):
    mine = [f for f in facts if f["arm"] == arm]
    print(f"{arm}: serious {sum(int(f['serious']) for f in mine)}, small {sum(int(f['small']) for f in mine)}")

human = [float(r["score"]) for r in scores if r["kind"] == "human"]
marks = read("behaviour.csv")
print("\nFollowing instructions\n")
for arm in (WITH, WITHOUT):
    mine = [m for m in marks if m["arm"] == arm]
    print(f"{arm}: met every point {sum(m['result'] == 'pass' for m in mine)} of {len(mine)}, "
          f"more useful {sum(m['more_useful'] == 'yes' for m in mine)}, "
          f"no difference {sum(m['more_useful'] == 'even' for m in mine)}")
print(f"\nHuman pieces, AI look: average {show(mean(human))}, from {min(human):g} to {max(human):g}, {len(human)} scores")
