# Handoff: 16-year Fermi-LAT SEDs for supernova remnants (AlmaLinux run)

You are an agent running on the user's AlmaLinux workstation (many cores, about 4 TB free). This document is your whole brief. It was written on 2026-12-11 by the agent working on the main project, on a different machine. The user will bring your output back to that machine.

**Your job:** produce homogeneous, fine-binned Fermi-LAT spectral energy distributions (SEDs) for 55 supernova remnants (SNRs) from about 16 years of data. Make them as measurements only. Do not interpret them physically.

---

## 1. Why this exists (context, short)

The project constrains cosmic-ray diffusion around hadronic SNRs from **breaks** in their γ-ray spectra.

- **Method.** Each SED is fitted elsewhere with π⁰-decay emission from a broken proton power law. The main project does this step, not you.
- **What we have so far.** We used the FL16Y catalogue's 8 broad energy bands. They are too coarse: a break above ~100 GeV in proton energy (~10 GeV in γ-rays) cannot be localised, and faint remnants show no break at all.
- **The proof that finer bins help.** IC 443 fitted with the 8 catalogue bands gives a 95% break range of 30–600 GeV. The published 16.5-yr fine-binned SED (29 bins, in `reference_IC443_Fermi_LHAASO2025_TableS3.csv`) gives 53–237 GeV.
- **What you deliver.** Fine-binned SEDs for every target, made the same way. That is the whole deliverable.

## 2. Ground rules

1. **Log everything.** The user requires full provenance. Keep `PROGRESS.md` (append-only, UTC timestamps) at the root of your output directory. Record:
   - every command that changes data or environment;
   - every download (URL, date, sha256);
   - every software version;
   - every analysis choice and why;
   - every failure and how you handled it.

   If you make a choice not fixed in this document, mark it `PROPOSED` in a `DECISIONS.md` file, with the alternatives. The user decides.
2. **Do not change the science choices below without asking the user.** Fixed choices are marked **[fixed]**. Choices marked **[verify]** are things the main agent was not certain of. Check them against the official Fermi Science Support Center (FSSC) documentation, then record what you found and used.
3. **Measurements only.** Do not fit physical models, derive diffusion coefficients, or classify sources. Spectral shapes are allowed only where needed to build the SED (see §6).
4. **Inputs are read-only.** Keep downloaded data in `data/` and never edit it. Write everything else to `work/` and `out/`.
5. **Ask the user before:**
   - deleting anything larger than 1 GB;
   - running anything as root;
   - installing system packages;
   - changing the target list;
   - discovering that a [fixed] choice cannot work.

   **While the user is away (§11) you cannot wait for an answer.** Append the question to `QUESTIONS.md` (with UTC time, context and your recommended option), do not act on it, and continue with every part of the work that does not depend on it. Never take a forbidden action because nobody replied.

## 3. What the user gives you (copy these next to this file)

| File | What | sha256 |
|---|---|---|
| `targets.csv` | 55 targets with priority, FL16Y source name, coordinates and notes (§5) | compute and log on arrival |
| `gll_psc_v41.fit` | FL16Y catalogue (Fermi-LAT 16-year source list, v41, header date 2025-11-19, data 2008-08-04 to 2024-08-02) | `057fc22a17c20d7e05500da78d93566f98b59b0648d86dea0f625b8e71c281de` |
| `reference_IC443_Fermi_LHAASO2025_TableS3.csv` | Published 16.5-yr IC 443 SED (LHAASO Collaboration 2025, arXiv:2510.26112, Suppl. Table S3), for validation | compute and log |

If `gll_psc_v41.fit` does not match this sha256, stop and tell the user.

## 4. Setup

### 4.1 Software

- Create a conda environment with **fermitools** and **fermipy**. **[verify]** Use the installation recipe in the current FSSC and fermipy documentation; do not guess channel names or versions.
- Record `conda list --explicit` and `pip freeze` into `out/env/`.
- Prefer the newest fermitools release the FSSC recommends, and a fermipy version compatible with it.
- Test the install with `gtbin --help` and `python -c "import fermipy; print(fermipy.__version__)"` before downloading data.

### 4.2 Data (all-sky, so every target shares it)

