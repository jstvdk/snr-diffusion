"""Figures and equation images for the seminar deck
"Letting go: how supernova remnants accelerate cosmic rays and set them free" (2026-12-08).

All plots are ILLUSTRATIVE schematics (no data, no fits). Parameters are stated in each function.
Run:  /Users/vdk/miniforge3/bin/python -I scripts/seminar_slides_figures.py
Output: figures/seminar_2026-12-08/{fig_*.png, eq_*.png}
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from scipy.integrate import quad

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "seminar_2026-12-08")
os.makedirs(OUT, exist_ok=True)

INK = "#1B2433"
GREY = "#7C8596"
BLUE = "#2F6FB3"     # confined / shock
ORANGE = "#D9692A"   # escaped CRs
GREEN = "#2E8B6E"    # clouds / target gas
plt.rcParams.update({
    "font.size": 17, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK,
    "ytick.color": INK, "text.color": INK, "axes.linewidth": 1.3, "mathtext.fontset": "cm",
    "savefig.transparent": True, "axes.spines.top": False, "axes.spines.right": False,
})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=200, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


# ---------------------------------------------------------------- equations
EQS = {
    "eq_budget": r"$\eta\,E_{\rm SN}\,\mathcal{R}_{\rm SN}\;\approx\;0.1\times10^{51}\,{\rm erg}\times\frac{3}{100\,{\rm yr}}\;\approx\;10^{41}\,{\rm erg\,s^{-1}}\;\approx\;L_{\rm CR}$",
    "eq_sedov": r"$R=1.15\left(\frac{E\,t^{2}}{\rho}\right)^{1/5}\qquad u=\frac{2}{5}\,\frac{R}{t}$",
    "eq_gain": r"$\left\langle\frac{\Delta E}{E}\right\rangle=\frac{4}{3}\,\frac{u_1-u_2}{c}$",
    "eq_pesc": r"$P_{\rm esc}=\frac{4\,u_2}{c}$",
    "eq_slope": r"$N(p)\propto p^{-(r+2)/(r-1)}\;=\;p^{-2}\quad(r=4)$",
    "eq_bohm": r"$D_{\rm Bohm}=\frac{1}{3}\,r_g\,c\;\approx\;3\times10^{22}\,\frac{E/{\rm GeV}}{B/\mu{\rm G}}\;{\rm cm^2\,s^{-1}}$",
    "eq_prec": r"$\ell_{\rm prec}=\frac{D}{u}\qquad t_{\rm acc}\approx\frac{20\,D}{u^{2}}$",
    "eq_age": r"$E_{\rm age}=\frac{3}{20}\,\frac{e\,B\,u^{2}\,t}{c}$",
    "eq_esc": r"$E_{\rm esc}=3\,\frac{e\,B\,\kappa R\,u}{c}$",
    "eq_min": r"$E_{\max}=\min\,(E_{\rm age},\,E_{\rm esc})$",
    "eq_param": r"$E_{\max}=E_{\rm knee}\left(\frac{t}{t_{\rm Sed}}\right)^{-\nu}\qquad\nu\approx2.5\!-\!2.8$",
    "eq_sobs": r"$s_{\rm obs}=s_{\rm src}+\delta\qquad D_{\rm Gal}\propto E^{\,\delta}$",
    "eq_e2": r"$E^{2}N_{\rm esc}(E)\approx\frac{\eta\,E_{\rm SN}}{\ln(E_{\max}/E_{\min})}={\rm const}$",
    "eq_o10": r"$K\propto R^{\,\beta},\;\;p_{\max}\propto R^{-\alpha}\;\;\Rightarrow\;\;N_{\rm esc}\propto p^{-(s+\beta/\alpha)}$",
    "eq_pion": r"$p+p\;\to\;\pi^{0}+X,\qquad\pi^{0}\to2\gamma\qquad E_\gamma\approx0.1\,E_p$",
    "eq_cloud": r"$F_\gamma\;\propto\;\frac{M_{\rm cl}}{d^{2}}\;w_{\rm CR}$",
    "eq_tpp": r"$\tau_{pp}\approx6\times10^{5}\,\left(\frac{n}{100\,{\rm cm^{-3}}}\right)^{-1}{\rm yr}$",
    "eq_green": r"$f(r,E,t)=\frac{N(E)}{\pi^{3/2}R_d^{3}}\;e^{-r^{2}/R_d^{2}}\qquad R_d=\sqrt{4\,D(E)\,\Delta t}$",
    "eq_g09": r"$f_{\rm cl}\propto\frac{N_{\rm esc}(E)}{R_d^{3}}\propto E^{-s_{\rm esc}-3\delta/2}\qquad E_{\rm low}:\;R_d(E)=d$",
    "eq_shell": r"$f\propto\frac{N}{R_d\,R_{\rm esc}\,r}\left[e^{-(r-R_{\rm esc})^{2}/R_d^{2}}-e^{-(r+R_{\rm esc})^{2}/R_d^{2}}\right]$",
    "eq_wall": r"$\ell=\min\,(\kappa R,\;L_1-R)$",
    "eq_pbr1": r"$p_{\rm br,1}=p_{\rm knee}\left[\frac{L_1}{(1+\kappa)\,R_{\rm Sed}}\right]^{-\alpha}$",
}


def render_eqs():
    for name, tex in EQS.items():
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.text(0, 0, tex, fontsize=30, color=INK)
        fig.savefig(os.path.join(OUT, name + ".png"), dpi=200, bbox_inches="tight", pad_inches=0.06,
                    transparent=True)
        plt.close(fig)


# ---------------------------------------------------------------- figures
def fig_phases():
    """R(t) with phase slopes m = 1, 2/5, 2/7; t_ST = 250 yr, t_rad = 3e4 yr (n = 1)."""
    t = np.logspace(0.5, 5.6, 400)
    tST, trad = 250.0, 3e4
    R = np.where(t < tST, (t / tST), (t / tST) ** 0.4)
    Rrad = (trad / tST) ** 0.4
    R = np.where(t > trad, Rrad * (t / trad) ** (2 / 7), R)
    fig, ax = plt.subplots(figsize=(9, 5.6))
    ax.loglog(t, R * 2.0, color=BLUE, lw=3.5)
    ax.axvline(tST, color=GREY, ls=":", lw=1.5)
    ax.axvline(trad, color=GREY, ls=":", lw=1.5)
    ax.text(20, 0.5, "free expansion\n$m=1$", ha="center")
    ax.text(2.2e3, 4.0, "Sedov–Taylor\n$m=2/5$", ha="center")
    ax.text(1.4e5, 60, "radiative\n$m\\approx2/7$", ha="center")
    ax.set_xlabel("age  t  (yr)")
    ax.set_ylabel("shock radius  R  (pc)")
    ax.set_title(r"$m\equiv d\ln R/d\ln t,\;\;u=m\,R/t$", fontsize=18, loc="left")
    ax.set_ylim(0.05, 200)
    save(fig, "fig_phases.png")


def fig_dsa():
    """Cartoon: shock at x=0, upstream (left) fast flow, downstream (right) slow, particle zig-zag."""
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.axis("off")
    ax.set_xlim(-5, 5); ax.set_ylim(-2.6, 2.6)
    ax.axvspan(0, 5, color=BLUE, alpha=0.10, lw=0)
    ax.plot([0, 0], [-2.4, 2.4], color=BLUE, lw=5)
    ax.text(-2.6, 2.15, "upstream", ha="center", fontsize=19)
    ax.text(2.6, 2.15, "downstream (shocked)", ha="center", fontsize=19)
    for y in (-1.6, 1.6):
        ax.add_patch(FancyArrowPatch((-4.5, y), (-2.5, y), arrowstyle="-|>", mutation_scale=26, lw=3, color=GREY))
        ax.add_patch(FancyArrowPatch((1.5, y), (2.3, y), arrowstyle="-|>", mutation_scale=22, lw=3, color=GREY))
    ax.text(-3.5, -2.05, "$u_1$", ha="center", fontsize=22, color=GREY)
    ax.text(1.9, -2.05, "$u_2=u_1/4$", ha="center", fontsize=22, color=GREY)
    rng = np.random.default_rng(3)
    x, y = [-0.3], [0.0]
    for k in range(90):
        x.append(x[-1] + rng.normal(0.02, 0.32)); y.append(y[-1] + rng.normal(0, 0.18))
        x[-1] = np.clip(x[-1], -2.2, 2.5); y[-1] = np.clip(y[-1], -1.1, 1.1)
    x.append(4.4); y.append(y[-1] - 0.2)
    ax.plot(x, y, color=ORANGE, lw=2, alpha=0.9)
    ax.plot(x[0], y[0], "o", color=ORANGE, ms=10)
    ax.text(4.5, y[-1] - 0.55, "advected\naway", color=ORANGE, ha="center", fontsize=16)
    ax.text(-2.4, -0.2, "scattering\ncentres", color=GREY, fontsize=15, ha="center")
    save(fig, "fig_dsa.png")


def fig_cr_spectrum():
    """Schematic all-particle spectrum E^2.7 J: E^-2.7 to knee (3 PeV), E^-3.1 to ankle (3 EeV)."""
    E = np.logspace(0, 11, 500)  # GeV
    Ek, Ea = 3e6, 3e9
    J = np.where(E < Ek, (E / Ek) ** -2.7, (E / Ek) ** -3.1)
    J = np.where(E > Ea, (Ea / Ek) ** -3.1 * (E / Ea) ** -2.6, J)
    lowE = 1 / (1 + (3 / E) ** 1.5)  # solar modulation-ish turnover
    fig, ax = plt.subplots(figsize=(9, 5.6))
    ax.loglog(E, J * lowE * E ** 2.7 / Ek ** 2.7, color=INK, lw=3.5)
    ax.annotate("knee\n~3 PeV", (Ek, 1), (Ek / 30, 0.15), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2),
                color=ORANGE, ha="center")
    ax.annotate("ankle", (Ea, (Ea / Ek) ** -0.4), (Ea * 8, 0.12), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=2),
                color=GREY, ha="center")
    ax.text(30, 1.35, r"$\propto E^{-2.7}$", fontsize=22)
    ax.axvspan(1, Ek, color=BLUE, alpha=0.08, lw=0)
    ax.text(300, 0.04, "Galactic: SNRs?", color=BLUE, ha="center", fontsize=18)
    ax.set_xlabel("energy  E  (GeV)"); ax.set_ylabel(r"$E^{2.7}\,J(E)$  (arb.)")
    ax.set_ylim(0.02, 3)
    ax.text(1.2, 0.022, "schematic", color=GREY, fontsize=13)
    save(fig, "fig_cr_spectrum.png")


def fig_emax_t():
    """E_max(t): age-limited rise ~t (free exp.), peak at t_Sed=300 yr, then t^-2.6 fall (parametrised)."""
    t = np.logspace(1, 5, 400)
    tS, Ek = 300.0, 3e6
    E = np.where(t < tS, Ek * (t / tS), Ek * (t / tS) ** -2.6)
    E = np.maximum(E, 1.0)
    fig, ax = plt.subplots(figsize=(9, 5.6))
    ax.fill_between(t, E, 1e8, where=t >= tS, color=ORANGE, alpha=0.18, lw=0)
    ax.fill_between(t, 1, E, color=BLUE, alpha=0.10, lw=0)
    ax.loglog(t, E, color=BLUE, lw=3.5)
    ax.axhline(Ek, color=GREY, ls=":", lw=1.4)
    ax.text(20, 1e2, "confined\n$E<E_{\\max}(t)$", color=BLUE, fontsize=18)
    ax.text(3e3, 2e5, "escaped", color=ORANGE, fontsize=22, weight="bold")
    ax.text(35, 3.5e5, "age-limited\nrise", color=INK, fontsize=15)
    for tt in (1e3, 3e3, 1e4):
        e0 = Ek * (tt / tS) ** -2.6
        ax.add_patch(FancyArrowPatch((tt, e0 * 1.3), (tt * 1.9, e0 * 6), arrowstyle="-|>", mutation_scale=18,
                                     lw=2, color=ORANGE))
    ax.text(5e3, 1e5 * 6, r"$E_{\max}\propto t^{-\nu}$", fontsize=20, color=INK)
    ax.set_xlabel("age  t  (yr)"); ax.set_ylabel("proton energy  E  (GeV)")
    ax.set_ylim(1, 3e7)
    ax.text(12, 1.3, "illustrative: $t_{\\rm Sed}=300$ yr, $\\nu=2.6$", color=GREY, fontsize=13)
    save(fig, "fig_emax_t.png")


def gamma_from_protons(Eg, Jp):
    """delta-function approximation (Aharonian & Atoyan 2000): q_pi(E_pi) ∝ Jp(m_p + E_pi/K)/K, K=0.17.
    q_g(E) = 2 ∫_{Emin} q_pi / sqrt(E_pi^2 - m_pi^2) dE_pi. Shape only; not accurate near threshold."""
    mp, mpi, K = 0.938, 0.135, 0.17
    out = []
    for e in Eg:
        emin = e + mpi ** 2 / (4 * e)
        val, _ = quad(lambda lx: (lambda ep: Jp(mp + ep / K) / K / np.sqrt(ep ** 2 - mpi ** 2) * ep)(np.exp(lx)),
                      np.log(emin), np.log(1e6), limit=200)
        out.append(2 * val)
    return np.array(out)


def fig_pion():
    """Protons: E^-2.3 vs broken (2.0 → 2.8 at 30 GeV); gamma via delta approx. Shape only."""
    def Jpl(E):
        return np.where(E > 1.3, (E) ** -2.3, 0.0)
    Ebr = 30.0
    def Jbr(E):
        return np.where(E > 1.3, np.where(E < Ebr, E ** -2.0, Ebr ** 0.8 * E ** -2.8), 0.0)
    Eg = np.logspace(-1.7, 3, 90)
    fig, ax = plt.subplots(figsize=(9, 5.6))
    for J, c, lab in ((Jpl, GREY, "protons $\\propto E^{-2.3}$"), (Jbr, ORANGE, "protons with a break at $E_{p,\\rm br}=30$ GeV")):
        q = gamma_from_protons(Eg, J)
        y = Eg ** 2 * q
        ax.loglog(Eg, y / y.max(), color=c, lw=3.2, label=lab)
    ax.axvline(0.0675, color=BLUE, ls=":", lw=1.5)
    ax.text(0.072, 0.03, "$m_\\pi c^2/2$", color=BLUE, fontsize=16)
    ax.annotate("$E_{\\gamma,\\rm br}\\sim0.1\\,E_{p,\\rm br}$", (3, 0.55), (25, 1.3),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2), color=ORANGE, fontsize=18)
    ax.text(0.03, 0.5, "pion\nbump", fontsize=18, color=INK)
    ax.set_ylim(0.02, 3); ax.set_xlim(0.02, 1e3)
    ax.set_xlabel("γ-ray energy  $E_\\gamma$  (GeV)"); ax.set_ylabel(r"$E_\gamma^{2}\,dN/dE_\gamma$  (arb.)")
    ax.legend(frameon=False, fontsize=14, loc="lower right")
    ax.text(0.022, 0.022, "δ-function approximation, shape only", color=GREY, fontsize=12)
    save(fig, "fig_pion.png")


def fig_spheres():
    """Diffusion spheres R_d(E) around a source at three energies; cloud at distance d."""
    fig, ax = plt.subplots(figsize=(8, 6.4))
    ax.set_aspect("equal"); ax.axis("off")
    for r, E, a in ((3.2, "100 TeV", 0.10), (2.0, "10 TeV", 0.16), (1.0, "1 TeV", 0.26)):
        ax.add_patch(Circle((0, 0), r, color=ORANGE, alpha=a, lw=0))
        ax.add_patch(Circle((0, 0), r, fill=False, color=ORANGE, lw=1.6))
        ax.text(r * 0.70, r * 0.72, E, color=ORANGE, fontsize=17)
    ax.add_patch(Circle((0, 0), 0.25, color=BLUE))
    ax.text(0, -0.65, "SNR", ha="center", color=BLUE, fontsize=17)
    cl = np.array([2.55, -1.2])
    ax.add_patch(Circle(cl, 0.42, color=GREEN))
    ax.text(cl[0], cl[1] - 0.8, "cloud", ha="center", color=GREEN, fontsize=17)
    ax.annotate("", cl, (0, 0), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4))
    ax.text(1.4, -0.35, "$d$", fontsize=20)
    ax.text(-3.4, 3.3, r"$R_d=\sqrt{4D(E)\,\Delta t}$", fontsize=20)
    ax.set_xlim(-3.6, 3.6); ax.set_ylim(-3.6, 3.7)
    save(fig, "fig_spheres.png")


def fig_g09():
    """Gabici+09-style spectrum at a cloud: impulsive release at t_esc(E), point source, E^-2 escaped,
    W=1e50 erg, D=1e28 (E/10 GeV)^0.5, E_max=3 PeV (t/300 yr)^-2.5, d=100 pc; plus CR sea E^-2.75."""
    pc, yr = 3.086e18, 3.156e7
    E = np.logspace(0, 6.3, 300)  # GeV
    tS, Ek, nu = 300.0, 3e6, 2.5
    tesc = tS * (E / Ek) ** (-1 / nu)
    D = 1e28 * (E / 10) ** 0.5
    E2N = 1e50 * 624.15 / np.log(Ek / 1.0)  # GeV
    d = 100 * pc
    sea = 2e-10 * (E / 10) ** -0.75  # GeV cm^-3 per lnE, rough local level
    fig, ax = plt.subplots(figsize=(9, 5.6))
    cols = ["#E9A27A", "#D9692A", "#A9471A", "#6E2C0E"]
    for t, c in zip((2e3, 5e3, 1e4, 3e4), cols):
        dt = np.clip(t - tesc, 1e-3, None) * yr
        Rd = np.sqrt(4 * D * dt)
        f = np.where(t > tesc, E2N / (np.pi ** 1.5 * Rd ** 3) * np.exp(-(d / Rd) ** 2), 0)
        ax.loglog(E, (f + sea) / 1e-10, color=c, lw=3, label=f"{t/1e3:g} kyr")
    ax.loglog(E, sea / 1e-10, color=GREY, lw=2, ls="--", label="CR sea")
    ax.set_ylim(3e-3, 30); ax.set_xlim(1, 2e6)
    ax.set_xlabel("proton energy  E  (GeV)"); ax.set_ylabel(r"$E^{2}f$ at cloud  (arb.)")
    ax.legend(frameon=False, fontsize=14, title="age, $d=100$ pc", title_fontsize=14)
    ax.text(1.2, 3.6e-3, "illustrative, after Gabici+ 2009", color=GREY, fontsize=12)
    save(fig, "fig_g09.png")


def fig_o11():
    """Left: geometry (SNR shell inside wind cavity of radius L1, cloud wall). Right: convex escaped spectrum."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 5.6), gridspec_kw=dict(width_ratios=[1, 1.25]))
    a1.set_aspect("equal"); a1.axis("off")
    a1.add_patch(Circle((0, 0), 3.4, color=GREEN, alpha=0.35, lw=0))
    a1.add_patch(Circle((0, 0), 2.6, color="#F6F4EE", lw=0))
    a1.add_patch(Circle((0, 0), 2.6, fill=False, color=GREEN, lw=2))
    a1.add_patch(Circle((0, 0), 1.7, color=BLUE, alpha=0.12, lw=0))
    a1.add_patch(Circle((0, 0), 1.7, fill=False, color=BLUE, lw=3))
    a1.add_patch(Circle((0, 0), 1.95, fill=False, color=ORANGE, lw=1.5, ls="--"))
    a1.annotate("", (2.6, 0), (0, 0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))
    a1.text(1.9, 0.15, "$L_1$", fontsize=19)
    a1.text(0, -0.5, "$R$", fontsize=19, color=BLUE, ha="center")
    a1.text(0, 2.95, "molecular cloud wall", ha="center", color=GREEN, fontsize=15)
    a1.text(-2.2, -1.95, "wind\ncavity", ha="center", color=GREY, fontsize=14)
    a1.text(1.0, -2.05, "escape\nboundary", ha="left", color=ORANGE, fontsize=14)
    a1.set_xlim(-3.6, 3.6); a1.set_ylim(-3.6, 3.6)
    p = np.logspace(0, 5, 200); pb = 60.0
    s, s2 = 2.0, 2.7
    y = np.where(p < pb, (p / pb) ** -s, (p / pb) ** -s2) * p ** 2
    a2.loglog(p, y / y.max(), color=ORANGE, lw=3.5)
    a2.axvline(pb, color=GREY, ls=":", lw=1.5)
    a2.text(pb * 1.15, 1.25, "$p_{\\rm br,1}$", fontsize=19)
    a2.text(3, 0.55, "$p^{-s}$  (released\ntogether at the wall)", fontsize=15)
    a2.text(500, 0.25, "$p^{-(s+\\beta/\\alpha)}$", fontsize=17)
    a2.set_ylim(1e-2, 2); a2.set_xlabel("proton momentum  p  (GeV/c)"); a2.set_ylabel(r"$p^{2}N_{\rm esc}$  (arb.)")
    a2.text(1.1, 1.15e-2, "schematic, after Ohira+ 2011", color=GREY, fontsize=12)
    save(fig, "fig_o11.png")


