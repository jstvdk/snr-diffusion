# Talk notes: “Letting go: how supernova remnants accelerate cosmic rays and set them free”

*Seminar 2026-12-08 · deck https://claude.ai/artifact/DvkniKKXofbXmLPmP3wkrP (30 slides) · the slides have no speaker notes; this file is the only text.*

## How to use these notes

Each slide has four parts:

- **On screen**: what the audience sees, and what each [click] reveals.
- **Understand it**: the physics behind the slide, explained for you. It is longer than what you will say. Read it until you could explain the slide without looking.
- **Say**: the points to get across, in order. Use your own words. Lines in quotes are suggested phrasings only.
- **If asked**: likely questions, with short answers.

Times assume ~130 words per minute: ≈ 36 min of speaking, which leaves room for questions in a 45–50 min slot. If you are short of time, cut 24 (shell) and 28 (lab) first. Each slide ends with a **Bridge →** sentence: the link to the next slide. Saying these links is what makes the talk feel like one story.

**The thread of the whole talk** (slide 2 shows it as five questions; problems A, B and C are tagged on their slides): a shock can accelerate particles only while it can hold them. It slows down all the time, so it lets go of the highest energies first. What it lets go of fills the Galaxy. We see the released protons when they hit gas and make pion γ-rays. The *break* in that spectrum is a fingerprint of the release, but several different physical processes can make a break. Telling them apart is the open problem.

**References:** all literature items in these notes were checked online on 2026-12-08 (list at the end). Numbers marked “approximate” are order-of-magnitude values, not quotes from a paper.

---

## 1. Letting go (cover) · 0.3 min

**On screen:** title.

**Say:** the talk is the life story of a cosmic-ray proton, from the shock that makes it to the cloud that gives it away. Questions are welcome at any time.

**Bridge →** Start from what we know, and what a source has to do.

## 2. The life of a cosmic ray, as five questions · 0.8 min

**On screen:** five cards, one question each:
- Born: who makes Galactic CRs?
- Raised: how does a shock accelerate?
- Let go: when are they released? **A**: how fast?
- Found: how do we see them? **B**: protons are invisible
- Interpret: what does the break mean? **C**: which scenario?

The bottom line states the thread.

**Understand it:** this slide is the spine of the talk. Each chapter answers one question, and each answer raises the next one. Three problems come up along the way, each tagged on its slide:
- **A, how fast does the remnant let go?** It is assumed in every model, not derived (slide 12).
- **B, protons are invisible.** Solved by pion γ-rays from clouds (slides 15–18).
- **C, one break, many interpretations.** The same break energy can mean different things (slide 20). Chapter 5 is about interpreting it.

There is also one open point you care about: **where is the escape boundary?** (slide 10). The open-problems slide (29) collects A, C and the boundary.

**Say:** read the five questions aloud, briefly. Then the thread: “when and how a remnant lets go is written into a break in the γ-ray spectrum, if we can read it. Three problems will come up on the way; I'll tag them A, B and C.”

**Bridge →** Chapter 1: who could possibly make these particles?

## 3. The cosmic-ray spectrum, and who can pay for it · 1.2 min

**On screen:** CR spectrum × E^2.7 (protons: AMS-02, DAMPE, LHAASO; all-particle: air-shower arrays) and the energy budget.

**Understand it:**
- *Why multiply by E^2.7?* The flux falls by about 30 orders of magnitude, so raw it is a featureless line. Multiplying by E^2.7 flattens it, so that changes of slope become visible. Flat means index 2.7. Falling to the right means steeper than 2.7.
- *Knee:* the steepening at ~3 PeV in the all-particle spectrum. LHAASO recently measured the proton knee directly, at a few PeV.
- *Why protons lie below the all-particle curve:* at the same total energy per particle, “all particles” = p + He + C/N/O + … + Fe, summed. The sum must be above any single component.
- *Below the knee the sources are Galactic.* A 1 PeV proton in a few μG has a gyroradius of ~0.3 pc, far smaller than the Galaxy, so it is confined. Above the ankle the gyroradius is comparable to the Galaxy, so those particles are extragalactic.
- *Budget:* the CR energy density near Earth is ~1 eV/cm³. CRs stay in the Galaxy for ~10⁷ yr (from B/C, slide 13). The power needed to keep the density steady is L_CR ~ 10⁴¹ erg/s. Supernovae give 10⁵¹ erg × ~3 per century ≈ 10⁴² erg/s. So ~10% of the kinetic energy of each explosion must end up in CRs. No other known Galactic source class supplies that much power so easily. This argument dates back to Baade & Zwicky and Ginzburg.

**Say:** these are only cosmic rays. Explain the E^2.7 trick in one sentence. Then: one power law up to the knee. Protons lie lower because the all-particle curve is a sum. Below the knee the sources are Galactic. The budget closes with ~10% of each supernova. So remnants are the prime suspects, but they must also reach the knee.

**If asked:**
- *Is the proton spectrum really one power law?* No. Seen up close it hardens at a few hundred GV and softens again at ~10–20 TeV (AMS-02, DAMPE). These features are part of today's CR physics, but not of this talk.
- *Other sources?* Young massive star clusters, pulsar wind nebulae, the Galactic centre. LHAASO sees many sources above 100 TeV, but few are clearly SNRs. Whether SNRs really reach the knee is open.

**Bridge →** So what is this object that has to do the job? Let’s watch one grow.

## 4. A supernova remnant in motion (animation) · 1.0 min

**On screen:** a 2D remnant over 40,000 yr, styled after Vink Fig. 5.1. Forward shock in blue.

**Understand it:** the ejecta move at ~10⁴ km/s, faster than sound in the interstellar gas, so a shock forms ahead of them: the **forward shock**. It compresses the gas by a factor 4 (strong shock, γ = 5/3: r = (γ+1)/(γ−1) = 4) and heats it. The ejecta are decelerated by the gas they push, which drives a **reverse shock** back into the ejecta. Between the two shocks lies the **contact discontinuity**, the boundary between swept-up gas and ejecta. It is Rayleigh–Taylor unstable, hence the jagged look. The reverse shock first moves outward with the ejecta, slower than they do, then turns inward and reaches the centre after a few thousand years. The exact time depends on the ejecta density profile (Truelove & McKee 1999, ApJS 120, 299 give the formulas); the 5000 yr in the animation is illustrative. The view zooms out because the radius grows from 0.3 pc to ~30 pc.

**Say:** walk through the legend, colour by colour. Then the speed in the corner: ~10⁴ km/s → a few hundred km/s. Close with: “the blue ring, the forward shock, is where cosmic rays are made, and it is always slowing down”.

**If asked:**
- *Is this a simulation?* Only the forward-shock radius comes from real formulas (see appendix). The rest is drawn to scale but is schematic.
- *Does the reverse shock accelerate CRs?* It can, in principle, but the field in the ejecta is weak. The usual picture puts CR acceleration at the forward shock.

**Bridge →** Let me put numbers on what you just saw.

## 5. An SNR grows up in three phases · 1.3 min · 3 clicks

**On screen:** R(t) on log–log axes, one phase highlighted per click.

**Understand it:**
- **Free expansion:** R ≈ v_ej t, with v_ej = √(2E/M). It lasts until the swept-up mass equals the ejecta mass: (4π/3)ρR³ = M_ej. For E = 10⁵¹ erg, M = 1.4 M☉ and n = 1 cm⁻³ this gives R ≈ 2 pc and t_ST ≈ 250 yr. It scales as t_ST ∝ M^{5/6} E^{−1/2} n^{−1/3}, so a core-collapse event with 10 M☉ of ejecta stays longer in this phase: ~1–2 kyr.
- **Sedov–Taylor:** the ejecta mass no longer matters and radiative losses are still negligible, so only E, ρ and t enter. The only length you can build from them is (Et²/ρ)^{1/5}, so R = 1.15 (Et²/ρ)^{1/5}. Then u = dR/dt = (2/5)R/t ∝ t^{−3/5}.
- **Radiative (snowplough):** once the gas behind the shock cools faster than the remnant evolves, the shell radiates its thermal energy and coasts with momentum conserved. R ∝ t^{2/7} (pressure-driven) or t^{1/4} (pure momentum). For n = 1 this starts at ~3×10⁴ yr. In dense gas it starts much earlier: the standard transition time is t_tr ≈ 2.9×10⁴ E₅₁^{4/17} n^{−9/17} yr (cf. Blondin et al. 1998, ApJ 500, 342), so n = 100 gives ~2×10³ yr.
- *Why it matters:* every acceleration and escape argument later depends on u(t). Escape models assume Sedov throughout, but remnants next to clouds are often already radiative (slide 29).

**Say:** [click] free expansion, and when it ends. [click] Sedov: the dimensional argument in one sentence, then “the shock always slows down”. [click] radiative: earlier in dense gas. The one thing to remember: the shock always slows down, and all the letting go follows from that.

**If asked:**
- *Where does the 1.15 come from?* From the self-similar solution (it depends weakly on γ). Dimensional analysis alone gives the 1/5 powers.

