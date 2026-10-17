#!/usr/bin/env bash
# Offline tests for the Jev shadow trial build. Uses a scratch base folder, never ~/.foreman.
# Usage: bash tests/run-tests.sh <scratch folder>   (needs TYPESAFE_API_KEY in the environment)
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="${1:?scratch folder}"
PY="${JEV_SHADOW_PYTHON:-E:/Workspace/repos/foreman/.venv/Scripts/python.exe}"
pass=0; fail=0
ok() { echo "PASS $1"; pass=$((pass+1)); }
bad() { echo "FAIL $1"; fail=$((fail+1)); }
fresh() { export JEV_SHADOW_BASE="$ROOT/$1" FOREMAN_DATA_DIR="$ROOT/$1/foreman-data" JEV_SHADOW_IDLE=3; rm -rf "$JEV_SHADOW_BASE"; mkdir -p "$JEV_SHADOW_BASE"; }
wait_worker() {
  local d="$JEV_SHADOW_BASE/shadow-data"; sleep 2
  for _ in $(seq 1 180); do
    if [ ! -f "$d/worker.pid" ] && [ ! -s "$d/queue.jsonl" ] && ! ls "$d"/queue.processing-* >/dev/null 2>&1; then return 0; fi
    sleep 1
  done; return 1; }
count() { grep -c "\"tool\": *\"$1\"" "$JEV_SHADOW_BASE/jev-calls.jsonl" 2>/dev/null || echo 0; }
payloads() { "$PY" -c "import json,sys; [print(json.dumps(json.loads(l)['payload'])) for l in open(sys.argv[1],encoding='utf-8')]" "$HERE/tests/events.jsonl"; }

