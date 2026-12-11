# The supervisor's table "SNR diffusion and escape" (DS-007): what it contains and what we can use

*Written 2026-10-26 by Claude from prompt P-0016. Check script: [scripts/check_supervisor_table.py](../../scripts/check_supervisor_table.py); its output is in [check_output.md](check_output.md). Literature statements marked (unverified) are from memory.*

## 1. What the files are

- `supervisor_documents/SNR_diffusion_and_escape_Sheet1.csv` is the working sheet. `..._Cleaned_table.csv` is a subset of its columns plus a LaTeX `table*` draft ("Selected supernova remnant sample with age and distance limits taken from the Manitoba list, and derived $\log D(E_{\max})$"). The numbers in the two files are the same.
- **Sample: 23 SNRs.** 20 are under "Classified SNRs", which appears to be the classified list of Acero+2016 (1st Fermi SNR catalogue); TS, spectral form, flux and index are given for these. 3 more (Kes 73, 3C391, RCW 103) are "Not listed Acero" and have no Fermi columns.
- **Inputs per SNR:** age min/max and distance min/max from the Manitoba list (SNRcat); angular size; an expansion parameter `m est` ($R\propto t^m$: 0.25 for 11 SNRs, 0.5 for 11, 0.7 for Cas A; corrected 2026-11-27, earlier text said 13/9).
- **Derived per SNR:** $t=\sqrt{t_{\min}t_{\max}}$, $d=\sqrt{d_{\min}d_{\max}}$, $R = d\,\theta/2$, and $\log D_{\rm br}$ with an error.
- **E_br is given for 11 of 23**, with no unit label beyond "GeV" and a reference only for W51C ("Lhaaso; Cao+24", $E_{\rm br}=180\pm45$, $\Gamma_1=2.56$, $\Delta\Gamma=1.5\pm0.5$).
- **$\log D_0$** (11 SNRs) is $D_{\rm br}$ rescaled to $E_0=10$ GeV with $\delta=0.3$. The sheet gives $\langle\log D_{\rm br}\rangle = 26.1\pm0.5$ and $\langle\log D_0\rangle = 25.8\pm0.4$ (cm² s⁻¹).

## 2. How $D_{\rm br}$ is computed (reverse-engineered, to confirm with the supervisor)

All 23 values are reproduced to within 0.05 dex (rounding) by

$$D_{\rm br} = \frac{u_{\rm sh}^2\,t}{8(1-m)},\qquad u_{\rm sh}=m\frac{R}{t}\quad\Longleftrightarrow\quad \frac{8D}{u_{\rm sh}^2} = \frac{t}{1-m}.$$

My reading: the DSA acceleration time $8D/u_{\rm sh}^2$ is set equal to the shock deceleration time $u_{\rm sh}/|\dot u_{\rm sh}| = t/(1-m)$. So $D_{\rm br}$ is the **diffusion coefficient at the shock** for which acceleration is limited by deceleration at energy $E_{\max}$, and $E_{\rm br}$ is identified with $E_{\max}$.

The errors are approximately $\sqrt{[\log(R_{\max}/R_{\min})]^2 + [\tfrac12\log(t_{\max}/t_{\min})]^2}$: half-ranges in quadrature. This matches all 23 rows to within the 0.05 dex rounding of the table.

Consequences:

1. **$D_{\rm br}$ does not use the γ-ray data.** It depends only on $R$, $t$ and $m$. The γ-ray break only says *at which energy* that $D$ applies, and enters $D_0$ only through $(E_0/E_{\rm br})^{0.3}$. A factor 10 in $E_{\rm br}$, e.g. a γ-ray versus proton break mix-up, moves $\log D_0$ by only 0.3 dex.
2. **The assumed $m$ is the dominant systematic.** The prefactor $m^2/[8(1-m)]$ is 0.010, 0.063 and 0.20 for $m$ = 0.25, 0.5 and 0.7. Moving from 0.25 to 0.5 changes $D$ by 0.78 dex, more than any quoted error (0.0–0.7). For Cas A, $m=0.7\to0.8$ adds 0.29 dex. The errors do not include this.
3. **Compared with the mappings in our rationale (§2.2):**
   - **(a) Precursor escape**, $\kappa u_{\rm sh}R$ with $\kappa=0.05$, agrees within 0.1 dex for $m=0.25$. It is 0.4 dex lower for $m=0.5$ and 0.8 dex lower for $m=0.7$.
   - **(a) Leakage**, $R^2/4t$, is 1.4 dex higher for $m=0.25$ and 0.6 dex higher for $m=0.5$.
   - The supervisor's formula is a fourth option, **(d) deceleration-limited acceleration**, close to our (c) but applied at all ages. Added to D-006.