**Bridge →** Now zoom into the shock, where the acceleration happens.

## 6. Diffusive shock acceleration (zoom, then animation) · 1.5 min

**On screen:** zoom from the remnant to the shock front (parsec → AU), then a random walk across a flat shock. Right side: gain, loss, power law, and the box on “no exit upstream”.

**Understand it:**
- **Why the zoom:** the region where acceleration happens (the precursor, ~100 AU for TeV) is 10⁻⁴ of the remnant radius. Locally, the shock is a flat wall.
- **Gain:** magnetic turbulence on both sides moves with the plasma. Upstream plasma flows in at u₁, downstream recedes at u₂ = u₁/4. Seen from either side, the plasma on the other side approaches at Δu = u₁ − u₂. A particle that crosses scatters off approaching “mirrors”, so every crossing gains energy. Averaged over angles: ⟨ΔE/E⟩ = (4/3)Δu/c per round trip (~1% for 3000 km/s).
- **Loss:** downstream, the flow carries particles away at u₂. The particle flux crossing the shock is nc/4, and the flux advected away is nu₂. So the chance of never returning per cycle is P_esc = 4u₂/c.
- **Power law:** after k cycles, E = E₀(1+g)^k and the number surviving is N₀(1−P)^k. Eliminating k gives N(>E) ∝ E^{−P/g} = E^{−3u₂/Δu} = E^{−3/(r−1)}. In differential form, N(E) ∝ E^{−(r+2)/(r−1)} = E^{−2} for r = 4. The slope depends only on the compression, which is why DSA is “universal”.
- **Why the animated particle never escapes upstream (your question):** for an infinite flat shock, a particle ahead of the shock random-walks, but the shock moves towards it at u₁. The probability that the shock eventually catches it is **exactly 1**. The upstream profile is f ∝ exp(−x u₁/D): particles reach ~D/u₁ ahead and no further on average. So in pure DSA the only loss is downstream. The animation's left edge acts like this, because the shock always catches up.
  - **Escape upstream needs something to break this picture:** a **finite cage**. Either the scattering waves exist only up to some distance (the CRs make them themselves, slide 8), or the precursor D/u becomes comparable to the size of the remnant, where the flat-shock picture fails. That is the “escape boundary” of slides 8–10.
  - **This is not only an early-phase statement.** It is true at all times *for particles whose precursor is much narrower than the cage*. As the shock slows, the highest energies stop satisfying this, and they leave upstream.
  - **“Swept away downstream” does not mean gone.** Those particles are inside the remnant. They lose energy adiabatically as it expands and are released much later, when the remnant dissolves, at lower energy. Most escape models ignore or simplify this population.

**Say:** zoom: this is the forward shock, flat at this scale. Mirror picture → gain ~1% per round trip. Swept downstream with probability 4u₂/c → loss. Gain vs loss = compound interest with a chance of bankruptcy → p⁻². Then: “Notice the particle never leaves to the left. For a flat infinite shock it can't: the shock always catches up. To escape upstream we need the cage to be finite. That is where the story goes next.”

**If asked:**
- *Is the walk in the animation random?* Yes. Each step takes a fresh random direction, so every run is new. The gain is exaggerated (7% per crossing) so you can see it.
- *Are real spectra p⁻²?* Young SNRs in γ-rays often show ~2.2–2.4. Proposed reasons include drift of the scattering waves, oblique fields and nonlinear feedback (e.g. hybrid kinetic simulations by Caprioli, Haggerty & Blasi 2020, ApJ, arXiv:2009.00007, which find spectra steeper than p⁻⁴ in f(p) because of a downstream “postcursor”). This is related to the slide 13 gap.

**Bridge →** Everything in DSA rests on scattering. How strongly are the particles scattered?

## 7. Held tightly at the shock, free in the Galaxy (animation) · 1.0 min

**On screen:** D ≈ λc/3 and ℓ_diff ≈ √(4Dt), the Bohm formula, and two boxes of particles. Both start at the centre and move at the same speed; left: short mean free path, right: long.

**Understand it:**
- **The diffusion coefficient is set by the mean free path:** CRs all move at ≈ c. What differs is how often they are deflected. Between scatterings a particle flies a distance λ, so D = λc/3 (3D, isotropic).
- **A random walk spreads as √t:** after N random steps of length λ the distance is ~λ√N, not λN. A cloud of particles released together has width ℓ_diff = √(4Dt).
- **Bohm limit:** the strongest scattering possible is once per gyration, λ ≈ r_g. For a 1 TeV proton in 100 μG: r_g ≈ 3×10¹³ cm ≈ 2 AU, so D_Bohm = r_g c/3 ≈ 3×10²³ cm²/s. Bohm needs turbulence δB ~ B at the gyroradius scale. The interstellar medium does not have that, so the CRs must make it themselves (slide 8).
- **Galaxy:** from B/C, D ≈ 3×10²⁸ cm²/s at ~1–10 GeV, growing as E^{0.3–0.6}. Compare at the same energy: the ratio is 10⁵–10⁶. In the same time, a particle in the Galaxy gets √(10⁵) ≈ 300 times further.
- **In the animation:** the right box has λ 12× longer (so D is 12× larger and the spread ~3.5× wider). The real factor would not fit on the screen.
- The precursor formula has moved to slide 8, where it is used.

**Say:** all CRs move at the speed of light; what differs is how often they are turned around. Left: Bohm, near the shock, particles stay put. Right: the Galaxy, they leave the box. The spread grows as √(Dt), and D differs by 10⁵. “Held tightly at the shock, free in the Galaxy: escape models connect these two worlds.”

**If asked:**
- *Why does Bohm diffusion grow with energy?* Because r_g ∝ E/B: higher-energy particles gyrate in wider circles, so even the strongest scattering leaves them with a longer step.

**Bridge →** But Bohm scattering needs strong turbulence, and the ISM does not have it. Where does it come from?

## 8. Particles build their own cage (animation) · 1.5 min

**On screen:** shock (blue), escape boundary (dashed), three energies with precursors of different widths, waves that fade where particles have left, and a counter of how many of each energy are still held. Cards: self-generated waves; ℓ = D/u ∝ E/(Bu) with the 70 AU example; escape is gradual.

**Understand it:**
- **Self-generated turbulence:** CRs that diffuse ahead of the shock form a current streaming away from it. A stream of charged particles faster than the Alfvén speed is unstable: it excites Alfvén waves at wavelength ≈ r_g (resonant streaming instability), which scatter the CRs back. Bell's non-resonant instability amplifies the field itself, by up to ~10–100 in young remnants. So the cage is made by the prisoners, and it exists only where they are: within ~D/u of the shock.
- **Precursor:** ahead of the shock, diffusion (outward) and advection (inward) balance at ℓ = D(E)/u. In steady state f(x) ∝ exp(−x u/D). For 1 TeV, 100 μG, 3000 km/s: ~70 AU. ℓ ∝ E/(Bu), so it grows with E, and it grows over time for every energy as u and B fall.
- **The escape boundary:** beyond some distance (often written κR, κ ~ 0.04–0.1) there are too few CRs to drive waves, and nothing sends a particle back. Models put a “free escape boundary” there: whatever reaches it is gone.
- **Is escape abrupt or gradual? (your question).** Gradual, and the new animation shows that. With a free escape boundary at distance ℓ_esc, the steady-state solution is f(x) ∝ e^{−xu/D} − e^{−ℓ_esc u/D}. The escaping flux, as a fraction of what the shock processes, is ~1/(e^{u ℓ_esc/D} − 1) [follows from the test-particle steady state with a free escape boundary; free-escape-boundary treatment: Caprioli, Amato & Blasi 2010, arXiv:0912.2714 and arXiv:0912.2964].
  - For D/u ≪ ℓ_esc it is exponentially small but **never zero**: a few particles always leak.
  - It turns on steeply as D/u approaches ℓ_esc, and becomes order unity.
  - So escape at a given energy is spread over a range of times. It peaks when D(E)/u ≈ ℓ_esc, which is what “E_max(t)” summarises.
  - The models then idealise this as “released at t_esc(E)”, which is fine as long as the turn-on is steep compared with how fast E_max changes.
  - The old animation released whole energy classes at once at a threshold. That was wrong, and it is fixed.
- **Highest energies leave first:** the 100 TeV precursor is widest, so its tail reaches the boundary first.

**Say:** the ISM field is too weak for Bohm, so CRs make their own waves, and the waves exist only where the CRs are. Each energy fills a layer D/u ∝ E. As the shock slows, the layers widen. The few particles that wander furthest cross the boundary and are gone. This happens gradually, highest energies first, then lower ones. “The cage is strongest for the low energies and weakest for the top.” Next: make it quantitative.

**If asked:**
- *Why does the boundary exist at all?* Far ahead there are too few CRs to drive waves, and the ISM turbulence is weak, so D jumps to near-Galactic values. Where exactly that happens is not derived: κ is a free parameter (slide 10 and slide 29).
- *Does escape also happen downstream?* Not in this sense. Downstream particles are trapped in the remnant (slide 6).

