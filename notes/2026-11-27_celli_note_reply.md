# Reply to the supervisor on the Celli et al. (2019) note: the three points explained

*Written 2026-11-27. Background: the supervisor shared a note in which another Claude
agent compares his "second power-law slope" idea with Celli et al. 2019. This
file explains the three points I suggested raising with him. The theory
background comes first, so the points can be read on their own.*

*Status: the Celli definitions (Eqs. 8 and 24) were checked against the
journal text. The physics estimates are back-of-envelope and need checking
against data. References marked "(from memory)" are not yet verified.*

---

## 0. Background in five steps

1. **Diffusion.** Cosmic rays (CRs) scatter on magnetic turbulence and
   random-walk. After a time $t$ they have spread over $r_d \approx \sqrt{4Dt}$.
2. **Energy dependence.** $D(E) = D_0 (E/E_0)^{\delta}$. Here $D_0$ is the
   normalisation: about $10^{28}$ cm²/s for the Galactic average at a few GeV,
   and about $10^{24}$–$10^{26}$ near SNR shocks in the supervisor's draft. $\delta$ is
   the energy index and reflects the type of turbulence: 1/3 for Kolmogorov,
   1/2 for Kraichnan, 1 for Bohm.
3. **The break.** Diffusive shock acceleration produces $N(E)\propto E^{-s}$
   with $s\approx 2$. Particles take part only while they stay close to the
   shock. Above some energy $E_{\rm br}$ they escape. The supervisor's draft obtains
   $D(E_{\rm br})$ from the condition that the acceleration time equals the
   time over which the shock decelerates:
   $$D(E_{\rm br}) \lesssim \frac{m^2 R^2}{8(1-m)\,t}, \qquad R\propto t^m.$$
