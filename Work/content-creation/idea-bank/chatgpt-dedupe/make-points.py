"""Writes one topic of the points bank as a file for ChatGPT.
Usage: python3 make-points.py points-bank.json "Cold email copy" OUT_DIR"""
import json, re, sys
bank, topic, out = sys.argv[1:4]
broken = {'-dwof7n7ELE', 'DoPx2vGYkoA', 'NjNHNa1R_OM'}
pts = [p for p in json.load(open(bank)) if p['topic'] == topic and p['video'] not in broken]
slug = topic.lower().replace(' ', '-')
rows = [f'# Points: {topic}', '', f'{len(pts)} points, P001 to P{len(pts):03}. Columns: id, speaker, video, point.', '']
for i, p in enumerate(pts, 1):
    text = re.sub(r'\s*\[[\d:, ]+\]\s*$', '', p['text']).replace('|', '/').replace('\n', ' ')
    rows.append(f"P{i:03} | {p['voice']} | {p['video']} | {text}")
open(f'{out}/{slug}.md', 'w').write('\n'.join(rows) + '\n')
json.dump({f'P{i:03}': p['id'] for i, p in enumerate(pts, 1)}, open(f'{out}/{slug}-ids.json', 'w'), indent=0)
print(len(pts), 'points')
