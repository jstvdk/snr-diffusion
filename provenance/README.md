# Provenance

This folder records **what was asked, what was decided, what was done, and with which data**, in time order. It exists so that any result in this project can be traced back to its inputs and to the reasoning behind it.

| File | Records | Written by |
|---|---|---|
| [prompts/prompt_log.jsonl](prompts/prompt_log.jsonl) | Every prompt given to Claude, verbatim, with a UTC timestamp, session ID and a sequential ID (`P-0001`, …). This is the canonical, exact record. | **Automatically**, by the hook in `.claude/settings.json` → `.claude/hooks/log_prompt.py` |
| [prompts/prompt_log.md](prompts/prompt_log.md) | A human-readable copy of the same entries | Automatically, as above |
| [timeline.md](timeline.md) | A chronological log of actions: what was done, which files changed, and which prompt triggered it | Claude or a human, after every meaningful action |
| [decisions.md](decisions.md) | The decision register: ID, date, status, who decided, options considered, rationale | Claude or a human, whenever a choice is made or proposed |
| [data_registry.md](data_registry.md) | Every external dataset: version, source URL, retrieval date, local path, sha256 | Claude or a human, **before** a dataset is used |

## Conventions

- **IDs.** Prompts are `P-NNNN`, decisions `D-NNN` and datasets `DS-NNN`. Cross-reference them freely (e.g. "D-004, from P-0001").
- **Dates.** Use ISO format (`2026-10-15`); timestamps are in UTC.
- **Decision status:** `OPEN` (a question nobody has answered yet) → `PROPOSED` (a recommendation awaiting approval) → `ACCEPTED` / `REJECTED` / `SUPERSEDED by D-xxx`. Never delete a decision; supersede it.
- **"Decided by"** is one of `user`, `supervisor`, `Claude (proposed)`, or `user+supervisor`. Claude never marks its own proposal as ACCEPTED.
- **Raw data** in `data/raw/` is immutable. Every derived product names the script and inputs that made it.
- **Prompt logging limits.** The hook captures prompts typed in Claude Code sessions in this project. Decisions made elsewhere (meetings, email, talks with the supervisor) must be added to `decisions.md` and `timeline.md` by hand.
- To pause prompt logging, disable the hook through `/hooks` in Claude Code, or delete the `UserPromptSubmit` entry from `.claude/settings.json`.