**Bridge →** So two things limit how high a particle can go: time and room. First, time.

## 9. Not enough time: the age limit (animation) · 0.9 min

**On screen:** a particle bouncing across the shock, a clock running to 300 yr, a log energy bar. Equations t_acc ≈ 20D/u² and E_age = (3/20)eBu²t/c. Below them: E_age ∝ u²t grows as t, then falls as t^{−1/5}.

**Understand it:**
- **Acceleration time:** one round trip takes (4/c)(D₁/u₁ + D₂/u₂). The energy gain per trip is (4/3)Δu/c. Dividing gives t_acc = 3/(u₁−u₂) · (D₁/u₁ + D₂/u₂) ≈ 20 D/u² for r = 4 and equal D on both sides. With Bohm D ∝ E, each doubling of energy takes twice as long. So energy grows only *linearly* in time.
- **E_age:** set t_acc(E) = t. With D = Ec/(3eB): E_age = (3/20) eBu²t/c. For 100 μG, 5000 km/s, 300 yr: ≈ 0.35 PeV.
- **It peaks when Sedov begins (your question):** in free expansion u is constant, so E_age ∝ t grows. In Sedov u ∝ t^{−3/5}, so u²t ∝ t^{−1/5} falls. If B also falls with the shock (B ∝ u), it falls faster, ∝ t^{−4/5}. So the largest energy is reached around t_ST. This is the “peak” of slide 11.
- **Why 300 yr (your question):** because that is ~t_ST for the reference remnant (1.4 M☉, n = 1: ~250 yr). It is the best case: the age limit is at its maximum there. For a 10 M☉ core-collapse event t_ST is ~1–2 kyr, but u is lower then.
- **Is 0.35 PeV realistic?** Only with ~100 μG amplified fields, which X-ray rims of young SNRs suggest. Reaching the knee needs even stronger fields very early (within decades). Observationally no SNR has been shown to be a PeVatron; e.g. MAGIC finds an exponential cutoff at ~3.5 TeV in Cas A (MAGIC Collaboration 2017, MNRAS 472, 2956, arXiv:1707.01583), so it is not a PeVatron at its present age, if the emission is hadronic.
- **The animation:** the bar is logarithmic, so a linear rise in E looks fast at first and then crawls. The particle's round trips get longer as E grows.

**Say:** the first limit is time. Each doubling of energy takes twice as long, so energy grows linearly. Equating to the age gives E_age. It is largest just as Sedov begins, because before that u is constant and after that u falls: hence 300 yr, our best case. Even then ~0.35 PeV, and only with an amplified field.

**Bridge →** Time is one limit; room is the other.

## 10. Not enough room: the escape limit (animation) · 0.8 min

**On screen:** a precursor that widens with energy until it touches the boundary κR; D(E)/u > κR → escape; E_esc = 3eBκRu/c; E_max = min(E_age, E_esc); and “Open: the boundary moves too”.

**Understand it:**
- **E_esc:** set ℓ = D(E)/u equal to κR. With D = Ec/(3eB): E_esc = 3eBκRu/c.
- **Time dependence:** in Sedov, R u ∝ t^{2/5} · t^{−3/5} = t^{−1/5}. So with constant B, E_esc ∝ t^{−1/5} (ν = 0.2). With B falling as u, it falls faster (slide 12).
- **Why the precursor widens:** D ∝ E/B, so it is wider at high E and wider when B falls. Advection is weaker when u falls. The boundary also moves out (∝ R), but more slowly than the precursors grow.
- **E_max = min(E_age, E_esc), and which one wins is only a factor ~2 question.** The ratio is E_age/E_esc = ut/(20κR). Since ut/R is fixed in each phase, the ratio is constant: free expansion (ut = R) 1/(20κ) ≈ 1.25 for κ = 0.04, so escape is slightly lower; Sedov (ut = 0.4R) 0.02/κ ≈ 0.5, so age is lower; radiative (ut = 0.29R) ≈ 0.36. With the other common choice t_acc ≈ 8D/u² (downstream D = upstream D/4), the Sedov ratio is 0.05/κ ≈ 1.25 and escape wins. So which limit is lower depends on O(1) coefficients and on κ. Both fall in the same way in Sedov (∝ BRu ∝ Bu²t), so the *shape* of E_max(t), the ν of slide 12 and problem A do not depend on which one wins. The lab (slide 28) shows the age limit lower in Sedov with κ = 0.04.
- **Open question (yours):** κ is put in by hand. Nobody has derived where the cage ends, or how it moves as the shock slows and the CR current changes.

**Say:** the second limit is room. Ahead of the shock the precursor widens with energy. Once it reaches the edge of the cage, nothing sends particles back. E_esc follows. The maximum energy is the lower of the two, and both fall as the shock slows. Then the open point, flagged as your interest: “Where is that boundary really? Every model puts it in by hand.”

**Bridge →** Now put both limits on one time axis, over the whole life of the remnant.

## 11. Maximum energy over the remnant's life · 1.0 min

**On screen:** E_max(t): rise, peak at t_ST, fall. t_esc(E) = t_ST (E/E_knee)^{−1/ν}. Box: “both ends assumed”. Source line: who uses this normalisation.

**Understand it:**
- The curve is min(E_age, E_esc): it rises in free expansion and falls in Sedov.
- **Read sideways:** for each energy, find the time when the falling curve crosses it. That is when particles of that energy are released: t_esc(E) = t_ST (E/E_knee)^{−1/ν}. This one function is the input of every escape model (Gabici 2009, Ohira 2010/11, Celli 2019).
- **Normalisation, your question (“why PeV at Sedov; is it standard; why release ends at the end of Sedov?”):**
  - *Upper anchor: E_max = E_knee (a few PeV) at t_ST.* This is the widely used parametrisation in escape models: Gabici, Aharonian & Casanova 2009 §2; Ohira, Murase & Yamazaki 2010, 2011 (p_max = p_knee at R_Sedov); Celli et al. 2019, Eqs. 8–9 (p_max = p_M (t/t_Sed)^{−δ}). It is **an assumption**, the “PeVatron hypothesis”. If SNRs make the Galactic CRs up to the knee, the knee must be reached when E_max peaks, i.e. at t_ST. It is not derived from shock physics, and observations so far do not confirm it. Celli & Morlino 2026 (IC 443, W51C) find p_M below 1 PeV, i.e. no past PeVatron activity for those two remnants.
  - *Lower anchor: E_max reaches ~1 GeV at the end of Sedov (t ~ 10⁴–10⁵ yr).* This fixes ν (slide 12) and is also **an assumption**, made so that remnants release the whole Galactic spectrum down to GeV. The physical motivation: when the shock turns radiative it is slow (≲ 200 km/s) and the gas ahead is partly neutral, so ion–neutral damping destroys the waves (slide 26), and the cage collapses. Celli 2019 likewise stops acceleration before the snowplough phase.
  - *Why not later?* Nothing forbids it. Radiative remnants still exist and can still re-accelerate or compress CRs (the “crushed cloud” model: Uchiyama et al. 2010, ApJL 723, L122, applied to W44 among others). The particles trapped downstream are released only when the remnant dissolves, ~10⁵–10⁶ yr, after adiabatic losses. The end-of-Sedov anchor is a convenient closure, not a result.
- The open question is the slope ν: slide 12.

**Say:** combine the two limits: a rise, a peak at the start of Sedov, a fall. Read it sideways: each energy has its release time. Then be honest about the normalisation: “Both ends are assumptions: the knee at the Sedov time, because if SNRs make the knee it must be then; and ~GeV at the end of Sedov, so that the remnant has released everything before it becomes too slow and the gas too neutral to hold anything.”

**If asked:**
- *Is the knee anchor standard?* Yes, in this family of models. Cite Gabici+ 2009, Ohira+ 2010/2011, Celli+ 2019.
- *What if SNRs never reach the knee?* Then the curve starts lower, and the released spectrum stops below the knee. The PeV CRs would need other sources (e.g. star clusters).

**Bridge →** How fast does this curve fall? That is our first problem.

## 12. How fast does the maximum energy fall? · 1.2 min

**On screen:** E_max(t) in Sedov for four field assumptions (ν = 0.2 … 2) vs the models' ν ≈ 2.5–2.8.

**Understand it:**
- E_max ∝ E_esc ∝ B R u. In Sedov R u ∝ t^{−1/5}.
  - Constant B → ν = 0.2.
  - B² ∝ ρu² (a fixed fraction of the ram pressure) → B ∝ u ∝ t^{−3/5} → ν = 0.8.
  - Bell-amplified fields with Bohm D → ν ≈ 1.1; with quasilinear D → ν ≈ 2 (Celli 2019, App. A).
- The models need ν ≈ 2.5–2.8 to go from PeV at ~250 yr to GeV at ~10⁴–10⁵ yr: ln(10⁶)/ln(t_end/t_ST) ≈ 14/5 ≈ 2.8.
- So the steep fall is **required**, not derived. Something must destroy the cage faster than the slowing shock alone: damping (slide 26), the shock entering a cavity wall (Ohira), or reduced injection.

