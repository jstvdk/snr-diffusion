#!/usr/bin/env python3
"""UserPromptSubmit hook: append every user prompt verbatim to the provenance log.

Writes two files under provenance/prompts/:
  prompt_log.jsonl  - canonical, machine-readable, exact text (one JSON object per line)
  prompt_log.md     - human-readable mirror of the same entries

Each prompt gets a sequential ID (P-0001, P-0002, ...) that timeline.md and
decisions.md use to cite the prompt that triggered an action or decision.
Python 3.9 compatible (macOS system python).
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "provenance" / "prompts"
JSONL = OUT_DIR / "prompt_log.jsonl"
MD = OUT_DIR / "prompt_log.md"


def main():
    payload = json.load(sys.stdin)
    prompt = payload.get("prompt", "")
    session = payload.get("session_id", "unknown")
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    n = sum(1 for _ in JSONL.open()) if JSONL.exists() else 0
    pid = "P-%04d" % (n + 1)

    with JSONL.open("a") as f:
        f.write(json.dumps({"id": pid, "utc": ts, "session_id": session,
                            "prompt": prompt}, ensure_ascii=False) + "\n")

    # Fence longer than any backtick run inside the prompt, so it renders verbatim.
    longest = max((len(m) for m in re.findall(r"`+", prompt)), default=0)
    fence = "`" * max(3, longest + 1)
    with MD.open("a") as f:
        f.write("\n## %s - %s - session `%s`\n\n%s text\n%s\n%s\n"
                % (pid, ts, session[:8], fence, prompt, fence))


if __name__ == "__main__":
    main()
