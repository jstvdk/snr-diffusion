# AlmaLinux setup: checklist for the user and prompt for Claude

Written 2026-12-14. Two parts: (1) what you do by hand while you are still at the machine, (2) the prompt to paste into Claude Code on the AlmaLinux PC.

---

## Part 1. Your checklist (about 30 min, before you leave)

1. **Copy the handoff folder** to the Alma PC, for example `~/fermi16yr/`. It must contain `FERMI_LAT_16YR_SED_HANDOFF.md`, `targets.csv`, `gll_psc_v41.fit`, `reference_IC443_Fermi_LHAASO2025_TableS3.csv` and this file. Check the catalogue: `sha256sum gll_psc_v41.fit` must give `057fc22a17c20d7e05500da78d93566f98b59b0648d86dea0f625b8e71c281de`.
2. **Install Claude Code** on the Alma PC (use the install steps in the current Claude Code docs) and log in with your **claude.ai account** (`/login`). An API key, Bedrock or a custom `ANTHROPIC_BASE_URL` will not work with Remote Control. Run `claude update` if `claude --version` is below 2.1.51.
3. **Install the Claude app** on your phone, sign in with the same account, and update it.
4. **Copy the permissions file** (Part 3) to `~/fermi16yr/.claude/settings.json`. Check the rule syntax against the current settings docs. If a rule is rejected, tell Claude.
5. **Root things only you can do** (Claude must ask first, so doing them now avoids a stalled prompt):
   - `sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target`
   - `loginctl enable-linger $USER`
   - Turn off screen lock and auto-logout in the desktop settings.
   - Install system packages Claude lists after its preflight (it will tell you; do not leave until this is answered).
6. **Decide and write** `config/run.env` values you care about: `ALERT_METHOD` (`none`, `mail`, or `ntfy`; `ntfy` sends a generic message through an external service), `ALERT_EMAIL`, `BACKUP_DIR` (a second disk if you have one), `AUTO_START_AFTER_VALIDATION` (`1` if you want the batch to start by itself once validation passes; otherwise it waits for you).
7. **Start the session in tmux, on the desktop session, not over SSH:**
   ```
   tmux new -s fermi
   cd ~/fermi16yr
   claude
   ```
   then run `/remote-control` (or start with `claude remote-control`) and scan the QR code or pick the session in the phone app (Code tab).
8. **Test from the phone**: send "hello" and check it arrives. If Remote Control refuses (headless Linux, Docker or SSH), you need another way in (Tailscale or VPN) before leaving.
9. **Tell a colleague and stick a note on the screen**: "Long compute job. Please do not power off or reboot. Contact: <you>." Ask IT whether the building has planned power or network work this week.
10. **Stay until the downloads have started and the first validation run is going** (or finished). Setup problems are much cheaper to fix while you are here.

While away: look at `out/STATUS.md` once a day from the phone (ask Claude to print it). Change `config/run.env` from the phone if needed; the scripts re-read it at every target.

---

## Part 2. Prompt to paste into Claude Code on the Alma PC

```
You are the agent for the 16-year Fermi-LAT SED run. Read FERMI_LAT_16YR_SED_HANDOFF.md in this directory completely before doing anything, especially §2 (ground rules), §11 (unattended operation) and §7 (validation). That document is your brief. This message only adds the order of work and the limits.

Context: I will be away from this machine for about a week and can only reach you from my phone through Remote Control. I am present now for setup (phase A) and ideally for validation (phase B). The long batch (phase C) must run as a systemd user service that does not depend on you.

Order of work:
1. Phase A. Copy the files as listed in §3, compute and log their sha256 (stop if gll_psc_v41.fit does not match). Run the preflight checks of §11.2 and report the results to me in one short table before going on. Ask me now about everything that needs root or a decision (sleep masking, linger, system packages, BACKUP_DIR, ALERT_METHOD, N_WORKERS). I am here, so ask all at once, do not drip them out.
2. Install fermitools and fermipy per §4.1 using the current FSSC and fermipy documentation. Start the photon and spacecraft download (§4.2) EARLY, in the background and resumable, because it takes the longest. Verify as §4.2 says and write data_manifest.txt.
3. Write the scripts and units of §11.3. Show me run_all.sh and the systemd units before enabling them. Test them on a dummy target (a stub that sleeps and writes DONE) including: kill -9 of a worker, kill of the service, and a simulated low-disk condition. Record the tests in PROGRESS.md.
4. Phase B. Run W 44 and IC 443 per §6 and §7. Report the numbers. Do not start priority 2 until I say validation is accepted (or AUTO_START_AFTER_VALIDATION=1 is set in config/run.env and the pass criteria are met).
5. Phase C. Enable fermi-batch.service and fermi-watch.timer. Confirm with systemctl --user status, show me out/STATUS.md once, then stop polling. Do not sit in a loop watching the run.

Rules for this run (they extend §2):
- Full provenance in PROGRESS.md and DECISIONS.md. Mark every choice not fixed by the brief PROPOSED.
- Do not change a [fixed] science choice, ever. A failed target is better than an inconsistent one.
- Never run sudo, install system packages, delete more than 1 GB, or change targets.csv without asking me. When I am away and a question comes up, write it to QUESTIONS.md with your recommendation, alert per config/run.env, and carry on with everything that does not depend on the answer.
- Stay inside this directory, the data directory and ~/.config/systemd/user/. Never delete anything in data/.
- Alerts that go outside this machine (ntfy) must be generic: no source names, no project details.
- If something in the brief is wrong or impossible on this machine (for example Remote Control refuses to start, or a URL has moved), say so immediately and propose the smallest fix as PROPOSED.

Start with step 1.
```

---

## Part 3. Permissions template (`.claude/settings.json`)

Template only; verify the syntax against the current Claude Code settings documentation. Anything not allowed here (sudo, rm over large trees, package installs) stays a prompt on purpose.

```json
{
  "permissions": {
    "allow": [
      "Read",
      "Edit",
      "Write",
      "Bash(conda:*)",
      "Bash(mamba:*)",
      "Bash(pip list:*)",
      "Bash(pip freeze:*)",
      "Bash(python:*)",
      "Bash(python3:*)",
      "Bash(gtbin:*)",
      "Bash(wget:*)",
      "Bash(curl:*)",
      "Bash(aria2c:*)",
      "Bash(sha256sum:*)",
      "Bash(tar:*)",
      "Bash(tmux:*)",
      "Bash(systemctl --user:*)",
      "Bash(journalctl --user:*)",
      "Bash(loginctl show-user:*)",
      "Bash(timedatectl:*)",
      "Bash(flock:*)",
      "Bash(rsync:*)",
      "Bash(df:*)",
      "Bash(free:*)",
      "Bash(nproc:*)",
      "Bash(ls:*)",
      "Bash(cat:*)",
      "Bash(tail:*)",
      "Bash(head:*)",
      "Bash(grep:*)",
      "Bash(chmod:*)",
      "Bash(mkdir:*)",
      "Bash(mv:*)",
      "Bash(cp:*)",
      "Bash(bash scripts/*)"
    ],
    "deny": [
      "Bash(sudo:*)",
      "Bash(rm -rf /*)",
      "Bash(rm -rf ~*)"
    ]
  }
}
```