if __name__ == "__main__":
    render_eqs()
    fig_phases(); fig_dsa(); fig_cr_spectrum(); fig_emax_t(); fig_pion(); fig_spheres(); fig_g09(); fig_o11()
    print("written to", os.path.abspath(OUT))


def fig_o11_geom():
    """Geometry-only panel of fig_o11 (added 2026-12-07 for the revised Ohira slide)."""
    fig, a1 = plt.subplots(figsize=(6, 6))
    a1.set_aspect("equal"); a1.axis("off")
    a1.add_patch(Circle((0, 0), 3.4, color=GREEN, alpha=0.35, lw=0))
    a1.add_patch(Circle((0, 0), 2.6, color="#F4F1EA", lw=0))
    a1.add_patch(Circle((0, 0), 2.6, fill=False, color=GREEN, lw=2))
    a1.add_patch(Circle((0, 0), 1.7, color=BLUE, alpha=0.12, lw=0))
    a1.add_patch(Circle((0, 0), 1.7, fill=False, color=BLUE, lw=3))
    a1.add_patch(Circle((0, 0), 1.95, fill=False, color=ORANGE, lw=1.8, ls="--"))
    a1.annotate("", (2.6, 0), (0, 0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))
    a1.text(1.9, 0.15, "$L_1$", fontsize=22)
    a1.text(0, -0.5, "$R$", fontsize=22, color=BLUE, ha="center")
    a1.text(0, 2.9, "molecular cloud wall", ha="center", color=GREEN, fontsize=17)
    a1.text(-2.15, -1.95, "wind\ncavity", ha="center", color=GREY, fontsize=16)
    a1.text(0.9, -1.25, "escape\nboundary", ha="left", color=ORANGE, fontsize=16)
    a1.set_xlim(-3.6, 3.6); a1.set_ylim(-3.6, 3.6)
    save(fig, "fig_o11_geom.png")


if __name__ == "__main__":
    fig_o11_geom()