4. **The slope above the break (the supervisor's idea).** Suppose escaped particles of
   energy $E$ have spread over a sphere much larger than the remnant,
   $r_d \gg R$. Their density in the remnant's gas is then diluted as
   $r_d^{-3}$. Because $r_d \propto E^{\delta/2}$, the density scales as
   $E^{-s}/E^{3\delta/2}$, so the spectrum steepens by
   $$\Delta q = \tfrac{3}{2}\delta.$$
   The break position gives $D$ at one energy and the slope change gives
   $\delta$; together they give the full $D(E)$. This is the classic result
   for a burst of CRs diffusing from a source (Aharonian & Atoyan 1996, from
   memory). If escape is continuous rather than a burst, the steepening is
   $\delta$ instead (from memory). The Galactic analogue: sources inject
   $E^{-2.2}$, escape from the Galaxy goes as $E^{-\delta}$, and we observe
   $E^{-2.7}$ at Earth, so $\delta\approx0.5$.
5. **Does the break need dilution? It depends on the injection assumption
   (corrected 2026-11-27).** The earlier text here said "the break does not
   need dilution", because the escape history alone steepens the spectrum.
   That holds only if a fixed fraction of the swept-up *mass* is injected. With
   the standard assumption, a fixed fraction of the *ram pressure*, the Sedov
   shock processes equal energy per log time. The escape history then adds
   almost nothing, and **a visible break needs the escaped particles to leave
   the gas**. See the toy model in
   [2026-11-27_escape_dilution_explainer.md](2026-11-27_escape_dilution_explainer.md) §3.

See [figure: spectrum regimes](spectrum_regimes_sketch.png) for a schematic.

---

## Point 1: the two meanings of δ in the Celli comparison

**Facts, checked in the journal text** (Celli, Morlino, Gabici & Aharonian
2019, MNRAS 490, 4317; arXiv:1906.09454):

- Eq. 8: $p_{\max}(t) = p_M (t/t_{\rm Sed})^{-\delta}$ for $t > t_{\rm Sed}$.
  **Celli's δ is how fast the maximum momentum falls with time.**
- Eq. 24: $D_{\rm out} = \chi\, 10^{28} (p/10\,{\rm GeV})^{1/3}$ cm²/s.
  **The energy index of D is fixed at 1/3.** χ scales the normalisation.
- The abstract says the steepening above the break is set by **both** the
  diffusion outside the SNR **and** the time dependence of the maximum energy.

**What the note gets right.** It defines Celli's δ correctly once ("how fast
p_max decays"). It also gets the role of χ right: small χ leaves escaped
particles inside and produces a second power law; large χ turns the break into
a sharp cutoff. Its caveats about the Sedov–Taylor restriction and the gradual
transition are fine too.

**What is wrong.** In its "key differences" section the note says Celli "bury
the energy dependence of D inside δ" and "never connect their fitted δ to D's
energy dependence". That assumes Celli's δ ought to be the energy index of D.
It is a different quantity, and Celli state D's energy index explicitly.

**The physics point that matters more than the notation.** Celli's slope above
the break contains the escape history ($p_{\max}(t)$). The supervisor's $3\delta/2$
contains only diffusion. His formula is "cleaner" because it leaves out the
escape history, not because Celli are opaque. Which effect dominates depends
on point 2.

**Notation.** the supervisor's draft (introduction) uses δ for the energy index of D,
so any comparison with Celli in the paper needs a different symbol for one of
them, e.g. $\beta$ for the decay index of $p_{\max}$.

---

## Point 2: does 3δ/2 apply just above the break?

**The question.** The dilution argument needs $r_d \gg R$. Is that true for
particles just above the break?

**Estimate using the draft's own formula.** Put $D(E_{\rm br})$ from step 3
into $r_d^2 = 4Dt$:
$$\left(\frac{r_d}{R}\right)^2 = \frac{m^2}{2(1-m)}
\quad\Rightarrow\quad r_d \approx 0.20\,R\ (m=0.25),\ \ 0.5\,R\ (m=0.5).$$
**The age cancels.** Particles at the break have **not** left the remnant. In
addition, particles just above the break escaped only recently, so they have
spread even less.

The answer depends on what D is *after* escape.

### Scenario A: D after escape equals D at the shock

Dilution starts only at energies where D is $(R/r_d)^2$ times larger, i.e. at
$E_{\rm dil}/E_{\rm br} = [2(1-m)/m^2]^{1/\delta}$:

| Phase | m | δ = 0.3 | δ = 0.5 | δ = 0.7 |
|---|---|---|---|---|
| young | 0.7 | ~2 | ~1 | ~1 |
| ejecta / early Sedov | 0.5 | ~100 | ~16 | ~7 |
| Sedov | 0.4 | ~800 | ~56 | ~18 |
| old (snowplough) | 0.25 | ~40 000 | ~600 | ~90 |

The ratio does not depend on age, only on the phase. **Older remnants
are worse**: the clean tail moves 2–4 orders of magnitude above the break.

### Scenario B: D is suppressed only near the shock and larger outside

This is plausible: the draft itself says the confining turbulence is
self-generated near the shock. Particles of energy $E$ reach $r_d = R$ after
$$t_{\rm dil}(E) \approx \frac{R^2}{4D_{\rm out}(E)}:$$

| $D_{\rm out}$ (cm²/s) | R = 5 pc | R = 10 pc | R = 20 pc |
|---|---|---|---|
| $10^{26}$ | 19 kyr | 75 kyr | 300 kyr |
| $10^{27}$ | 1.9 kyr | 7.5 kyr | 30 kyr |
| $10^{28}$ (Galactic) | 0.2 kyr | 0.8 kyr | 3 kyr |

At fixed energy $r_d/R\propto t^{1/2-m}$, which grows with age. **Here, older
remnants are better.** This is Celli's χ: small χ corresponds to scenario A,
χ ≈ 1 to scenario B.

**Why it matters.** It decides which part of the spectrum gives δ. If the
slope is fitted just above the break, from Fermi data alone, it may measure
the escape history rather than δ. That would bias $D(E)$.

**What to ask the supervisor:**
> Is $3\delta/2$ meant as the asymptotic slope, valid only where
> $r_d(E)\gg R$? With $D(E_{\rm br})$ from the draft formula,
> $r_d\approx0.2$–$0.5R$ at the break. And is D after escape the same as at
> the shock (then age does not help) or larger outside (then
> $t_{\rm dil}\approx R^2/4D_{\rm out}$ decides which remnants are diluted)?

---

## Point 3: the test with data

**Idea.** If point 2 is right, a spectrum over a wide energy range should show
three regions (see the figure):

1. **Confined**, below $E_{\rm br}$: slope $s$.
2. **Transition**, just above $E_{\rm br}$: steepening set by the escape
   history; escaped particles still inside the remnant.
3. **Diluted tail**, far above: slope $s + 3\delta/2$ (burst-like escape).
   Only this region gives δ.

**How.** Combine Fermi-LAT (GeV) with TeV spectra from LHAASO, H.E.S.S., MAGIC
or VERITAS. Fit the proton spectrum (naima `PionDecay`) with a break plus two
slopes above it, or with a model that has $D_{\rm out}$ as a free parameter.
Check that δ from the far slope is consistent with $D(E_{\rm br})$ and with
scenario A or B.

**First targets.** IC 443 and W51C, which have TeV data, with LHAASO points
reaching high energies (per the talk and the supervisor's table). W44 has no comparable
TeV spectrum (from memory), so it is not a first target.

**Before sending:** check whether the observed slope changes in IC 443 and
W51C match $3\delta/2$ for a reasonable δ. The values in the literature are
not verified here.

---

## Draft message to the supervisor

> I read the Celli note. Three thoughts:
>
> 1. In Celli et al. δ is the decay index of p_max(t) (their Eq. 8), and D ∝
>    p^{1/3} is fixed (Eq. 24). The comparison in the note mixes the two δ's.
>    Their slope above the break also includes the escape history, which
>    3δ/2 does not.
> 2. With D(E_br) from your formula, r_d = √(4Dt) ≈ 0.2–0.5 R at the break,
>    independent of age. So particles just above the break are still inside
>    the remnant. Is 3δ/2 meant only asymptotically, where r_d ≫ R? And do you
>    expect D after escape to be the same as at the shock, or larger outside?
>    With equal D, the clean tail sits 1–4 orders of magnitude above the
>    break, further for older SNRs. With a larger D_out, t_dil ≈ R²/4D_out
>    decides which remnants are in the diluted regime.
> 3. If useful, I could try fits with Fermi + TeV data for IC 443 and W51C to
>    separate the near-break slope from the far tail.

---

## References

- Celli, Morlino, Gabici & Aharonian 2019, MNRAS 490, 4317; arXiv:1906.09454
  (verified). Notes: [../literature/celli2019.md](../literature/celli2019.md).
  PDF: `../data/raw/celli2019/Celli2019_arXiv1906.09454v2.pdf`. The full text confirms Sec. 3 ("the spectral trend above the momentum break strongly depends on δ and on the energy dependence of the diffusion coefficient") and Sec. 6 ("E_max ∝ t^−δ with δ between 2 and 3").
- Aharonian & Atoyan 1996, A&A 309, 917: diffusion of CRs from a burst-like
  source (from memory).
- Gabici, Aharonian & Casanova 2009, MNRAS 396, 1629 (from memory).
- Ohira, Murase & Yamazaki 2011, MNRAS 410, 1577 (verified in rationale.md).
- Vink 2020, *Physics and Evolution of Supernova Remnants*, Springer, ch. 11–12
  (from memory).
