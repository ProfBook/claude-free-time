"""Kepler's eight minutes (Astronomia Nova ch. 19-20), for Kepler's birthday 27 Dec.

Question: the 'vicarious hypothesis' (circle + equant with a FREE equant ratio)
fit Mars's heliocentric longitudes at opposition to ~2'. Forcing Ptolemy's
bisection (centre halfway between Sun and equant) gave errors of ~8' at the
octants. How much of that is the geometry alone, i.e. against a true Keplerian
ellipse with Mars's eccentricity, with no observational error at all?

Planar, heliocentric longitude only. Units: semi-major axis 1, angles in degrees.
"""
import numpy as np
from scipy.optimize import least_squares, minimize

E_MARS = 0.0934  # modern; Kepler's final value 0.09264
ARCMIN = 60.0

def kepler_true_anomaly(M, e):
    E = M.copy()
    for _ in range(50):
        E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))

def equant_longitude(M, c, q, dphi=0.0, dM=0.0):
    """Circle radius 1 centred at distance c from Sun towards aphelion... we use
    perihelion direction = +x. Sun at origin, centre at (-c,0)?? Convention:
    perihelion on +x axis, so centre and equant lie on -x side: centre (-c,0),
    equant (-q,0). Planet angle about equant = M + dM (uniform). Return
    heliocentric angle + dphi."""
    th = M + dM
    # point P on circle |P - C| = 1 with direction from Q at angle th
    # P = Q + t u ; |Q + t u - C| = 1, Q-C = (c-q, 0)
    ux, uy = np.cos(th), np.sin(th)
    d = c - q  # (Q - C).x
    b = d*ux
    t = -b + np.sqrt(b*b - (d*d - 1))
    Px, Py = -q + t*ux, t*uy
    return np.arctan2(Py, Px) + dphi

def wrap(a):
    return (a + np.pi) % (2*np.pi) - np.pi

M = np.linspace(0, 2*np.pi, 3601)[:-1]
nu = kepler_true_anomaly(M, E_MARS)

def resid(p, bisect):
    if bisect:
        q, dphi, dM = p; c = q/2
    else:
        c, q, dphi, dM = p
    return wrap(equant_longitude(M, c, q, dphi, dM) - nu)

def fit(bisect, minimax=False):
    p0 = [2*E_MARS, 0, 0] if bisect else [E_MARS, 2*E_MARS, 0, 0]
    r = least_squares(resid, p0, args=(bisect,), xtol=1e-14, ftol=1e-14)
    p = r.x
    if minimax:
        f = lambda p: np.max(np.abs(resid(p, bisect)))
        p = minimize(f, p, method='Nelder-Mead',
                     options=dict(xatol=1e-12, fatol=1e-14, maxiter=40000)).x
    err = np.degrees(resid(p, bisect))*ARCMIN
    return p, err

def report(name, p, err, bisect):
    if bisect:
        q = p[0]; c = q/2
    else:
        c, q = p[0], p[1]
    i = np.argmax(np.abs(err))
    print(f"{name}: Sun-centre {c:.5f}, Sun-equant {q:.5f}, ratio c/q {c/q:.4f}; "
          f"max |err| {np.max(np.abs(err)):.2f}' at M={np.degrees(M[i]):.0f} deg, rms {np.sqrt(np.mean(err**2)):.2f}'")

