"""Ceres 1801: how good was Gauss's prediction, and how much did the 41-day arc pin?

Truth: JPL osculating elements for 1 Ceres at MJD 55400 (2010-07-22; the
sample row on ssd.jpl.nasa.gov/sb/elem_tables.html, J2000 ecliptic), integrated
back to 1801 as a test particle under the Sun + 8 planets, planet positions
from ERFA plan94 (heliocentric, with the indirect term). No other asteroids.

Observations: Piazzi's 19 positions (Monatliche Correspondenz Sept 1801) as
tabulated by Abdulle & Wanner 2002 (Elem. Math. 57, 45), geocentric ecliptic
longitude/latitude (latitude south). Times not given there: taken as Palermo
meridian transit (Piazzi used a meridian circle), computed here.

Gauss's December 1801 elements, same source, Table 1.2 ('Sonnenferne' =
aphelion longitude). Epoch 31 Dec 1800, mean longitude; the time of day is not
given, so noon at Seeberg (Zach's observatory, 10.72 E) is the default and
+-12 h is tested.

Usage: python3 ceres_gauss.py
"""
import numpy as np
import erfa
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

K = 0.01720209895
K2 = K * K
C = 173.1446327
INV_MASS = {1: 6023600.0, 2: 408523.71, 3: 328900.56, 4: 3098708.0,
            5: 1047.3486, 6: 3497.898, 7: 22902.98, 8: 19412.24}
EPS0 = np.radians(23.4392911)
PALERMO_LON, PALERMO_LAT = np.radians(13.3567), np.radians(38.1115)
SEEBERG_LON = 10.72

def jd(y, m, d):
    a, b = erfa.cal2jd(y, m, int(d))
    return a + b + (d - int(d))

def rx(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])

def kep2rv(a, e, i, Om, w, M, mu=K2):
    """heliocentric state in the elements' own ecliptic frame"""
    E = M
    for _ in range(50):
        E = E - (E - e*np.sin(E) - M) / (1 - e*np.cos(E))
    nu = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
    r = a*(1 - e*np.cos(E))
    p = a*(1 - e*e)
    rp = np.array([r*np.cos(nu), r*np.sin(nu), 0])
    vp = np.sqrt(mu/p)*np.array([-np.sin(nu), e + np.cos(nu), 0])
    cO, sO, ci, si, cw, sw = np.cos(Om), np.sin(Om), np.cos(i), np.sin(i), np.cos(w), np.sin(w)
    R = np.array([[cO*cw - sO*sw*ci, -cO*sw - sO*cw*ci, sO*si],
                  [sO*cw + cO*sw*ci, -sO*sw + cO*cw*ci, -cO*si],
                  [sw*si, cw*si, ci]])
    return R @ rp, R @ vp

def kepler_prop(r0, v0, dt, mu=K2):
    """two-body propagation via universal-free route: elements then M advance"""
    h = np.cross(r0, v0); r = np.linalg.norm(r0); v2 = v0 @ v0
    a = 1/(2/r - v2/mu)
    evec = ((v2 - mu/r)*r0 - (r0 @ v0)*v0)/mu; e = np.linalg.norm(evec)
    n = np.sqrt(mu/a**3)
    P = evec/e; Q = np.cross(h/np.linalg.norm(h), P)
    cosE = (1 - r/a)/e; sinE = (r0 @ v0)/(e*np.sqrt(mu*a))
    E0 = np.arctan2(sinE, cosE); M = E0 - e*np.sin(E0) + n*dt
    E = M
    for _ in range(50):
        E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return a*(np.cos(E) - e)*P + a*np.sqrt(1-e*e)*np.sin(E)*Q

# ---------- truth ----------
T0 = 2455400.5
Q_ECL2EQ = rx(EPS0)
r0, v0 = kep2rv(2.7653485, 0.07913825, *np.radians([10.58682, 80.39320, 72.58981, 113.4104434]))
r0, v0 = Q_ECL2EQ @ r0, Q_ECL2EQ @ v0

def planet(t, p):
    return np.array(erfa.plan94(t, 0.0, p)[0])

def rhs(planets):
    mus = [K2/INV_MASS[p] for p in planets]
    def f(t, y):
        r = y[:3]
        a = -K2*r/np.linalg.norm(r)**3
        for p, mu in zip(planets, mus):
            rp = planet(T0 + t, p); d = rp - r
            a += mu*(d/np.linalg.norm(d)**3 - rp/np.linalg.norm(rp)**3)
        return np.concatenate([y[3:], a])
    return f

