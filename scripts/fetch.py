"""Download the Office for National Statistics' labour productivity tables.
    python3 scripts/fetch.py        (standard library only)

Writes archive/prdy.csv (the whole PRDY dataset: quarterly and yearly) and archive/sources.json.
archive/old-measure.csv is a fixed copy: output per hour on the old, survey-based measure and on the new one, from figure 2 of
the ONS article of 17 November 2026. The ONS plans to stop publishing the old measure in 2027. Run with --old to fetch it again.
"""
import datetime, hashlib, json, pathlib, sys, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
BASE = "https://www.ons.gov.uk"
TOPIC = "/employmentandlabourmarket/peopleinwork/labourproductivity"
PRDY = f"{BASE}/file?uri={TOPIC}/datasets/labourproductivity/current/prdy.csv"
OLD = f"{BASE}/generator?uri={TOPIC}/articles/ukproductivityintroduction/julytoseptember2026/45c7004a&format=csv"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


ARCHIVE.mkdir(exist_ok=True)
log = ARCHIVE / "sources.json"
sources = json.loads(log.read_text()) if log.exists() else {}
for name, url, start, wanted in (("prdy.csv", PRDY, '"Title","Output per Worker', True), ("old-measure.csv", OLD, '"Figure 2: Output per hour', "--old" in sys.argv)):
    if not wanted:
        continue
    raw = get(url)
    if not raw.decode("utf-8-sig").startswith(start):
        raise SystemExit(f"fetch: {name} doesn't look as expected")
    (ARCHIVE / name).write_bytes(raw)
    sources[name] = {"url": url, "retrieved": datetime.date.today().isoformat(), "sha256": hashlib.sha256(raw).hexdigest()}
    print(name, len(raw), "bytes")
log.write_text(json.dumps(sources, indent=2) + "\n")
