"""Print the figures quoted in README.md, the charts and the promotion pack.
    python3 scripts/facts.py
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
Y = {r["year"]: r for r in csv.DictReader(open(ROOT / "data" / "yearly.csv"))}
Q = {r["quarter"]: r for r in csv.DictReader(open(ROOT / "data" / "quarterly.csv"))}
new, old = "output_per_hour", "output_per_hour_old_measure"
v = lambda T, k, c=new: float(T[k][c])
rate = lambda a, b, c=new: round(((v(Y, b, c) / v(Y, a, c)) ** (1 / (int(b) - int(a))) - 1) * 100, 2)
last, ly = list(Q)[-1], list(Y)[-1]
print(len(Q), "quarters to", last, "|", len(Y), "years to", ly)
for c in (new, old):
    print(c, {k: Y[k][c] for k in ("1997", "2007", "2009", "2019", "2020", ly)}, "| since 1997 Q1", round(v(Q, last, c) / v(Q, "1997 Q1", c) * 100 - 100, 1), "% | latest against 2019", round(v(Q, last, c) / v(Y, "2019", c) * 100 - 100, 1),
          "% | growth a year 1997-2007", rate("1997", "2007", c), "2007-2019", rate("2007", "2019", c), f"2007-{ly}", rate("2007", ly, c), f"2019-{ly}", rate("2019", ly, c))
trend = v(Y, "2007") * (v(Y, "2007") / v(Y, "1997")) ** ((int(ly) - 2007) / 10)
print("pre-2008 trend in", ly, round(trend, 1), "| above actual by", round(trend / v(Y, ly) * 100 - 100, 1), "%")
print("growth on a year earlier", {k: r["output_per_hour_growth_percent"] for k, r in Q.items() if k >= "2024"}, "| by year", {k: r["output_per_hour_growth_percent"] for k, r in Y.items()})
print("quarterly 2019-2021", {k: r[new] for k, r in Q.items() if "2019" <= k < "2022"})
print("highest quarters", sorted(((float(r[new]), k) for k, r in Q.items()), reverse=True)[:4])
print("per worker and per job, latest against 2019", {c: round(v(Q, last, c) / v(Y, "2019", c) * 100 - 100, 1) for c in ("output_per_worker", "output_per_job", "hours_worked")}, "| per worker 2020", Y["2020"]["output_per_worker"], "2019", Y["2019"]["output_per_worker"])
A = {f"{r[0][3:]} {r[0][:2]}": float(r[2]) for r in csv.reader(open(ROOT / "archive" / "old-measure.csv", encoding="utf-8-sig")) if r[0][:1] == "Q" and r[0][1:2].isdigit()}
print("largest gap between the article's new measure and the PRDY series", max(abs(A[k] - v(Q, k)) for k in A if k in Q))
print("old measure: growth by year 2020-2025", {y: round(v(Y, y, old) / v(Y, str(int(y) - 1), old) * 100 - 100, 1) for y in map(str, range(2020, 2026))}, "| 2026 Q3 on a year earlier", round(v(Q, "2026 Q3", old) / v(Q, "2025 Q3", old) * 100 - 100, 1))
for a, b in (("1997", "2007"), ("1997", "2008"), ("2000", "2007")):
    print(f"gap in 2025 if the pace of {a}-{b} had carried on", round((v(Y, b) * (v(Y, b) / v(Y, a)) ** ((2025 - int(b)) / (int(b) - int(a)))) / v(Y, "2025") * 100 - 100, 1), "%")