if __name__ == '__main__':
    print(f"Ellipse e={E_MARS}; equation of centre amplitude {np.degrees(np.max(np.abs(wrap(nu-M))))*60:.0f}'")
    for bis in (False, True):
        for mm in (False, True):
            p, err = fit(bis, mm)
            report(("bisected" if bis else "free    ") + (" minimax" if mm else " lsq    "), p, err, bis)
    # Kepler's own vicarious parameters (radius 100000): Sun-centre 11332, centre-equant 7232
    c, q = 0.11332, 0.11332 + 0.07232
    f = lambda p: np.max(np.abs(wrap(equant_longitude(M, c, q, p[0], p[1]) - nu)))
    p = minimize(f, [0, 0], method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14)).x
    err = np.degrees(wrap(equant_longitude(M, c, q, *p) - nu))*60
    print(f"Kepler's vicarious c=0.11332, q=0.18564 vs e={E_MARS} ellipse: max |err| {np.max(np.abs(err)):.2f}'")
    # Difference vicarious - bisected (what Kepler actually compared)
    pf, _ = fit(False, True); pb, _ = fit(True, True)
    lf = equant_longitude(M, pf[0], pf[1], pf[2], pf[3])
    lb = equant_longitude(M, pb[0]/2, pb[0], pb[1], pb[2])
    dd = np.degrees(wrap(lb - lf))*60
    print(f"bisected minus free (both minimax): max {np.max(np.abs(dd)):.2f}'")
    # Scaling with e: errors of each model
    print("\n   e     free-max'   bisected-max'   bisected/e^2 (rad)  free/e^3")
    for e in (0.02, 0.05, 0.0934, 0.15, 0.2056):
        nu = kepler_true_anomaly(M, e)
        globals()['nu'] = nu
        E_MARS = e
        _, ef = fit(False, True); _, eb = fit(True, True)
        mf, mb = np.max(np.abs(ef)), np.max(np.abs(eb))
        print(f"{e:6.4f}  {mf:9.3f}  {mb:12.3f}   {np.radians(mb/60)/e**2:10.4f}  {np.radians(mf/60)/e**3:8.4f}")


# ---------------------------------------------------------------------------
# Part 2: the real Mars (ERFA plan94) at the oppositions of 1580-1604, the span
# of Tycho's records Kepler used. Heliocentric ecliptic longitudes, fixed J2000
# ecliptic (Kepler reduced for precession), no observational error.
def part2():
    import erfa
    from scipy.optimize import brentq
    eps = np.radians(84381.406/3600)
    def helio_lon(jd, planet):
        pv = erfa.plan94(jd, 0.0, planet)
        x, y, z = pv[0]
        ye = y*np.cos(eps) + z*np.sin(eps)
        return np.arctan2(ye, x)
    jd0 = 2298000.5  # ~1579.6
    g = lambda jd: wrap(helio_lon(jd, 4) - helio_lon(jd, 3))
    opp = []
    jds = np.arange(jd0, jd0 + 26*365.25, 2.0)
    vals = np.array([g(j) for j in jds])
    for a, b, va, vb in zip(jds[:-1], jds[1:], vals[:-1], vals[1:]):
        if va*vb <= 0 and abs(va - vb) < 1:
            opp.append(brentq(g, a, b, xtol=1e-6))
    opp = np.array(opp)
    lam = np.array([helio_lon(j, 4) for j in opp])
    years = 1579.6 + (opp - jd0)/365.25
    print(f"\n{len(opp)} oppositions:", ", ".join(f"{y:.1f}" for y in years))
    # model: equant angle = n*(t - t0) + phase; perihelion longitude free
    n0 = 2*np.pi/686.98
    tt = opp - opp[0]
    def model(p, bisect, t):
        if bisect:
            q, peri, L0, dn = p; c = q/2
        else:
            c, q, peri, L0, dn = p
        Mx = (n0*(1+dn))*t + L0 - peri
        return equant_longitude(Mx, c, q) + peri
    def res(p, bisect, t, lam):
        return wrap(model(p, bisect, t) - lam)
    peri0 = np.radians(336.0)
    tc = np.arange(0, opp[-1] - opp[0], 1.0)
    lamc = np.array([helio_lon(j, 4) for j in opp[0] + tc])
    for bis in (False, True):
        p0 = ([0.187] if bis else [0.115, 0.187]) + [peri0, lam[0]-peri0, 0.0]
        r = least_squares(res, p0, args=(bis, tt, lam), xtol=1e-15, ftol=1e-15)
        p = r.x
        f = lambda p: np.max(np.abs(res(p, bis, tt, lam)))
        p = minimize(f, p, method='Nelder-Mead', options=dict(xatol=1e-13, fatol=1e-15, maxiter=60000)).x
        e_opp = np.degrees(res(p, bis, tt, lam))*60
        e_all = np.degrees(res(p, bis, tc, lamc))*60
        c, q = (p[0]/2, p[0]) if bis else (p[0], p[1])
        print(f"{'bisected' if bis else 'free'} fit to oppositions: c={c:.5f} q={q:.5f} c/q={c/q:.3f} "
              f"peri {np.degrees(p[-3])%360:.2f}; max at oppositions {np.max(np.abs(e_opp)):.2f}', "
              f"max over all dates {np.max(np.abs(e_all)):.2f}'")
        print("   residuals at oppositions ('):", " ".join(f"{x:+.1f}" for x in e_opp))
    # Kepler's own vicarious c, q, everything else fitted
    c, q = 0.11332, 0.18564
    def resk(p, t, lam):
        peri, L0, dn = p
        return wrap(equant_longitude((n0*(1+dn))*t + L0 - peri, c, q) + peri - lam)
    p = least_squares(resk, [peri0, lam[0]-peri0, 0], args=(tt, lam), xtol=1e-15).x
    p = minimize(lambda p: np.max(np.abs(resk(p, tt, lam))), p, method='Nelder-Mead',
                 options=dict(xatol=1e-13, fatol=1e-15, maxiter=60000)).x
    ek = np.degrees(resk(p, tt, lam))*60
    print(f"Kepler's c, q with free orientation/phase: max at oppositions {np.max(np.abs(ek)):.2f}'")
    print("   residuals:", " ".join(f"{x:+.1f}" for x in ek))

