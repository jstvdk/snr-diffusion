"""Check SAETASS on the T-002 use case: impulsive thin-shell release, uniform and two-zone D, 1D radial."""
import numpy as np, astropy.units as u
from scipy.special import erf
from scipy.integrate import solve_ivp
from saetass import Grid, Particle, Solver, State
from saetass import units as su
CM2S = 1/3.017e23   # cm^2/s -> pc^2/Myr
def run(r, t_end_myr, D2d, p, psi0, nt=400):
    t = np.linspace(0, t_end_myr, nt+1)*su.TIME
    g = Grid(r_centers=r*su.LENGTH, t_grid=t, p_centers=p*su.MOMENTUM)
    st = State(psi_p=psi0*su.PSI_P, grid=g, particle=Particle.PROTON)
    s = Solver(state=st, problem_type="diffusion",
        operator_params={"diffusion":{"D_values":D2d*su.DIFFUSION_COEFFICIENT,"psi_end":0.0*su.PSI_P}},
        substeps={"diffusion":1}, splitting_scheme="strang", quiet=True)
    s.step(nt)
    return s.state.psi_p.to_value(su.PSI_P)
# radial grid: uniform 0.1 pc to 60 pc, then geometric to 600 pc
r = np.concatenate([np.arange(0,60,0.1), 60*np.geomspace(1,10,200)[1:]])
dV = None
def vol_weights(r):
    f = np.concatenate([[0],0.5*(r[1:]+r[:-1]),[r[-1]+0.5*(r[-1]-r[-2])]])
    return 4/3*np.pi*(f[1:]**3-f[:-1]**3)
w = vol_weights(r)
R, sig = 10.0, 0.25
shell = np.exp(-0.5*((r-R)/sig)**2); shell /= (shell*w).sum()   # unit particle number
p = np.logspace(1,3,9)
# ---- Test A: uniform D(p), analytic delta-shell Green function (Ohira+2011 eq. 6)
D0=1e26*CM2S; D = D0*(p/10.)**0.5
D2d = np.tile(D[:,None],(1,len(r)))
psi0 = np.tile(shell,(len(p),1))
tA = 0.02  # Myr
out = run(r,tA,D2d,p,psi0)
print("Test A: uniform D, thin shell at R=10 pc, t=%.0f kyr"%(tA*1e3))
for k,pk in enumerate(p):
    Rd = np.sqrt(4*D[k]*tA)
    ana = (np.exp(-(r-R)**2/Rd**2)-np.exp(-(r+R)**2/Rd**2))/(4*np.pi**1.5*Rd*R*np.maximum(r,1e-9))
    ana[0]=ana[1]
    # inside-R fraction: numeric vs analytic (analytic by quadrature on same grid)
    fin_n = (out[k]*w)[r<R].sum()/(out[k]*w).sum(); fin_a=(ana*w)[r<R].sum()/(ana*w).sum()
    print(f"  p={pk:6.0f}  r_d/R={Rd/R:5.2f}  N_tot={(out[k]*w).sum():.4f}  f_inside numeric={fin_n:.4f} analytic={fin_a:.4f}  max|num-ana|/max(ana)={np.abs(out[k]-ana).max()/ana.max():.3e}")
# ---- Test B: two-zone D (halo r<30 pc suppressed), compare to independent BDF integration on a 2x finer grid
Dsh=1e26*CM2S; Dout=1e27*CM2S
def Dzone(Dp, rr): return np.where(rr<30.0, Dp, Dp*(Dout/Dsh))
D2b = np.stack([Dzone(D[k],r) for k in range(len(p))])
tB=0.05
outB = run(r,tB,D2b,p,psi0,nt=800)
def ref(Dprof, rr, t_end, psi_init, N=None):
    rf = np.concatenate([[0],0.5*(rr[1:]+rr[:-1]),[rr[-1]+0.5*(rr[-1]-rr[-2])]])
    Af = 4*np.pi*rf**2; V = 4/3*np.pi*(rf[1:]**3-rf[:-1]**3)
    h = rr[1:]-rr[:-1]; Dm = (h)/( (rf[1:-1]-rr[:-1])/Dprof[:-1] + (rr[1:]-rf[1:-1])/Dprof[1:])
    cond = Af[1:-1]*Dm/h
    def rhs(t,y):
        F = cond*(y[1:]-y[:-1]); d = np.zeros_like(y)
        d[:-1]+=F; d[1:]-=F
        # Dirichlet 0 at outer face
        d[-1]-= Af[-1]*Dprof[-1]/(rf[-1]-rr[-1])*y[-1]
        return d/V
    sol = solve_ivp(rhs,(0,t_end),psi_init,method="BDF",rtol=1e-8,atol=1e-14,t_eval=[t_end])
    return sol.y[:,-1]
print("Test B: two-zone D (halo r<30 pc, D_out=10 D_in), t=%.0f kyr, vs independent BDF reference"%(tB*1e3))
for k,pk in enumerate(p):
    rf_ = ref(D2b[k], r, tB, shell)
    fin_n=(outB[k]*w)[r<R].sum()/(outB[k]*w).sum(); fin_r=(rf_*w)[r<R].sum()/(rf_*w).sum()
    print(f"  p={pk:6.0f}  N_tot num={(outB[k]*w).sum():.4f} ref={(rf_*w).sum():.4f}  f_inside(R) num={fin_n:.4f} ref={fin_r:.4f}  rel.L1 diff={np.abs(outB[k]-rf_).__mul__(w).sum()/(rf_*w).sum():.3e}")
