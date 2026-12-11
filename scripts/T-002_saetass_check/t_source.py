import numpy as np, astropy.units as u
from saetass import Grid, Particle, Solver, State
from saetass import units as su
exec(open('t_use_case.py').read().split("# ---- Test A")[0].split("def run")[0])  # imports + constants only
CM2S = 1/3.017e23
r = np.concatenate([np.arange(0,60,0.1), 60*np.geomspace(1,10,200)[1:]])
f = np.concatenate([[0],0.5*(r[1:]+r[:-1]),[r[-1]+0.5*(r[-1]-r[-2])]]); w = 4/3*np.pi*(f[1:]**3-f[:-1]**3)
R,sig=10.0,0.25
shell=np.exp(-0.5*((r-R)/sig)**2); shell/=(shell*w).sum()
p=np.logspace(1,3,9)
D = 1e26*CM2S*(p/10.)**0.5
tend=0.06; nt=1200
tesc = 0.040*(p/10.)**(-0.5)          # Myr, higher p escapes earlier (energy-dependent release)
width = 0.002                          # Myr, release pulse
def source(rr, pp, t):
    tt=t.to_value(u.Myr); pv=pp.to_value(su.MOMENTUM)
    te = 0.040*(pv/10.)**(-0.5)
    on = ((tt>=te)&(tt<te+width)).astype(float)/width      # (np,)
    return (on[:,None]*shell[None,:])*su.SOURCE_PSI_P
t = np.linspace(0,tend,nt+1)*su.TIME
g = Grid(r_centers=r*su.LENGTH, t_grid=t, p_centers=p*su.MOMENTUM)
st = State(psi_p=np.zeros((len(p),len(r)))*su.PSI_P, grid=g, particle=Particle.PROTON)
s = Solver(state=st, problem_type="diffusion-source",
   operator_params={"diffusion":{"D_values":np.tile(D[:,None],(1,len(r)))*su.DIFFUSION_COEFFICIENT,"psi_end":0.0*su.PSI_P},
                    "source":{"source":source}},
   substeps={"diffusion":1,"source":1}, splitting_scheme="strang", quiet=True)
s.step(nt)
out=s.state.psi_p.to_value(su.PSI_P)
print("Test C: energy-dependent release time t_esc(p)=40 kyr (p/10)^-0.5, pulse 2 kyr, uniform D(p); read at t=60 kyr")
for k,pk in enumerate(p):
    el = tend-(tesc[k]+width/2); Rd=np.sqrt(4*D[k]*el)
    ana=(np.exp(-(r-R)**2/Rd**2)-np.exp(-(r+R)**2/Rd**2))/(4*np.pi**1.5*Rd*R*np.maximum(r,1e-9)); ana[0]=ana[1]
    fn=(out[k]*w)[r<R].sum()/(out[k]*w).sum(); fa=(ana*w)[r<R].sum()/(ana*w).sum()
    print(f"  p={pk:6.0f} t_esc={tesc[k]*1e3:5.1f} kyr  N_tot={(out[k]*w).sum():.4f}  f_inside num={fn:.4f} ana={fa:.4f}")
