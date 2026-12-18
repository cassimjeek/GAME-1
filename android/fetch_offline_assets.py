#!/usr/bin/env python3
"""Makes the app work with NO internet: downloads the 3D engine and the two fonts once and packs them into the app.
Run it once before building (GitHub Actions does this for you):   python3 fetch_offline_assets.py
Needs internet only for this step.  Safe to run again."""
import os, re, sys, urllib.request

A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app', 'src', 'main', 'assets')
UA = 'Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36'
def get(url, ua=False):
    req = urllib.request.Request(url, headers={'User-Agent': UA} if ua else {})
    return urllib.request.urlopen(req, timeout=60).read()

# 1. the 3D engine
three = os.path.join(A, 'three.min.js')
if not (os.path.exists(three) and os.path.getsize(three) > 100000):
    print('downloading three.js ...'); open(three, 'wb').write(get('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js'))
assert os.path.getsize(three) > 100000, 'three.js looks too small'

# 2. fonts (Lilita One + Nunito)
fd = os.path.join(A, 'fonts'); os.makedirs(fd, exist_ok=True)
css_url = 'https://fonts.googleapis.com/css2?family=Lilita+One&family=Nunito:wght@600;800;900&display=swap'
if not os.path.exists(os.path.join(fd, 'fonts.css')):
    print('downloading fonts ...')
    css = get(css_url, ua=True).decode('utf-8')
    for i, u in enumerate(sorted(set(re.findall(r'url\((https://[^)]+)\)', css)))):
        name = 'f%02d.woff2' % i
        open(os.path.join(fd, name), 'wb').write(get(u)); css = css.replace(u, name)
    open(os.path.join(fd, 'fonts.css'), 'w', encoding='utf-8').write(css)

# 3. point the page at the local copies
p = os.path.join(A, 'index.html'); h = open(p, encoding='utf-8').read(); n = h
n = re.sub(r'<link[^>]*href="https://fonts\.googleapis\.com/css2[^>]*>', '<link rel="stylesheet" href="fonts/fonts.css">', n)
n = re.sub(r'<link[^>]*rel="preconnect"[^>]*fonts\.(googleapis|gstatic)\.com[^>]*>', '', n)
if n != h: open(p, 'w', encoding='utf-8').write(n)
print('done - the app can now run completely offline.')
