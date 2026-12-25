"""Apollo 8 trans-Earth injection (25 Dec 1968): how precise did it have to be?

Documented (SP-4029 tables; Apollo 8 post-launch report M-932-68-08):
  launch GET 0 = 1968-12-21 12:51:00 UTC
  TEI ignition 89:19:16.6, alt 60.2 nmi, 5,342 ft/s, FPA -0.16 deg
  TEI cutoff   89:22:40.3, alt 66.1 nmi, 8,842 ft/s, FPA +5.10 deg
  duration 203.7 s (planned 198), dV 3,519 ft/s (planned 3,531)
  only return MCC: 4.8 ft/s at 103:59:54 (planned 5.0 at 104:16:10)
  entry interface (400,000 ft) 146:46:12.8, 36,221 ft/s, FPA -6.50 deg
Assumed (memory, flagged): SPS thrust 20,500 lbf, Isp 314 s.

Part 1: finite-burn check in the Moon's field alone (does a constant-thrust burn
of 203.7 s reproduce the cutoff speed, altitude and FPA?).
Part 2: planar Sun-Earth-Moon model with ephemeris positions. Circular retrograde
lunar orbit in the Moon's orbital plane; choose ignition phase and burn length
so that entry happens at the flown EI time with FPA -6.50; then measure
sensitivities of the entry angle to burn errors, and what the 4.8 ft/s MCC at
GET 104 could fix.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import fsolve
from astropy.time import Time, TimeDelta
from astropy.coordinates import get_body_barycentric, solar_system_ephemeris
import astropy.units as u

solar_system_ephemeris.set("builtin")
FT = 0.3048
NMI = 1852.0
GM_M = 4.9028e12
GM_E = 3.986004418e14
GM_S = 1.32712440018e20
R_M = 1737.4e3
R_E = 6378.137e3
H_EI = 400000 * FT
G0 = 9.80665
F = 20500 * 4.4482216     # N, assumed
ISP = 314.0               # s, assumed
MDOT = F / (ISP * G0)
DV_FLOWN = 3519.0 * FT
T_BURN = 203.7
# mass at ignition from rocket equation with flown dV and duration
M0 = MDOT * T_BURN / (1 - np.exp(-DV_FLOWN / (ISP * G0)))

GET0 = Time("1968-12-21 12:51:00", scale="utc")
def get(h, m, s):
    return GET0 + TimeDelta(h * 3600 + m * 60 + s, format="sec")
T_IGN = get(89, 19, 16.6)
T_EI = get(146, 46, 12.8)
T_MCC = get(103, 59, 54)

# ---------------- Part 1 -------------------------------------------------
def moon_only(steer):
    r0 = R_M + 60.2 * NMI
    v0 = 5342 * FT
    g = np.radians(-0.16)
    y0 = [r0, 0, v0 * np.sin(g), v0 * np.cos(g), M0]
    att0 = None
    def f(t, y):
        r = y[:2]; v = y[2:4]; m = y[4]
        a = -GM_M * r / np.linalg.norm(r) ** 3
        if steer == "tangent":
            d = v / np.linalg.norm(v)
        else:  # inertially fixed, along the mid-burn velocity of a tangent burn approx
            d = att0
        return [*v, *(a + F / m * d), -MDOT]
    if steer != "tangent":
        # fix attitude at the initial velocity rotated by half the burn arc
        th = 0.5 * T_BURN * v0 / r0 * 1.15
        c, s = np.cos(th), np.sin(th)
        d0 = np.array(y0[2:4]) / v0
        att0 = np.array([c * d0[0] - s * d0[1], s * d0[0] + c * d0[1]])
        # 'th' rotates toward +x... sign check: orbit moves +y at +x, so
        # forward rotation is counter-clockwise -> standard rotation is right.
    sol = solve_ivp(f, [0, T_BURN], y0, rtol=1e-10, atol=1e-6)
    r = sol.y[:2, -1]; v = sol.y[2:4, -1]
    alt = (np.linalg.norm(r) - R_M) / NMI
    sp = np.linalg.norm(v) / FT
    fpa = np.degrees(np.arcsin(np.dot(r, v) / np.linalg.norm(r) / np.linalg.norm(v)))
    return alt, sp, fpa

# ---------------- Part 2 -------------------------------------------------
t_grid = T_IGN + TimeDelta(np.arange(-3600, 64 * 3600, 600), format="sec")
sec = (t_grid - T_IGN).sec
def body(name):
    p = get_body_barycentric(name, t_grid).xyz.to(u.m).value.T
    return CubicSpline(sec, p)
SE, SM, SS = body("earth"), body("moon"), body("sun")

# orbital-plane frame (Moon's geocentric orbit at ignition), 2-D coordinates
rem = SM(0) - SE(0)
vem = SM(0, 1) - SE(0, 1)
hhat = np.cross(rem, vem); hhat /= np.linalg.norm(hhat)
e1 = rem / np.linalg.norm(rem)
e2 = np.cross(hhat, e1)
P = np.vstack([e1, e2])          # project 3-D -> plane
def proj(x):
    return P @ x

def accel(t, r):
    """geocentric: Earth central + Moon and Sun third-body (direct - indirect)"""
    a = -GM_E * r / np.linalg.norm(r) ** 3
    for S, gm in ((SM, GM_M), (SS, GM_S)):
        b = proj(S(t) - SE(t))
        d = r - b
        a -= gm * (d / np.linalg.norm(d) ** 3 + b / np.linalg.norm(b) ** 3)
    return a

def rhs(t, y, thrust_until=0.0, pitch=0.0):
    r = y[:2]; v = y[2:4]; m = y[4]
    a = accel(t, r)
    dm = 0.0
    if t < thrust_until:
        vrel = v - proj(SM(t, 1) - SE(t, 1))
        d = vrel / np.linalg.norm(vrel)
        c, s = np.cos(pitch), np.sin(pitch)
        d = np.array([c * d[0] - s * d[1], s * d[0] + c * d[1]])
        a = a + F / m * d
        dm = -MDOT
    return [*v, *a, dm]

def ei_event(t, y, *args):
    return np.linalg.norm(y[:2]) - (R_E + H_EI)
ei_event.terminal = True; ei_event.direction = -1

def lunar_state(theta, t0=0.0):
    """retrograde circular orbit, alt 60.2 nmi, phase theta from Earth line"""
    r0 = R_M + 60.2 * NMI
    vc = np.sqrt(GM_M / r0)
    rm, vm = proj(SM(t0) - SE(t0)), proj(SM(t0, 1) - SE(t0, 1))
    u_r = np.array([np.cos(theta), np.sin(theta)])
    u_t = np.array([np.sin(theta), -np.cos(theta)])   # retrograde (clockwise)
    return np.array([*(rm + r0 * u_r), *(vm + vc * u_t), M0])

R_NEAR = 60000e3
def near_event(t, y, *args):
    return np.linalg.norm(y[:2]) - R_NEAR
near_event.terminal = True; near_event.direction = -1

def conic_entry(r, v):
    """geocentric conic from state: vacuum perigee radius, and FPA / time-to-go
    at the EI radius (Earth-only, from r=60,000 km inward; small error)."""
    rn, vn = np.linalg.norm(r), np.linalg.norm(v)
    h = r[0] * v[1] - r[1] * v[0]
    eps = vn ** 2 / 2 - GM_E / rn
    a = -GM_E / (2 * eps)
    e = np.sqrt(1 + 2 * eps * h ** 2 / GM_E ** 2)
    rp = a * (1 - e)
    rei = R_E + H_EI
    vei = np.sqrt(2 * (eps + GM_E / rei))
    c = abs(h) / (rei * vei)
    fpa = -np.degrees(np.arccos(min(c, 1.0)))
    # elliptic Kepler time from current r (inbound) to max(rei, rp)
    def M_of(rr):
        E = np.arccos(np.clip((1 - rr / a) / e, -1, 1))
        return E - e * np.sin(E)
    n = np.sqrt(GM_E / a ** 3)
    tgo = (M_of(rn) - M_of(max(rei, rp))) / n
    return rp, fpa, vei, tgo

def fly(theta, tb, t0=0.0, pitch=0.0, mcc=None, full=False):
    """returns (time at R_NEAR, vacuum perigee radius, conic EI FPA, EI speed);
    with full=True integrates on to EI and returns the integrated values too."""
    y0 = lunar_state(theta, t0)
    tend = (T_EI - T_IGN).sec + 12 * 3600
    kw = dict(rtol=1e-11, atol=1e-4, method="DOP853")
    if mcc is None:
        sol = solve_ivp(rhs, [t0, tend], y0, args=(t0 + tb, pitch),
                        events=near_event, **kw)
    else:
        tm, dv_along = mcc
        s1 = solve_ivp(rhs, [t0, tm], y0, args=(t0 + tb, pitch), **kw)
        y1 = s1.y[:, -1].copy()
        y1[2:4] += dv_along * y1[2:4] / np.linalg.norm(y1[2:4])
        sol = solve_ivp(rhs, [tm, tend], y1, args=(0.0, 0.0),
                        events=near_event, **kw)
    if len(sol.t_events[0]) == 0:
        return None
    t = sol.t_events[0][0]; y = sol.y_events[0][0]
    rp, fpa, vei, tgo = conic_entry(y[:2], y[2:4])
    if not full:
        return t + tgo, rp, fpa, vei
    s2 = solve_ivp(rhs, [t, t + 6 * 3600], y, args=(0.0, 0.0),
                   events=ei_event, **kw)
    te = s2.t_events[0][0]; ye = s2.y_events[0][0]
    r, v = ye[:2], ye[2:4]
    g = np.degrees(np.arcsin(np.dot(r, v) / np.linalg.norm(r) / np.linalg.norm(v)))
    return te, g, np.linalg.norm(v)

def dv_of(tb):
    return ISP * G0 * np.log(M0 / (M0 - MDOT * tb))

T_EI_S = (T_EI - T_IGN).sec

def rp_for(gamma=-6.50, vei=36221.1 * FT):
    rei = R_E + H_EI
    h = rei * vei * np.cos(np.radians(gamma))
    eps = vei ** 2 / 2 - GM_E / rei
    a = -GM_E / (2 * eps); e = np.sqrt(1 + 2 * eps * h ** 2 / GM_E ** 2)
    return a * (1 - e)

if __name__ == "__main__":
    print(f"implied mass at ignition {M0:.0f} kg ({M0/0.45359237:.0f} lb); "
          f"propellant {MDOT*T_BURN:.0f} kg")
    for st in ("tangent", "fixed"):
        a, s, g = moon_only(st)
        print(f"Part 1 [{st}]: cutoff alt {a:.1f} nmi (66.1), speed {s:.0f} ft/s "
              f"(8842), FPA {g:.2f} (5.10)")
    print(f"vacuum perigee for -6.50 deg at EI: {(rp_for()-R_E)/1e3:.1f} km alt")
    RP = rp_for()
    def res(x):
        o = fly(x[0], x[1])
        return [(o[1] - RP) / 1e3, (o[0] - T_EI_S) / 60]
    x = np.array([np.radians(344.4), T_BURN])
    for it in range(8):
        f0 = np.array(res(x))
        J = np.empty((2, 2)); h = [np.radians(0.01), 0.05]
        for k in range(2):
            xp = x.copy(); xp[k] += h[k]
            J[:, k] = (np.array(res(xp)) - f0) / h[k]
        x = x - np.linalg.solve(J, f0)
        if np.max(np.abs(f0)) < 1e-4:
            break
    th, tb = x
    te, g, v = fly(th, tb, full=True)
    o = fly(th, tb)
    print(f"  conic vs integrated: EI time {o[0]-te:+.0f} s, FPA {o[2]-g:+.3f} deg")
    print(f"targeted: phase {np.degrees(th):.2f} deg, burn {tb:.1f} s (flown 203.7),"
          f" dV {dv_of(tb)/FT:.0f} ft/s (flown 3519, planned 3531)")
    print(f"  EI: FPA {g:.3f} (-6.50), speed {v/FT:.0f} ft/s (36221),"
          f" dt {(te-T_EI_S):.0f} s")
    base = fly(th, tb, full=True)

    def d_gamma(**kw):
        return fly(th, kw.pop("tb", tb), **kw, full=True)
    print("sensitivities of the entry angle (integrated to EI):")
    # burn length: 1 ft/s of dV
    dtb = FT / (F / (M0 - MDOT * tb))
    o = d_gamma(tb=tb + dtb)
    print(f"  +1 ft/s at TEI (burn +{dtb*1e3:.0f} ms): FPA {o[1]-base[1]:+.3f} deg,"
          f" EI time {o[0]-base[0]:+.0f} s")
    sens_dv = o[1] - base[1]
    o = d_gamma(pitch=np.radians(0.1))
    print(f"  +0.1 deg thrust pitch: FPA {o[1]-base[1]:+.3f} deg, EI {o[0]-base[0]:+.0f} s")
    sens_pitch = (o[1] - base[1]) / 0.1
    W = np.sqrt(GM_M / (R_M + 60.2 * NMI) ** 3)   # orbit rate, rad/s
    o = fly(th - W * 1.0, tb, t0=1.0, full=True)
    print(f"  ignition 1 s late (same burn): FPA {o[1]-base[1]:+.3f},"
          f" EI {o[0]-base[0]:+.0f} s")
    # the planned ignition was 89:16:10, 186.6 s earlier, on the same orbit:
    # unknowns are burn length and a constant pitch offset
    tp = -186.6; thp = th + W * 186.6
    def resp(x):
        o = fly(thp, x[0], t0=tp, pitch=np.radians(x[1]))
        if o is None:
            return [1e3, 1e3]
        return [(o[1] - RP) / 1e3, (o[0] - T_EI_S) / 60]
    best = None
    for pd in np.arange(-15, 15.1, 0.5):
        o = fly(thp, tb, t0=tp, pitch=np.radians(pd))
        if o is not None and (best is None or abs(o[1] - RP) < best[0]):
            best = (abs(o[1] - RP), pd)
    x = np.array([tb, best[1]])
    for it in range(10):
        f0 = np.array(resp(x)); J = np.empty((2, 2)); h = [0.05, 0.01]
        for k in range(2):
            xp = x.copy(); xp[k] += h[k]
            J[:, k] = (np.array(resp(xp)) - f0) / h[k]
        x = x - np.linalg.solve(J, f0)
        if np.max(np.abs(f0)) < 1e-4:
            break
    print(f"  same orbit, ignition at planned 89:16:10: burn {x[0]:.1f} s, pitch"
          f" {x[1]:+.2f} deg, ideal dV {dv_of(x[0])/FT:.0f} ft/s (planned 3531, 198 s)")
    print(f"  orbit arc in 186.6 s: {np.degrees(W*186.6):.1f} deg")
    # MCC at GET 103:59:54
    tm = (T_MCC - T_IGN).sec
    o = fly(th, tb, mcc=(tm, FT), full=True)
    sens_mcc = o[1] - base[1]
    # perpendicular (in-plane) unit burn at GET 104, for the most effective direction
    def fly_vec(dvx):
        y0 = lunar_state(th, 0.0)
        kw = dict(rtol=1e-11, atol=1e-4, method="DOP853")
        s1 = solve_ivp(rhs, [0, tm], y0, args=(tb, 0.0), **kw)
        y1 = s1.y[:, -1].copy(); y1[2:4] += dvx
        s2 = solve_ivp(rhs, [tm, tm + 60 * 3600], y1, args=(0.0, 0.0),
                       events=ei_event, **kw)
        ye = s2.y_events[0][0]
        return np.degrees(np.arcsin(np.dot(ye[:2], ye[2:4]) /
                                    np.linalg.norm(ye[:2]) / np.linalg.norm(ye[2:4])))
    s1 = solve_ivp(rhs, [0, tm], lunar_state(th, 0.0), args=(tb, 0.0),
                   rtol=1e-11, atol=1e-4, method="DOP853")
    vv = s1.y[2:4, -1]; ua = vv / np.linalg.norm(vv); up = np.array([-ua[1], ua[0]])
    ga = fly_vec(FT * ua) - base[1]; gp = fly_vec(FT * up) - base[1]
    gmax = np.hypot(ga, gp)
    print(f"  at GET 104 per ft/s: along {ga:+.3f}, perpendicular {gp:+.3f},"
          f" best direction {gmax:.3f} deg")
    print(f"  +1 ft/s along velocity at GET 104: FPA {sens_mcc:+.3f} deg,"
          f" EI {o[0]-base[0]:+.0f} s")
    print(f"  => 4.8 ft/s at GET 104 moves entry by {4.8*sens_mcc:+.2f} deg; "
          f"equivalent TEI error {4.8*sens_mcc/sens_dv:+.2f} ft/s "
          f"({4.8*sens_mcc/sens_dv/3519*1e6:.0f} ppm) or "
          f"{4.8*sens_mcc/sens_pitch:+.3f} deg pitch")
    print(f"  upper bound: 4.8 ft/s in the best direction = {4.8*gmax:.2f} deg of entry angle")
    for corr in (0.5, 1.0):
        print(f"  +-{corr} deg corridor half-width = TEI dV +-{corr/abs(sens_dv):.1f} ft/s"
              f" ({corr/abs(sens_dv)/3519*100:.2f}%), or pitch +-{corr/abs(sens_pitch):.3f} deg")