def integrate(planets, t_end, y0=None, t_start=T0):
    y0 = np.concatenate([r0, v0]) if y0 is None else y0
    f = rhs(planets)
    g = lambda t, y: f(t + t_start - T0, y)
    return solve_ivp(g, (0, t_end - t_start), y0, method='DOP853', rtol=1e-11, atol=1e-13, dense_output=True)

ALL = [1, 2, 3, 4, 5, 6, 7, 8]
T_A, T_B = jd(1800, 12, 1), jd(1802, 3, 1)
_back = integrate(ALL, T_A)
def ceres_true(t, sol=None, ts=T0):
    sol = sol or _back
    return sol.sol(t - ts)[:3]

# ---------- observation model ----------
def ecl_of_date(t, helio_fn):
    """apparent geocentric ecliptic (true equinox & ecliptic of date) lon, lat in deg"""
    E = planet(t, 3)
    x = helio_fn(t) - E
    for _ in range(3):
        x = helio_fn(t - np.linalg.norm(x)/C) - E
    u = x/np.linalg.norm(x)
    vE = np.array(erfa.plan94(t, 0.0, 3)[1])/C   # annual aberration (heliocentric velocity, fine at 1")
    u = u + vE - u*(u @ vE); u /= np.linalg.norm(u)
    Npn = erfa.pnm06a(t, 0.0)                    # GCRS -> true equator of date
    dpsi, deps = erfa.nut06a(t, 0.0)
    eps = erfa.obl06(t, 0.0) + deps
    w = rx(-eps) @ (Npn @ u)
    return np.degrees(np.arctan2(w[1], w[0])) % 360, np.degrees(np.arcsin(w[2])), u

def transit_time(date_jd0, helio_fn):
    """UT JD of upper transit at Palermo near local evening of the civil date"""
    t = date_jd0 + 0.85   # ~20:24 UT guess
    for _ in range(6):
        _, _, u = ecl_of_date(t, helio_fn)
        v = erfa.pnm06a(t, 0) @ u
        ra = np.arctan2(v[1], v[0])
        ha = (erfa.gst06a(t, 0, t, 0) + PALERMO_LON - ra + np.pi) % (2*np.pi) - np.pi
        t -= ha/(2*np.pi)*0.99727
    return t

PIAZZI = [  # (day of Jan 1801, lon d m s, lat-south d m s)
    (1, (53, 23, 6.38), (3, 6, 45.16)), (2, (53, 19, 38.18), (3, 2, 26.46)),
    (3, (53, 16, 37.70), (2, 58, 8.04)), (4, (53, 14, 21.44), (2, 53, 51.98)),
    (10, (53, 7, 57.64), (2, 28, 53.64)), (13, (53, 10, 5.60), (2, 16, 46.08)),
    (14, (53, 11, 54.20), (2, 12, 54.02)), (19, (53, 26, 1.98), (1, 53, 37.82)),
    (21, (53, 34, 22.68), (1, 46, 13.06)), (22, (53, 39, 11.58), (1, 42, 28.80)),
    (23, (53, 44, 12.46), (1, 38, 46.78)), (28, (54, 15, 18.52), (1, 21, 4.92)),
    (30, (54, 30, 10.52), (1, 14, 14.24)), (31, (54, 38, 5.58), (1, 10, 51.02)),
    (32, (54, 46, 27.14), (1, 7, 34.18)), (33, (54, 55, 1.52), (1, 4, 18.10)),
    (36, (55, 22, 45.20), (0, 54, 34.54)), (39, (55, 53, 4.52), (0, 45, 8.28)),
    (42, (56, 26, 28.20), (0, 35, 55.02))]
dms = lambda x: x[0] + x[1]/60 + x[2]/3600
OBS_T = np.array([transit_time(jd(1801, 1, 1) + d - 1, ceres_true) for d, _, _ in PIAZZI])
OBS_L = np.array([dms(l) for _, l, _ in PIAZZI])
OBS_B = np.array([-dms(b) for _, _, b in PIAZZI])

def resid(helio_fn, ts=OBS_T, L=OBS_L, B=OBS_B):
    out = []
    for t, l, b in zip(ts, L, B):
        lc, bc, _ = ecl_of_date(t, helio_fn)
        out.append([((l - lc + 180) % 360 - 180)*np.cos(np.radians(b))*3600, (b - bc)*3600])
    return np.array(out)

