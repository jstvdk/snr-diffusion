# Seminar study plan: cosmic-ray escape and diffusion around SNR shocks

*Created 2026-12-02 (see provenance/timeline.md). A 4-day preparation plan for a group seminar aimed at students. The talk runs from basic SNR physics to the Gabici (2009) and Ohira (2010, 2011) escape models.*

**How to use this file.** Each day has a reading list and a set of derivations. Do the derivations on paper before looking at the "check" line. Each one has a short recipe; if you get stuck, the hint is in the source listed. Most of these derivations become slides, so keep your handwritten versions.

**Sources:**

| Short name | Full reference | Where |
|---|---|---|
| Vink | J. Vink 2020, *Physics and Evolution of Supernova Remnants* (Springer) | `literature/Vink_2020_...pdf` |
| G09 | Gabici, Aharonian & Casanova 2009, MNRAS 396, 1629 (arXiv:0901.4549) | `podcast_sources/1_particle_escape_diffusion/05_...pdf` |
| O10 | Ohira, Murase & Yamazaki 2010, A&A 513, A17 (arXiv:0910.3449) | `podcast_sources/1_particle_escape_diffusion/06_...pdf` |
| O11 | Ohira, Murase & Yamazaki 2011, MNRAS 410, 1577 (arXiv:1007.4869) | `~/Downloads/1007.4869v3.pdf`; notes in `literature/ohira2011.md` |

Optional background:
- Bell 1978 (MNRAS 182, 147): the particle picture of DSA.
- Drury 1983 (Rep. Prog. Phys. 46, 973): the DSA review.
- Ptuskin & Zirakashvili 2005 (A&A 429, 755): escape-limited acceleration.
- Aharonian & Atoyan 1996 (A&A 309, 917): CRs diffusing near an accelerator.

*The optional references are quoted from memory and have not been verified.* The four main sources were read in full or in part on 2026-12-02.

---

## Day 1: SNR evolution and diffusive shock acceleration (Parts 1–2 of the talk)

**Printed reading:** `literature/seminar_reading/Vink2020_Day1_reading.pdf` (29 book pages) and `Vink2020_Day2_reading.pdf` (9 pages).

**Priorities.** The shock hydrodynamics is background: the talk needs its *results*, not its derivations. Spend the time on the particle physics (D2–D4).

### Reading

| Source | Sections | Focus |
|---|---|---|
| Vink | 5.1, 5.2 | the four phases and the expansion parameter $m$ (the main hydrodynamics reading) |
| Vink | 5.8.2 (skim) | wind bubbles; needed later for Ohira's cavity wall |
| Vink | 4.1 (results only), skip 4.3 | just the strong-shock results below |
| Vink | 11.1.3–11.1.4, 11.2.1–11.2.7; 11.4.3 (skim) | CR transport and SNRs as sources; DSA theory up to escape; Bell instability |
| O10 | §2, §3 intro | age-limited vs escape-limited acceleration, in Ohira's notation |

### Facts to quote on slides (no derivation needed)

- Strong shock: compression ratio $r=4$, post-shock temperature $kT=\tfrac{3}{16}\mu m_pu^2$ (about $10^8$ K at 3000 km/s).
- Free expansion ends once the swept-up mass equals the ejecta mass: about 200–250 yr at $R\approx2$ pc (for $n=1$ cm⁻³ and $1.4\,M_\odot$).
- Expansion parameter $m=d\ln R/d\ln t$, so $u=mR/t$: 1 in free expansion, 2/5 in the Sedov phase, 2/7 to 1/4 in the radiative (snowplough) phase.
- The radiative phase starts after about $3\times10^4$ yr at $n=1$, and much earlier in dense gas (Vink 5.7). Remnants interacting with clouds are therefore often past the Sedov phase, although both escape models assume Sedov dynamics. Keep this for the caveats slide.
- Acceleration time: $t_{\rm acc}=\frac{3}{u_1-u_2}\left(\frac{D_1}{u_1}+\frac{D_2}{u_2}\right)\approx20D/u^2$ (O10 Eq. 1, with $r=4$ and $D_1=D_2$).

### Derivations (4)

