"""Luna 1 (2 Jan 1959): which overspeed explains the 5,995 km miss?

Sources (fetch agent, 30 Dec 2026): Wikipedia 'Luna 1'; russianspaceweb.com/luna1.html;
orbitalfocus.uk Luna 1 diary.
  launch 16:41:24 UTC 2 Jan 1959; cutoff 731.2 s after liftoff (R)
  'extra 175 m/s' from the delayed Block E cutoff (W) vs
  'two-degree error in pointing of a ground-based radio-control antenna ... extra 42 m/s' (R)
  burnout speed '11.34 km/s relative to the surface of the Earth' (R)
  closest approach 5,995 km (W, O; from the surface per W), 4 Jan 02:52 (R) / 02:59 UTC (O)
  sodium release 113,000 km from Earth at 00:56-00:57 UTC 3 Jan (W, O)
  O: 4 Jan 06:00 UTC 426,700 km from Earth; 19:00 UTC 513,285 km; 5 Jan ~07:00 ~600,000 km
  heliocentric (W): a 1.146 AU, e 0.14767, q 0.9766, Q 1.315, i 0.01 deg, P 450 d

Model: spacecraft integrated in the barycentric frame under Sun, Earth, Moon (astropy
builtin ephemeris, splined). Burnout state: in the Moon's orbital plane at arrival,
radius R_E + h, flight-path angle gamma, inertial speed v, at polar angle theta.
Unknowns h, gamma are scanned (not documented); theta and v are fitted so that the
flown trajectory passes 5,995 km above the lunar surface at 02:59 UTC on 4 Jan,
on the side reached by arriving early. Then dv = speed decrease (same theta, h, gamma)
that makes the trajectory hit the Moon's centre. Planar launch geometry is a
simplification (Baikonur 46 N vs the Moon's declination is not modelled).
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, fsolve
from astropy.time import Time, TimeDelta
from astropy.coordinates import get_body_barycentric, solar_system_ephemeris
import astropy.units as u

solar_system_ephemeris.set("builtin")
GM = {"sun": 1.32712440018e11, "earth": 398600.4418, "moon": 4902.8}
R_E, R_M = 6378.137, 1737.4
AU = 1.495978707e8

T_LAUNCH = Time("1959-01-02 16:41:24", scale="utc")
T_BO = T_LAUNCH + TimeDelta(731.2, format="sec")
T_CA = Time("1959-01-04 02:59:00", scale="utc")
TCA = (T_CA - T_BO).sec
RP_FLOWN = R_M + 5995.0

# ephemeris splines, t in s from burnout, out to 40 days
sec = np.linspace(-3600, 40 * 86400, 4000)
tg = T_BO + TimeDelta(sec, format="sec")
SPL = {b: CubicSpline(sec, get_body_barycentric(b, tg).xyz.to(u.km).value.T)
       for b in ("sun", "earth", "moon")}
DSPL = {b: SPL[b].derivative() for b in SPL}

def rhs(t, y):
    r = y[:3]
    a = np.zeros(3)
    for b in SPL:
        d = SPL[b](t) - r
        a += GM[b] * d / np.linalg.norm(d) ** 3
    return np.concatenate([y[3:], a])

# Moon's orbit plane at nominal arrival (geocentric)
rm = SPL["moon"](TCA) - SPL["earth"](TCA)
vm = DSPL["moon"](TCA) - DSPL["earth"](TCA)
EX = rm / np.linalg.norm(rm)
EZ = np.cross(rm, vm); EZ /= np.linalg.norm(EZ)
EY = np.cross(EZ, EX)

def burnout_state(theta, v, h, gam):
    r = R_E + h
    rhat = np.cos(theta) * EX + np.sin(theta) * EY
    that = np.cross(EZ, rhat)
    vv = v * (np.sin(gam) * rhat + np.cos(gam) * that)
    return np.concatenate([SPL["earth"](0) + r * rhat, DSPL["earth"](0) + vv])

def fly(y0, tmax=3 * 86400, dense=False):
    return solve_ivp(rhs, (0, tmax), y0, method="DOP853", rtol=1e-11, atol=1e-6,
                     dense_output=True)

def closest(sol, tmax=3 * 86400):
    ts = np.linspace(0, tmax, 1500)
    d = [np.linalg.norm(sol.sol(t)[:3] - SPL["moon"](t)) for t in ts]
    i = int(np.argmin(d))
    lo, hi = ts[max(i - 1, 0)], ts[min(i + 1, len(ts) - 1)]
    for _ in range(60):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        f1 = np.linalg.norm(sol.sol(m1)[:3] - SPL["moon"](m1))
        f2 = np.linalg.norm(sol.sol(m2)[:3] - SPL["moon"](m2))
        if f1 < f2: hi = m2
        else: lo = m1
    t = 0.5 * (lo + hi)
    rel = sol.sol(t)[:3] - SPL["moon"](t)
    # signed: + if spacecraft is ahead of the Moon along the Moon's velocity
    vmt = DSPL["moon"](t) - DSPL["earth"](t)
    s = np.sign(np.dot(rel, vmt))
    return t, s * np.linalg.norm(rel)

def fit_flown(h, gam, guess, side=+1):
    def eqs(p):
        th, v = p
        sol = fly(burnout_state(th, v, h, gam))
        t, rp = closest(sol)
        return [(t - TCA) / 3600.0, (rp - side * RP_FLOWN) / 1000.0]
    th, v = fsolve(eqs, guess, xtol=1e-10)
    return th, v

def miss_for(th, v, h, gam):
    sol = fly(burnout_state(th, v, h, gam))
    return closest(sol), sol

def dv_to_hit(th, v, h, gam):
    """signed dv (km/s) with v - dv hitting the Moon's centre; + means flown was too fast"""
    f = lambda dv: miss_for(th, v - dv, h, gam)[0][1]
    f0 = f(0.0)
    for step in (0.01, 0.02, 0.04, 0.07, 0.1, 0.14, 0.2, 0.28, 0.4):
        for sgn in (+1, -1):
            if np.sign(f(sgn * step)) != np.sign(f0) and abs(f(sgn * step)) < 5e4:
                a, b = sorted((0.0, sgn * step))
                return brentq(f, a, b, xtol=1e-7)
    return np.nan

