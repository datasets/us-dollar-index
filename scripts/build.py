#!/usr/bin/env python3
"""The Federal Reserve's US dollar indexes, daily since 2006 (H.10 release).

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, gzip, io, sys, time, urllib.request, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://www.federalreserve.gov/releases/h10/data/FRB_h10_xml.zip'
RAW = ROOT / 'archive' / 'h10-dollar-indexes.csv.gz'
SERIES = {'broad': 'JRXWTFB_N.B', 'advanced_economies': 'JRXWTFN_N.B', 'emerging_economies': 'JRXWTFO_N.B'}
day = datetime.date.fromisoformat; live = '--offline' not in sys.argv
if live:
    req = urllib.request.Request(URL, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: raw = urllib.request.urlopen(req, timeout=180).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(10 * (i + 1))
    # keep only the three series, as a small table
    S = {}
    for _, e in ET.iterparse(zipfile.ZipFile(io.BytesIO(raw)).open('H10_data.xml')):
        if e.tag.endswith('}Series'):
            if e.get('SERIES_NAME') in SERIES.values():
                S[e.get('SERIES_NAME')] = {o.get('TIME_PERIOD'): 'ND' if o.get('OBS_STATUS') == 'ND' else o.get('OBS_VALUE') for o in e if o.tag.endswith('}Obs')}
            e.clear()
    assert set(S) == set(SERIES.values()) and len({tuple(v) for v in S.values()}) == 1, 'series missing or on different days'
    t = io.StringIO(); w = csv.writer(t, lineterminator='\n'); w.writerow(['Time Period', *SERIES.values()])
    w.writerows([d, *(S[c][d] for c in SERIES.values())] for d in S[SERIES['broad']])
    RAW.write_bytes(gzip.compress(t.getvalue().encode(), 9, mtime=0))
R = list(csv.reader(io.StringIO(gzip.decompress(RAW.read_bytes()).decode('utf-8-sig'))))
head = next(r for r in R if r and r[0] == 'Time Period'); col = {k: head.index(v) for k, v in SERIES.items()}
rows = []
for r in R[R.index(head) + 1:]:
    if not r: continue
    v = [r[c].strip() for c in col.values()]
    if set(v) <= {'ND', ''}: continue   # holiday
    assert all(50 < float(x) < 250 for x in v), ('value', r)
    rows.append({'date': day(r[0]).isoformat(), **{k: f'{float(x):.4f}' for k, x in zip(col, v)}})
ds = [r['date'] for r in rows]
assert len(rows) >= 5255 and ds[0] == '2006-01-02' and all(0 < (day(b) - day(a)).days <= 7 for a, b in zip(ds, ds[1:])), ('short file or hole', len(rows))
for k in SERIES:
    jan = [float(r[k]) for r in rows if r['date'] < '2006-02']; assert abs(sum(jan) / len(jan) - 100) < .1, ('base changed', k)
    assert all(abs(float(b[k]) / float(a[k]) - 1) < .06 for a, b in zip(rows, rows[1:])), ('jump', k)
if live: assert (datetime.date.today() - day(ds[-1])).days <= 16, ('source has stopped', ds[-1])
f = ROOT / 'data' / 'daily.csv'
old = {r['date']: r for r in csv.DictReader(open(f))} if f.exists() else {}
assert not set(old) - set(ds), 'published days gone'
# the Fed revises the weights once a year, which moves history a little
drift = max((abs(float(r[k]) / float(old[r['date']][k]) - 1) for r in rows if r['date'] in old for k in SERIES), default=0)
assert drift < .015, ('history rewritten', drift)
with open(f, 'w', newline='') as h:
    w = csv.DictWriter(h, list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), rows[-1], f'largest revision {drift:.3%}')
