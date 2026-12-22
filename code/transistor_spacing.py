"""Why the gold contacts had to be ~50 um apart (point-contact transistor, 23 Dec 1947).

Model from Bardeen & Brattain 1949 (BSTJ 28:239, Sec. V): holes injected at the emitter
drift to the collector in the collector's spreading field F = rho*Ic/(2 pi r^2).
Transit time T = 2 pi s^3 / (3 mu rho Ic)  (paper's worked value: s=.005 cm -> ~0.25e-7 s).
Holes recombine with lifetime tau (paper: ~2e-7 s), so the collected fraction ~ exp(-T/tau).
Inputs are the paper's: rho=10 ohm cm, Ic=1 mA, mu_h=1000 (paper's estimate; Haynes 1700).
"""
import math
kT_q = 0.0259          # V at 300 K
rho, Ic, tau = 10.0, 1e-3, 2e-7

def T_drift(s, mu): return 2*math.pi*s**3/(3*mu*rho*Ic)
def T_diff(s, mu):  return s**2/(4*mu*kT_q)          # rough 1D diffusion time, D = mu kT/q

print("check vs paper (s=.005 cm, mu=1000): T = %.2e s (paper ~0.25e-7)" % T_drift(0.005, 1000))
for mu in (1000, 1700):
    s_half = (3*mu*rho*Ic*tau*math.log(2)/(2*math.pi))**(1/3)
    s_e    = (3*mu*rho*Ic*tau/(2*math.pi))**(1/3)
    print(f"mu={mu}: half the holes survive at s = {s_half*1e4:.0f} um; 1/e at {s_e*1e4:.0f} um")
    for s_um in (25, 50, 100, 150, 250, 500):
        s = s_um*1e-4
        T = T_drift(s, mu)
        print(f"   s={s_um:4d} um  T_drift={T:.1e} s  T_diff={T_diff(s,mu):.1e} s  "
              f"surviving={math.exp(-T/tau):.3g}  f(90deg)~1/(4T)={1/(4*T)/1e6:.2g} MHz")
# drift beats diffusion while s < 3 rho Ic /(8 pi kT/q)   (mu cancels)
print("drift/diffusion crossover s* = %.0f um (independent of mobility)" % (3*rho*Ic/(8*math.pi*kT_q)*1e4))
# footnote 47: log g linear-ish in s^3/Ic, scale ~1e-3 cm^3/A -> e-fold spacing at 1 mA
print("footnote 47 scale: s^3/Ic=1e-3 cm^3/A at Ic=1 mA -> s = %.0f um" % ((1e-3*Ic)**(1/3)*1e4))
# how spacing needed scales: s_half ~ (rho Ic tau)^(1/3); 10x worse lifetime costs 2.15x spacing
print("10x shorter lifetime -> spacing / %.2f" % 10**(1/3))
