"""Seminar deck, revision 1 (2026-12-07): equation images and new schematic figures.

All figures are ILLUSTRATIVE schematics (no data, no fits).
Run:  /Users/vdk/miniforge3/bin/python -I scripts/seminar_slides_figures_v2.py
Output: figures/seminar_2026-12-08/v2/
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "figures", "seminar_2026-12-08", "v2")
RAW = os.path.join(HERE, "..", "data", "raw")
os.makedirs(OUT, exist_ok=True)

INK, GREY, BLUE, ORANGE, GREEN = "#16202F", "#7C8596", "#2A62A0", "#C9571F", "#2A7A61"
BG_ALT = "#E7E1D3"
plt.rcParams.update({
    "font.size": 17, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "text.color": INK, "axes.linewidth": 1.3, "mathtext.fontset": "cm", "savefig.transparent": True,
    "axes.spines.top": False, "axes.spines.right": False,
})


def save(fig, name, **kw):
    fig.savefig(os.path.join(OUT, name), dpi=200, bbox_inches=kw.pop("bbox", "tight"), pad_inches=0.08, **kw)
    plt.close(fig)


# ------------------------------------------------------------------ equations
EQS = {
    # SNR phases
    "eq_ed": r"$R\simeq v_{\rm ej}\,t,\qquad v_{\rm ej}=\sqrt{2E/M_{\rm ej}}\approx10^{4}\,{\rm km\,s^{-1}}$",
    "eq_ed_end": r"$\frac{4\pi}{3}\rho R^{3}=M_{\rm ej}\;\;\Rightarrow\;\;t_{\rm ST}\approx250\,{\rm yr}$",
    "eq_sedov": r"$R=1.15\left(\frac{E\,t^{2}}{\rho}\right)^{1/5},\qquad u=\frac{2}{5}\,\frac{R}{t}$",
    "eq_rad": r"$R\propto t^{2/7},\qquad t_{\rm rad}\approx3\times10^{4}\,{\rm yr}\;\;(n=1\,{\rm cm^{-3}})$",
    # confinement and limits
    "eq_prec2": r"$\ell_{\rm prec}=\frac{D(E)}{u}\;\propto\;\frac{E}{B\,u}$",
    "eq_esccond": r"$\frac{D(E)}{u}\;>\;\kappa R\quad\Rightarrow\quad{\rm escape}$",
    "eq_tacc": r"$t_{\rm acc}\approx\frac{20\,D(E)}{u^{2}}\;\propto\;E$",
    "eq_age": r"$E_{\rm age}=\frac{3}{20}\,\frac{e\,B\,u^{2}\,t}{c}$",
    "eq_esc": r"$E_{\rm esc}=3\,\frac{e\,B\,\kappa R\,u}{c}$",
    "eq_min": r"$E_{\max}=\min\,(E_{\rm age},\,E_{\rm esc})$",
    "eq_param": r"$E_{\max}=E_{\rm knee}\left(\frac{t}{t_{\rm ST}}\right)^{-\nu}$",
    "eq_tesc": r"$t_{\rm esc}(E)=t_{\rm ST}\left(\frac{E}{E_{\rm knee}}\right)^{-1/\nu}$",
    # leaky box
    "eq_lb1": r"$\frac{dN}{dt}=Q(E)-\frac{N(E)}{\tau_{\rm esc}(E)}$",
    "eq_lb2": r"$\frac{dN}{dt}=0\;\;\Rightarrow\;\;N(E)=Q(E)\,\tau_{\rm esc}(E)$",
    "eq_lb3": r"$\tau_{\rm esc}\sim\frac{H^{2}}{D(E)}\;\propto\;E^{-\delta},\qquad\delta\approx0.3\!-\!0.6$",
    "eq_lb4": r"$Q\propto E^{-s_{\rm src}}\;\;\Rightarrow\;\;N\propto E^{-(s_{\rm src}+\delta)}$",
    "eq_lb5": r"$s_{\rm src}=2.7-\delta\approx2.1\!-\!2.4\qquad{\rm but}\qquad s_{\rm DSA}=2.0$",
    # escaped spectrum
    "eq_es1": r"$W_{\rm CR}\approx\xi\,\rho\,u^{2}R^{3}\;\propto\;E_{\rm SN}={\rm const}\quad({\rm Sedov})$",
    "eq_es2": r"$E^{2}N_{\rm esc}(E)\approx\frac{W_{\rm CR}}{\ln(E_{\max}/E_{\min})}={\rm const}$",
    "eq_es3": r"$N_{\rm esc}(E)\;\propto\;E^{-2}$",
    "eq_es4": r"$N_{\rm in}(p)\propto K\,p^{-s},\qquad K\propto R^{\,\beta},\qquad p_{\max}\propto R^{-\alpha}$",
    "eq_es5": r"$N_{\rm esc}(p)\;\propto\;p^{-(s+\beta/\alpha)}$",
    # pions and clouds
    "eq_pion": r"$p+p\;\to\;\pi^{0}+X,\qquad\pi^{0}\to\gamma+\gamma$",
    "eq_pion2": r"$E_\gamma=\frac{m_\pi c^{2}}{2}\approx67.5\,{\rm MeV}\;\;(\pi^0\;{\rm rest\;frame})$",
    "eq_pion3": r"$E_\gamma\approx0.1\,E_p$",
    "eq_cloud": r"$F_\gamma\;\propto\;\frac{M_{\rm cl}}{d^{2}}\;w_{\rm CR}$",
    "eq_tpp": r"$\tau_{pp}\approx6\times10^{5}\left(\frac{n}{100\,{\rm cm^{-3}}}\right)^{-1}{\rm yr}$",
    "eq_tdiff": r"$\tau_{\rm diff}\approx\frac{R_{\rm cl}^{2}}{6D}\;\ll\;\tau_{pp}$",
    # models
    "eq_green": r"$f(r,E,t)=\frac{N(E)}{\pi^{3/2}R_d^{3}}\;e^{-r^{2}/R_d^{2}}$",
    "eq_rd": r"$R_d=\sqrt{4\,D(E)\,\Delta t},\qquad D(E)=D_0\,(E/10\,{\rm GeV})^{\delta}$",
    "eq_g09": r"$f_{\rm cl}\propto\frac{N_{\rm esc}(E)}{R_d^{3}}\propto E^{-s_{\rm esc}-3\delta/2}$",
    "eq_elow": r"$E_{\rm low}:\;\;R_d(E)=d\;\;\Rightarrow\;\;E_{\rm low}=10\,{\rm GeV}\left(\frac{d^{2}}{4D_0\,\Delta t}\right)^{1/\delta}$",
    "eq_shell": r"$f\propto\frac{N}{R_d\,R_{\rm esc}\,r}\left[e^{-(r-R_{\rm esc})^{2}/R_d^{2}}-e^{-(r+R_{\rm esc})^{2}/R_d^{2}}\right]$",
    "eq_shell_ds": r"$R_d\ll R_{\rm esc}:\;f\propto E^{-(s+\delta/2)}\qquad R_d\gg R_{\rm esc}:\;f\propto E^{-(s+3\delta/2)}$",
    "eq_wall": r"$\ell=\min\,(\kappa R,\;L_1-R)$",
    "eq_pbr1": r"$p_{\rm br,1}=p_{\rm knee}\left[\frac{L_1}{(1+\kappa)\,R_{\rm ST}}\right]^{-\alpha}$",
    "eq_ds_wall": r"$\Delta s=\frac{\beta}{\alpha}\approx\frac{1.2}{6.5}\approx0.2$",
    "eq_bohm": r"$D_{\rm Bohm}=\frac{1}{3}\,r_g\,c\;\approx\;3\times10^{22}\,\frac{E/{\rm GeV}}{B/\mu{\rm G}}\;{\rm cm^2\,s^{-1}}$",
}


def render_eqs():
    for name, tex in EQS.items():
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.text(0, 0, tex, fontsize=30, color=INK)
        fig.savefig(os.path.join(OUT, name + ".png"), dpi=200, bbox_inches="tight", pad_inches=0.06, transparent=True)
        plt.close(fig)


# ------------------------------------------------------------------ phase stepper
def r_of_t(t):
    tST, trad = 250.0, 3e4
    R = np.where(t < tST, (t / tST), (t / tST) ** 0.4)
    Rrad = (trad / tST) ** 0.4
    return np.where(t > trad, Rrad * (t / trad) ** (2 / 7), R) * 2.0


def fig_phase_steps():
    """Four images with identical axes: base, and each phase highlighted. Opaque background so they stack."""
    t = np.logspace(0.5, 5.6, 400)
    bands = [(10 ** 0.5, 250, "free expansion", "$m=1$", BLUE), (250, 3e4, "Sedov–Taylor", "$m=2/5$", ORANGE),
             (3e4, 10 ** 5.6, "radiative", r"$m\approx2/7$", GREEN)]
    for k in range(4):
        fig = plt.figure(figsize=(9, 6), facecolor=BG_ALT)
        ax = fig.add_axes([0.12, 0.14, 0.84, 0.80], facecolor=BG_ALT)
        for j, (a, b, name, m, c) in enumerate(bands):
            on = (k == j + 1)
            if on:
                ax.axvspan(a, b, color=c, alpha=0.16, lw=0)
            ax.text(np.sqrt(a * b), 120, name, ha="center", fontsize=16 if not on else 18,
                    color=c if on else GREY, weight="bold" if on else "normal")
            ax.text(np.sqrt(a * b), 60, m, ha="center", fontsize=17, color=c if on else GREY)
        ax.loglog(t, r_of_t(t), color=INK, lw=3.2)
        if k > 0:
            a, b, _, _, c = bands[k - 1]
            tt = np.logspace(np.log10(a), np.log10(b), 100)
            ax.loglog(tt, r_of_t(tt), color=bands[k - 1][4], lw=6)
        for x in (250, 3e4):
            ax.axvline(x, color=GREY, ls=":", lw=1.4)
        ax.set_xlabel("age  t  (yr)"); ax.set_ylabel("shock radius  R  (pc)")
        ax.set_ylim(0.05, 300); ax.set_xlim(10 ** 0.5, 10 ** 5.6)
        fig.savefig(os.path.join(OUT, f"fig_phase_{k}.png"), dpi=200, facecolor=BG_ALT, transparent=False)
        plt.close(fig)


# ------------------------------------------------------------------ how steep
def fig_nu_compare():
    """E_max(t) in the Sedov phase for different B assumptions (normalised at t_ST) vs the model law."""
    t = np.logspace(np.log10(250), np.log10(3e4), 200)
    x = t / 250
    fig, ax = plt.subplots(figsize=(10, 6))
    cases = [(0.2, "B constant", "#9AA3B2"), (0.8, r"$B^2\propto\rho u^2$", "#6E8FB8"),
             (1.1, r"$B^2\propto\rho u^3$ (Bell), Bohm", BLUE), (2.0, "Bell saturation, quasilinear", "#1C3F6B")]
    for nu, lab, c in cases:
        ax.loglog(t, 3e6 * x ** -nu, color=c, lw=3, label=fr"{lab}:  $\nu={nu:g}$")
    ax.fill_between(t, 3e6 * x ** -2.8, 3e6 * x ** -2.5, color=ORANGE, alpha=0.25, lw=0)
    ax.loglog(t, 3e6 * x ** -2.6, color=ORANGE, lw=3.5, ls="--", label=r"escape models need $\nu\approx2.5\!-\!2.8$")
    ax.axhline(1, color=GREY, ls=":", lw=1.4)
    ax.text(2.9e4, 1.4, "1 GeV", color=GREY, fontsize=15, ha="right")
    ax.set_xlabel("age  t  (yr)"); ax.set_ylabel(r"$E_{\max}$  (GeV)")
    ax.set_ylim(1e-3, 1e7)
    ax.legend(frameon=False, fontsize=14, loc="lower left", bbox_to_anchor=(0.0, 0.08))
    ax.text(3e4, 4e6, r"$E_{\max}\propto t^{-\nu}$, Sedov phase" + "\nnormalised to 3 PeV at " + r"$t_{\rm ST}$", ha="right", va="top", fontsize=14, color=GREY)
    save(fig, "fig_nu_compare.png")


# ------------------------------------------------------------------ break icons
def icon(name, kind):
    E = np.logspace(0, 5, 300)
    fig, ax = plt.subplots(figsize=(3.4, 2.3))
    if kind == "cutoff":
        y = E ** -0.2 * np.exp(-E / 3e3)
    elif kind == "concave":
        sea = E ** -0.75
        bump = 30 * (E / 3e3) ** -0.8 * np.exp(-(3e3 / E) ** 1.5)
        y = sea + bump * 1e-2
    elif kind == "wall":
        y = np.where(E < 300, 1.0, (E / 300) ** -0.5)
    elif kind == "contact":
        y = np.where(E < 300, 1.0, 0.08 * (E / 300) ** -0.5)
    elif kind == "dsone":
        y = np.where(E < 300, 1.0, (E / 300) ** -1.0)
    elif kind == "geometry":
        y = np.where(E < 30, 1.0, np.where(E < 1e3, (E / 30) ** -0.25, (1e3 / 30) ** -0.25 * (E / 1e3) ** -0.75))
    ax.loglog(E, y / y.max(), color=ORANGE, lw=3)
    ax.set_xticks([]); ax.set_yticks([]); ax.minorticks_off()
    ax.set_xlabel("E", fontsize=15); ax.set_ylabel(r"$E^2 N$", fontsize=15)
    ax.set_ylim(1e-3 if kind != "contact" else 1e-3, 3)
    save(fig, f"icon_{name}.png")


# ------------------------------------------------------------------ how each model makes Δs
def fig_ds_models():
    E = np.logspace(0, 6, 400)
    fig, axs = plt.subplots(1, 3, figsize=(16, 5))
    # G09: concave at cloud
    sea = E ** -0.75
    bump = 40 * (E / 1e4) ** -0.75 * np.exp(-(1e4 / E) ** 2)
    axs[0].loglog(E, sea, color=GREY, ls="--", lw=2); axs[0].loglog(E, sea + bump * 1e-2, color=ORANGE, lw=3)
    axs[0].set_title("Gabici+ 2009: distant cloud", fontsize=17, loc="left")
    axs[0].annotate(r"$E_{\rm low}$: not arrived yet", (2.5e3, 0.08), (8, 0.004), fontsize=14,
                    arrowprops=dict(arrowstyle="-|>", color=INK))
    axs[0].text(5e4, 0.3, r"$s_{\rm esc}+\frac{3\delta}{2}$", fontsize=17)
    axs[0].text(2, 1.5, "CR sea", color=GREY, fontsize=14)
    # O11: convex broken PL
    y = np.where(E < 1e2, 1, (E / 1e2) ** -0.2)
    y = np.where(E < 1e4, y, (1e2 / 1e2) * (1e4 / 1e2) ** -0.2 * (E / 1e4) ** -0.75)
    axs[1].loglog(E, y, color=ORANGE, lw=3)
    axs[1].axvline(1e2, color=GREY, ls=":"); axs[1].axvline(1e4, color=GREY, ls=":")
    axs[1].text(1.2e2, 1.6, r"$p_{\rm br,1}$ (wall)", fontsize=14); axs[1].text(1.2e4, 1.6, r"$p_{\rm br,ext}$", fontsize=14)
    axs[1].text(3e2, 0.15, r"$\Delta s=\beta/\alpha$", fontsize=16); axs[1].text(2e4, 0.03, r"$+\,\delta$ (geometry)", fontsize=16)
    axs[1].set_title("Ohira+ 2011: cavity wall + shell", fontsize=17, loc="left")
    # Celli: confined + escaped inside SNR
    y = np.where(E < 3e2, 1, (E / 3e2) ** -1.0)
    axs[2].loglog(E, y, color=ORANGE, lw=3); axs[2].axvline(3e2, color=GREY, ls=":")
    axs[2].text(3.5e2, 1.6, r"$p_{\max}(t_{\rm age})$", fontsize=14)
    axs[2].text(2, 0.3, "confined", fontsize=15, color=BLUE)
    axs[2].text(4.5e3, 0.2, "escaped but\nstill nearby:\nslope set by $\\nu$, $\\delta$", fontsize=14, color=ORANGE)
    axs[2].set_title("Celli+ 2019: gas around the SNR", fontsize=17, loc="left")
    for a in axs:
        a.set_ylim(1e-3, 4); a.set_xticks([]); a.set_yticks([]); a.minorticks_off()
        a.set_xlabel("proton energy", fontsize=15); a.set_ylabel(r"$E^2 N$", fontsize=15)
    fig.tight_layout()
    save(fig, "fig_ds_models.png")


# ------------------------------------------------------------------ leaky box
def fig_leaky_box():
    fig, ax = plt.subplots(figsize=(8, 4.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    ax.add_patch(FancyBboxPatch((1.5, 1.2), 7, 3.2, boxstyle="round,pad=0.1,rounding_size=0.6", fc=BLUE, alpha=0.12, ec=BLUE, lw=2))
    ax.text(5, 4.0, "Galaxy: CR halo of height H", ha="center", fontsize=17, color=BLUE)
    rng = np.random.default_rng(2)
    ax.scatter(rng.uniform(2.2, 7.8, 40), rng.uniform(1.6, 3.6, 40), s=12, color=ORANGE)
    for x in (3.0, 5.0, 7.0):
        ax.add_patch(FancyArrowPatch((x, 5.6), (x, 4.6), arrowstyle="-|>", mutation_scale=22, lw=2.5, color=INK))
    ax.text(5, 5.75, "sources inject  Q(E)", ha="center", fontsize=16)
    for x in (1.6, 8.4):
        ax.add_patch(FancyArrowPatch((x, 1.6), (x + (0.9 if x > 5 else -0.9), 0.9), arrowstyle="-|>", mutation_scale=22, lw=2.5, color=ORANGE))
    ax.text(5, 0.35, r"leak out after $\tau_{\rm esc}(E)$: faster at high E", ha="center", fontsize=16, color=ORANGE)
    save(fig, "fig_leaky_box.png")


# ------------------------------------------------------------------ open questions
def fig_open_questions():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(15, 5.5))
    t = np.logspace(np.log10(250), 5, 200); x = t / 250
    a1.fill_between(t, 3e6 * x ** -2.0, 3e6 * x ** -0.2, color=BLUE, alpha=0.18, lw=0)
    a1.loglog(t, 3e6 * x ** -2.6, color=ORANGE, lw=3, ls="--")
    a1.text(400, 3e2, "what turbulence physics\nallows ($\\nu$ = 0.2–2)", color=BLUE, fontsize=15)
    a1.text(3e3, 1e3 * 0.02, "what the models\nassume ($\\nu\\approx2.6$)", color=ORANGE, fontsize=15)
    a1.text(1.5e4, 3e5, "?", fontsize=60, color=INK, alpha=0.5)
    a1.set_xlabel("age (yr)"); a1.set_ylabel(r"$E_{\max}$ (GeV)"); a1.set_ylim(1, 1e7)
    a1.set_title("1. How fast does the shock let go?", loc="left", fontsize=18)
    r = np.logspace(-0.3, 2.3, 200)
    lo = np.where(r < 1, 1e24, 1e24 * r ** 3); lo = np.minimum(lo, 1e28)
    a2.fill_between(r, lo, 1e28, color=GREEN, alpha=0.18, lw=0)
    a2.loglog(r, np.full_like(r, 1e28), color=GREY, lw=2, ls="--"); a2.text(40, 1.6e28, "Galactic average", color=GREY, fontsize=14)
    a2.axvline(1, color=BLUE, lw=3); a2.text(1.1, 3e23, "shock", color=BLUE, fontsize=15)
    a2.text(3, 1e26, "self-confined?\nTeV halos say D is\n100× lower here", color=GREEN, fontsize=15)
    a2.text(30, 2e25, "?", fontsize=60, color=INK, alpha=0.5)
    a2.set_xlabel(r"distance from the SNR centre  $r/R$"); a2.set_ylabel(r"$D$ at 10 GeV (cm$^2$/s)")
    a2.set_ylim(1e23, 1e29)
    a2.set_title("2. How fast do the escaped CRs spread?", loc="left", fontsize=18)
    fig.tight_layout()
    save(fig, "fig_open_questions.png")


# ------------------------------------------------------------------ take-home
def fig_takeaway():
    fig, ax = plt.subplots(figsize=(10, 5.6))
    fig.patch.set_alpha(0)
    E = np.logspace(0, 5, 300)
    y = np.where(E < 50, (E / 50) ** 0.0, (E / 50) ** -0.8)
    c = "#F4F1EA"
    ax.loglog(E, y, color="#E88A4F", lw=4)
    ax.axvline(50, color="#B9C4D6", ls=":", lw=2)
    for s in ax.spines.values():
        s.set_color(c)
    ax.tick_params(colors=c); ax.set_xticks([]); ax.set_yticks([]); ax.minorticks_off()
    ax.set_xlabel("proton energy", color=c, fontsize=18); ax.set_ylabel(r"$E^2 N$ at the cloud", color=c, fontsize=18)
    ax.text(60, 1.5, "the break", color=c, fontsize=20)
    for (txt, xy) in [("when it was released:\nmaximum energy vs age", (3.5e3, 1.15)), ("how far it travelled:\nD around the remnant", (3.5e3, 0.33)),
                      ("where the gas is:\ncloud contact, cavity", (3.5e3, 0.095))]:
        ax.annotate(txt, (55, 0.9), xy, color=c, fontsize=16, arrowprops=dict(arrowstyle="-|>", color="#B9C4D6", lw=1.5))
    ax.set_ylim(5e-3, 3)
    save(fig, "fig_takeaway.png")


# ------------------------------------------------------------------ external images, resized
def resize_external():
    im = Image.open(os.path.join(RAW, "evoli_cr_spectrum_2026", "The_CR_Spectrum_2026.png")).convert("RGBA")
    im.thumbnail((1400, 1500)); im.save(os.path.join(OUT, "ext_cr_spectrum_evoli2026.png"), optimize=True)
    im = Image.open(os.path.join(RAW, "eso_barnard68", "eso0102a_screen.jpg")).convert("RGB")
    im.thumbnail((900, 900)); im.save(os.path.join(OUT, "ext_barnard68_eso.jpg"), quality=88)


if __name__ == "__main__":
    render_eqs()
    fig_phase_steps(); fig_nu_compare(); fig_ds_models(); fig_leaky_box(); fig_open_questions(); fig_takeaway()
    for n, k in [("cutoff", "cutoff"), ("concave", "concave"), ("wall", "wall"), ("contact", "contact"), ("dsone", "dsone"), ("geometry", "geometry")]:
        icon(n, k)
    resize_external()
    print("written to", os.path.abspath(OUT))
