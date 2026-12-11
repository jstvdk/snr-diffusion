import numpy as np
pc=3.086e18; yr=3.156e7
al=6.5; be=1.2; ka=0.04; s=2.2; RS=2.1; tS=210.; pk=10**6.5  # GeV/c
pre={'W51C':(0.22,0.1,14.7,23.7,31.5),'W28':(0.19,0.9,18.5,26.9,63.0),'W44':(0.40,1.0,12.4,16.2,23.1),'IC443':(0.62,0.01,11.5,14.7,23.1)}
def model(dl,chi,L1,L2,tage,p):
    t=tage*1e3
    Rw=L1/(1+ka); pb1=pk*(Rw/RS)**(-al); tw=tS*(Rw/RS)**2.5
    Resc=np.where(p<pb1,L1,(1+ka)*RS*(p/pk)**(-1/al))
    tesc=np.where(p<pb1,tw,tS*(p/pk)**(-2.5/al))
    Nesc=np.where(p<pb1,(Rw/RS)**be*p**-s,(Resc/(1+ka)/RS)**be*p**-s)
    D=1e28*chi*(p/10)**dl
    dt=(t-tesc)*yr
    Rd=np.sqrt(4*D*np.clip(dt,1,None))/pc
    r=np.linspace(L1,L2,400)[None,:]
    a=Resc[:,None]; R=Rd[:,None]
    frac=np.trapz(r/(np.sqrt(np.pi)*R*a)*(np.exp(-(r-a)**2/R**2)-np.exp(-(r+a)**2/R**2)),r,axis=1)
    F=Nesc*frac
    F[dt<=0]=0
    return F,pb1,tw
p=np.logspace(0,5,600)
for k,v in pre.items():
    F,pb1,tw=model(*v,p)
    sl=-np.gradient(np.log(F+1e-300),np.log(p))
    def at(x): return sl[np.argmin(abs(p-x))]
    print(k,"pb1=%.3g tw=%.3g kyr"%(pb1,tw/1e3)," slope at pb1/2 %.2f, 1.3pb1 %.2f, 3pb1 %.2f, 30pb1 %.2f, 300pb1 %.2f"%(at(pb1/2),at(1.3*pb1),at(3*pb1),at(30*pb1),at(300*pb1)), " max slope above %.2f"%sl[(p>pb1)&(p<1e5)].max())
