"""Add ?v=<content hash> to every page image in songs.json so phones re-download edited photos."""
import json, hashlib, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
d = json.load(open('songs.json'))
for s in d['songs']:
    for part, pages in s['pages'].items():
        out = []
        for p in pages:
            path = p.split('?')[0]
            h = hashlib.md5(open(path, 'rb').read()).hexdigest()[:8]
            out.append(f'{path}?v={h}')
        s['pages'][part] = out
json.dump(d, open('songs.json', 'w'), indent=2)
print('versioned', sum(len(v) for s in d['songs'] for v in s['pages'].values()), 'image links')
