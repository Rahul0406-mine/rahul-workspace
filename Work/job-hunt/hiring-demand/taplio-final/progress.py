import json, pathlib, collections, sys
D = pathlib.Path(__file__).resolve().parent
use = collections.defaultdict(lambda: collections.defaultdict(lambda: {'calls': 0, 'returned': 0, 'errors': 0}))
for l in open(D/'calls.jsonl'):
    r = json.loads(l); u = use[r['utc'][:10]][r['endpoint']]
    u['calls'] += 1; u['returned'] += r['results']; u['errors'] += r['status'] != 200
(D/'progress.json').write_text(json.dumps({'done': json.loads(sys.argv[1]), 'remaining': json.loads(sys.argv[2]), 'allowance_used': use, 'next_action': sys.argv[3]}, indent=1))