def helio(sol_long, t):
    y = sol_long.sol(t)
    r = y[:3] - SPL["sun"](t); v = y[3:] - DSPL["sun"](t)
    mu = GM["sun"]
    rn = np.linalg.norm(r); en = v @ v / 2 - mu / rn
    a = -mu / (2 * en)
    hv = np.cross(r, v)
    e = np.linalg.norm(np.cross(v, hv) / mu - r / rn)
    return a / AU, e, a * (1 - e) / AU, a * (1 + e) / AU, 2 * np.pi * np.sqrt(a ** 3 / mu) / 86400

def initial_guess(h, gam):
    # crude: scan theta for a speed that reaches the Moon's distance at TCA
    best = None
    for v in np.arange(10.95, 11.35, 0.04):
        for th in np.radians(np.arange(100, 300, 8)):
            sol = fly(burnout_state(th, v, h, gam), tmax=TCA * 1.05)
            d = np.linalg.norm(sol.sol(TCA)[:3] - SPL["moon"](TCA))
            if best is None or d < best[0]:
                best = (d, th, v)
    return best[1:]

def run_case(h, gam_deg, guess=None, side=+1):
    gam = np.radians(gam_deg)
    if guess is None:
        guess = initial_guess(h, gam)
    th, v = fit_flown(h, gam, guess, side)
    (t, rp), sol = miss_for(th, v, h, gam)
    dv = dv_to_hit(th, v, h, gam)
    (tn, _), _ = miss_for(th, v - dv, h, gam)
    # surface-relative speed if launch is due east at 45.9 N (upper bound on rotation help)
    vrot = 0.4651 * np.cos(np.radians(45.9))
    return dict(h=h, gam=gam_deg, theta=np.degrees(th), v=v, t_ca=t / 3600, rp=rp,
                dv=dv * 1000, t_nom=tn / 3600, dt_min=(tn - t) / 60, v_surf_east=v - vrot,
                th_rad=th)

def checks(c):
    gam = np.radians(c["gam"])
    sol = fly(burnout_state(c["th_rad"], c["v"], c["h"], gam), tmax=40 * 86400)
    out = {}
    for label, tstr in [("Na 3 Jan 00:57", "1959-01-03 00:57:00"),
                        ("4 Jan 06:00", "1959-01-04 06:00:00"),
                        ("4 Jan 19:00", "1959-01-04 19:00:00"),
                        ("5 Jan 07:00", "1959-01-05 07:00:00")]:
        t = (Time(tstr, scale="utc") - T_BO).sec
        out[label] = np.linalg.norm(sol.sol(t)[:3] - SPL["earth"](t))
    out["helio@30d"] = helio(sol, 30 * 86400)
    return out

R_SOI = 60000.0  # km; B-plane taken from the Moon-relative two-body state here

