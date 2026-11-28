"""Open every page of site/index.html in headless Chromium, report console errors, save screenshots.
Usage: python3 tools/verify.py [page1,page2,...]   (screenshots go to /tmp/shots)"""
import sys, os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = 'file://' + ROOT + '/site/index.html'
PAGES = ['goal', 'problem', 'method', 'plant', 'streams', 'equipment', 'phase', 'model', 'optimize', 'control', 'plan', 'sources']
shots = sys.argv[1].split(',') if len(sys.argv) > 1 else []
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1440, 'height': 900})
    pg.on('console', lambda m: errs.append((cur[0], m.text)) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append((cur[0], str(e))))
    cur = ['']
    for name in PAGES:
        cur[0] = name; pg.goto(U + '#' + name); pg.wait_for_timeout(1500)
        if name in shots: pg.screenshot(path=f'/tmp/shots/{name}.png', full_page=True)
    b.close()
print('errors:', len(errs)); [print(' ', e) for e in errs[:20]]
