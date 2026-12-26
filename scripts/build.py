#!/usr/bin/env python3
"""Profits, loans, deposits and paper losses of all US banks insured by the FDIC, quarterly since 1984, from the
"Time Series Spreadsheets" of the FDIC's Quarterly Banking Profile.

pip install openpyxl==3.1.5
python3 scripts/build.py            find the newest spreadsheet, fetch it, save the rows used in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, io, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://www.fdic.gov'
RAW = ROOT / 'archive' / 'qbp-rows.csv.gz'
I, B = 'Quarterly Income', 'Balance Sheet'
HTM, AFS = 'Held to maturity on non-equity securities unrealized gain/loss', 'Available for sale on non-equity securities unrealized gain/loss'
# column: (sheet, row name, may be blank at the start)
COLS = {'banks': (I, 'Number of institutions reporting', False), 'net_income_busd': (I, 'Net income (loss) attributable to bank', False), 'net_interest_income_busd': (I, 'Net interest income', False),
        'loss_provisions_busd': (I, 'Provision for loan and lease losses', False), 'charge_offs_busd': (I, 'Net charge-offs', False), 'banks_losing_money': (I, 'Number of unprofitable institutions', False),
        'unrealized_gains_busd': (B, 'Total unrealized gain/loss on non-equity securities', True), 'unrealized_gains_for_sale_busd': (B, AFS, True), 'unrealized_gains_held_busd': (B, HTM, True),
        'securities_busd': (B, 'Securities', False), 'loans_busd': (B, 'Total loans and leases', False), 'assets_busd': (B, 'Total Assets', False),
        'deposits_busd': (B, 'Deposits', False), 'insured_deposits_busd': (B, 'Estimated insured deposits', True), 'capital_busd': (B, 'Total equity capital', False)}
def fetch(url):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'DataHub (+https://datahub.io)'}), timeout=180).read()
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
live = '--offline' not in sys.argv
if live:
    import openpyxl
    page = fetch(SITE + '/quarterly-banking-profile').decode('utf-8', 'replace')
    found = {(int(m[2]), int(re.sub(r'\D', '', m[1]))): m[0] for m in re.finditer(r'/quarterly-banking-profile/quarterly-banking-profile-(q\d|\dq)-(20\d\d)', page)}; assert found, 'no quarter listed on the FDIC page'
    want = max(found); time.sleep(1); page = fetch(SITE + found[want]).decode('utf-8', 'replace')
    link = set(re.findall(r'href="([^"]*time-?series-spreadsheets?[^"]*\.xlsx)"', page)); assert len(link) == 1, ('spreadsheet link not found', found[want], link)
    link = link.pop(); time.sleep(1); book = openpyxl.load_workbook(io.BytesIO(fetch(link if link.startswith('http') else SITE + link)), read_only=True, data_only=True)
    t = io.StringIO(); w = csv.writer(t, lineterminator='\n'); w.writerow(['sheet', 'row', 'quarter', 'value'])
    for sheet in (I, B):
        rows = [list(r) for r in book[sheet].iter_rows(values_only=True)]
        assert any(x == '(Amounts in $ Millions)' for r in rows[:7] for x in r), ('unit changed', sheet)
        head = next(r for r in rows if sum(bool(re.fullmatch(r'\d{4}Q[1-4]', str(x))) for x in r) > 100); at = {i: x for i, x in enumerate(head) if x and re.fullmatch(r'\d{4}Q[1-4]', str(x))}
        name = lambda r: next((re.sub(r'\s+', ' ', str(x)).strip() for x in r[:min(at)] if x is not None), '')
        assert max(at.values()) == f'{want[0]}Q{want[1]}', ('spreadsheet ends on another quarter', want, max(at.values()))
        for c, (s, label, _) in COLS.items():
            if s != sheet: continue
            hit = [r for r in rows if name(r) == label]; assert len(hit) == 1, ('row gone or twice', label, len(hit))
            w.writerows([sheet, label, q, hit[0][i]] for i, q in at.items())
    RAW.parent.mkdir(exist_ok=True); RAW.write_bytes(gzip.compress(t.getvalue().encode(), 9, mtime=0))
V = {(r['sheet'], r['row'], r['quarter']): r['value'] for r in csv.DictReader(io.StringIO(gzip.decompress(RAW.read_bytes()).decode()))}
quarters = sorted({q for *_, q in V}); n = lambda q: int(q[:4]) * 4 + int(q[5])
assert quarters[0] == '1984Q1' and len(quarters) >= 171 and all(n(b) - n(a) == 1 for a, b in zip(quarters, quarters[1:])), ('quarters missing', quarters[0], quarters[-1], len(quarters))
if live:
    y, q = int(quarters[-1][:4]), int(quarters[-1][5]); end = datetime.date(y + q // 4, q % 4 * 3 + 1, 1); assert (datetime.date.today() - end).days <= 170, ('source has stopped', quarters[-1])
out, started = [], set()
for q in quarters:
    r = {'quarter': f'{q[:4]}-{int(q[5]) * 3 - 2:02d}-01'}
    for c, (s, label, may) in COLS.items():
        v = V[s, label, q]
        if v in ('N/A', ''): assert may and c not in started, ('blank', c, q); r[c] = ''; continue
        if c.startswith('unrealized') and q < '2012Q1': r[c] = ''; continue   # until 2011 the spreadsheet disagrees with the FDIC's own chart (see archive/PROVENANCE.md)
        if c == 'insured_deposits_busd' and q == '1984Q1': r[c] = ''; continue   # $681 billion, then $1,982 billion a quarter later: looks incomplete, and the FDIC gives no insured share for it
        started.add(c); v = float(v); r[c] = str(int(v)) if c.startswith('banks') else f'{v / 1000:.3f}'   # billions of dollars
    x = lambda c: float(r[c] or 0)
    if r['unrealized_gains_busd']: assert abs(x('unrealized_gains_busd') - x('unrealized_gains_for_sale_busd') - x('unrealized_gains_held_busd')) < .01, ('paper losses do not add up', r)
    assert 2500 < x('banks') < 19000 and x('banks_losing_money') < x('banks') and 2000 < x('assets_busd') < 60000 and x('loans_busd') + x('securities_busd') < x('assets_busd') and x('insured_deposits_busd') < x('deposits_busd') < x('assets_busd') and 0 < x('capital_busd') < .2 * x('assets_busd') and -80 < x('net_income_busd') < 200, ('implausible', r)
    out.append(r)
with open(ROOT / 'data' / 'quarterly.csv', 'w', newline='') as h: w = csv.DictWriter(h, list(out[0]), lineterminator='\n'); w.writeheader(); w.writerows(out)
print(len(out), 'quarters to', out[-1])
