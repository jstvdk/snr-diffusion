import numpy as np, astropy.units as u, time
from scipy.integrate import solve_ivp
from saetass import Grid, Particle, Solver, State
from saetass import units as su
CM2S=1/3.017e23
r=np.concatenate([np.arange(0,60,0.1),60*np.geomspace(1,10,200)[1:]])
f=np.concatenate([[0],0.5*(r[1:]+r[:-1]),[r[-1]+0.5*(r[-1]-r[-2])]]); w=4/3*np.pi*(f[1:]**3-f[:-1]**3)
R,sig=10.,0.25; shell=np.exp(-0.5*((r-R)/sig)**2); shell/=(shell*w).sum()
p=np.logspace(1,3,9); D0=1e26*CM2S*(p/10.)**0.5
tau=0.03; r_h=30.
def Dfun(t):   # halo r<r_h: suppression factor 10 relaxing to 1 on timescale tau (Myr); outside: Galactic-like 10x D_sh
    supp=1.0+9.0*(1-np.exp(-t/tau)) # D_in/D_sh grows 1 -> 10
    return np.where(r[None,:]<r_h, D0[:,None]*supp, D0[:,None]*10.)
tend=0.08; nt=1600; t=np.linspace(0,tend,nt+1)
g=Grid(r_centers=r*su.LENGTH,t_grid=t*su.TIME,p_centers=p*su.MOMENTUM)
st=State(psi_p=np.tile(shell,(len(p),1))*su.PSI_P,grid=g,particle=Particle.PROTON)
s=Solver(state=st,problem_type="diffusion",
  operator_params={"diffusion":{"D_values":lambda tt:Dfun(tt.to_value(u.Myr))*su.DIFFUSION_COEFFICIENT,"psi_end":0.0*su.PSI_P}},
  substeps={"diffusion":1},splitting_scheme="strang",quiet=True)
t0=time.time(); s.step(nt); wall=time.time()-t0
out=s.state.psi_p.to_value(su.PSI_P)
def ref(k):
    rf=f; Af=4*np.pi*rf**2; V=w; h=r[1:]-r[:-1]
    def rhs(tt,y):
        Dp=Dfun(tt)[k]; Dm=h/((rf[1:-1]-r[:-1])/Dp[:-1]+(r[1:]-rf[1:-1])/Dp[1:]); F=Af[1:-1]*Dm/h*(y[1:]-y[:-1])
        d=np.zeros_like(y); d[:-1]+=F; d[1:]-=F; d[-1]-=Af[-1]*Dp[-1]/(rf[-1]-r[-1])*y[-1]; return d/V
    return solve_ivp(rhs,(0,tend),shell,method="BDF",rtol=1e-8,atol=1e-14,t_eval=[tend]).y[:,-1]
print(f"Test D: time-dependent halo D(t) via callable, {nt} steps, 9 p-bins x {len(r)} r-cells, wall {wall:.1f} s")
for k in (0,4,8):
    rf_=ref(k); fn=(out[k]*w)[r<R].sum()/(out[k]*w).sum(); fr=(rf_*w)[r<R].sum()/(rf_*w).sum()
    print(f"  p={p[k]:6.0f} N_tot={(out[k]*w).sum():.4f} f_inside(R) num={fn:.4f} ref={fr:.4f}")