**D1. Sedov–Taylor radius and shock speed** (about 15 min).
- The only parameters are $E$ [g cm² s⁻²], $\rho$ [g cm⁻³] and $t$ [s]. Find the single combination with units of length, then differentiate.
- *Check:* $R=1.15\,(Et^2/\rho)^{1/5}$ and $u_{\rm sh}=\tfrac25R/t$, so $m=2/5$.
- *Numbers:* $R$ and $u$ at $t=10^4$ yr for $n=1$ and $n=10$.
- *Why it matters:* every $E_{\max}(t)$ in the escape models is built on $R(t)$ and $u(t)$.

**D2. The DSA spectrum: Bell's particle argument** (the most important derivation of the talk).
- *Energy gain per cycle:* a particle with speed $v$ crossing the shock sees the other side moving towards it at $\Delta u=u_1-u_2$. Average over an isotropic flux through a plane (weight $\propto\cos\theta$). *Check:* $\langle\Delta p/p\rangle=\tfrac{4}{3}\Delta u/v$.
- *Escape probability per cycle:* particles cross the shock with flux $nv/4$; downstream, advection removes them with flux $nu_2$. *Check:* $P_{\rm esc}=4u_2/v$.
- *Result:* after $k$ cycles, $p=p_0(1+\Delta)^k$ and $N=N_0(1-P_{\rm esc})^k$. Eliminate $k$: $\ln(N/N_0)/\ln(p/p_0)\approx-P_{\rm esc}/\Delta$.
- *Check:* $N(>p)\propto p^{-3/(r-1)}$, so $N(p)\propto p^{-2}$ and $f(p)\propto p^{-4}$ for $r=4$.
- *Physical point:* the slope depends only on $r$, not on $D$ or $B$. The spectrum is universal.

**D3. Diffusion near the shock vs in the ISM** (about 15 min).
- Bohm limit: $D=\tfrac13\lambda c$ with $\lambda=r_g=E/eB$. *Check:* $D_{\rm Bohm}\approx3\times10^{22}\,(E/{\rm GeV})(B/\mu{\rm G})^{-1}$ cm²/s.
- Precursor length: $D/u$. Compute it for 1 TeV, $B=100\,\mu$G and $u=3000$ km/s, and compare with $R\sim5$ pc.
- Compare $D_{\rm Bohm}$ with the Galactic average, about $10^{28}$ cm²/s at 10 GeV (a factor of about $10^5$ larger).
- *Physical point:* particles are confined extremely well near the shock but spread fast in the ISM. The escape models link these two very different values of $D$.

**D4. Maximum energy: age vs escape limit, and its time evolution.**
- *Age limit:* set $t_{\rm acc}=t$ with Bohm $D$. *Check:* $E_{\max}^{\rm age}=\tfrac{3}{20}\,eBu^2t/c$, about 0.4 PeV for $B=100\,\mu$G, $u=5000$ km/s and $t=300$ yr (compare O10 Eq. 29).
- *Escape limit:* set $D/u=\ell=\kappa R$. *Check:* $E_{\max}^{\rm esc}=3eB\kappa Ru/c$.
- *Ratio:* $E^{\rm esc}/E^{\rm age}=20\kappa R/(ut)=20\kappa/m$. $E_{\max}$ is the **lower** of the two. *(Corrected 2026-12-04.)* With $\ell=\kappa R$ and constant $\kappa$, the ratio *rises* by only 2.5× from free expansion ($m=1$) to Sedov ($m=2/5$), so the age limit becomes slightly *more* binding later; with O11's $\kappa=0.04$ the ratio is 2 in Sedov (age-limited). O10's "age early, escape late" (O10 Eq. 17 and text) assumes $\ell\ll u\,t$ develops at late times, i.e. $\ell$ not tied to $R$. With $\kappa(t)$ free, which limit wins is set by assumption.
  - O10 Eq. 14 writes the condition as $qD/u=\ell$, which gives $(r+1)\ell/(ut)$ (O10 Eq. 17). Note the order-of-unity ambiguity in the escape condition.
