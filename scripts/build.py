"""Build data/quarterly.csv and data/yearly.csv from archive/.
    python3 scripts/build.py        (standard library only)
"""
import csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SERIES = {  # our column: the ONS's series code and the title it must have
    "output_per_hour": ("LZVB", "UK Whole Economy: Output per hour worked SA: Index 2024 = 100"),
    "output_per_worker": ("A4YM", "Output per Worker: Whole Economy SA: Index 2024=100: UK"),
    "output_per_job": ("LNNN", "Output per Filled Job : Whole Economy SA: Index 2024=100: UK"),
    "hours_worked": ("LZVA", "UK Whole Economy: Productivity hours SA: Index 2024 = 100"),
    "output_per_hour_growth_percent": ("LZVD", "UK Whole Economy: Output per hour worked % change per annum SA"),
}


def stop(msg):
    raise SystemExit("build: " + msg)


table = list(csv.reader(open(ROOT / "archive" / "prdy.csv", encoding="utf-8-sig")))
titles, codes = table[0], table[1]
col = {}
for name, (code, title) in SERIES.items():
    col[name] = codes.index(code) if code in codes else stop(f"series {code} is gone")
    if titles[col[name]] != title:
        stop(f"{code} is now called '{titles[col[name]]}': check the base year and the wording")
values = {r[0]: {n: float(r[i]) for n, i in col.items() if r[i].strip()} for r in table if re.fullmatch(r"\d{4}( Q[1-4])?", r[0])}
values = {k: v for k, v in values.items() if len(v) >= len(SERIES) - 1}  # there is no growth rate for the first year

old = {}
for r in csv.reader(open(ROOT / "archive" / "old-measure.csv", encoding="utf-8-sig")):
    m = re.fullmatch(r"Q([1-4]) (\d{4})", r[0])
    if m:
        old[f"{m[2]} Q{m[1]}"] = float(r[1])
if len(old) != 119:
    stop(f"expected 119 quarters of the old measure, got {len(old)}")

quarters = sorted(k for k in values if "Q" in k)
years = sorted(k for k in values if "Q" not in k)
if quarters[0] != "1997 Q1" or any(int(b[:4]) * 4 + int(b[-1]) - int(a[:4]) * 4 - int(a[-1]) != 1 for a, b in zip(quarters, quarters[1:])):
    stop("a quarter is missing")
if years[0] != "1997" or len(years) != int(years[-1]) - 1996 or len(quarters) < 119:
    stop("a year is missing")
for y in years:
    q = [values[f"{y} Q{n}"]["output_per_hour"] for n in range(1, 5)]
    if abs(sum(q) / 4 - values[y]["output_per_hour"]) > 0.35:
        stop(f"{y}: the quarters don't match the year")



def write(name, head, rows):
    path = ROOT / "data" / name
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows, {path.stat().st_size:,} bytes")


write("quarterly.csv", ["quarter", "quarter_start", *SERIES, "output_per_hour_old_measure"],
      [[k, f"{k[:4]}-{int(k[-1]) * 3 - 2:02d}-01", *(values[k].get(n, "") for n in SERIES), old.get(k, "")] for k in quarters])
write("yearly.csv", ["year", *SERIES, "output_per_hour_old_measure"],
      [[y, *(values[y].get(n, "") for n in SERIES),
        f"{sum(old[f'{y} Q{n}'] for n in range(1, 5)) / 4:.1f}" if f"{y} Q4" in old else ""] for y in years])