**Say:** the shock slowing alone gives 0.2. Amplified fields that fall with the shock give up to ~2. The models need ~2.6. That number is chosen, not computed.

**Bridge →** Problem A stays open; we come back to it. But first: why should anyone care when particles leave? Because of what we measure at Earth.

## 13. From the source to Earth: the leaky box · 1.5 min · 5 clicks

**On screen:** the Galaxy as a box over a Milky Way image; five equation steps, each with a picture; final line: “The −δ from transport is understood. The extra 0.1–0.4 must come from the sources: how particles leave the remnant.”

**Understand it, step by step:**
1. dN/dt = Q(E) − N(E)/τ_esc(E). Sources inject Q, and particles leak out after τ_esc.
2. Steady state: N = Q τ_esc. What we see = injection × how long each particle stays.
3. τ_esc ~ H²/D(E) ∝ E^{−δ}. Leaking is diffusion out of a halo of height H (a few kpc). We measure δ with B/C: boron is made only by spallation of C, N, O on the way, so B/C ∝ grammage ∝ τ_esc ∝ E^{−δ}. AMS-02 gives δ ≈ 0.3–0.5 (the slide says 0.3–0.6 to cover model differences).
4. Q ∝ E^{−s_src} ⇒ N ∝ E^{−(s_src+δ)}. Transport steepens the spectrum by exactly δ, because faster leakage at high E means fewer high-energy particles stay.
5. Observed s ≈ 2.7 ⇒ s_src = 2.7 − δ ≈ 2.1–2.4. But test-particle DSA gives 2.0.

**Your reading, sharpened:** yes, we expect the observed spectrum to be steeper than the injected one by δ, from Galactic escape, and that part is well understood. The *problem* is not that the observed spectrum is “too steep”. It is that once you remove δ, the **source spectrum** (2.1–2.4) is still steeper than what the shock produces (2.0). So 0.1–0.4 in slope is unexplained, and it must be explained *at or near the source*. The candidates:
- **(a) Escape (this talk):** what the Galaxy receives is not the spectrum inside the remnant but the time-integrated escaped flux. Its slope depends on the escape history (slide 14).
- **(b) The shock itself makes steeper spectra:** wave drift, oblique fields and nonlinear effects. Young SNRs in γ-rays indeed show ~2.2–2.4.
- **(c) A population effect:** a superposition of remnants with different E_max.
Probably some mix. The talk follows (a), because it also produces the observable breaks.

**Say:** [click] in and out. [click] steady state: seen = injected × time here. [click] leaking is diffusion; B/C tells us δ. [click] so transport steepens by δ; this part we understand. [click] remove δ, and the sources must inject 2.1–2.4, but the shock gives 2.0. “The extra steepening must come from the sources, and one natural place is how particles leave the remnant.”

**If asked:**
- *Couldn't δ simply be larger?* B/C constrains it. δ ≈ 0.7 would make s_src = 2.0 but conflicts with B/C and with CR anisotropy (too large at high E).

**Bridge →** So what does escape do to the spectrum the Galaxy receives?

## 14. What does the escaped spectrum look like? (animation) · 1.3 min · 1 click

**On screen:** an animation with two spectra.
- **Left, inside the remnant:** a power law (s = 2.0, what the shock makes) that ends at the **top**, E_max(t), marked by an orange dashed line. As time runs, the top slides down to lower energies, and the curve rises because the growing remnant keeps adding particles.
- **Right, escaped so far:** each slice that falls off the top flies over (orange dots) and is added here. This is what the Galaxy receives. The grey dashed line has the slope of the inside spectrum, for comparison; the orange escaped spectrum ends up steeper.

[click] The result N_esc ∝ p^−(s+β/α), one sentence, and the conclusion.

**Understand it:**
- **The top** is E_max(t), the highest energy the shock can hold right now. When the top falls below an energy E, protons of that energy can no longer be held and leave. So every energy leaves at its own moment, highest first.
- **The escaped spectrum** is the sum of all those slices. A slice of energy E is taken from the inside spectrum *at the moment it leaves*.
- **Why it is steeper:** the remnant keeps adding particles as it grows. The normalisation grows as R^β, while the top falls as R^−α. Low energies leave late, when the remnant is big and full, so there are more of them in the escaped spectrum than in the inside spectrum. In numbers: the slice at energy E has the normalisation K(R) at R(E) ∝ E^{−1/α}, so K ∝ E^{−β/α}, and N_esc ∝ E^{−(s+β/α)}.
- **Values in the animation:** s = 2.0 inside (plain DSA, slide 6), with Ohira 2011's β = 1.2 and α = 6.5, so β/α ≈ 0.2 and the escaped index is ≈ 2.2, in the range the Galaxy needs (slide 13: 2.1–2.4). On this plot the inside spectrum is flat, so the steeper escaped one stands out against the flat dashed line.
- **Analogy:** a bouncer lets the tallest people out first, then the next tallest, while more people keep arriving. By the time the shorter ones are let out there are more of them, so the crowd outside has more short people than the crowd inside ever had.
- **The animation is computed from these formulas** (arbitrary units): top from 3 PeV down to 1 GeV while R grows from R_ST to ~10 R_ST, normalisation ∝ R^1.2, inside slope 2.0.

**Say:** “On the left, the spectrum inside the remnant. Its top is the maximum energy, and it slides down as the shock slows. Every slice that falls off the top leaves, and builds up the spectrum on the right: what the Galaxy gets. Meanwhile the remnant keeps adding particles, so the slices that leave late, the low energies, are bigger. [click] The escaped spectrum is steeper than the one inside, by β over α, about 0.2: the shock's 2.0 becomes about 2.2. What the Galaxy receives is the release history, and that history steepens it the way the Galaxy needs.”

**If asked:**
- *Is it always steeper?* Only if β > 0, i.e. if the remnant keeps injecting more particles as it grows. β is a model choice, not derived.
- *The energy argument (Ptuskin & Zirakashvili 2005, used in Gabici+ 2009, Eq. 6):* if the protons at the top always hold a fixed share of the shock energy, which is constant in Sedov, then each factor drop of the top releases the same energy. Equal energy per factor in E is an E⁻² spectrum, whatever the slope inside. That corresponds to one particular injection history.
- *Instantaneous vs integrated:* at one moment only a narrow slice near the top is leaving. A nearby cloud sees that time-filtered release, which is why breaks appear (slides 21–27). The Galaxy sees the integral over the whole life.

**Bridge →** So escape may matter for the origin of CRs; But we cannot watch escape directly: escaped protons are invisible. Problem B.

## 15. Protons are invisible. How do we find them? · 1.2 min · 2 clicks

**On screen:** the problem (charged, deflected, faint) → [click] p + p → π⁰ → γγ → [click] the model spectrum with the pion bump and a break, two lines explaining them, and the question “The trick needs gas. Where is the most gas next to a remnant?”

**Understand it:**
- **Kinematics:** the threshold is ~280 MeV proton kinetic energy. In the π⁰ rest frame each photon has m_π c²/2 = 67.5 MeV. For an isotropic decay of a moving pion, the photon spectrum is flat in E_γ between limits whose geometric mean is 67.5 MeV. Summing over pions gives a spectrum symmetric about 67.5 MeV in log E. In E²dN/dE this shows as a steep **rise** below ~200 MeV: the **pion bump**. Bremsstrahlung from electrons does not fall that steeply, so the bump is the hadronic fingerprint.
- **Energy transfer:** on average a photon carries ~10% of the proton energy (the pion takes ~17%, split between two photons). So a proton break at E_p,br appears at E_γ,br ≈ 0.1 E_p,br. Always keep the two apart.
- This slide only shows what we *expect*. The data come three slides later (18), after we know where to look.

**Say:** [click] the trick: protons hit gas, make π⁰, photons fly straight. [click] the bump at ~70 MeV is the fingerprint, and the γ-rays keep the shape of the proton spectrum, ~10× lower in energy: so the release history should be readable in them. “But the trick needs gas. Where is the most gas next to a remnant?”

**If asked:**
- *Could it be leptonic?* The steep rise below 200 MeV favours π⁰; bremsstrahlung needs an ad hoc break in the electrons. This was the point of Ackermann+ 2013 (slide 18).

**Bridge →** The trick needs target gas, and the densest gas is a molecular cloud.

## 16. What is a molecular cloud? · 0.9 min

**On screen:** Barnard 68 and a table of typical properties.

**Understand it:** clouds are the coldest, densest ISM phase: H₂ at 10–20 K, n ~ 10²–10⁴ cm⁻³ (vs ~1 on average). Giant clouds have masses of 10⁴–10⁶ M☉ and sizes of 10–100 pc. H₂ has no dipole moment and is cold, so it barely emits. We trace it with CO (the J = 1→0 line at 2.6 mm, converted with X_CO) and with dust. Massive stars form in clouds and explode within ~3–40 Myr, often still nearby. Their winds first blow a low-density cavity, which matters for Ohira's model.