def bplane(th, v, h, gam, tmax=3 * 86400):
    """signed impact parameter (km, + = prograde about the Moon), time at R_SOI,
    and closest-approach time from the Moon-relative hyperbola"""
    def ev(t, y):
        return np.linalg.norm(y[:3] - SPL["moon"](t)) - R_SOI
    ev.terminal = True; ev.direction = -1
    sol = solve_ivp(rhs, (0, tmax), burnout_state(th, v, h, gam), method="DOP853",
                    rtol=1e-11, atol=1e-6, events=ev)
    if not sol.t_events[0].size:
        return np.nan, np.nan, np.nan, np.nan
    t = sol.t_events[0][0]; y = sol.y_events[0][0]
    r = y[:3] - SPL["moon"](t); w = y[3:] - DSPL["moon"](t)
    mu = GM["moon"]; rn = np.linalg.norm(r)
    vinf = np.sqrt(w @ w - 2 * mu / rn)
    hz = np.dot(np.cross(r, w), EZ)
    B = hz / vinf
    # hyperbolic time from r to periapsis
    a_h = mu / vinf ** 2
    e = np.sqrt(1 + (B / a_h) ** 2)
    F = np.arccosh((rn / a_h + 1) / e)
    dt = np.sqrt(a_h ** 3 / mu) * (e * np.sinh(F) - F)
    rp = a_h * (e - 1)
    return B, t + dt, rp, vinf

def hit_theta(v, h, gam, th_guess):
    f = lambda th: bplane(th, v, h, gam)[0]
    # bracket around guess
    for w in (0.01, 0.03, 0.08, 0.15, 0.3):
        a, b = th_guess - w, th_guess + w
        fa, fb = f(a), f(b)
        if np.isfinite(fa) and np.isfinite(fb) and np.sign(fa) != np.sign(fb):
            return brentq(f, a, b, xtol=1e-10)
    raise RuntimeError("no bracket")

def theta_scan(v, h, gam):
    best = None
    for th in np.radians(np.arange(150, 330, 2)):
        d = bplane(th, v, h, gam)[0]
        if np.isfinite(d) and (best is None or abs(d) < best[0]):
            best = (abs(d), th)
    return best[1]

# from the planar flown fits (h=200: v 11.17; h=600: 10.86) the speed that reaches the
# Moon in ~34 h; hit trajectories are built near those speeds.
if __name__ == "__main__" and len(sys.argv) == 1:
    import warnings; warnings.filterwarnings("ignore")
    print(f"burnout {T_BO.iso} UTC; flown closest approach {TCA/3600:.3f} h after burnout")
    b_flown = np.sqrt(RP_FLOWN ** 2 + 2 * RP_FLOWN * GM["moon"] / 2.4 ** 2)
    print(f"5,995 km above surface at v_inf ~2.4 km/s -> impact parameter {b_flown:.0f} km")
    for h, v0 in ((200, 11.15), (600, 10.84)):
        thg = None
        for g in (0, 10, 20, 30, 45, 60):
            gam = np.radians(g)
            if thg is None:
                thg = theta_scan(v0, h, gam)
            try:
                th = hit_theta(v0, h, gam, thg)
            except (RuntimeError, ValueError):
                thg = theta_scan(v0, h, gam); th = hit_theta(v0, h, gam, thg)
            thg = th + np.radians(9)  # next gamma shifts theta
            d = 0.005
            bp, tp, _, _ = bplane(th, v0 + d, h, gam)
            bm, tm, _, _ = bplane(th, v0 - d, h, gam)
            _, t0, _, vinf = bplane(th, v0, h, gam)
            dBdv = (bp - bm) / (2 * d * 1000)        # km per m/s
            dTdv = (tp - tm) / (2 * d * 1000) / 60   # min per m/s
            # timing part alone: Moon's speed times the arrival-time shift, projected
            print(f"h {h} gam {g:2d}  theta {np.degrees(th):6.1f}  T_hit {t0/3600:5.2f} h"
                  f"  v_inf(Moon) {vinf:.2f}  dB/dv {dBdv:7.1f} km/(m/s)  dT/dv {dTdv:5.2f} min/(m/s)"
                  f"  dv for b_flown {b_flown/abs(dBdv):7.1f} m/s")
            sys.stdout.flush()

def extra():
    """energy equivalence; heliocentric orbit vs speed (h=200, gam=20)"""
    import warnings; warnings.filterwarnings("ignore")
    h, v0 = 200, 11.15
    thg = None
    for hh, vv in ((200, 11.1731), (600, 10.8583)):
        c3 = vv ** 2 - 2 * GM["earth"] / (R_E + hh)
        print(f"h {hh}: flown fit v {vv} km/s -> C3 {c3:.2f} km2/s2, v_inf {np.sqrt(c3):.3f},"
              f" same energy at the surface {np.sqrt(c3 + 2*GM['earth']/R_E):.3f} km/s")
    gam = np.radians(20)
    th = hit_theta(v0, h, gam, theta_scan(v0, h, gam))
    for dv in (0.0, 0.0234, 0.04, 0.06):
        v = 11.1731 + dv
        sol = fly(burnout_state(th, v, h, gam), tmax=35 * 86400)
        a, e, q, Q, P = helio(sol, 30 * 86400)
        print(f"flown+{dv*1000:4.0f} m/s: helio a {a:.4f} e {e:.4f} q {q:.4f} Q {Q:.4f} P {P:.0f} d")
    print("Wikipedia: a 1.146 e 0.14767 q 0.9766 Q 1.315 P 450")

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "extra":
    extra()