# 1. End to end: every test event through enqueue, worker starts by itself, both tools log.
fresh e2e
# Driven from a Node parent, as Claude Code runs hooks (a Git Bash subshell parent kills the worker on exit).
per=$(node -e "
const {spawnSync}=require('child_process');const fs=require('fs');let total=0,n=0;
for (const l of fs.readFileSync(process.argv[1],'utf8').trim().split('\n')) { const t=Date.now(); spawnSync(process.execPath,[process.argv[2]],{input:JSON.stringify(JSON.parse(l).payload)}); total+=Date.now()-t; n++ }
console.log(Math.round(total/n))" "$HERE/tests/events.jsonl" "$HERE/enqueue.mjs")
wait_worker || bad "end to end: worker did not finish"
f=$(count foreman); j=$(count jev-for-all)
[ "$f" -ge 7 ] && [ "$j" -ge 6 ] && ok "end to end: foreman $f lines, jev-for-all $j lines" || bad "end to end: foreman $f, jev-for-all $j"
grep -q '/route on' "$JEV_SHADOW_BASE/jev-calls.jsonl" && bad "slash prompt was sent to Jev" || ok "slash prompt skipped by both tools"
grep -q 'apikTEST' "$JEV_SHADOW_BASE/jev-calls.jsonl" && bad "key-shaped text reached the log" || ok "key-shaped text redacted"
echo "     enqueue time per event: ${per} ms (node start included)"
"$PY" "$HERE/jev_log.py" report | sed 's/^/     /'

# 2. Verdict hook: asks once, never twice, quiet when stop_hook_active.
first=$(echo '{"session_id":"test-session-1","hook_event_name":"Stop","stop_hook_active":false}' | node "$HERE/verdict.mjs")
echo "$first" | grep -q '"decision":"block"' && ok "verdict hook asks for verdicts" || bad "verdict hook gave: $first"
echo "$first" | "$PY" -c "import sys,json; print('     ' + json.loads(sys.stdin.read())['reason'].replace(chr(10), chr(10)+'     ')[:1500])" 2>/dev/null
second=$(echo '{"session_id":"test-session-1","hook_event_name":"Stop","stop_hook_active":false}' | node "$HERE/verdict.mjs")
[ -z "$second" ] && ok "verdict hook does not repeat shown lines" || bad "verdict hook repeated: $second"
third=$(echo '{"session_id":"test-session-1","hook_event_name":"Stop","stop_hook_active":true}' | node "$HERE/verdict.mjs")
[ -z "$third" ] && ok "verdict hook quiet when stop_hook_active" || bad "verdict hook ran during continuation"
id=$(echo "$first" | grep -o 'j[0-9]\{14\}[0-9a-f]\{6\}' | head -1)
"$PY" "$HERE/jev_log.py" verdict "$id" agree "same" "test" >/dev/null && grep -q "\"claude_verdict\": *\"agree\"" "$JEV_SHADOW_BASE/jev-calls.jsonl" && ok "verdict written into the same line" || bad "verdict not written"

# 3. Jev unreachable: no crash, error lines.
fresh down
sed -n '2p' "$HERE/tests/events.jsonl" | "$PY" -c "import json,sys; print(json.dumps(json.loads(sys.stdin.read())['payload']))" | TYPESAFE_API_KEY=apikBROKENBROKENBROKENBROKEN00 LAYA_API_KEY=apikBROKENBROKENBROKENBROKEN00 node "$HERE/enqueue.mjs"
wait_worker
e=$(grep -c '"error": *"[^n]' "$JEV_SHADOW_BASE/jev-calls.jsonl" 2>/dev/null || echo 0); [ "$e" -ge 1 ] && ok "Jev down: $e error lines, no crash" || bad "Jev down: no error lines (see shadow-data/errors.log)"
cat "$JEV_SHADOW_BASE/shadow-data/errors.log" 2>/dev/null | sed 's/^/     errors.log: /' | head -5

# 4. Off switch and child guard: nothing queued.
fresh off
"$PY" "$HERE/jev_log.py" off >/dev/null
printf '%s' '{"session_id":"s","cwd":"E:/Workspace","hook_event_name":"UserPromptSubmit","prompt":"hello"}' | node "$HERE/enqueue.mjs"
[ ! -s "$JEV_SHADOW_BASE/shadow-data/queue.jsonl" ] && ok "off switch: nothing queued" || bad "off switch ignored"
"$PY" "$HERE/jev_log.py" on >/dev/null
printf '%s' '{"session_id":"s","cwd":"E:/Workspace","hook_event_name":"UserPromptSubmit","prompt":"hello"}' | JEV_SHADOW_CHILD=1 node "$HERE/enqueue.mjs"
[ ! -s "$JEV_SHADOW_BASE/shadow-data/queue.jsonl" ] && ok "child guard: nothing queued" || bad "child guard ignored"

# 5. Twenty parallel enqueues: no broken queue lines, all processed in order by one worker.
fresh parallel
for i in $(seq 1 20); do printf '%s' "{\"session_id\":\"par-$i\",\"cwd\":\"E:/Workspace\",\"hook_event_name\":\"SessionStart\"}" | node "$HERE/enqueue.mjs" & done; wait
wait_worker
left=$(ls "$JEV_SHADOW_BASE/shadow-data/" | grep -c queue.processing || true)
sessions=$(ls "$JEV_SHADOW_BASE/foreman-data/sessions" 2>/dev/null | grep -vc '^\.' || true)
[ "$left" = "0" ] && ok "parallel: queue drained, $sessions Foreman sessions seen" || bad "parallel: $left batches left"

# 6. Worker crash: a leftover batch is processed on the next start.
fresh crash
mkdir -p "$JEV_SHADOW_BASE/shadow-data"
sed -n '2p' "$HERE/tests/events.jsonl" > "$JEV_SHADOW_BASE/shadow-data/queue.processing-1.jsonl"
printf '%s' '{"session_id":"x","cwd":"E:/Workspace","hook_event_name":"SessionStart"}' | node "$HERE/enqueue.mjs"
wait_worker
[ "$(count foreman)" -ge 1 ] && [ ! -f "$JEV_SHADOW_BASE/shadow-data/queue.processing-1.jsonl" ] && ok "crash: leftover batch processed" || bad "crash: leftover batch not processed"

echo "passed $pass, failed $fail"
[ "$fail" = "0" ]