**Say:** coldest, densest gas; invisible H₂, so we see it through CO and dust. Remnants and clouds are neighbours because massive stars are born there.

**Bridge →** Why exactly are clouds so useful?

## 17. A molecular cloud is a cosmic-ray detector · 1.0 min

**On screen:** three cards: bright, transparent, positioned.

**Understand it:**
1. **Bright:** F_γ ∝ (M_cl/d²) · w_CR, where w_CR is the CR energy density. CO gives M_cl and the distance d, so γ-rays measure w_CR at the cloud. A cloud of 10⁵ M☉ at 1 kpc bathed in the ordinary CR sea is near Fermi sensitivity. Any excess means extra CRs from a nearby source.
2. **Transparent:** the pp loss time is τ_pp ≈ 6×10⁵ yr (n/100 cm⁻³)⁻¹. Crossing a 10 pc cloud with D ~ 10²⁸ cm²/s takes ~R²/6D ~ 500 yr, much shorter. So CRs pass through almost unaffected, and the cloud samples them without filtering. (Inside dense cores, with suppressed D, this may fail.)
3. **Positioned:** clouds at different distances from a remnant see different moments of its escape history, because higher energies arrive first.

**Say:** bright, transparent, positioned. The γ-rays measure the CR density at the cloud. The cloud samples rather than filters. Several clouds are several snapshots. Then read the closing line on the slide: “now point this detector at remnants that touch clouds. What do we see?”

**Bridge →** Let’s look: two famous remnants that touch clouds, seen by Fermi.

## 18. We look: the fingerprint is there, and so is a break · 1.3 min · 1 click

**On screen:** Fermi-LAT and AGILE spectra of IC 443 and W44 (Ackermann et al. 2013, via Vink Fig. 12.19), first plain. [click] The same figure with dashed guide lines and the breaks circled, and the text on the break.

**Understand it:**
- **The bump:** in both remnants the spectrum rises steeply below ~200 MeV, as the pion model predicts. This was the 2013 result: the first clear evidence that these γ-rays come from protons, not electrons.
- **Reading an E²dN/dE plot (key for your question):** the slope on this plot is 2 − Γ. Flat = Γ ≈ 2; falling with slope −1 = Γ ≈ 3. A “break” is where the slope changes. In real data it is **not a sharp kink**. The pion kernel smooths any proton break over about a decade in γ-ray energy, and on top of that the curve is already bending over at the bump. That is why the break was hard to see in the plain figure.
- **The guide lines** (drawn by eye along the published π⁰ model curves):
  - **W44:** almost flat (slope ≈ 0) up to ~2–3 GeV, then falling with slope ≈ −1.2, so Γ jumps from ~2 to ~3.2 within a factor ~2 in energy: a **sharp break at ~3 GeV**.
  - **IC 443:** slope ≈ −0.2 at 1–10 GeV, slope ≈ −1.1 at 0.1–1 TeV. The lines cross at ~30 GeV, but the change is spread over two decades: a **mild break at ~30 GeV**.
- **In protons:** roughly 10× higher. Ackermann+ 2013 (Science 339, 807) fitted broken power laws to the protons: the IC 443 break is near ~200 GeV, about ten times higher than in W44 (~20 GeV) (as summarised by Physics Today). Don't quote the fitted slopes: they were not checked.
- **Why IC 443 looks different on slide 19:** there Ohira+ 2011 fit *older* data (2010) with their model and put the main proton break at p_br,1 ≈ 63 GeV/c (γ ≈ 6 GeV), plus a second break at ~15 GeV in γ. The **position of a mild break depends on the data and on the model you fit**. What is robust: the spectrum steepens by ~1 in slope somewhere between a few and a few tens of GeV.


**Say:** “Here are two remnants that touch molecular clouds, IC 443 and W44, seen by Fermi.” Point to the steep rise on the left: “the pion bump: these are protons.” [click] Trace the dashed lines with your hand: “and something we didn't ask for: the slope changes. W44 bends sharply at about 3 GeV, IC 443 gently around 30 GeV. On this kind of plot a break is a change of slope, not a kink. In protons that is about ten times higher, far below the knee.”

**If asked:**
- *Why do the IC 443 numbers differ from the next slide?* Different data and different models. That ambiguity is exactly why break interpretation is hard (slide 20).

**Bridge →** Is that just two odd remnants?

## 19. Not by chance: the same break in four remnants · 0.9 min

**On screen:** four Ohira+ 2011 fits (W51C, W28 north, W44, IC 443) with orange bands where the γ-ray spectra steepen.

**Understand it:** four middle-aged (~20–60 kyr), cloud-interacting remnants, all with a bump and a steepening at ~0.5–5 GeV in γ-rays. Ohira's fitted proton breaks p_br,1 are 13 (W51C), 3 (W28), 40 (W44) and 63 GeV/c (IC 443) (their Table 1). The orange bands are my approximate markings of where the plotted spectra steepen; they are not fitted values. For IC 443, compare slide 18: newer data with a different model put the break higher. The interpretation of a mild break is model-dependent.

**Say:** not just two. Four remnants that touch clouds, same shape: bump, then a steepening at ~GeV. In protons that is ~5–60 GeV, far below the knee: these remnants have let go of everything above. The lines are Ohira's fits, which we will see later. The break is measured; the question is what sets it.

**Bridge →** The break is real. But what makes it? Problem C.

## 20. One break, many possible causes · 1.3 min · 6 clicks

**On screen:** six mechanisms, each with an icon.

**Understand it, what each measures and what shape it gives:**
1. **Still confined:** the break is the *current* E_max of the shock. Shape: an exponential-like cutoff, not a power-law step.
2. **Escape to a distant cloud (Gabici):** a bump on the CR sea, at the energy where √(4DΔt) ≈ d. It measures D·Δt/d².
3. **Release at a cavity wall (Ohira):** a mild steepening Δs = β/α ≈ 0.2 at an energy set by the cavity size.
4. **Damping on contact:** everything below E_max is released at the moment of contact, so the break records that time.
5. **Damping inside the emitting gas (Malkov, Diamond & Sagdeev 2011, Nat. Commun., doi:10.1038/ncomms1195):** in partly ionised gas, waves below some energy are damped, which makes the transport faster above it. They predict a steepening by exactly 1: for W44 a proton spectrum E⁻² turning into E⁻³ at ~7 GeV, fitted to Fermi data (arXiv:1004.4714).
6. **Geometry:** a source of finite size vs the diffusion length gives steps of δ/2 and 3δ/2 (Ohira, Celli).
The discriminants are the **slope change**, the **shape** (cutoff vs step vs bump) and **how the break energy moves with age** across remnants.

**Say:** one click per cause, one sentence each: what it measures and what shape it gives. End: “so the slope change and how the break moves with age are what we must measure.”

**Bridge →** Too many possible causes. To interpret a break we need a recipe.

## 21. How to interpret a break: three ingredients · 1.5 min · 4 clicks

**On screen:** three cards appear one by one:
1. When do they leave? t_esc(E)
2. How do they travel? R_d = √(4DΔt)
3. Where is the gas?

Then a map of four geometries, each with what its break measures, and the line “every model shares 1 and 2; they differ in 3”.

**Understand it:** this slide is the bridge from “the break is real but ambiguous” (problem C) to the individual models. Any prediction of the γ-ray spectrum from escaped protons needs exactly three things:
1. **When particles of each energy leave:** t_esc(E), from E_max(t) (slide 11). Every model uses the same parametrisation, PeV at t_ST and ν ≈ 2.5–2.8, which carries problem A with it.
2. **How they travel after leaving:** diffusion with R_d = √(4DΔt) and D ∝ E^δ (slide 22). D near the source is unknown.
3. **Where the target gas is.** This is what the models really differ in, and it decides what the break energy measures:
   - **Gas far away** (Gabici 2009): the break, really a bump, sits where R_d(E) ≈ d, so it measures D·Δt/d².
   - **Gas as a wall around the remnant** (Ohira 2011): the *main* break sits at E_max when the escape boundary hits the wall, so it measures the cavity size. D still shows up above it (slide 25).
   - **The shock touches the gas** (damping, the physical mechanism behind the wall of Scenario 2): the break sits at E_max at the moment of contact, so it measures the contact time.
   - **Surrounding gas** (Celli 2019): no separate cloud; the remnant sits in gas that is everywhere around it, and the γ-rays come from that gas in and right around the remnant. Below today's p_max the protons are still confined at the shock (many); above it they have escaped and only those not yet diffused away still overlap with the gas (few). So the break sits at today's p_max, and measures the age through p_max(t). The slope above it depends on how fast p_max fell and on D outside (D_out = χ D_Gal; large χ turns the break into a sharp cutoff). Fits remnants already inside dense gas, like W44 and IC 443. (Celli uses δ for the time index of p_max, not for the energy index of D.)

So a single measured break energy is degenerate between these scenarios. The slope change, the shape and how the break moves with age (slide 20) are what can tell them apart.