# ---------- Gauss Dec 1801 elements ----------
def gauss_fn(dt_epoch=0.0):
    a = 10**0.4414902; e = 0.0819603
    Om = dms((81, 1, 44)); i = dms((10, 36, 21))
    varpi = dms((326, 53, 50)) - 180.0           # aphelion -> perihelion longitude
    L0 = dms((77, 54, 29))
    t_ep = jd(1800, 12, 31) + 0.5 - SEEBERG_LON/360 + dt_epoch
    n = K/a**1.5
    # frame: mean ecliptic & equinox of epoch -> GCRS
    tf = jd(1801, 7, 1)
    Rm = erfa.pmat06(tf, 0.0)                      # GCRS -> mean equator of date
    R = Rm.T @ rx(erfa.obl06(tf, 0.0))             # mean ecliptic of date -> GCRS
    def f(t):
        M = np.radians(L0 - varpi) + n*(t - t_ep)
        r, _ = kep2rv(a, e, np.radians(i), np.radians(Om), np.radians(varpi - Om), M)
        return R @ r
    return f

def sep_deg(l1, b1, l2, b2):
    l1, b1, l2, b2 = np.radians([l1, b1, l2, b2])
    c = np.sin(b1)*np.sin(b2) + np.cos(b1)*np.cos(b2)*np.cos(l1 - l2)
    return np.degrees(np.arccos(np.clip(c, -1, 1)))

RECOV = [('1801-12-07', jd(1801, 12, 7) + 0.2), ('1801-12-31', jd(1801, 12, 31) + 0.2),
         ('1802-01-01', jd(1802, 1, 1) + 0.2)]

# ---------- fits to Piazzi's data ----------
T_FIT = jd(1801, 1, 21)
FRAME = erfa.pmat06(jd(1801, 7, 1), 0.0).T @ rx(erfa.obl06(jd(1801, 7, 1), 0.0))

def kepler_model(p):
    a, e, i, Om, w, M = p
    r, v = kep2rv(a, e, i, Om, w, M); r, v = FRAME @ r, FRAME @ v
    return lambda t: kepler_prop(r, v, t - T_FIT)

def circ_model(p):
    a, i, Om, u = p
    return kepler_model([a, 1e-9, i, Om, 0.0, u])

def fit(model, p0, idx=None, L=OBS_L, B=OBS_B, lo=None, hi=None):
    idx = np.arange(len(OBS_T)) if idx is None else idx
    g = lambda p: resid(model(p), OBS_T[idx], L[idx], B[idx]).ravel()
    kw = {} if lo is None else dict(bounds=(lo, hi))
    s = least_squares(g, p0, x_scale='jac', **kw)
    return s.x, np.sqrt(np.mean(s.fun**2))