- *Time evolution in the Sedov phase:* $E^{\rm esc}\propto BRu$ with $Ru\propto t^{-1/5}$. Try $B$ constant, $B\propto u$ and $B^2\propto u^3$. *Check:* this gives $t^{-0.2}$ to about $t^{-1.1}$.
- Now compare with the models' phenomenological choice (from the knee at $t_{\rm ST}$ to 1 GeV at the end of the Sedov phase):
  - O10 §4.2: $p_{\max}\propto R^{-6.5}\propto t^{-2.6}$;
  - G09 §2: $t^{-\delta}$. G09's stated anchor points (5 PeV at 200 yr, 1 GeV at $5\times10^4$ yr) give $\delta=\log(5\times10^6)/\log(250)=2.79$, but the paper quotes 2.48 (confirmed 2026-12-04). A time ratio of 500 would give 2.482, so probably a typo or different anchors; unconfirmed. *On the slides:* a footnote only.
  - O10 Eq. 32: $p_m=p_{\rm knee}(t/t_{\rm Sedov})^{-6.5/a}$ with 1 GeV reached at $t=10^a t_{\rm Sedov}$, $a\approx2.5$ "ad hoc"; with $R\propto t^{2/5}$ this is $\alpha=6.5$ in $R$: 6.5 decades in $p$ (knee $10^{15.5}$ eV to 1 GeV) over one decade in $R$.
- *Physical point:* the steep fall of $E_{\max}$ is a **parametrisation chosen to reproduce Galactic CRs**, not a derivation. This is a key caveat for the talk.

**D4b. Why $\delta$? What turbulence physics gives** (added 2026-12-04; Celli+ 2019 App. A). Summary in `notes/2026-12-04_D1-D4_summary.md`.
- Quasilinear diffusion: $D=D_{\rm Bohm}(B_0)/F$, with $F$ the turbulent energy per $\ln k$ at the resonant scale $k\sim1/r_g$, normalised to $B_0^2/8\pi$. $D\propto1/\delta B^2$ because random kicks $\propto\delta B/B_0$ add as a random walk: $N\sim(B_0/\delta B)^2$ kicks to turn a particle.
- Age limit: $p_{\max}\propto F\,u^2t$, with $u^2t\propto t^{-1/5}$ in Sedov.
- *Check:* $F$ const $\to\delta=1/5$ (lower limit, stationary turbulence); $F\propto u^2$ (resonant) $\to7/5$; $F\propto u^3$ (Bell saturation) $\to2$; damping (ion–neutral, cascade) $\to>2$, not a clean power law. Models: 2.5–2.8 (fitted).
- Bohm in the total field ($D\propto1/B$) with the same Bell law gives only $t^{-1.1}$: **the diffusion regime changes $\delta$ by about a factor of 2.**
- Escape-limit version: $p_{\max}\propto F\kappa Ru$. Required $\kappa(t)$ for $t^{-2.6}$: $\propto t^{-1.5}$ (Bohm + Bell) but only $\propto t^{-0.6}$ (quasilinear + Bell).
- *Physical point:* $F$ (strength) and $\kappa$ (extent) summarise one unknown function, the turbulence profile $F(x,k,t)$ ahead of a decelerating shock. Open problem; see `notes/2026-12-03_escape_boundary_kappa_review.md`.
- **Notation warning for slides:** G09 use $\delta$ for the $p_{\max}(t)$ exponent and $s$ for $D_{\rm ISM}\propto E^{s}$; O10 uses $\alpha$ for $p_{\max}\propto R^{-\alpha}$, $s$ for the spectral index, and $\delta$ for $d\ln E_{\rm ej}/d\ln R$; O11 and this plan (D6, D9–D11) use $\delta$ for $D\propto E^\delta$. Pick one notation and footnote the mapping.

---

## Day 2: Why escape matters, and the two models (Parts 3–5 of the talk)

*Revised 2026-12-04:* time is short (one full day left for slides). Day 2 is done as guided walk-throughs in chat rather than reading the papers in full. Priority: G09 (D7, D9, D10), O10 §3.3 + §4.2 only (D8), O11 (D11, D12), signatures (D13, D14), then Celli+ 2019 (D15). D5–D6 quick.

### Reading