**Say:** [click] ingredient one: when they leave, which we already have from E_max(t). [click] ingredient two: how they travel, by diffusion. [click] ingredient three: where the gas is, and this is where the models differ. [click] four pictures, four meanings of the same break. “So the next slides are not unrelated models. They answer one question: where is the gas? The third picture is not a separate model: it is what physically happens when the shock reaches a wall of dense gas, so it belongs to the second scenario.”

**Bridge →** Ingredient 1 we already have from E_max(t). Ingredient 2: how particles travel once they are free.

## 22. Foundation: the diffusion sphere (animation) · 1.2 min · 4 clicks

**On screen:** left, the animation; right, four numbered steps, one per click. Only one formula, with every symbol explained on the slide.

**Understand it, the animation:**
- **Blue dot “SNR”:** the remnant, treated as a point (the cloud is far away compared with its size).
- **Circles labelled 100 TeV, 10 TeV, 1 TeV:** the protons of each energy after they have left. Each circle's radius is the spread R_d = √(4·D·Δt). The fill fades as the circle grows, because the same protons are spread over a bigger volume.
- **Order of appearance:** 100 TeV is released first, then 10 TeV, then 1 TeV, following the falling maximum energy (slide 11).
- **Growth speed:** D grows with energy (here D ∝ √E), so the 100 TeV circle grows fastest.
- **Green region on the right:** a molecular cloud at distance d (dashed line). It lights up, with an orange glow on its edge, when a circle reaches it. By then the protons in that circle are already diluted.

**Understand it, the four steps:**
1. Protons of one energy leave the remnant together and random-walk away, so they occupy a growing sphere.
2. **R_d = √(4·D(E)·Δt), with D(E) = D₀·(E/10 GeV)^δ.** R_d is the radius of the sphere; Δt is the time since that energy left; D is the diffusion coefficient, D₀ its value at 10 GeV, and δ ≈ 0.3–0.6 says how fast it grows with energy. The square root is the random walk: twice the distance takes four times as long.
3. The number of protons stays the same while the volume grows as R_d³, so their density falls as 1/R_d³. (The full formula is a Gaussian, f = N/(π^{3/2} R_d³) · exp(−r²/R_d²); the slide keeps only what matters.)
4. A cloud at distance d sees an energy once R_d ≈ d. High energies leave first and spread fastest, so they arrive first, but diluted. This is the rule behind Gabici's figure on the next slide.

**Say:** “Every model uses this one piece of physics. [click] Protons of one energy leave together and spread as a sphere. [click] Its radius grows as the square root of D times time, and D is larger for higher energy. [click] Same protons, bigger sphere: they get diluted. [click] A cloud sees an energy once the sphere reaches it. High energies leave first and spread fastest, so they arrive first, but diluted.”

**Bridge →** Now turn the third dial. First scenario: put the gas far away.

## 23. Scenario 1, gas far away: a point source and a distant cloud (Gabici 2009) · 1.3 min

**On screen:** Gabici, Aharonian & Casanova 2009, Fig. 1, large, with three captions. No formulas.

**Understand it, reading the figure line by line:**
- **Two panels:** the same remnant, with a molecular cloud 50 parsec away (left) or 100 parsec away (right).
- **x-axis, “Log(E) [TeV]”:** proton energy, logarithmic: −2 is 10 GeV, 0 is 1 TeV, 2 is 100 TeV, 4 is 10 PeV.
- **y-axis, “E² F(E) [eV/cm³]”:** how much energy the protons at the cloud carry per logarithmic energy interval, per cubic centimetre. The usual way to plot cosmic-ray spectra: a flat line would be an E⁻² spectrum.
- **The straight falling line (with the arrow “CR sea”):** the ordinary Galactic cosmic rays, which fill every cloud. It falls because the Galactic spectrum (E^−2.7) is steeper than E⁻².
- **Curves 1, 2, 3, 4:** the total at the cloud, sea plus protons from the remnant, at 500, 2 000, 8 000 and 32 000 years after the explosion.
- **Each curve has:**
  - **a vertical cliff on the left:** energies below it have not arrived yet. The remnant releases the highest energies first (slide 11), and they also diffuse fastest. Lower energies leave later and move more slowly, so at a given time they have not reached the cloud.
  - **a peak:** the energies that have just arrived, still concentrated.
  - **a falling right side:** energies that arrived earlier and are now spread over a bigger and bigger sphere, so their density drops. This side is steeper than the released spectrum by 3δ/2, where δ is the energy index of the diffusion coefficient (D ∝ E^δ). The density falls as 1/(spread)³ and the spread grows as √D ∝ E^(δ/2).
- **With time (1 → 4)** the cliff and peak move to lower energies: more energies have arrived.
- **Farther cloud (right panel):** the peaks are lower (the protons are more diluted) and appear later.
- **The rule behind the cliff:** an energy E arrives once its spread √(4·D(E)·t) reaches the distance d. So the peak energy measures D·t/d². With d = 100 pc, t = 2 000 years, D = 10²⁸ cm²/s at 10 GeV and δ = 0.5, it sits near 15 TeV. Knowing the distance and the age, the peak gives D.
- **Assumptions:** the remnant is a point (the cloud is far compared with its size), each energy is released at t_esc(E) from slide 11, and D is the same everywhere between the remnant and the cloud.

**Say:** “Gabici: the cloud is far away, so the remnant is a point. The straight line is the Galactic sea. Curves 1 to 4 are four moments, from 500 to 32 000 years. Each has a cliff: energies to the left have not arrived yet. As time passes the bump slides to lower energy, and for the farther cloud it is lower. An energy arrives when its spread √(4Dt) reaches the cloud, so the bump's position measures D times age over distance squared.”

**If asked:** *Is this a break?* Not really a power-law break: a bump with a sharp lower edge on top of the sea. In γ-rays the edge is smoothed by the pion production, so it can look like a break.

**Bridge →** Now bring the gas close. Then the remnant is no longer a point.

## 24. Scenario 2, first step: escaped protons start from the whole remnant, not a point · 1.0 min (cut first)

**On screen:** Celli et al. 2019, Fig. 1, with three short captions and one key line. No formulas.

**Understand it, reading the plot:**
- **x-axis:** distance from the centre of the remnant, in units of R_esc, the shock radius when these 10 TeV protons escaped. 1.0 is where the shock was at that moment.
- **y-axis:** density of these escaped protons, relative to their density at the shock when they escaped.
- **Blue (t = t_esc):** a flat block. At escape the protons fill the remnant evenly up to the shock, none outside.
- **Orange (1.1 t_esc):** the edge softens; a few protons are already outside the old shock radius.
- **Green and red (1.5 and 2 t_esc):** the centre empties (0.9, then 0.64) and a long tail spreads outside.
- **Vertical dashed lines:** the shock position at each time (1.03, 1.17, 1.32 R_esc). The shock keeps moving out, but more slowly than the protons spread. Everything to the right of a dashed line is protons running ahead of the shock: the ones that light up gas outside.

**Why it gives a break:** compare the spread R_d = √(4DΔt) with the remnant size.
- **R_d smaller than the remnant:** the protons have barely moved, and the density near the remnant stays close to its starting value, almost independent of D.
- **R_d larger than the remnant:** the source looks like a point, and the density falls as 1/R_d³ ∝ E^(−3δ/2), as in Gabici.

D grows with energy, so low energies sit in the first regime and high energies in the second. The switch at R_d(E) ≈ R_esc is a break from geometry alone.

