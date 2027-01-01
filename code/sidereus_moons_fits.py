import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
import numpy as np
from sidereus_moons import *
# collect (|g|, |m|, moon, jd, delta) at dt=+0.5 (Italian hours start ~ half hour after sunset)
def collect(dt):
    out=[]
    for (mo,d,h,gal,note) in OBS:
        hh=1.0 if h is None else h
        jd=sunset_jd_ut(mo,d)+(hh+dt)/24
        model,rj=moons_arcmin(jd)
        mt=match(gal,model)
        if mt is None: continue
        for gv,m in zip(sorted(gal),mt):
            out.append((abs(gv),abs(m[1]),m[0],jd,rj,h is None))
    return out
for dt in [0.0,0.5]:
    o=collect(dt); g=np.array([x[0] for x in o]); m=np.array([x[1] for x in o])
    A=np.vstack([np.ones_like(m),m]).T
    c,res,_,_=np.linalg.lstsq(A,g,rcond=None)
    r=g-A@c
    print(f"dt {dt}: |g| = {c[0]:.2f} + {c[1]:.3f}|m|  rms {np.sqrt(np.mean(r**2)):.2f}'  n={len(g)}")
    # in Jupiter radii
    rj=np.array([x[4] for x in o]); mR=m/rj
    c2,_,_,_=np.linalg.lstsq(np.vstack([np.ones_like(m),mR]).T,g,rcond=None)
    r2=g-np.vstack([np.ones_like(m),mR]).T@c2
    print(f"   vs radii: |g| = {c2[0]:.2f} + {c2[1]:.4f}*R  rms {np.sqrt(np.mean(r2**2)):.2f}'  ; arcmin/radius Jan7 {rj[0]:.4f} last {rj[-1]:.4f}")
    # per moon ratio for |m|>2
    for n in NAMES:
        k=np.array([x[2]==n for x in o])&(m>2)
        if k.sum(): print(f"   moon {n}: n={k.sum()} median g/m {np.median(g[k]/m[k]):.2f}")
    # time trend of ratio for |m|>4
    jd=np.array([x[3] for x in o]); k=m>4
    p=np.polyfit(jd[k]-jd[k].min(), g[k]/m[k],1)
    print(f"   ratio g/m (m>4') trend {p[0]*30:+.3f}/30d, start {p[1]:.2f}; Jupiter distance scale change {rj[-1]/rj[0]:.3f}")
    # undated-hour obs
    u_=np.array([x[5] for x in o]); print(f"   no-hour obs rms resid {np.sqrt(np.mean(r[u_]**2)):.2f} vs hour-given {np.sqrt(np.mean(r[~u_]**2)):.2f}")
# max elongations
from pymeeus.JupiterMoons import JupiterMoons as JM
print("--- p scan: g = a + b * m * (rj/rj0)^p  (p=0 arcmin units, p=-1 Jupiter-radius units)")
o=collect(0.5); g=np.array([x[0] for x in o]); m=np.array([x[1] for x in o]); rj=np.array([x[4] for x in o]); jd=np.array([x[3] for x in o])
rj0=rj.mean()
for p in [1,0.5,0,-0.5,-1,-1.5,-2]:
    X=np.vstack([np.ones_like(m), m*(rj/rj0)**p]).T
    c,_,_,_=np.linalg.lstsq(X,g,rcond=None); r=g-X@c
    print(f" p {p:+.1f}: a {c[0]:+.2f} b {c[1]:.3f} rms {np.sqrt(np.mean(r**2)):.3f}")
# bootstrap p
rng=np.random.default_rng(1); ps=np.linspace(-3,2,51); best=[]
for _ in range(500):
    i=rng.integers(0,len(g),len(g)); rr=[]
    for p in ps:
        X=np.vstack([np.ones(len(i)), m[i]*(rj[i]/rj0)**p]).T
        c,_,_,_=np.linalg.lstsq(X,g[i],rcond=None); rr.append(np.sum((g[i]-X@c)**2))
    best.append(ps[int(np.argmin(rr))])
print(" bootstrap best p: median %.2f, 16-84%%: %s"%(np.median(best), np.percentile(best,[16,84])))
for name,k in [("Jan",jd<2309131.5),("Feb-Mar",jd>=2309131.5)]:
    X=np.vstack([np.ones(k.sum()), m[k]]).T; c,_,_,_=np.linalg.lstsq(X,g[k],rcond=None)
    print(f" {name}: n={k.sum()} g = {c[0]:+.2f} + {c[1]:.3f} m ; mean rj {rj[k].mean():.4f}")
print(" Jupiter apparent radius arcmin range:", rj.min().round(4), rj.max().round(4))
print("--- block bootstrap by observation entry, dt=0.5")
# rebuild with entry index
rows=[]
for ei,(mo,d,h,gal,note) in enumerate(OBS):
    hh=1.0 if h is None else h
    jd=sunset_jd_ut(mo,d)+(hh+0.5)/24
    model,rjj=moons_arcmin(jd); mt=match(gal,model)
    if mt is None: continue
    for gv,mm in zip(sorted(gal),mt): rows.append((ei,abs(gv),abs(mm[1]),rjj))
R=np.array(rows); E=np.unique(R[:,0])
def fit(sub,p):
    g,m,rj=sub[:,1],sub[:,2],sub[:,3]
    X=np.vstack([np.ones_like(m),m*(rj/rj0)**p]).T; c,_,_,_=np.linalg.lstsq(X,g,rcond=None)
    return c, np.sum((g-X@c)**2)
ps=np.linspace(-3,2,26); A=[];B=[];P=[];D=[]
for _ in range(1000):
    pick=rng.choice(E,len(E)); sub=np.vstack([R[R[:,0]==e] for e in pick])
    c,_=fit(sub,0); A.append(c[0]); B.append(c[1])
    ss=[fit(sub,p)[1] for p in ps]; P.append(ps[int(np.argmin(ss))])
    D.append(fit(sub,0)[1]-fit(sub,-1)[1])
q=lambda x:np.percentile(x,[2.5,16,50,84,97.5]).round(3)
print(" intercept a (p=0):",q(A)); print(" slope b (p=0):",q(B)); print(" best p:",q(P))
print(" frac of bootstraps with SSE(p=0)<SSE(p=-1):",np.mean(np.array(D)<0))
c0,s0=fit(R,0); c1,s1=fit(R,-1); n=len(R)
print(f" n={n}, entries={len(E)}, SSE p0 {s0:.1f} p-1 {s1:.1f}, naive dchi2 = {(s0-s1)/(s1/(n-2)):.1f}")
print(" implied true-arcmin offset a/b:", round(-c0[0]/c0[1],3), "vs mean true Jupiter radius", rj0.round(3))