4. **Order of magnitude.** $D_0\approx10^{25.8}$ cm² s⁻¹ at 10 GeV is about $10^3\times$ Bohm for $B=10\,\mu$G ($D_{\rm Bohm}\approx3\times10^{22}$), and about $10^{-2.7}$ of the Galactic average ($\sim10^{28.5}$, unverified). It is also about $10^{-2}$ of the Chen+2026 values ($\chi\approx0.04$–0.29). That is expected, because Chen fit the *surrounding* medium and this formula gives $D$ *at the shock*. The two are different quantities and must not be compared naively.

## 3. Cross-check against Suzuki+2022 and our FL16Y census

The full table is in [check_output.md](check_output.md).

- **Overlap with Suzuki+2022: 20 of 23.** Not in Suzuki: G292.0+1.8, G298.6−0.0, Kes 73. Suzuki has 18 SNRs not in this table, including Tycho, SN 1006, RX J1713, Vela Jr, RCW 86, CTB 37B, Kes 79, HB 9, HB 3 and G24.7+0.6.
- **All 23 have an FL16Y counterpart.** Strong log-parabola curvature (LP_SigCurv > 8): IC 443 (25σ), W44 (23σ), HB21 (15σ), W51C (12σ), G205.5+0.5 (10σ), W49B, CTB 37A, W28, Cygnus Loop and Puppis A. HB21, G205.5+0.5 and the Cygnus Loop are curved but have **no E_br in the table**.
- **Hadronic-sample concerns.** A PSR/PWN or confusing TeV source overlaps:
  - G78.2+2.1 (PSR J2021+4026)
  - HB21 (PSR J2051+5050)
  - G205.5+0.5 (two PSRs)
  - G291.0−0.1 (PSR J1111−6039)
  - G292.0+1.8 (PSR J1124−5916; its FL16Y spectrum is PLSuperExpCutoff, i.e. pulsar-like)
  - G326.3−1.8 (MSH 15−56 PWN)
  - CTB 37A (PSR J1714−3830)
  - Kes 73 (HESS J1841−055)
  - RCW 103 (HESS J1616−508)

  OH-1720 MHz maser SNRs in the table (unverified, check against Zhou+2023 / Jiang+2010): W28, W44, W51C, IC 443, CTB 37A, 3C391, G349.7+0.2.
- **The E_br column is heterogeneous** (unverified, references needed):
  - W44 = 22 and IC 443 = 239 match the **proton** break momenta of Ackermann+2013 (GeV/c).
  - W51C = 180 ± 45 is cited to a LHAASO paper (Cao+24), presumably a joint GeV–TeV fit.
  - Cas A = 8000 is probably a cutoff, not a break.
  - Kes 73 and RCW 103 = 3000 are round numbers, perhaps cutoffs or limits.
  - W49B = 2530 is surprising: published GeV breaks for W49B are a few GeV (unverified). It may be in MeV.

## 4. What we can take from it for this project

1. **It is DS-007** (the "supervisor's compilation" in next_steps A.4), and it answers D-006 in practice: the supervisor uses mapping (d). A reference list per $E_{\rm br}$ is still needed.
2. **A ready per-source $R$, $t$, $d$ table** (SNRcat-based, with ranges) for 23 SNRs. It seeds our census columns; we add the environment (CO density, maser flag, SNR–cloud geometry).
3. **A population test that uses the γ-ray data properly.** If $D(E)=D_0(E/E_0)^\delta$ is universal, then $\log E_{\rm br} = \log E_0 + \delta^{-1}[\log D_{\rm br}(R,t,m) - \log D_0]$. Regressing $\log E_{\rm br}$ on $\log D_{\rm br}$ then **measures $\delta$ and $D_0$** instead of assuming them.
   - First look, N = 11 with mixed $E_{\rm br}$ types: $r=0.53$; the OLS slopes bracket $1/\delta$ between 1.2 and 4.2 ($\delta$ ≈ 0.24–0.85).
   - A universal $D_0$ is rejected with the quoted errors ($\chi^2=46$ for 10 dof), but the errors leave out $m$ and $E_{\rm br}$.
   - The test needs homogeneous $E_{\rm br}$ (Suzuki Table 3 covers 20 of the 23).
4. **A possible explanation of the Suzuki scatter.** For $\delta\approx0.3$, a 0.4 dex spread in $D$ becomes $0.4/\delta\approx1.3$ dex in $E_{\rm br}$, matching Suzuki's 1.1–1.6 dex at fixed age. A large $E_{\rm br}$ scatter does not require a large spread in $D$. This connects to our novelty point 0 (D-008).
5. **Systematics to add before any result:**
   - Treat $m$ as a parameter: per-source from dynamics, or marginalise over 0.25–0.5.
   - Separate γ-ray from proton breaks, and breaks from cutoffs.
   - Compute $D$ under mappings (a), (a′) and (d) side by side.
6. **Sample decisions for the supervisor:**
   - Drop or flag the PSR/PWN-confused SNRs for a hadronic sample.
   - Fill $E_{\rm br}$ for the 12 empty rows from Suzuki Table 3 where possible.
   - Decide whether to add Suzuki's 18 extra SNRs, or the clean FL16Y-curved SNRs from the census.