- **Photons:** the all-sky weekly photon files from the FSSC/HEASARC LAT data archive, covering 2008-08-04 to the latest complete week. **[verify]** Check:
  - the archive path and file pattern;
  - that the files contain the SOURCE event class (evclass 128);
  - the total size (the main agent's rough guess was a few hundred GB, which fits in 4 TB).
- **Spacecraft:** the mission-long spacecraft (FT2) file, or the weekly ones, covering the same range.
- Verify each download's integrity: checksums if the archive provides them, otherwise file sizes, and FITS open tests. Log the list of files.
- **Diffuse models [verify]:**
  - Use the Galactic interstellar emission model and isotropic template recommended for **FL16Y**, as stated in the FL16Y documentation/README on the FSSC page (paper: Ballet et al. 2026, arXiv:2602.22148).
  - If FL16Y still uses `gll_iem_v07.fits` with `iso_P8R3_SOURCE_V3_v1.txt` (the 4FGL-DR4 choice), use those. If it introduced new ones, use the new ones.
  - Record which, with sha256.
- **Extended-source templates [verify]:** download the FL16Y extended-source template archive from the FSSC FL16Y page. 31 targets use an extended template (column `fl16y_extended_template` in `targets.csv`). Record the sha256.

### 4.3 Time range [fixed]

- **Start:** 2008-08-04 (MET 239557417).
- **End:** the last complete week available on the day you download. Record the exact MET.

Using more data than FL16Y (which ends 2024-08-02) is intended.

## 5. Targets (`targets.csv`)

Columns:

| Column | Meaning |
|---|---|
| `priority` | Run order: 1 → 2 → 3 |
| `green_name`, `name` | SNR identity (Green 2024 catalogue) |
| `tier`, `tier_detail` | Action class (`H` hadronic sample, `U` uncertain, `X` excluded) and the detailed tier behind it; for information only |
| `screening_status` | Result of the coarse screening; for information only |
| `fl16y_source` | The FL16Y source used as "the SNR" |
| `fl16y_extended_template` | Non-empty if that source is extended |
| `ra_deg`, `dec_deg` | FL16Y position |
| `green_ra_deg`, `green_dec_deg`, `green_size_arcmin` | Radio remnant position and size |
| `other_fl16y_overlapping` | Other FL16Y sources overlapping the remnant |
| `notes` | Shared sources, missing counterparts, etc. |

Run order:

- **Priority 1 (2): validation (§7).** W 44 and IC 443. **Do not start priority 2 until validation passes.**
- **Priority 2 (38):** the hadronic and uncertain classes (`tier` = H or U).
- **Priority 3 (15):** the excluded class, kept so the sample is homogeneous.

Special cases:

- **Shared FL16Y source** (e.g. CTB 37A with G348.5−0.0, Kes 78 with Kes 79): analyse the FL16Y source once. Write one SED, and in the summary list both remnants as sharing it. Do not split sources.
- **No FL16Y counterpart** (Kes 69 G21.8−0.6, G346.6−0.2):
  - Make a residual TS map (0.1° pixels, ≥ 1 GeV) of a 3°×3° region at the Green position.
  - Report the peak TS and its position.
  - Make an SED only if a new source with TS > 25 lies within the remnant's radius plus 0.1°.
- **Galactic centre region** (Sgr A East G0.0+0.0, G0.3+0.0, G1.4−0.1, G359.1−0.5): the background model is hardest here. Flag the results as GC-region in the summary.
- **Remnant whose FL16Y source is a γ-ray pulsar** (`notes` says "off-pulse"): CTB 37A and G348.5−0.0 (PSR J1714−3830), G5.4−1.2 (PSR J1801−2451). The catalogue assigns all the GeV emission there to the pulsar, so a normal SED measures the pulsar.
  1. Get the pulsar timing solution (ephemeris). **[verify]** The Fermi Third Pulsar Catalog (3PC) provides these via the FSSC.
  2. Assign pulse phases to the photons (`tempo2` with the Fermi plugin, or PINT; record which).
  3. Define the off-pulse window from the 3PC light curve, and record it.
  4. Repeat §6 on off-pulse photons only, with the exposure scaled by the off-pulse fraction. The pulsar is removed from the model; any remaining remnant emission is modelled as a point source or the catalogue's extended template if there is one.
  5. Write it as `sed_offpulse.csv`, in addition to the normal `sed.csv`.

  If no valid ephemeris covers the full data span, do the off-pulse part only for the covered interval, say so in `notes`, and continue.

## 6. Analysis recipe (per target)

Use fermipy binned likelihood. Fixed choices:

| Setting | Value |
|---|---|
| Event class / type | SOURCE (evclass 128), evtype 3 (FRONT+BACK) **[fixed]** for the main analysis |
| IRFs | P8R3_SOURCE_V3 **[fixed]**, or the current equivalent if renamed **[verify]** |
| Energy range | 100 MeV – 1 TeV for the main fit **[fixed]** |
| Zenith cut | 90° **[fixed]**; also log what the FSSC recommends below 300 MeV |
| Data filter | `(DATA_QUAL>0)&&(LAT_CONFIG==1)` **[fixed]** |
| ROI | 15° × 15° counts cube, 0.1° pixels, centred on the FL16Y position **[fixed]** |
| Energy binning | 8 bins per decade for likelihood **[fixed]** |
| Energy dispersion | on (fermipy `edisp: True`, the default number of extra bins) **[fixed]** |
| Source model | FL16Y sources within 20° of the ROI centre, with their catalogue spectra and templates; the diffuse models of §4.2 |

### 6.1 Fit sequence

1. Free:
   - the normalisations of all sources within 5° and of both diffuse components;
   - all spectral parameters of the target;
   - all spectral parameters of FL16Y sources within 1° of the target with TS > 100.

   Fix everything else at catalogue values. Fit.
2. Make a residual TS map (≥ 1 GeV) and search for new point sources with TS > 25 not in FL16Y within 3° of the target. Add them with power-law spectra and refit. Record each addition in `PROGRESS.md`.
3. Keep the target's **catalogue spatial model**. Do not refit position or extension for the main SED. You may report a localisation and extension test separately, if cheap, as extra information.
4. **SED [fixed]:** fermipy `sed()` for the target. Use 5 bins per decade from 100 MeV to 1 TeV (20 bins), a fixed power-law index of 2 inside each bin, and other sources' normalisations free within 3°. Keep the upper limits at 95% CL and record the CL in the output.
5. **Low-energy extension [fixed]:** repeat the SED bins at 50–100 MeV with a **PSF3-only** dataset (evtype 32 and the matching isotropic template). This follows the LHAASO-2025 IC 443 approach, which uses PSF3 to limit low-energy confusion. Mark these bins `dataset = PSF3` in the output.
6. **Diffuse-model systematics [fixed]:** redo the SED with the Galactic diffuse normalisation fixed at its best-fit value ×1.06 and ×0.94, and store both as columns. This is the classic ±6% method. If the FSSC recommends a better standard method, use it as well and record it.

### 6.2 Parallelism

- One target per process.
- Use as many processes as cores allow, while leaving the machine responsive. GNU parallel or a Python process pool are both fine.
- Make the pipeline **resumable**: skip a target whose `out/<green_name>/DONE` exists.
- Write logs to `out/<green_name>/log.txt`.

## 7. Validation (must pass before priority 2)

Run W 44 and IC 443 first.

**IC 443.** Compare your SED with `reference_IC443_Fermi_LHAASO2025_TableS3.csv` (dN/dE in MeV⁻¹ cm⁻² s⁻¹ per log₁₀E bin; their bins differ from ours, so compare by interpolating log flux at our bin centres).

- **Pass:** median |log₁₀ ratio| < 0.05 (12%) over 0.3–100 GeV, and no bin off by more than 3σ (combined errors).
- **Background:** their analysis is P8R3 SOURCE, 2008-08-04 → 2025-02-05, gll_iem_v07, 50 log bins, PSF3 below ~200 MeV. Their model also adds an extended source 2FGES J0618.3+2227 next to IC 443. If FL16Y lacks it and you see residuals there, add it as they did (Gaussian extension; see their paper's supplement) and log the choice.

**W 44.** No published table is available. Check that:

- your SED peaks near 0.5–1 GeV;
- E²dN/dE at 1 GeV is within 20% of FL16Y's `nuFnu_Band` for 1–3 GeV;
- the spectrum steepens clearly above a few GeV.

Ackermann et al. 2013 (Science 339, 807; verified) report a proton break near 22 GeV c⁻¹ for W 44 and 239 GeV c⁻¹ for IC 443. This is context only; you do not fit protons.

**If validation fails:** do not tune things to force agreement. Record what differs and how, and ask the user.

## 8. Output format (what to bring back)

```
out/
  PROGRESS.md           append-only log (§2)
  DECISIONS.md          anything you had to choose
  env/                  conda list --explicit, pip freeze, fermitools/fermipy versions
  data_manifest.txt     every downloaded file: path, size, sha256, URL, UTC date
  summary.csv           one row per target (columns below)
  <green_name>/
    sed.csv             the SED (columns below)
    fit_results.yaml    fermipy ROI summary after the final fit (or the .npy it writes)
    model.xml           final source model
    tsmap_resid.png     residual TS map >= 1 GeV
    sed.png             SED plot
    log.txt
    DONE
```

**`sed.csv`**, one row per energy bin:

```
e_min_mev,e_ref_mev,e_max_mev,dataset,e2dnde_erg_cm2_s,e2dnde_err_lo,e2dnde_err_hi,e2dnde_ul95,ts,npred,is_ul,e2dnde_diffp6,e2dnde_diffm6
```

- `dataset` is `FB` (FRONT+BACK) or `PSF3`.
- `is_ul = 1` when TS < 4. The value columns then hold the best-fit value, and `e2dnde_ul95` holds the limit.
- `e2dnde_diffp6` and `e2dnde_diffm6` are the SED with the Galactic diffuse model at +6% and −6%.

**`summary.csv`**, one row per target:

```
green_name,name,fl16y_source,shared_with,roi_ts_target,n_new_sources_added,
fit_quality_note,low_energy_psf3_done,gc_region,validation_role,status,notes
```

`status` is `ok`, `ok_with_warnings`, `failed` (with the reason in `notes`) or `skipped`.

Package with `tar czf fermi16yr_seds_<date>.tar.gz out/` (exclude the photon data) and tell the user the path and its sha256.

## 9. Things the main agent was not sure about (check, do not assume)

- The exact FSSC URLs, file names and sizes of the weekly photon files, the spacecraft file, the diffuse models and the FL16Y templates.
- Whether FL16Y introduced a new Galactic diffuse model or isotropic template.
- The fermipy configuration key names for the choices in §6 (follow the fermipy docs of the installed version).
- Whether running a CPU-heavy job for days is acceptable on this machine (ask the user about scheduling, `nice`, or a batch system).

## 10. When you are done

Write a short `out/REPORT.md` (one page) covering:

- validation results (numbers);
- the number of targets per status;
- known problems (convergence, residuals, GC region, shared sources);
- the total CPU time.

Then stop. The main agent will do the break fitting.

---

## 11. Unattended operation (the user is away for about a week)

The user will be away from the machine for roughly a week and can only look in from a phone (Claude Remote Control; no SSH). Everything below exists to make the run survive crashes, reboots, a dead Claude session and a full disk. **The long computation must not depend on this Claude session being alive.** Your session is for setup, validation and rescue. The batch is a system service.

### 11.1 Phases

| Phase | Who | What |
|---|---|---|
| A. Setup | you, with the user present | environment, downloads, manifest, preflight checks (§11.2), scripts (§11.3) |
| B. Validation | you, with the user present if possible | priority 1 (W 44, IC 443) and the §7 pass criteria |
| C. Batch | the systemd service | priority 2 and 3, no human, no Claude |
| D. Wrap-up | you | collect results, `REPORT.md`, tarball, sha256 |

Do not start phase C until the user has said the validation result is accepted. If the user has already left and the validation passes the §7 criteria cleanly, record it in `DECISIONS.md` as `PROPOSED: validation passed, batch started` and start the batch only if `AUTO_START_AFTER_VALIDATION=1` is set in `config/run.env` by the user. Otherwise wait and write the request to `QUESTIONS.md` and send the alert.

### 11.2 Preflight checks (phase A; write the results to `PROGRESS.md`)

1. **Disk.** `df -h` on the data and output partitions. Require ≥ 1 TB free after the photon download. Set `MIN_FREE_GB` (default 200) in `config/run.env`.
2. **RAM and cores.** Measure peak RSS of one target (use the IC 443 validation run) and set `N_WORKERS = min(cores/2, floor((RAM_GB − 8) / peak_rss_GB))`. Record the numbers and the formula.
3. **Sleep.** Check whether sleep, suspend, hibernate, screen lock or auto-logout can act. Fixing it needs root: **ask the user** (it is a system change). The command is `sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target`.
4. **Network.** Test outbound HTTPS to the FSSC/HEASARC hosts and to `api.anthropic.com`.
5. **Linger.** Check `loginctl show-user $USER -p Linger`. If `no`, ask the user to run `loginctl enable-linger $USER` (or do it if that needs no root).
6. **Clock and time zone.** Log `timedatectl`. All logs use UTC.
7. **Scheduled maintenance.** Ask the user whether the machine reboots for patching. The service in §11.3 handles a reboot, but record the answer.
8. **Remote Control.** Check that `claude remote-control` or `/remote-control` is accepted on this machine (it may refuse headless Linux, Docker or SSH). Record the result. If refused, tell the user immediately.

### 11.3 Scripts to write (all in `scripts/`, all logged in `PROGRESS.md`)

- **`run_all.sh`.** Reads `targets.csv` in priority order and runs each target in its own process with `nice -n 10` and a timeout (`TARGET_TIMEOUT_H`, default 12). Skip a target if `out/<green_name>/DONE` exists. On failure or timeout write `out/<green_name>/FAILED` (with the reason and the last 50 log lines) and continue. One bad target never stops the others. It uses a lock file (`flock`) so two copies cannot run at once.
- **Validation gate.** Before priority 2 the script checks `out/VALIDATION_OK`. That file is written only by the validation script when the §7 criteria are met and by the user's go-ahead. If `out/VALIDATION_FAILED` exists, stop and alert.
- **Resumable downloads.** `wget -c` or `aria2c -c` with retries and a manifest verification step (size, checksum if provided, FITS open test). `run_all.sh` re-verifies the manifest at start and re-downloads only bad files.
- **Disk guard.** Before each target, require `MIN_FREE_GB` free. If below, pause (sleep and re-check every 10 min), alert once, and resume when space returns.
- **Cleanup.** After a target's `DONE`, delete that target's intermediates (counts cubes, exposure maps, model cubes) under `work/<green_name>/` only. Keep what §8 lists. Never delete anything in `data/`, and never delete anything outside `work/<green_name>/`. Any other deletion over 1 GB goes to `QUESTIONS.md`.
- **`watch_status.sh`.** Every 15 minutes write `out/STATUS.md` (overwrite): UTC time, targets done / running / failed / pending, each running target and its elapsed time, load average, free disk, free RAM, last log line of each running target, and whether `VALIDATION_OK` exists. It is the one-glance health check from a phone.
- **Stall detection.** If no target's `log.txt` has changed for `STALL_H` hours (default 6) while targets are pending, write `out/ALERT_STALL`.
- **Alerts (`scripts/alert.sh`).** Reads `ALERT_METHOD` from `config/run.env`: `none` (the default; alerts exist only as `out/ALERTS.md`), `mail` (local `mail` or `sendmail` to `ALERT_EMAIL`), or `ntfy` (an external service; the message is sent over the internet, so the alert text must be generic: no target names, no project details, only "state, count, time"). Alert on: `VALIDATION_FAILED`, stall, disk low, more than 5 consecutive failed targets, service restarted, and completion. Always append to `out/ALERTS.md` as well.
- **systemd user units** (`~/.config/systemd/user/`): `fermi-batch.service` runs `run_all.sh` with `Restart=on-failure`, `RestartSec=300`, `StartLimitIntervalSec=0`; `fermi-watch.service` and `fermi-watch.timer` run `watch_status.sh` every 15 min. Enable both. They must start after a reboot with no login (needs linger, §11.2). Record `systemctl --user status` output in `PROGRESS.md`. If systemd user services are unavailable, use `cron` `@reboot` plus a `*/15` watchdog, and record why.
- **Backups of the logs.** Every 6 hours `rsync -a` the provenance files (`PROGRESS.md`, `DECISIONS.md`, `QUESTIONS.md`, `data_manifest.txt`, `env/`, every `log.txt`, `STATUS.md`, `summary.csv` so far) to `BACKUP_DIR` (a second disk or another directory chosen by the user; ask if unset).
- **`config/run.env`.** One place for `N_WORKERS`, `TARGET_TIMEOUT_H`, `MIN_FREE_GB`, `STALL_H`, `ALERT_METHOD`, `ALERT_EMAIL`, `BACKUP_DIR`, `AUTO_START_AFTER_VALIDATION`. The scripts re-read it at the start of every target, so the user can change it from a phone without restarting.

### 11.4 Failure handling table

| Failure | Required behaviour |
|---|---|
| Reboot or power loss | The service restarts and skips `DONE` targets. Half-finished targets restart from scratch (delete only their own `work/<green_name>/`). |
| Download corruption | Re-verify, re-download only the bad file, log it. |
| OOM kill or fermipy crash | `FAILED` marker, continue. After the first pass, retry each failed target once with `N_WORKERS` reduced and the reason logged. |
| Fit does not converge | Do not tune. Record `ok_with_warnings` or `failed` with the reason and move on. |
| Disk fills | Disk guard pauses, alerts, resumes. |
| This Claude session ends or hits a usage limit | No effect on phase C. |
| An approval prompt would block you | Do not wait. Write it to `QUESTIONS.md` and continue elsewhere. |
| Archive has no new complete week | Keep the end time fixed (§4.3). Do not re-download during the run. |

### 11.5 Rules that matter more while unattended

- Keep the §2 provenance rules. In particular, never overwrite an existing log, and append every restart to `PROGRESS.md` with its reason.
- Do not "fix" a problem in a way that changes a **[fixed]** analysis choice. A failed target is better than an inconsistent one. Record it and let the user decide.
- Never touch anything outside the output directory, the data directory and `~/.config/systemd/user/`. No system packages, no `sudo`, no deleting over 1 GB.
- Keep the Claude session quiet: it does not need to poll. Check `STATUS.md` when the user connects.