**Background, only if asked:** Ohira 2011 uses a thin shell as the source (protons released on the sphere's surface). Seen from near the shell, that gives an intermediate steepening by δ/2 before the point-like 3δ/2. Celli's figure starts from a filled sphere instead. Both pictures give a geometric break where R_d ≈ the source size. Across that break the slope changes by an amount set only by δ, which is the clean way to measure δ (see the Ohira slide).

**Say:** “Gabici's remnant was a point. But when the gas is close, the remnant has a size. Here are 10 TeV protons right after they escape: at first they fill the remnant, blue. Then they spread: the edge softens, the centre empties, and they run ahead of the shock, the dashed lines. Now compare how far protons of each energy have spread with the size of the remnant. Spread smaller than the remnant: the block is still mostly there, so their density barely drops. Spread larger: they fill a sphere much bigger than the remnant, it looks like a point source, and their density drops, more for higher energies, which spread further: steeper by 3δ/2. So the spectrum bends where the spread equals the remnant size: a break from geometry alone.” Analogy if needed: a big blob of ink in water looks much the same shortly after; much later it looks like a single drop that spread out, and is much paler.

**Bridge →** With a shell source in hand, put the gas as a wall around the remnant.

## 25. Scenario 2, gas as a wall: a remnant inside a wind cavity (Ohira 2011) · 1.5 min · 4 clicks

**On screen:** the cavity picture and four numbered steps, one per click. No formulas. Their fits are not repeated here; slide 19 already shows them.

**Understand it, the picture:** the blue circle (R) is the remnant's shock; the dashed orange circle just outside it is the escape boundary (where protons are lost, at (1+κ)R with κ = 0.04); the white region is the low-density cavity; the green ring (at radius L₁) is the wall of molecular gas.

**Understand it, step by step:**
1. **The cavity:** a massive star blows a strong wind for millions of years before it explodes, and sweeps a low-density bubble around itself. The edge of the bubble is dense gas: the wall.
2. **The release:** inside the cavity the remnant behaves normally, and the highest energies escape as E_max falls. When the escape boundary reaches the wall, the cage can't extend any further, and every proton still held (all energies below the current E_max) is released into the wall gas at once. That energy is the main break p_br,1. Below it, all protons left together, so they keep the slope they had inside (s = 2.2).
3. **Sensitivity:** in their model E_max falls as R^−6.5 (α = 6.5, which matches ν ≈ 2.6 from slide 12). So a cavity 1.6 times larger is reached later, when E_max is 1.6^6.5 ≈ 20 times lower. W28 (wall at 18.5 pc) breaks at 3 GeV/c in protons; IC 443 (11.5 pc) at 63 GeV/c. In γ-rays that is ~0.3 and ~6 GeV. The break measures the cavity size, given α, κ and the PeV anchor: those are degenerate with it.
4. **Above the break:** two steepenings. First +β/α ≈ 0.2, from the release history (slide 14). Then the geometry: while the spread √(4DΔt) is smaller than the source, the slope steepens by δ/2; once larger, by 3δ/2. That second step changes the slope by exactly δ, independent of s, β and α: the clean place to measure the energy index of D. It is visible only if it falls above the pion threshold: in IC 443 and W51C yes (~15 and ~12 GeV in γ-rays), in W28 and W44 no.

**Say:** [click] “The massive star first blew a bubble with a dense wall.” [click] “The remnant grows inside; when its escape boundary hits the wall, everything still held is released at once: the main break.” [click] “The maximum energy falls steeply with size, so a 60% bigger cavity gives a 20 times lower break: W28 versus IC 443.” [click] “D does not set the main break. It shows up above it: a second step, by exactly δ, where the spread reaches the size of the source. That is where D hides.”

**If asked:**
- *Can you measure δ in this model?* Yes, from the slope change across the second break (exactly δ), if that break is above the pion threshold and covered by data. The age must be known well, because the spectrum above also carries a factor Δt(p)^−3/2. Their own fitted δ ranges from 0.19 to 0.62, fitted by eye.
- *Why κ = 0.04, α = 6.5?* Chosen, not derived (problem A and the open κ).

**Bridge →** Ohira’s wall is geometry. What happens physically when the shock touches the gas?

## 26. Scenario 2, the physics at the wall: damping, the cage collapses (animation) · 1.3 min

**On screen:** eyebrow “Scenario 2 · the physics at the wall: damping”, title “What happens at the wall: the cage collapses”. As slide 8, but with a cloud wall ahead. On contact the waves die and everything below the current maximum leaves. The Nava+ 2016 damping-rate figure was removed (too small to read); the citation stays in the text.

**Understand it:**
- **Why this is part of Scenario 2, not a third scenario:** damping on contact only acts where the shock actually reaches dense, partly neutral gas. In Gabici's picture the cloud is 50–100 pc away and the shock never gets there, so it doesn't apply. In Ohira's picture the wall is exactly such gas: Ohira puts the sudden release in geometrically (the escape boundary cannot pass the wall), and damping is the physical reason. The two predict the same break, because the cavity size fixes when the shock arrives. If the remnant sits in partly neutral gas everywhere (Celli-like), damping acts continuously and limits E_max all the time instead of causing one sudden release. Caveat: a fast shock can pre-ionise the gas ahead of it with its own radiation; damping is strongest for slow, older shocks.
- In partly neutral gas the waves live on the ions, but ions collide with neutrals, which do not feel the field. This drains the wave energy: **ion–neutral damping**. In dense, cold cloud gas the waves die in ~10 yr (Nava+ 2016), much faster than they are driven.
- On contact, the cage collapses for *all* energies, so everything below E_max at that moment is released at once. This is *not* gradual; it is a genuine sudden release, unlike slide 8.
- *Why we need it (your earlier question):* it is a physical way to get the steep fall of slide 12, and it ties the break energy to the time of contact. It is the physical version of Ohira's “wall” (slide 25).
- **The animation:** before contact, escape is gradual exactly as on slide 8 (100 TeV leaks out, 10 TeV starts to); at contact the cage collapses and everything still held leaves at once.

**Say:** same cage, now a cloud ahead. In dense, partly neutral gas the waves are damped in ~10 years. On contact the cage collapses, and everything below the current maximum floods out. This is a physical answer to problem A, a fast drop, and the break then records when the shock met the gas. Ohira’s wall was the geometric version; this is the physical one.

**Bridge →** Put the scenarios side by side.

## 27. Outcome: how would we tell them apart? · 1.2 min

**On screen:** schematic spectra of the three models.

**Understand it:** all three use t_esc(E) and the diffusion solution. They differ in **where we look**:
- **Gabici:** a distant cloud → a bump with a cutoff below. Energy ∝ (Dt/d²)^{1/δ}.
- **Ohira:** at the cavity wall → a broken power law, β/α plus geometry.
- **Celli 2019:** the surrounding gas → the break at today's p_max. Above it, particles have escaped but are still nearby; the slope depends on ν and D.

**Say:** three models, three meanings for the same break energy: distance and D, wall size, or age.

**What this slide is for:** it answers problem C (slide 20). The break energy alone cannot decide between the scenarios, because the same number means distance × D, cavity size or age. The **shape** around the break, the **slope change**, and **how the break moves with age** across remnants can decide. Each card ends with the test for that scenario:
- **Gabici:** a sharp drop below a bump on the sea, and the bump sliding to lower energies as the remnant ages.
- **Ohira:** a mild steepening Δs ≈ β/α ≈ 0.2 at the main break, then a second geometric step with Δs = δ.
- **Celli:** the break at today's p_max, so older remnants show lower break energies.
- **Damping** is not a separate card any more: it is the physical mechanism of Ohira's wall (card “Ohira (+ damping)”). Its test, that the break tracks when the shock reached the wall, is Ohira's test in other words, because the cavity size fixes that time through R(t).

**Say (first view):** “So how would we tell them apart? Not from the break energy alone. Gabici predicts a bump that slides down with age; Ohira a mild step and then a second step by δ; Celli a break that falls with the remnant's age. Shape and trend with age decide, and that is what my project wants to measure.”

**If asked: does any scenario explain the Galactic spectrum gap from slides 13–14?** (No longer on the slide; the Galaxy needs sources injecting 2.1–2.4, the shock gives 2.0.)

**Understand it:** first separate two spectra. The gap is about the *total* spectrum all remnants release into the Galaxy over their lives. The scenarios are about the *local* spectrum a cloud near one remnant sees. The δ/2 and 3δ/2 steepening is local dilution, not a change of the source spectrum; it is gone once the protons mix into the Galactic sea, so it does not close the gap.
- **Gabici 2009: no, and it doesn't try.** It takes the escaped spectrum as E⁻² (the energy-counting argument, Ptuskin & Zirakashvili 2005), i.e. 2.0.
- **Ohira 2010/2011: yes, by construction, and the only one that ties both together.** The escaped spectrum s + β/α ≈ 2.2 + 0.2 ≈ 2.4 is in the needed range, and the same spectrum fits the breaks of four remnants. But s = 2.2 inside is assumed (not DSA's 2.0) and β is chosen; with s = 2.0 you get ~2.2, the low end.
- **Damping on contact: no, by itself.** Everything below E_max leaves at once with the slope it had inside (s). Different contact times across many remnants could steepen the total as a population effect, but nobody has computed that.
- **Celli 2019:** not the question that paper asks (γ-rays near the remnant). My notes cover its sections 1–4 only.

**Possible answer:** “And the question from earlier: does any of this explain why the Galaxy's sources look steeper than the shock? Gabici doesn't try. Ohira does, by construction: escape adds β over α, about 0.2. Damping keeps the slope from inside. So only one scenario links the local break to the Galactic spectrum, and it does so through a model choice. That question is still open.”

**Bridge →** You can play with all of this yourself.

## 28. All of it in one interactive model · 1.0 min (optional, cut first)

**On screen:** link to the lab.

**Say:** Demo 4: the bump slides down; change D or the distance. Demo 5: the shock reaches a cloud 20 pc away at ~2×10⁴ yr, and everything below ~40 GeV floods it. That gives a proton break at tens of GeV and a γ-ray break at a few GeV, without tuning. “This is an order-of-magnitude teaching model, not a fit.”

**Bridge →** So what stops us from interpreting breaks today?

## 29. Open problems: what the models assume, and we do not know · 1.0 min

**On screen:** the open-questions figure and four cards.

**Understand it:**
A. **How fast the shock lets go (ν):** physics gives ≲ 2, the models assume ~2.6. Nobody has computed the turbulence ahead of a slowing shock self-consistently.
C. **Which scenario? It depends on how fast escaped particles spread:** D near sources is unknown. Escaping CRs can drive their own waves and self-confine. HAWC measured D ~100× below Galactic around Geminga and PSR B0656+14 (TeV halos).
κ. **Where the boundary is:** κ is free and not derived, and the boundary moves with the shock. This is your stated interest.
+. **The rest:** interacting remnants are often radiative, not Sedov. Breaks can also come without escape: Malkov, Diamond & Sagdeev 2011, or re-acceleration plus compression of Galactic CRs in a radiative shell (Uchiyama et al. 2010, ApJL 723, L122).

**Say:** this slide collects the problems tagged along the way: A, C and the boundary, plus the rest. One sentence each. Pause on κ: “this is the one I would most like to work out”.

**Bridge →** To sum up.

## 30. The break is where the remnant let go · 1.0 min

**On screen:** the summary figure and four cards (Accelerate, Let go, Find, Measure); bottom line: “Next step: breaks versus age across many hadronic remnants, to measure D around them”.

**Understand it, the positive message:** the scenarios disagree on details, but most of them tie the break to diffusion in the same way. Escape from the precursor (D/u ≈ κR) and leakage from a region of size L over the age (√(4Dt) ≈ L) both reduce to **D(E_br) ≈ ξ·R²/t** in self-similar phases. The *scaling* with radius and age is robust; the model sets only the order-one factor ξ (geometry, which length). The real ambiguity is *which kind* of break it is, and the slope change answers that: Δs ≈ δ or 3δ/2 for a transport break, Δs ≈ 0.2 for Ohira's release history, Δs = 1 for damping in the target gas (which measures the turbulence, not D). With many hadronic remnants of different ages, the trend of the break energy with R²/t tests the whole picture and gives D. That is the project with the supervisor (rationale.md).

**Say:** “Shocks accelerate protons and build their own cage. As the shock slows, the cage weakens and the top leaks out; what escapes fills the Galaxy. We see escaped protons where they hit gas, as a pion bump and a break. The scenarios differ in detail, but in most of them the break energy is set by diffusion: D at the break is about R squared over the age, times a factor of order one. The slope change tells us which kind of break we are looking at. So the next step is to collect breaks for many hadronic remnants of different ages and measure D around them. Thank you.”

**If asked:** *But slide 27 said the break alone can't decide?* The break *energy* alone can't; the energy plus the slope change plus a sample across ages can. That is exactly why the project uses a population, not one remnant.

---

## Appendix: removed slide “Dark in leptons, bright in hadrons” (for questions)

**On screen:** W28, H.E.S.S. TeV contours on NANTEN CO.

**Understand it:**
- In young remnants TeV γ-rays could be inverse Compton from ~10–100 TeV electrons. Their X-ray synchrotron rims prove such electrons exist, so the origin is ambiguous.
- In old remnants the shock is slow. The maximum electron energy is loss-limited, E_max,e ∝ u/√B, so electrons cannot reach the ~10 TeV needed for X-ray synchrotron or TeV IC on the CMB. No non-thermal X-ray rim → “dark in leptons”.
- In W28 the TeV sources sit on the CO clouds, and the southern ones lie outside the radio shell, where the shock never arrived. Escaped protons are the natural explanation.

**Say:** old remnant, slow shock, no energetic electrons, so the γ-rays follow the gas, partly outside the shell: escaped protons.

## Appendix: how the animations work (for questions)

All animations are drawn live in the browser (HTML canvas, JavaScript). None is a plasma or hydrodynamic simulation. Each uses a simple rule chosen to show one effect.

| Slide | What is computed | What is schematic |
|---|---|---|
| 4 · SNR explosion | Shock radius from real formulas: free expansion v₀t with v₀ = √(2E/M), joined smoothly to Sedov R = 1.15 (Et²/ρ)^{1/5}, then R ∝ t^{2/7} after 3×10⁴ yr (E = 10⁵¹ erg, M = 1.4 M☉, n = 1). Speed u = dR/dt. | Layout and names after Vink 2020 Fig. 5.1. The contact discontinuity sits at 0.86→0.74 R. The reverse shock is at 0.78 R in free expansion, then moves inward to reach the centre at 5000 yr (illustrative; the real time depends on the ejecta profile, Truelove & McKee 1999). Starts at 1 yr with a brief flash (the remnant appears as a ~10 px point), reaches 30 yr after 2.5 s, then runs to 4×10⁴ yr. View zoom: displayed radius ∝ R^0.4, with an adaptive scale bar (lower left). |
| 6 · zoom + DSA | Zoom: geometric magnification up to ×4000. DSA: 2D Monte-Carlo random walk (step 16 px, random direction each step) plus flow drift: 2.4 px/step upstream, 0.6 downstream (u₂ = u₁/4). E × 1.07 per crossing. The particle is lost when the flow carries it off the right edge. On the left it can never escape, as for a real infinite flat shock. | Gain 7% per crossing instead of ~1%. |
| 7 · diffusion | Two boxes with 110 particles each, all at the same speed (3 px/frame), changing to a random direction after exponentially distributed free paths with mean λ = 4 px (left) or 50 px (right). Dashed circle = rms distance, computed from the particles. | D ratio 12.5 instead of ~10⁵. |
| 8 · confinement | Three energies with precursor scale w ∝ D/u (14, 100, 200 px at the start), growing as 1/u while u falls linearly to 28%. Each particle makes repeated excursions ahead of the shock; the depth of each excursion is drawn anew from an exponential distribution with mean w (the steady-state precursor profile). If an excursion reaches the boundary, the particle escapes. So escape is gradual, with a fraction ~exp(−L/w) per excursion, and turns on steeply as w approaches L. Wave amplitude = Σ (fraction still held) × exp(−x/w). Typical outcome: 100 TeV leaks from the start and is mostly gone by the end; 10 TeV starts leaking halfway; 1 TeV stays. | Excursion motion is smooth, not a true random walk; the boundary distance is fixed. |
| 9 · age limit | E grows linearly in time from 1 GeV to 0.35 PeV over 300 yr (E_age for 100 μG, 5000 km/s). The bar is logarithmic. The round-trip period grows with log E. | Particle motion schematic. |
| 10 · escape limit | The precursor width grows ∝ E at a fixed shock speed; the particle leaves when the precursor reaches the boundary. | Single particle; fixed boundary. |
| 26 · damping | Same gradual escape as slide 8 before contact (excursion depth drawn from the exponential precursor profile), plus a cloud wall: on contact the waves decay in 0.9 s and every particle still held is released at once. | Damping time not to scale (real: ~10 yr). |
| 14 · escaped spectrum | Ohira 2010 picture in arbitrary units: the top falls from 3 PeV to 1 GeV while R grows from R_ST to ~10 R_ST (top ∝ R^−6.5); inside N = K E^−2.0 with K ∝ R^1.2; escaped N_esc(E) = K(R(E)) E^−2.0 ∝ E^−2.18. Grey dashed reference has the inside slope. | Flying dots only illustrate slices moving over. |
| 22 · diffusion sphere | Radius = √(4D(t − t_esc)) with D ∝ E^0.5; release times staggered, highest energy first. Cloud brightness ∝ Σ exp(−d²/R_d²)/R_d³. | Units arbitrary. |
| Lab page | Same R(t) as slide 4; E_age and E_esc with Bohm D and B ∝ u^a; Gabici-type point-source spectrum at the cloud; optional release on shock–cloud contact. | Order-of-magnitude teaching model. |

## Appendix: references checked online (2026-12-08)

- Truelove & McKee 1999, ApJS 120, 299: reverse-shock evolution (cited for the formulas only; the 5000 yr in slide 4 is illustrative).
- Blondin, Wright, Borkowski & Reynolds 1998, ApJ 500, 342: transition to the radiative phase. The scaling t_tr ≈ 2.9×10⁴ E₅₁^{4/17} n^{−9/17} yr is the standard transition time in the literature; I could not see the original derivation, hence “cf.”.
- Ackermann et al. (Fermi-LAT) 2013, Science 339, 807, arXiv:1302.3307: proton breaks ~200 GeV (IC 443) and ~20 GeV (W44). Fitted slopes not checked.
- Caprioli, Amato & Blasi 2010: arXiv:0912.2714 (nonlinear DSA with a free escape boundary) and arXiv:0912.2964 (SNR contribution to Galactic CRs).
- Caprioli, Haggerty & Blasi 2020, ApJ, arXiv:2009.00007: kinetic simulations, spectra steeper than test-particle DSA.
- MAGIC Collaboration 2017, MNRAS 472, 2956, arXiv:1707.01583: Cas A cutoff at 3.5 (+1.6/−1.0) TeV.
- Uchiyama, Blandford, Funk, Tajima & Tanaka 2010, ApJL 723, L122: crushed-cloud re-acceleration model.
- Malkov, Diamond & Sagdeev 2011, Nat. Commun., doi:10.1038/ncomms1195: Δs = 1 from ion–neutral damping (W44).