| Source | Sections | Focus |
|---|---|---|
| Vink | 12.3.4, 13.6.3 | γ-ray evidence for escaping CRs; the pion-decay γ-ray spectrum |
| G09 | §1–3 in full; §4–5 lighter (cloud time scales, broadband SED) | the point-source model; the concave spectrum |
| O10 | §3.1–3.3 in full; §4 (§4.3 on CR cooling can be skimmed); **skip §5 (AGN)** | the escaped spectrum $s+\beta/\alpha$; injection models |
| O11 | §2–5 and Table 1 | shell source; the break momenta; model 2; fits to four SNRs |

Use `literature/ohira2011.md` as a companion to O11.

### Derivations

**D5. The CR energy budget.**
- Multiply the efficiency (about 10%) by $10^{51}$ erg and by the SN rate (about 3 per century).
- *Check:* about $10^{41}$ erg/s, roughly the power needed to keep the Galactic CRs in steady state.

**D6. Source spectrum vs spectrum at Earth.**
- In steady state, $N_{\rm obs}\propto Q(E)\,\tau_{\rm esc,Gal}(E)$ with $\tau_{\rm esc,Gal}\propto1/D\propto E^{-\delta}$.
- *Check:* $s_{\rm obs}=s_{\rm src}+\delta$. With $s_{\rm obs}=2.7$ and $\delta\approx0.3$–0.6, you need $s_{\rm src}\approx2.1$–2.4, while DSA gives 2.0 (D2).
- *Physical point:* this mismatch is why the spectrum of the CRs that *escape* matters.

**D7. Escaped spectrum, version 1: $E^{-2}$ from energy bookkeeping** (Ptuskin & Zirakashvili 2005; used by G09).
- Assume a hard shock spectrum ($s<2$), so the CR energy sits near $p_{\max}$.
- Assume the CR pressure is a fixed fraction of the ram pressure, so the energy in CRs near $p_{\max}$ is about $\xi\rho u^2R^3\propto E_{\rm SN}$, a constant during the Sedov phase.
- Each time $p_{\max}$ drops by one logarithmic interval, about the same energy leaves.
- *Check:* equal energy per $d\ln E$ means $E^2N(E)=$ const, so $N\propto E^{-2}$. This is independent of the slope at the shock.
- Check the normalisation in G09 Eq. 6: $\eta E_{\rm SN}/\ln(E_{\max}/E_{\min})$.

**D8. Escaped spectrum, version 2: $s_{\rm esc}=s+\beta/\alpha$** (O10 §3.3, Eqs. 18–28).
- Assume the particles inside follow $N(p)\,d\ln\chi\propto K(\chi)p^{-s}e^{-p/p_m(\chi)}$, with $K\propto\chi^\beta$ and $p_m\propto\chi^{-\alpha}$. Here $\chi$ is the age or the radius.
- Particles leave only near $p_m$; O10 replaces their Gaussian $G$ with a delta function.
- The number escaping per $d\ln\chi$ is about $K\,p_m^{1-s}$. Change variables using $d\ln p_m=-\alpha\,d\ln\chi$.
- *Check:* $N_{\rm esc}(p)\propto p^{-s}K(\chi(p))\propto p^{-(s+\beta/\alpha)}$.
- *Then:* show that D7 is the special case of O10's "PH" model with $\delta=0$ (O10 Eq. 49): $s_{\rm esc}=2$.
- *Physical point:* the escaped spectrum depends on how the number of accelerated particles evolves ($\beta$, which is set by injection) relative to how fast $p_{\max}$ falls ($\alpha$). The escaped slope can be softer or harder than the slope at the shock.

**D9. The diffusion Green's function.**
- Show that $f=\frac{N}{\pi^{3/2}R_d^3}\exp(-r^2/R_d^2)$ with $R_d=\sqrt{4D\Delta t}$ solves $\partial_tf=D\nabla^2f$. Substitute directly, or Fourier-transform.
- Check that $\int f\,d^3r=N$.
- *Numbers:* for $D=10^{28}$ cm²/s and $\Delta t=10^4$ yr, $R_d\approx36$ pc.
- *Physical point:* this is the "diffusion sphere" picture. High energies (large $D$) arrive first and spread thin; low energies arrive later.