if __name__ == '__main__':
    print("== 1. Piazzi vs modern ephemeris (transit times assumed) ==")
    R = resid(ceres_true)
    for (d, _, _), t, (dl, db) in zip(PIAZZI, OBS_T, R):
        y, m, dd, fd = erfa.jd2cal(t, 0)
        print(f"  {m:2d}/{dd:2d} {fd*24:5.2f}h UT  dlon*cosb {dl:+7.1f}\"  dlat {db:+7.1f}\"")
    print(f"  mean {R.mean(0).round(1)}  sd {R.std(0, ddof=1).round(1)} arcsec")
    rate = np.diff(OBS_L)/np.diff(OBS_T)*3600
    print(f"  lon rate range {rate.min():+.0f} .. {rate.max():+.0f} \"/day (1 h timing = up to {abs(rate).max()/24:.0f}\")")

    print("\n== 2. Gauss's Dec-1801 elements vs truth ==")
    for dte in (0.0, -0.5, 0.5):
        gf = gauss_fn(dte)
        Rg = resid(gf)
        print(f"  epoch shift {dte:+.1f} d: fit to Piazzi rms {np.sqrt((Rg**2).mean()):.0f}\", mean {Rg.mean(0).round(0)}")
        for lab, t in RECOV:
            lg, bg, _ = ecl_of_date(t, gf); lt, bt, _ = ecl_of_date(t, ceres_true)
            print(f"     {lab}: Gauss {lg:7.3f} {bg:+6.3f}  true {lt:7.3f} {bt:+6.3f}  "
                  f"dlon {(lg-lt)*60*np.cos(np.radians(bt)):+6.1f}'  dlat {(bg-bt)*60:+5.1f}'  sep {sep_deg(lg,bg,lt,bt):.3f} deg")
    # heliocentric distance check
    gf = gauss_fn(); t = RECOV[1][1]
    print(f"  r_helio 31 Dec 1801: Gauss {np.linalg.norm(gf(t)):.4f}  true {np.linalg.norm(ceres_true(t)):.4f} AU;"
          f" helio angle {np.degrees(np.arccos(gf(t)@ceres_true(t)/np.linalg.norm(gf(t))/np.linalg.norm(ceres_true(t)))):.3f} deg")
    E = planet(t, 3); d = ceres_true(t) - E
    print(f"  geocentric distance 31 Dec 1801 {np.linalg.norm(d):.3f} AU;  elongation "
          f"{np.degrees(np.arccos(-E@d/np.linalg.norm(E)/np.linalg.norm(d))):.0f} deg")

    print("\n== 3. Fits to Piazzi's 19 positions, predicted 31 Dec 1801 ==")
    lt, bt, _ = ecl_of_date(RECOV[1][1], ceres_true)
    # true osculating state at T_FIT in FRAME for starting guesses
    rT = np.linalg.inv(FRAME) @ ceres_true(T_FIT)
    lon_h = np.arctan2(rT[1], rT[0])
    p_c0 = [2.77, np.radians(10.6), np.radians(81.0), lon_h - np.radians(81.0)]
    rows = []
    for name, model, p0, lo, hi in [
            ('circular', circ_model, p_c0, [1.5, 0, 0, -10], [5, 1, 7, 10]),
            ('circular a=2.0', None, None, None, None),
            ('ellipse (6 el.)', kepler_model, [2.77, 0.08, np.radians(10.6), np.radians(81), np.radians(73), np.radians(0)],
             [1.5, 0, 0, 0, -10, -10], [5, 0.6, 1, 7, 10, 10])]:
        if model is None:
            continue
        # several starts in a to find the global minimum (degenerate for circles)
        best = None
        for a0 in (2.0, 2.4, 2.77, 3.2, 3.8):
            pp = list(p0); pp[0] = a0
            if name.startswith('ellipse'):
                # mean anomaly start: put helio longitude right
                pp[5] = lon_h - pp[3] - pp[4]
            try:
                x, rms = fit(model, pp, lo=lo, hi=hi)
            except Exception:
                continue
            f = model(x); lp, bp, _ = ecl_of_date(RECOV[1][1], f)
            rows.append((name, a0, x[0], rms, sep_deg(lp, bp, lt, bt), (lp-lt)*np.cos(np.radians(bt)), bp-bt))
    for r in rows:
        print(f"  {r[0]:16s} start a={r[1]:.2f}: a={r[2]:.3f} rms {r[3]:5.1f}\"  -> 31 Dec off {r[4]:6.2f} deg (dlon {r[5]:+6.2f}, dlat {r[6]:+5.2f})")

    # circular: prediction error vs fixed a (shows how weakly the arc pins a)
    print("\n  circular orbit, a fixed, other 3 fitted:")
    for a in (2.4, 2.6, 2.7, 2.77, 2.85, 3.0, 3.2):
        m = lambda p, a=a: circ_model([a, *p])
        x, rms = fit(m, p_c0[1:])
        lp, bp, _ = ecl_of_date(RECOV[1][1], m(x))
        print(f"   a={a:.2f}: rms {rms:5.1f}\"  31 Dec off {sep_deg(lp, bp, lt, bt):5.2f} deg  (dlon {(lp-lt):+6.2f})")

    print("\n== 4. what the planets did between Jan and Dec 1801 ==")
    y0 = _back.sol(T_FIT - T0)
    for lab, pl in [('Sun only', []), ('Jupiter', [5]), ('all', ALL)]:
        s = integrate(pl, RECOV[1][1] + 1, y0=y0, t_start=T_FIT)
        f = lambda t, s=s: s.sol(t - T_FIT)[:3]
        lp, bp, _ = ecl_of_date(RECOV[1][1], f)
        print(f"  start true at 21 Jan, {lab:8s}: 31 Dec off {sep_deg(lp, bp, lt, bt)*3600:6.0f}\"")


# ---------- extras: run with  python3 ceres_gauss.py extra ----------
GM_PALLAS = K2*1.03e-10     # GM 13.6 km^3/s^2 (Dawn-era estimates ~13.6-14.3)
P0_PAL = kep2rv(2.7721532, 0.23099956, *np.radians([34.84090, 173.12950, 310.15094, 96.1482660]))
P0_PAL = (Q_ECL2EQ @ P0_PAL[0], Q_ECL2EQ @ P0_PAL[1])

