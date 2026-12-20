"""How finely could the Newgrange beam mark the solstice?  (notes/20)

Inputs from Ray 1989 (Nature 337, 343): roof-box to chamber 18 m; window seen from
chamber entrance az 133d49'-137d29', apparent alt 55'-2d11'; obliquity at
construction 24d02'.  Latitude 53.6947 N.  Solar disc semidiameter 16.3' (December).
Spherical astronomy only; parallax (0.15') ignored.
"""
import numpy as np
D = np.pi/180; LAT = 53.6947*D; L = 18.0; SD = 16.3/60
AZ = (133+49/60, 137+29/60); ALT = (55/60, 2+11/60)

def refr(h):            # Saemundsson form: refraction from TRUE altitude, degrees
    return 1.02/np.tan((h+10.3/(h+5.11))*D)/60
def true_alt(happ):     # invert by iteration
    h = happ
    for _ in range(50): h = happ-refr(h)
    return h
def dec(az, happ):      # declination of a point at azimuth az, apparent altitude happ
    h = true_alt(happ)*D
    return np.arcsin(np.sin(LAT)*np.sin(h)+np.cos(LAT)*np.cos(h)*np.cos(az*D))/D
def az_at(dc, happ, dr=0.):   # dr: extra refraction, degrees
    h = (true_alt(happ)-dr)*D
    return np.arccos((np.sin(dc*D)-np.sin(LAT)*np.sin(h))/(np.cos(LAT)*np.cos(h)))/D
def sun_dec(t, eps, rate):    # t days from solstice; rate = deg of longitude per day
    return -np.arcsin(np.sin(eps*D)*np.cos(rate*t*D))/D

def in_window(dc):      # (centre visible?, any of disc visible?) along the rising track
    h = np.linspace(0.3, 3.0, 2701); a = az_at(dc, h)
    c = (a>=AZ[0])&(a<=AZ[1])&(h>=ALT[0])&(h<=ALT[1])
    dx = np.maximum(np.maximum(AZ[0]-a, a-AZ[1]), 0)*np.cos(h*D)
    dy = np.maximum(np.maximum(ALT[0]-h, h-ALT[1]), 0)
    return c.any(), (np.hypot(dx, dy) < SD).any()

if __name__ == "__main__":
    # rate: Earth near perihelion now; c.3150 BC perihelion was ~90 deg earlier, use mean
    for name, eps, rate in (("today", 23.436, 1.018), ("3150 BC", 24+2/60, 0.986)):
        print(f"\n== {name}: obliquity {eps:.3f}")
        a0 = az_at(-eps, 1.0)
        print(f" solstice azimuth at 55' alt: {az_at(-eps,55/60):.3f}")
        print(" days | dec change ' | azimuth change ' | shift at 18 m, mm | extra step from previous day, mm")
        prev = 0
        for t in (0.5,1,2,3,4,5,7,10,14):
            dd = (sun_dec(t,eps,rate)+eps)*60; da=(a0-az_at(sun_dec(t,eps,rate),1.0))*60
            s = da/60*D*L*1000
            s1= (a0-az_at(sun_dec(max(t-1,0),eps,rate),1.0))*D*L*1000
            print(f" {t:4} | {dd:6.2f} | {da:6.2f} | {s:7.1f} | {s-s1:6.1f}")
        ts = np.arange(0, 40, .05)
        r = [in_window(sun_dec(t,eps,rate)) for t in ts]
        for k,l in ((0,"disc centre"),(1,"any part of disc")):
            v=[t for t,x in zip(ts,r) if x[k]]
            print(f" {l} in window to +-{max(v):.1f} d" if v else f" {l}: never")
        # error sources, expressed as mm in the chamber
        mm = lambda dr: abs(az_at(-eps,1.0,dr)-a0)*D*L*1000
        print(f" 1' of anomalous refraction = {mm(1/60):.1f} mm;  solar-disc blur (full penumbra) = {2*SD*D*L*1000:.0f} mm")
        # alignment error -> days
        for da in (5/60, .25, .5):
            t = np.interp(da, [a0-az_at(sun_dec(x,eps,rate),1.0) for x in ts], ts)
            print(f" azimuth error of {da*60:.0f}' = sunrise {t:.1f} d from solstice")
        # Monte Carlo: pick the solstice sunrise from edge readings with error sigma mm
        rng=np.random.default_rng(20); N=20000; k=(a0-az_at(sun_dec(1,eps,rate),1.0))*D*L*1000
        d=np.arange(-20,21)
        for sig in (1,3,5,10,20,30):
            x=rng.uniform(-.5,.5,N)[:,None]
            y=k*(d-x)**2+rng.normal(0,sig,(N,d.size))
            win=abs(d)<=5
            best=d[win][np.argmin(y[:,win],1)]
            # bracket: crossing of the 8-day mark (~17 cm, fits the beam) before and after, by local linear interpolation
            m=k*64; 
            def cross(side):
                q=(side*d>=5)&(side*d<=11); t=d[q]; Y=y[:,q]-m
                tb=t.mean(); b=(Y*(t-tb)).sum(1)/((t-tb)**2).sum(); return tb-Y.mean(1)/b
            mid=(cross(-1)+cross(1))/2
            print(f" reading error {sig:2} mm: extreme-day rule right {np.mean(best==0):.0%}, within 1 d {np.mean(abs(best)<=1):.0%};"
                  f"  halving right {np.mean(np.rint(mid)==0):.0%}, rms error {np.std(mid-x[:,0]):.2f} d")

    print("\n== validation against Ray 1989")
    e0=24+2/60
    print(f" 3150 BC first gleam (upper limb at 55'): azimuth {az_at(-e0,(55-16.3)/60):.3f}; Ray 133d54' +-4' = 133.900")
    h=np.linspace(.3,3,27001); a=az_at(-23.436,h); i=np.argmax(a>=AZ[0]); j=np.argmax(h>=(55-16.3)/60)
    def ha(h): 
        t=true_alt(h)*D; dc=-23.436*D
        return np.arccos((np.sin(t)-np.sin(LAT)*np.sin(dc))/(np.cos(LAT)*np.cos(dc)))/D
    print(f" today: first gleam -> disc centre at window's left edge: {(ha(h[j])-ha(h[i]))*4:.1f} min; leading limb {(ha(h[j])-ha(h[np.argmax(a>=AZ[0]-SD)]))*4:.1f} min (Ray 4.5)")
    print("\n== grazing-angle stretch along the floor (altitude when Sun reaches left edge)")
    def h_at(dc,dr=0.): return np.interp(AZ[0], az_at(dc,h,dr), h)
    h0=h_at(-23.436)
    for t in (1,2,3,5):
        dh=h_at(sun_dec(t,23.436,1.018))-h0
        print(f" {t} d: altitude {dh*60:+.2f}', floor tip moves {dh/h0*18000:.0f} mm")
    dh=h_at(-23.436,1/60)-h0; print(f" 1' refraction: altitude {dh*60:+.2f}', floor tip moves {dh/h0*18000:.0f} mm")
    R=refr(true_alt(1.0))*60
    print(f"\n refraction at 1 deg apparent: {R:.1f}'; 10 C change -> {R*10/278:.2f}', 20 hPa -> {R*20/1013:.2f}'")
