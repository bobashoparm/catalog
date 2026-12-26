"""Auto-sync: MASTER DATABASE (CATALOG sheet + photo folder) -> catalog.bobashoparm.com.
Runs in GitHub Actions every 15 minutes. Read-only access to the sheet via the Apps Script web app."""
import json, os, sys, base64, io, subprocess, urllib.request
from PIL import Image

EP = 'https://script.google.com/macros/s/AKfycbwqN-FU7K08ECrS0-uUkhiZbjEgvdDDqNqhrJtdCScDNRKaUbu5UWJnieBlYTAMK3-Q/exec'

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'boba-catalog-sync'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode('utf-8'))

def s(v):
    if isinstance(v, float) and v.is_integer(): v = int(v)
    return '' if v is None else str(v)

d = get(EP + '?f=rows')
rows = [[s(c) for c in r] for r in d.get('rows', []) if r and s(r[0]).strip()]
if len(rows) < 100 or any('#REF!' in c for r in rows for c in r[9:12]):
    sys.exit(f'sheet looks broken ({len(rows)} rows) - nothing changed')
json.dump(rows, open('catalog_sheet.json', 'w'), ensure_ascii=False)
json.dump([[s(a), s(b)] for a, b in d.get('settings', [])], open('catalog_settings.json', 'w'), ensure_ascii=False)

# photos: files named by ArmSoft code (e.g. 1032.jpg) in the Drive photo folder
os.makedirs('img/p', exist_ok=True)
man_p = 'tools/photos.json'
man = json.load(open(man_p)) if os.path.exists(man_p) else {}
for f in d.get('photos', []):
    code = os.path.splitext(f['name'])[0].strip()
    if not code.isdigit(): continue
    key = f"{f['id']}:{f['t']}"
    if man.get(code) == key and os.path.exists(f'img/p/{code}.jpg'): continue
    try:
        x = get(EP + '?f=img&id=' + f['id'])
        im = Image.open(io.BytesIO(base64.b64decode(x['data']))).convert('RGB')
        im.thumbnail((720, 720)); im.save(f'img/p/{code}.jpg', quality=80)
        man[code] = key; print('photo', code)
    except Exception as e:
        print('photo failed', code, e)
json.dump(man, open(man_p, 'w'), indent=0, sort_keys=True)

subprocess.run([sys.executable, 'tools/build.py'], check=True)
subprocess.run([sys.executable, 'tools/seo_ld.py'], check=True)
subprocess.run([sys.executable, 'tools/pages.py'], check=True)
for t in ('sheet_rows.json',):
    if os.path.exists(t): os.remove(t)
print('sync ok', len(rows), 'rows')