**D10. The CR spectrum at a distant cloud** (G09 §3).
- Inside the diffusion sphere ($R_d\gg d$), $f\propto N_{\rm esc}(E)/R_d^3\propto E^{-s_{\rm esc}-3\delta/2}$.
- Low-energy cutoff: set $R_d(E)=d$ and solve for $E_{\rm low}=E_0\left(d^2/4D_0\Delta t\right)^{1/\delta}$.
- *Check:* for $d=100$ pc, $t=2000$ yr, $D_0=10^{28}$ at 10 GeV and $\delta=0.5$ (ignoring $t_{\rm esc}$), $E_{\rm low}\approx15$ TeV. G09 says "several tens of TeV"; including $t_{\rm esc}$ raises the value.
- *Then:* add the CR sea ($E^{-2.75}$, G09 Eq. 10) and sketch the total. You should get the concave shape of G09 Fig. 1.

**D11. Shell source instead of point source** (O11 Eq. 6).
- For spherical symmetry, $rf$ obeys the 1D diffusion equation. A thin shell of radius $R_{\rm esc}$ therefore gives a pair of 1D Gaussians: one centred at $r=R_{\rm esc}$, plus a mirror image at $-R_{\rm esc}$ with opposite sign, so that the solution stays regular at $r=0$.
- *Check:* $f\propto\frac{N}{R_dR_{\rm esc}r}\left[e^{-(r-R_{\rm esc})^2/R_d^2}-e^{-(r+R_{\rm esc})^2/R_d^2}\right]$.
- *Limits:* for $R_d\gg R_{\rm esc}$, expand to recover D9, so **G09's geometry is a limiting case of O11's**. For $R_d\ll R_{\rm esc}$ the solution is planar: $f\propto1/R_d$ instead of $1/R_d^3$.
- *Then:* explain the breaks $p_{\rm br,ext}$ (where $R_{\rm esc}=R_d$) and $p_{\rm br,2}$ (where $L_2=R_{\rm esc}+R_d$), and the slope steps $\delta/2$ and $3\delta/2$.

**D12. Ohira's wall break $p_{\rm br,1}$.**
- The escape boundary is $\ell=\min(\kappa R,\,L_1-R)$ (O11 Eq. 25). Once the shell reaches $L_1/(1+\kappa)$, everything below the current $p_{\max}$ leaves at once.
- Use $p_{\max}=p_{\rm knee}(R/R_{\rm Sedov})^{-\alpha}$.
- *Check:* $p_{\rm br,1}=p_{\rm knee}[L_1/((1+\kappa)R_{\rm Sedov})]^{-\alpha}$. Insert $L_1=11.5$ pc and $18.5$ pc and reproduce the Table 1 values of 62.9 GeV/c (IC 443) and 2.96 GeV/c (W28).
- *Physical point:* because of the power 6.5, a factor of 1.6 in cavity size gives a factor of 20 in break energy. Here the break measures the size of the wind bubble, not $D_{\rm ISM}$.
- The escaped spectrum is $p^{-s}$ below $p_{\rm br,1}$ (everything released together) and $p^{-(s+\beta/\alpha)}$ above it. Sketch the convex shape.

**D13. Pion-decay kinematics.**
- In the pion rest frame each photon has $m_\pi c^2/2\approx67.5$ MeV. Boost an isotropic decay: the photon spectrum is flat between $E_\pm$ with $E_+E_-=(m_\pi c^2/2)^2$.
- *Check:* the spectrum is symmetric in $\ln E$ about 67.5 MeV. This is the "pion bump", seen as a steep rise below about 200 MeV in $E^2dN/dE$.
- Rule of thumb: $E_\gamma\approx0.1E_p$, so a γ-ray break at 1–10 GeV corresponds to protons at 10–100 GeV.

**D14. Can CRs enter a cloud?** (G09 §4).
- *pp loss time:* $\tau_{pp}=1/(nc\kappa\sigma_{pp})$ with $\kappa\approx0.45$ and $\sigma_{pp}\approx35$ mb. *Check:* $\approx6\times10^5\,(n/100\,{\rm cm^{-3}})^{-1}$ yr.
- *Diffusion time across a cloud:* $\tau_{\rm diff}=R_{\rm cl}^2/6D$. Compare the two for a 20 pc, $10^5\,M_\odot$ cloud.
- *Physical point:* protons above the pion threshold enter freely unless the cloud is extreme (Sgr B2). So the cloud is a passive target that traces the CR density.

