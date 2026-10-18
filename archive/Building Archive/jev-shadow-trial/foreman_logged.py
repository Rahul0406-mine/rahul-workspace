"""Foreman side of the Jev shadow trial (DEC-120).

Runs Foreman's own `foreman hook --client codex` in process for one queued Claude Code hook event.
Claude Code's hook input already carries every field Foreman's Codex adapter reads
(session_id, cwd, hook_event_name, prompt, tool_name, tool_input, tool_response, stop_hook_active).
JevDecisionAdapter.evaluate is wrapped to record each Jev call; run_hook is wrapped to learn what
Foreman would have done. Foreman's source is not edited and its output never reaches Claude Code.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import time
from datetime import datetime

import jev_log

os.environ.setdefault("FOREMAN_DECISION_PROVIDER", "jev")
os.environ.setdefault("FOREMAN_DECISION_TIMEOUT_SECONDS", "10")

import foreman.cli as foreman_cli  # noqa: E402
from foreman.decision_models import jev as foreman_jev  # noqa: E402

_calls: list[dict] = []
_outcome: dict = {}

_original_evaluate = foreman_jev.JevDecisionAdapter.evaluate
_original_run_hook = foreman_cli.run_hook


def _usage(response) -> tuple[str | None, dict | None]:
    model = getattr(response, "model", None)
    usage = getattr(response, "usage", None)
    tokens = None
    if usage is not None:
        tokens = {
            "input": getattr(usage, "input_tokens", None) or getattr(usage, "inputTokens", None),
            "output": getattr(usage, "output_tokens", None) or getattr(usage, "outputTokens", None),
        }
    return (str(model) if model else None), tokens


async def _logged_evaluate(self, state, questions):
    started = time.monotonic()
    state = jev_log.clean(dict(state), cap=10**9)  # keys never leave the machine; no cap on what Jev sees
    record = {
        "state": dict(state),
        "questions": dict(questions),
        "answers": None,
        "jev_model": self.model,
        "tokens": None,
        "error": None,
    }
    try:
        result = await _original_evaluate(self, state, questions)
        record["answers"] = dict(result.values)
        model, tokens = _usage(result.response)
        record["jev_model"] = model or self.model
        record["tokens"] = tokens
        return result
    except Exception as error:
        record["error"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        record["seconds"] = round(time.monotonic() - started, 3)
        _calls.append(record)


async def _logged_run_hook(runtime, event):
    outcome = await _original_run_hook(runtime, event)
    _outcome["action"] = getattr(outcome.action, "value", str(outcome.action))
    _outcome["reason"] = outcome.reason
    return outcome


foreman_jev.JevDecisionAdapter.evaluate = _logged_evaluate
foreman_cli.run_hook = _logged_run_hook


def _would_do(event: str, action: str | None, error: str | None, reason: str | None) -> str:
    if error:
        return "error"
    if action in (None, "allow"):
        return "continue"
    if action == "inject_context" and event == "UserPromptSubmit":
        # Foreman always attaches its core responsibilities; only a Jev-picked extra one is a real act.
        names = (reason or "").split("Active responsibilities:", 1)[-1].split("\n", 1)[0]
        picked = [n.strip(" .") for n in names.split(",") if n.strip(" .")]
        if picked and all(n.startswith(("core.", "repository.")) for n in picked):
            return "inject_core"
        return "inject"
    if action == "inject_context":
        return "steer"
    if action == "block":
        return "block"
    if action == "halt":
        return "halt"
    return str(action)


def handle(item: dict) -> None:
    payload = item.get("payload") or {}
    event = payload.get("hook_event_name") or ""
    if event not in {"SessionStart", "UserPromptSubmit", "PreToolUse", "PostToolUse", "Stop"}:
        return
    prompt = (payload.get("prompt") or "").strip()
    if event == "UserPromptSubmit" and (not prompt or prompt.startswith("/")):
        return
    _calls.clear()
    _outcome.clear()
    stdin, stdout, stderr = io.StringIO(json.dumps(payload)), io.StringIO(), io.StringIO()
    exit_error = None
    started = time.monotonic()
    old_stdin = sys.stdin
    try:
        sys.stdin = stdin
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            try:
                foreman_cli.hook(client="codex", data_dir=None)
            except BaseException as error:  # typer.Exit, SystemExit, anything Foreman raises
                code = getattr(error, "exit_code", getattr(error, "code", 1))
                if code not in (0, None):
                    exit_error = (stderr.getvalue().strip() or f"{type(error).__name__}: {error}")[:2000]
    finally:
        sys.stdin = old_stdin
    if not _calls and not exit_error:
        return
    # A failed Jev call makes Foreman block or halt; that is a tool failure, not a Jev decision to judge.
    call_error = next((c["error"] for c in _calls if c.get("error")), None)
    would_do = _would_do(event, _outcome.get("action"), exit_error or call_error, _outcome.get("reason"))
    base = {
        "tool": "foreman",
        "decision_type": "routing" if event == "UserPromptSubmit" else "assessment",
        "session_id": payload.get("session_id"),
        "cwd": payload.get("cwd"),
        "agent": payload.get("agent_type") or payload.get("agent_id") or "main",
        "event": event,
        "tool_name": payload.get("tool_name"),
        "prompt": payload.get("prompt") if event == "UserPromptSubmit" else None,
        "queued": item.get("received"),
        "queue_delay_seconds": round(time.time() - item.get("received_ms", time.time() * 1000) / 1000, 1),
        "event_seconds": round(time.monotonic() - started, 3),
        "would_do": would_do,
        "would_say": _outcome.get("reason"),
    }
    calls = list(_calls) or [{"state": None, "questions": None, "answers": None, "jev_model": None,
                              "tokens": None, "error": exit_error, "seconds": None}]
    now = datetime.now().isoformat(timespec="seconds")
    records = []
    for call in calls:
        record = {"id": jev_log.new_id(), "time": now, **base, **call}
        if exit_error and not record.get("error"):
            record["error"] = exit_error
        record.update({"claude_verdict": None, "claude_decision": None, "claude_reason": None})
        records.append(record)
    jev_log.append(records)
