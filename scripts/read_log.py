#!/usr/bin/env python3
# skill-audit: local-tool
"""PostToolUse hook: record every file read, whole or partial, with its content hash.

scripts/brief_gate.py reads this log to decide whether a brief's author read what the
brief rests on, so "read in full" is something the log shows rather than something a brief
says. Accepts Claude Code (`Read`), Gemini CLI (`read_file`), Antigravity (`toolCall`
`read_file`), and governance `get_file` payloads. The log lives under the repository's
shared git common directory (`agent-state/reads.jsonl`) so parallel worktrees share it
without polluting `git status`, with an exclusive lock on each append.
"""

import fcntl
import hashlib
import json
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
DEFAULT_LIMIT = 2000
ANTIGRAVITY_LINE_LIMIT = 800
ANTIGRAVITY_BYTE_LIMIT = 46080

HOME = ROOT.parent
GATE_ROOTS = {
    "mcp__governance__": ROOT,
    "mcp__governance-ha-integration-ci__": HOME / "ha-integration-ci",
    "mcp__governance-ha-panel-ci__": HOME / "ha-panel-ci",
    "mcp__governance-release-flow__": HOME / "release-flow",
    "mcp__governance-ha-ci-testing__": HOME / "ha-ci-testing",
}


def _state_dir(root: pathlib.Path) -> pathlib.Path:
    """Shared untracked state directory across worktrees, falling back when .git is RO."""
    try:
        raw = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--git-common-dir"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except OSError, subprocess.SubprocessError:
        return root / ".tmp" / "agent-state"
    common = pathlib.Path(raw)
    if not common.is_absolute():
        common = (root / common).resolve()
    target = common / "agent-state"
    probe = target if target.exists() else common
    if not os.access(probe, os.W_OK):
        return root / ".tmp" / "agent-state"
    return target


LOG = _state_dir(ROOT) / "reads.jsonl"


def _whole_offset(data: bytes, args: dict) -> bool:
    """Whether an offset/limit read covered every line of data."""
    offset = args.get("offset") or 1
    limit = args.get("limit") or DEFAULT_LIMIT
    return offset <= 1 and limit >= len(data.splitlines())


def _whole_range(data: bytes, args: dict) -> bool:
    """Whether an Antigravity read_file call covered every line and byte of data."""
    if (args.get("ByteOffset") or 0) > 0:
        return False
    if len(data) > ANTIGRAVITY_BYTE_LIMIT:
        return False
    start = args.get("StartLine") or 1
    end = args.get("EndLine")
    total = len(data.splitlines())
    if start > 1 or total > ANTIGRAVITY_LINE_LIMIT:
        return False
    return end is None or end >= total


def _extract(payload: dict) -> tuple[str, dict, str | None]:
    """Normalise Claude Code, Gemini CLI and Antigravity hook payloads."""
    session = payload.get("session_id") or payload.get("conversationId")
    tool_call = payload.get("toolCall")
    if isinstance(tool_call, dict):
        return (
            tool_call.get("name") or "",
            tool_call.get("args") or {},
            session,
        )
    return (
        payload.get("tool_name") or "",
        payload.get("tool_input") or {},
        session,
    )


def record(payload: dict) -> dict | None:
    """The log entry for this tool call, or None when it read no file."""
    tool, args, session = _extract(payload)
    if tool == "Read" and args.get("file_path"):
        path = pathlib.Path(args["file_path"])
        mode = "offset"
    elif tool == "read_file" and args.get("Path"):
        path = pathlib.Path(args["Path"])
        mode = "range"
    elif tool == "read_file" and (args.get("path") or args.get("file_path")):
        path = pathlib.Path(args.get("path") or args["file_path"])
        mode = "offset"
    elif tool.endswith("get_file") and args.get("path"):
        root = next((r for p, r in GATE_ROOTS.items() if tool.startswith(p)), None)
        if root is None:
            return None
        path = root / args["path"]
        mode = "whole"
    else:
        return None
    if not path.is_file():
        return None
    data = path.read_bytes()
    if mode == "whole":
        full = True
    elif mode == "range":
        full = _whole_range(data, args)
    else:
        full = _whole_offset(data, args)
    return {
        "session": session,
        "path": str(path.resolve()),
        "sha256": hashlib.sha256(data).hexdigest(),
        "full": full,
    }


def main() -> int:
    """Append this call's entry to the log; never block and never print."""
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        return 0
    entry = record(payload)
    if entry is not None:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a") as log:
            fcntl.flock(log.fileno(), fcntl.LOCK_EX)
            try:
                log.write(json.dumps(entry) + "\n")
                log.flush()
            finally:
                fcntl.flock(log.fileno(), fcntl.LOCK_UN)
    return 0


if __name__ == "__main__":
    sys.exit(main())
