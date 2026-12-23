"""Halley's 1759 return: how much did each planet delay it?

N-body (Sun + planets from ERFA plan94 at 1682 perihelion, massless comet),
integrated back to 1607 and forward to 1759. Comet = 1682 elements as tabulated
on SEDS (from modern orbit work; labels there look swapped: 'asc. node' 109.20
is omega, 'Len.Peri' 54.85 is Omega; taken as B1950 ecliptic, heliocentric
osculating at perihelion). No nongravitational forces.

Usage: python3 halley_clairaut.py
"""
import itertools
import numpy as np
import erfa
from scipy.integrate import solve_ivp

K2 = 0.01720209895**2           # GM_sun, AU^3/day^2
# inverse masses (Sun/planet), IAU 2009/2015 nominal; planet 3 = Earth+Moon
INV_MASS = {1: 6023600.0, 2: 408523.71, 3: 328900.56, 4: 3098708.0,
            5: 1047.3486, 6: 3497.898, 7: 22902.98, 8: 19412.24}
NAMES = {1: 'Mercury', 2: 'Venus', 3: 'Earth', 4: 'Mars', 5: 'Jupiter',
         6: 'Saturn', 7: 'Uranus', 8: 'Neptune'}

def jd(y, m, d):
    a, b = erfa.cal2jd(y, m, int(d))
    return a + b + (d - int(d))

T1607_OBS = jd(1607, 10, 27.5406)   # SEDS (Julian? see below)
T1682 = jd(1682, 9, 15.2794)
T1759_OBS = jd(1759, 3, 13.1)       # Yeomans 1986
# erfa.cal2jd is proleptic Gregorian; 1607 & 1682 & 1759 are all Gregorian-era
# dates as astronomers give them, so this is consistent.

def comet_state_b1950ecl(q, e, i, om, Om, gm=K2):
    i, om, Om = np.radians([i, om, Om])
    r = q
    v = np.sqrt(gm * (1 + e) / q)
    # perifocal at perihelion: r along P, v along Q
    cO, sO, ci, si, co, so = np.cos(Om), np.sin(Om), np.cos(i), np.sin(i), np.cos(om), np.sin(om)
    P = np.array([cO*co - sO*so*ci, sO*co + cO*so*ci, so*si])
    Q = np.array([-cO*so - sO*co*ci, -sO*so + cO*co*ci, co*si])
    return r * P, v * Q

def b1950ecl_to_j2000eq(x):
    jb = erfa.epb2jd(1950.0)
    eps = erfa.obl06(*jb)
    c, s = np.cos(eps), np.sin(eps)
    R = np.array([[1, 0, 0], [0, c, -s], [0, s, c]])   # ecl -> eq (of B1950)
    Pm = erfa.pmat06(*jb)                             # GCRS -> mean of B1950
    return Pm.T @ (R @ x)

def setup(planets):
    pos, vel, mu = [np.zeros(3)], [np.zeros(3)], [K2]
    for p in planets:
        pv = erfa.plan94(T1682, 0.0, p)
        pos.append(np.array(pv[0])); vel.append(np.array(pv[1]))
        mu.append(K2 / INV_MASS[p])
    pos, vel, mu = np.array(pos), np.array(vel), np.array(mu)
    # make barycentric
    M = mu.sum()
    rc = (mu[:, None] * pos).sum(0) / M
    vc = (mu[:, None] * vel).sum(0) / M
    pos -= rc; vel -= vc
    rq, vq = comet_state_b1950ecl(0.582621, 0.967933, 162.2617, 109.2028, 54.8507)
    rq, vq = b1950ecl_to_j2000eq(rq), b1950ecl_to_j2000eq(vq)
    # comet is heliocentric: add Sun's barycentric state
    cpos, cvel = pos[0] + rq, vel[0] + vq
    y0 = np.concatenate([pos.ravel(), cpos, vel.ravel(), cvel])
    return y0, mu

def rhs_factory(mu):
    n = len(mu)
    def f(t, y):
        r = y[:3*(n+1)].reshape(n+1, 3)
        a = np.zeros_like(r)
        d = r[None, :n, :] - r[:, None, :]          # (n+1, n, 3): from body i to massive j
        dist3 = np.sum(d*d, -1)**1.5
        for j in range(n):
            dist3[j, j] = np.inf
        a = np.sum(mu[None, :, None] * d / dist3[..., None], 1)
        return np.concatenate([y[3*(n+1):], a.ravel()])
    return f

def perihelion(sol, n, tguess, span=1500):
    """Time of minimum comet-Sun distance near tguess (days)."""
    ts = np.linspace(tguess - span, tguess + span, 30001)
    Y = sol.sol(ts)
    rc = Y[3*n:3*n+3] - Y[0:3]
    d = np.linalg.norm(rc, axis=0)
    k = np.argmin(d)
    lo, hi = ts[max(k-2, 0)], ts[min(k+2, len(ts)-1)]
    for _ in range(60):  # golden-section refine
        m1, m2 = lo + (hi-lo)*0.382, lo + (hi-lo)*0.618
        f = lambda t: np.linalg.norm(sol.sol(t)[3*n:3*n+3] - sol.sol(t)[0:3])
        if f(m1) < f(m2): hi = m2
        else: lo = m1
    return 0.5*(lo+hi)

def run(planets):
    y0, mu = setup(planets)
    n = len(mu)
    f = rhs_factory(mu)
    kw = dict(method='DOP853', rtol=1e-12, atol=1e-14, dense_output=True)
    fw = solve_ivp(f, (0, 82*365.25), y0, **kw)
    bw = solve_ivp(f, (0, -82*365.25), y0, **kw)
    P0 = 2*np.pi*np.sqrt((0.582621/(1-0.967933))**3 / K2)
    t_next = perihelion(fw, n, P0 - 600)
    t_prev = perihelion(bw, n, -P0 + 600)
    return t_prev, t_next, P0

def date(t):
    y, m, d, fd = erfa.jd2cal(T1682 + t, 0.0)
    return f"{y}-{m:02d}-{d + fd:05.2f}"

if __name__ == '__main__':
    allp = [1, 2, 3, 4, 5, 6, 7, 8]
    base = {}
    cases = [('none', []), ('Jupiter', [5]), ('Saturn', [6]), ('Uranus', [7]),
             ('Neptune', [8]), ('J+S', [5, 6]), ('inner (Me-Ma)', [1, 2, 3, 4]),
             ('all but U,N', [1, 2, 3, 4, 5, 6]), ('all', allp)]
    print(f"obs: 1607 {T1607_OBS - T1682:+.2f} d, 1759 {T1759_OBS - T1682:+.2f} d from 1682 perihelion")
    print(f"{'case':16s} {'prev':>12s} {'next':>12s} {'P_in':>9s} {'P_out':>9s} {'out-in':>8s} {'out-P0':>8s} {'in-P0':>8s}")
    for name, pl in cases:
        tp, tn, P0 = run(pl)
        print(f"{name:16s} {date(tp):>12s} {date(tn):>12s} {-tp:9.2f} {tn:9.2f} {tn+tp:8.2f} {tn-P0:8.2f} {-tp-P0:8.2f}")
