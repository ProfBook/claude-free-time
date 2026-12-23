"""Newton's two spheres (System of the World): one-foot spheres of earth-like
matter, a quarter inch apart, 'would not ... come together ... in less than a
month's time'. Compute the real time, and test simple slips that give a month.
Also check his hemispherical-mountain claim (3 mi high, 6 broad, < 2' deflection).
"""
import numpy as np
from scipy.integrate import quad, dblquad

G = 6.674e-11
FT, IN, MI = 0.3048, 0.0254, 1609.344
R_E = 6.371e6
g = 9.81
day = 86400.0

def fall_time(m_tot, d0, d1):
    """Exact radial infall time of separation d0 -> d1 under G*m_tot/d^2."""
    mu = G * m_tot
    # t = int_{d1}^{d0} dd / sqrt(2 mu (1/d - 1/d0))
    f = lambda d: 1.0 / np.sqrt(2 * mu * (1 / d - 1 / d0))
    t, _ = quad(f, d1, d0, limit=200)
    return t

print("== spheres ==")
r = 0.5 * FT
for rho in (5000.0, 5500.0, 6000.0):   # Newton: earth 5-6 x water
    m = 4 / 3 * np.pi * r**3 * rho
    gap = 0.25 * IN
    t = fall_time(2 * m, 2 * r + gap, 2 * r)
    a0 = G * m / r**2
    print(f"rho={rho:.0f}: surface g ratio g/a = {g/a0:.3e}; exact fall time {t:.0f} s = {t/60:.1f} min")

# Newton's own ratio 2e7 is for a small body AT the surface of one sphere.
# Two touching spheres have centres 1 ft = 2r apart, so each feels g_s/4 and the
# relative acceleration is g_s/2. Constant-acceleration estimates:
gap_rel = 0.25 * IN
tE = np.sqrt(2 * gap_rel / g)     # time to fall 1/4 in under earth gravity
for label, ratio in (("Newton's 2e7", 2e7), ("true ~4.19e7", g / (G*4/3*np.pi*r**3*5500/r**2))):
    arel = g / ratio / 2
    t_ok = np.sqrt(2 * gap_rel / arel)
    t_slip = tE * (g / arel)      # slip: time scaled like 1/force instead of 1/sqrt(force)
    print(f"{label}: g/a_rel = {g/arel:.2e}; correct sqrt scaling {t_ok:.0f} s = {t_ok/60:.1f} min;"
          f" linear (slip) scaling {t_slip/day:.1f} days")
t_ex = fall_time(2*4/3*np.pi*r**3*5500, 2*r+gap_rel, 2*r)
print(f"tE = {tE:.4f} s; (30 d)/exact = {30*day/t_ex:.0f}; sqrt(g/a_rel) true = {np.sqrt(2*4.186e7):.0f}")

print("== mountain ==")
# Uniform hemisphere radius a (3 mi high, 6 broad), density rho_m; pendulum bob at
# the edge of its base, on the ground. Horizontal attraction / g, with g from a
# uniform earth of the same density: g = (4/3) pi G rho R.
a = 3 * MI
def horiz_accel_over_Grho(a, x0):
    # point at (x0,0,0), hemisphere centred at origin, z>=0. Integrate in
    # spherical coords about the hemisphere centre.
    def integrand(rr, th, ph):
        x = rr*np.sin(th)*np.cos(ph); y = rr*np.sin(th)*np.sin(ph); z = rr*np.cos(th)
        dx = x - x0; d = np.sqrt(dx*dx + y*y + z*z)
        return dx / d**3 * rr*rr*np.sin(th)
    from scipy.integrate import tplquad
    val, _ = tplquad(lambda rr, th, ph: integrand(rr, th, ph), 0, 2*np.pi,
                     lambda ph: 0, lambda ph: np.pi/2,
                     lambda ph, th: 0, lambda ph, th: a, epsabs=1e-6*a, epsrel=1e-5)
    return val
for x0_fac in (1.0, 1.05, 1.2):
    ax = horiz_accel_over_Grho(a, x0_fac * a)    # units of G*rho*m
    ratio = ax / (4/3*np.pi*R_E)
    print(f"bob at {x0_fac:.2f} a: deflection {np.degrees(abs(ratio))*60:.2f} arcmin (same density as earth)")
for rho_ratio in (2.7/5.5,):
    ax = horiz_accel_over_Grho(a, 1.0*a)
    print(f"  rock 2.7 vs earth 5.5: {np.degrees(abs(ax)/(4/3*np.pi*R_E))*60*rho_ratio:.2f} arcmin")
