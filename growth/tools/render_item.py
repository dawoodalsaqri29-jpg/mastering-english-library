#!/usr/bin/env python3
"""Render one growth-queue item to growth/out/<id>.mp4. Run from the repo root: python3 growth/tools/render_item.py <item-id>"""
import json, os, subprocess, sys
item_id = sys.argv[1]
q = json.load(open('growth/growth-queue.json'))
it = next(x for x in q['items'] if x['id'] == item_id)
spec = dict(it['spec'])
root = os.getcwd()
for p in spec['parts']:
    for k in ('src', 'ass'):
        if p.get(k) and not p[k].startswith('/'):
            p[k] = os.path.join(root, p[k])
spec['work'] = f'/tmp/growth_work/{item_id}'
os.makedirs('growth/out', exist_ok=True)
spec['out'] = os.path.join(root, f'growth/out/{item_id}.mp4')
json.dump(spec, open(f'/tmp/{item_id}.json', 'w'), ensure_ascii=False)
subprocess.run([sys.executable, 'growth/tools/make_short.py', f'/tmp/{item_id}.json'], check=True)