**D15. Celli et al. 2019 (MNRAS; `podcast_sources/1_particle_escape_diffusion/07_Celli2019_particle_escape_SNR_gamma.pdf`): main points to derive** (added 2026-12-04, to do at the end of Day 2).
- It builds on G09's $p_{\max}\propto t^{-\delta}$ (Celli Eq. 8, peak at $t_{\rm Sed}$, $\delta$ free) and $t_{\rm esc}(p)=t_{\rm Sed}(p/p_M)^{-1/\delta}$ (Eq. 9), but looks at the **SNR itself**, not a distant cloud: confined particles (advected, adiabatic losses) vs non-confined ones (escaped but still near or inside the remnant), with a shell-like source as in O11 (App. B).
- Derive: the confined spectrum, the escape time and radius, the break $p_{\rm br}=p_{\max,0}(T_{\rm SNR})$ (Table 2) and how the slope above it depends on $\delta$ and on $D$; the condition $\delta>\delta^*=3/10$; App. A ($\delta$ from turbulence, done in D4b).
- *Why it matters:* it is the framework closest to applying escape models to an SNR population study.

---

## Day 3: Slides

Plan for about 20 slides and 40 minutes. Use at most one equation per slide, and say what each symbol means physically.

| Talk part | Derivations it uses | Figures to make or reuse |
|---|---|---|
| 1. SNR evolution | D1 | cartoon: $R(t)$ on log–log axes with the four slopes; cartoon: wind cavity and cloud wall |
| 2. Particles at the shock | D2–D4 | cartoon: particle crossing the shock back and forth; cartoon: $E_{\max}(t)$ rising, then falling, with particles leaking from the top |
| 3. Why it matters | D5–D6 | CR spectrum at Earth with the knee (a standard figure) |
| 4. Observations | D13 | Fermi pion bump of W44 and IC 443 (Ackermann+2013); a broken power law of an interacting SNR; the W28 TeV and cloud map |
| 5. Models | D7–D12, D14 | cartoon: diffusion spheres at three energies; G09 Fig. 1 and Fig. 4; O11 Fig. 1 or Fig. 4; a side-by-side table |
| 6. Open questions | D4 caveats; radiative-phase fact (Day 1) | — |

Slides to draw yourself, because the intuition lives in them: $R(t)$, the particle crossing the shock, $E_{\max}(t)$ with leakage, and the diffusion spheres.

## Day 4: Rehearsal

- Give the talk aloud twice, with a timer.
- Try Part 2 on one student. If they follow D2 and D4, the rest of the talk will work.
- Prepare answers to the questions you are likely to get:

| Question | Short answer | Based on |
|---|---|---|
| Why does $E_{\max}$ fall so steeply? | It is a parametrisation tuned to Galactic CRs, not derived from physics | D4 |
| Why use the Galactic $D$ near the source? | Probably wrong: escaping CRs can excite turbulence and slow diffusion (TeV halos) | — |
| Are interacting SNRs really in the Sedov phase? | Often not: they are radiative earlier in dense gas | Day 1 facts |
| Can the GeV break be explained without escape? | Yes: crushed clouds and re-acceleration (Uchiyama+2010); ion–neutral damping with a slope step of exactly 1 (Malkov+2011) | — |
| How would you distinguish the models? | Slope step at the break, clouds at known distances, spatially resolved spectra, time evolution | D10–D12 |
| Why is G09's spectrum concave and O11's convex? | Point source and distant cloud (moving low-energy cutoff on top of the CR sea) vs a cloud wall that triggers mass release | D10, D12 |

---

## Checklist

- [x] D1–D4 done (Day 1), plus D4b. *Still open:* D1 numbers; D2 pieces 2.2–2.4 (angle average, $P_{\rm esc}$, $p^{-2}$ spectrum)
- [ ] D5–D15 done (Day 2)
- [x] Recomputed G09's $\delta$ from its anchor points (D4): 2.79 vs quoted 2.48; present as a footnote
- [ ] Reproduced O11 Table 1 $p_{\rm br,1}$ values (D12)
- [ ] Slides drafted (Day 3)
- [ ] Two timed rehearsals (Day 4)