def with_pallas(gm=GM_PALLAS):
    f0 = rhs(ALL)
    def f(t, y):
        c, p = y[:6], y[6:]
        dc = f0(t, c); dp = f0(t, p)
        d = p[:3] - c[:3]; rp = p[:3]
        dc[3:] += gm*(d/np.linalg.norm(d)**3 - rp/np.linalg.norm(rp)**3)
        return np.concatenate([dc, dp])
    y0 = np.concatenate([r0, v0, *P0_PAL])
    return solve_ivp(f, (0, T_A - T0), y0, method='DOP853', rtol=1e-11, atol=1e-13, dense_output=True)

def profile_ellipse(a_grid):
    out = []
    lt, bt, _ = ecl_of_date(RECOV[1][1], ceres_true)
    rT = np.linalg.inv(FRAME) @ ceres_true(T_FIT); lon_h = np.arctan2(rT[1], rT[0])
    prev = [0.08, np.radians(10.6), np.radians(81), np.radians(73), lon_h - np.radians(154)]
    for a in a_grid:
        m = lambda p, a=a: kepler_model([a, *p])
        best = None
        for start in (prev, [0.08, np.radians(10.6), np.radians(81), np.radians(73), lon_h - np.radians(154)]):
            try:
                x, rms = fit(m, start, lo=[0, 0, 0, -10, -10], hi=[0.7, 1, 7, 10, 10])
            except Exception:
                continue
            if best is None or rms < best[1]:
                best = (x, rms)
        x, rms = best; prev = list(x)
        lp, bp, _ = ecl_of_date(RECOV[1][1], m(x))
        out.append((a, x[0], rms, (lp - lt)*np.cos(np.radians(bt)), bp - bt))
    return out

if __name__ == '__main__' and __import__('sys').argv[-1] == 'extra':
    print("\n== 5. Pallas's pull on the 1801 truth ==")
    s = with_pallas()
    for lab, t in [('1801-01-21', OBS_T[8]), ('1801-12-31', RECOV[1][1])]:
        l0, b0, _ = ecl_of_date(t, ceres_true)
        l1, b1, _ = ecl_of_date(t, lambda tt: s.sol(tt - T0)[:3])
        print(f"  {lab}: adding Pallas moves Ceres dlon {(l1-l0)*3600:+.1f}\"  dlat {(b1-b0)*3600:+.1f}\"")
    Rp = resid(lambda tt: s.sol(tt - T0)[:3])
    print(f"  Piazzi residual mean with Pallas: {Rp.mean(0).round(1)}")

    print("\n== 6. Ellipse profile: fix a, fit 5 elements to Piazzi; prediction for 31 Dec ==")
    for a, _, rms, dl, db in profile_ellipse([2.55, 2.6, 2.65, 2.7, 2.75, 2.8, 2.85, 2.9, 3.0]):
        print(f"   a={a:.2f}: rms {rms:5.2f}\"  31 Dec dlon {dl:+6.2f} deg  dlat {db:+5.2f}")

    print("\n== 7. Circular fine scan ==")
    lt, bt, _ = ecl_of_date(RECOV[1][1], ceres_true)
    rT = np.linalg.inv(FRAME) @ ceres_true(T_FIT); lon_h = np.arctan2(rT[1], rT[0])
    for a in np.arange(2.50, 2.96, 0.05):
        best = None
        for Om0 in (60, 81, 100):
            m = lambda p, a=a: circ_model([a, *p])
            x, rms = fit(m, [np.radians(10.6), np.radians(Om0), lon_h - np.radians(Om0)])
            if best is None or rms < best[1]: best = (x, rms, m)
        x, rms, m = best
        lp, bp, _ = ecl_of_date(RECOV[1][1], m(x))
        print(f"   a={a:.2f}: rms {rms:6.1f}\"  i {np.degrees(x[0]):5.2f} Om {np.degrees(x[1])%360:6.2f}  31 Dec dlon {(lp-lt)*np.cos(np.radians(bt)):+6.2f} deg")

    print("\n== 8. Gauss's elements: which epoch-longitude shift fits Piazzi best? ==")
    for sh in np.arange(-0.6, 0.61, 0.1):
        gf = gauss_fn(0.0)
        a = 10**0.4414902; n = np.degrees(K/a**1.5)
        gfs = lambda t, sh=sh: gauss_fn(sh/n)(t)   # shift of mean longitude by sh deg
        Rg = resid(gfs)
        lg, bg, _ = ecl_of_date(RECOV[1][1], gfs)
        print(f"   L0 {sh:+.1f} deg: Piazzi rms {np.sqrt((Rg**2).mean()):6.0f}\" mean {Rg.mean(0).round(0)}  31 Dec dlon {(lg-lt)*np.cos(np.radians(bt))*60:+6.1f}'")
