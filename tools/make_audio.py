#!/usr/bin/env python3
"""Record every Portuguese word and sentence of Endless Ice River as an audio file, for free.

  1.  pip install edge-tts
  2.  node tools/export_texts.js            (makes tools/texts.json - already done in the zip)
  3.  python3 tools/make_audio.py --limit 50     <- a quick test: listen to a few files first
  4.  python3 tools/make_audio.py                <- the real run (about 14,000 clips; stop and restart any time)

Files and the lookup list (index.json) go to android/app/src/main/assets/audio/.
Words come first, so even a partial run helps.  Uses Microsoft's free European-Portuguese neural voices.
Needs internet.  No account, no key.  If ffmpeg is installed the clips are shrunk to ~1/3 of the size.
"""
import argparse, asyncio, json, os, shutil, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument('--voice', default='pt-PT-RaquelNeural', help='pt-PT-RaquelNeural (female) or pt-PT-DuarteNeural (male)')
ap.add_argument('--limit', type=int, default=0, help='only make this many new clips (for a test)')
ap.add_argument('--out', default='android/app/src/main/assets/audio')
ap.add_argument('--texts', default='tools/texts.json')
ap.add_argument('--rate', default='-5%', help='speaking speed, e.g. -10%% for slower')
ap.add_argument('--workers', type=int, default=4)
ap.add_argument('--no-shrink', action='store_true')
a = ap.parse_args()

try:
    import edge_tts
except ImportError:
    sys.exit('Please run:  pip install edge-tts')

key = lambda t: ' '.join(str(t).lower().split())
texts = json.load(open(a.texts, encoding='utf-8'))
os.makedirs(a.out, exist_ok=True)
ipath = os.path.join(a.out, 'index.json')
index = json.load(open(ipath, encoding='utf-8')) if os.path.exists(ipath) else {}
ffmpeg = None if a.no_shrink else shutil.which('ffmpeg')
ext = 'ogg' if ffmpeg else 'mp3'
todo = [t for t in texts if key(t) not in index or not os.path.exists(os.path.join(a.out, index[key(t)]))]
ndone = len(texts) - len(todo)
if a.limit: todo = todo[:a.limit]
print(f'{len(texts)} texts, {ndone} already done, {len(todo)} to make, voice {a.voice}, format {ext}')
n_done = 0

def save_index():
    tmp = ipath + '.tmp'
    json.dump(index, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False)
    os.replace(tmp, ipath)

async def one(t, num, sem):
    global n_done
    name = f'{num:05d}.{ext}'
    dest = os.path.join(a.out, name)
    raw = dest + '.part.mp3'
    async with sem:
        for attempt in range(5):
            try:
                await edge_tts.Communicate(t, a.voice, rate=a.rate).save(raw)
                if os.path.getsize(raw) < 500: raise RuntimeError('empty audio')
                break
            except Exception as e:
                if attempt == 4:
                    print('  failed:', t[:40], e); return
                await asyncio.sleep(2 + attempt * 3)
    if ffmpeg:
        r = subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-i', raw, '-ac', '1', '-c:a', 'libopus', '-b:a', '20k', dest])
        os.remove(raw)
        if r.returncode: print('  ffmpeg failed for', t[:40]); return
    else:
        os.replace(raw, dest)
    index[key(t)] = name
    n_done += 1
    if n_done % 50 == 0:
        save_index(); print(f'  {n_done}/{len(todo)}')

async def main():
    nxt = max([int(v.split('.')[0]) for v in index.values()] + [0]) + 1
    sem = asyncio.Semaphore(a.workers)
    await asyncio.gather(*[one(t, nxt + i, sem) for i, t in enumerate(todo)])
    save_index()
    print('done:', n_done, 'new clips;', len(index), 'in total.  Failed ones are retried when you run it again.')

asyncio.run(main())
