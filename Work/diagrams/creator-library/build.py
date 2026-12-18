"""Inline each creator's JSON and the source files into one index.html.
Run: python3 -I Work/diagrams/creator-library/build.py"""
import json, os, base64, subprocess
B = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(B, '..', 'creator-analysis')
def rd(p): return open(p, encoding='utf-8').read()
def js(p): return json.load(open(p, encoding='utf-8'))
def small(p):
    # 640 px wide copy embedded in the page so it works from any folder; the 960 px originals stay on disk
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'scale=640:-2', '-q:v', '7', '-f', 'image2pipe', '-vcodec', 'mjpeg', '-'], capture_output=True, check=True).stdout
    return 'data:image/jpeg;base64,' + base64.b64encode(out).decode()
CREATORS = [('nick', 'nick-saraev', '5C_l4yBFeq8'), ('diandra', 'diandra-escobar', None), ('harry', 'harry-long', None), ('nate', 'nate-herk', None), ('greg', 'greg-isenberg', None)]
import sys
args = sys.argv[1:]; OUT = B + '/index.html'
if '--out' in args: i = args.index('--out'); OUT = args[i + 1]; args = args[:i] + args[i + 2:]
ONLY = set(args)   # optional: build only these creator keys, e.g. build.py harry --out /tmp/x.html
data, code = {}, []
for key, folder, vid in CREATORS:
    d = os.path.join(A, 'creators', folder)
    if ONLY and key not in ONLY: continue
    if not os.path.exists(B + '/src/%s.js' % key) or not os.path.exists(d + '/graphics.json'): continue
    if os.path.exists(d + '/meta.json'): vid = js(d + '/meta.json')['video']   # the video whose words drive the caption demo
    tr = js(os.path.join(A, 'raw', vid, 'transcript.json'))
    words = [[w[0], w[1], w[2]] for s in tr for w in s['words'] if w[1] < 12]
    data[key] = {'graphics': js(d + '/graphics.json'), 'editing': js(d + '/editing.json'), 'sound': js(d + '/sound.json'),
                 'frequency': js(d + '/frequency.json'), 'combinations': js(d + '/combinations.json'),
                 'refs': sorted(os.listdir(d + '/ref_frames')), 'refData': {f: small(d + '/ref_frames/' + f) for f in sorted(os.listdir(d + '/ref_frames'))}, 'captionWords': words}
    code.append('(function(){\n' + rd(B + '/src/%s.js' % key) + '\n})();')
    print('included', key)
html = rd(B + '/src/shell.html')
html = html.replace('__DATA__', json.dumps(data, ensure_ascii=False)).replace('__ENGINE__', rd(B + '/src/engine.js')).replace('__VIEWS__', rd(B + '/src/views.js')).replace('__CREATOR__', '\n'.join(code))
open(OUT, 'w', encoding='utf-8').write(html)
print('built', len(html) // 1024, 'KB')
