# pause-guard-rules.py: pause or restore the guard rules "Build in Building first" and
# "Plan approved before building" for the level zero build (decision 145).
# Run from E:/Workspace by Rahul:  python Building/parallel-build-rules/pause-guard-rules.py pause
#                                  python Building/parallel-build-rules/pause-guard-rules.py restore
# pause backs up the rule file to Building/parallel-build-rules/guardrails.before.json first.
import json, shutil, sys

PATH = '.claude/harness/guardrails.json'
BACKUP = 'Building/parallel-build-rules/guardrails.before.json'
IDS = ('GUARD-13', 'GUARD-15')

mode = sys.argv[1] if len(sys.argv) > 1 else ''
d = json.load(open(PATH, encoding='utf-8-sig'))
if mode == 'pause':
    paused = [r for r in d['rules'] if r['id'] in IDS]
    if len(paused) != len(IDS):
        sys.exit('Rules already paused or missing; nothing changed.')
    shutil.copyfile(PATH, BACKUP)
    d['rules'] = [r for r in d['rules'] if r['id'] not in IDS]
    d['paused_rules'] = {'why': 'Decision 145: paused for the level zero build; restore after the first real Job Hunt run. The guard ignores this list.', 'rules': paused}
elif mode == 'restore':
    if 'paused_rules' not in d:
        sys.exit('Nothing is paused; nothing changed.')
    d['rules'] += d.pop('paused_rules')['rules']
else:
    sys.exit('Give pause or restore.')
open(PATH, 'w', encoding='utf-8', newline='\n').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
print(mode, 'done;', len(d['rules']), 'rules active')
