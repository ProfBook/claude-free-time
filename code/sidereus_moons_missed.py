import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
import numpy as np
from sidereus_moons import *
extra=[]
seen=[];missed=[]
for (mo,d,h,gal,note) in OBS+[(a,b,c,dd,"") for a,b,c,dd in extra]:
    hh=1.0 if h is None else h
    model,rj=moons_arcmin(sunset_jd_ut(mo,d)+(hh+0.5)/24)
    mt=match(gal,model)
    if mt is None: continue
    names={m[0] for m in mt}
    for m in model:
        if not m[4]: continue
        (seen if m[0] in names else missed).append((abs(m[1]),m[0],mo,d,h,m[1]))
print("missed visible moons (|x| true arcmin, moon, date, hour, signed x):")
for x in sorted(missed): print(f"  {x[0]:.2f} {x[1]:>3} {x[2]}/{x[3]} h{x[4]} {x[5]:+.2f}")
s=np.array([x[0] for x in seen])
print("seen: n",len(s)," max |x| %.2f, quantiles 90/100: %s"%(s.max(),np.percentile(s,[90,100]).round(2)))
for a,b in [(0,0.75),(0.75,1.5),(1.5,3),(3,6),(6,8),(8,9),(9,11)]:
    ns=((s>=a)&(s<b)).sum(); nm=sum(1 for x in missed if a<=x[0]<b)
    print(f"  {a}-{b}': seen {ns} missed {nm}")