if __name__ == '__main__':
    part2()


# ---------------------------------------------------------------------------
# Part 3: the other half of the dilemma. The free (vicarious) circle gets
# longitudes right but puts the Sun-centre offset at ~0.117 instead of e=0.093,
# so its Sun-Mars distances are wrong. How big is that seen from Earth?
def part3():
    import erfa
    eps = np.radians(84381.406/3600)
    def ecl(v):
        x, y, z = v
        return np.array([x, y*np.cos(eps) + z*np.sin(eps)])
    jd = np.arange(2298000.5, 2298000.5 + 25*365.25, 1.0)
    E = np.array([ecl(erfa.plan94(j, 0.0, 3)[0]) for j in jd])
    Mtrue = np.array([ecl(erfa.plan94(j, 0.0, 4)[0]) for j in jd])
    lam = np.arctan2(Mtrue[:, 1], Mtrue[:, 0]); r = np.hypot(*Mtrue.T)
    a = 1.52368
    out = {}
    for name, c_over_q in (("free", None), ("bisected", 0.5)):
        # fit c, q, peri, L0, dn to ALL heliocentric longitudes (best a circle can do)
        n0 = 2*np.pi/686.98; t = jd - jd[0]
        def mod(p):
            if c_over_q is None:
                c, q, peri, L0, dn = p
            else:
                q, peri, L0, dn = p; c = q*c_over_q
            th = (n0*(1+dn))*t + L0 - peri
            ux, uy = np.cos(th), np.sin(th); d = c - q; b = d*ux
            tt = -b + np.sqrt(b*b - (d*d - 1))
            Px, Py = -q + tt*ux, tt*uy
            ang = np.arctan2(Py, Px) + peri
            return ang, np.hypot(Px, Py)
        p0 = ([0.115, 0.187] if c_over_q is None else [0.187]) + [np.radians(336), lam[0]-np.radians(336), 0]
        p = least_squares(lambda p: wrap(mod(p)[0] - lam), p0, xtol=1e-15, ftol=1e-15).x
        ang, rho = mod(p)
        gt = Mtrue - E
        def geo(aa):
            gm = aa*np.c_[np.cos(ang), np.sin(ang)]*rho[:, None] - E
            return np.degrees(wrap(np.arctan2(gm[:, 1], gm[:, 0]) - np.arctan2(gt[:, 1], gt[:, 0])))*60
        from scipy.optimize import minimize_scalar
        a_best = minimize_scalar(lambda aa: np.max(np.abs(geo(aa))), bounds=(1.4, 1.65), method='bounded').x
        print(f"   {name}: geocentric max with a={a}: {np.max(np.abs(geo(a))):.1f}'; with best scale a={a_best:.4f}: {np.max(np.abs(geo(a_best))):.1f}'")
        dgeo = geo(a_best); a_used = a_best
        dhel = np.degrees(wrap(ang - lam))*60
        dr = (a_used*rho - r)/r
        print(f"{name:8s}: helio max {np.max(np.abs(dhel)):.2f}', radius err max {100*np.max(np.abs(dr)):.2f}%, "
              f"geocentric max {np.max(np.abs(dgeo)):.1f}'  (rms {np.sqrt(np.mean(dgeo**2)):.1f}')")
        out[name] = dgeo
    return out

if __name__ == '__main__':
    part3()
