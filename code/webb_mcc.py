"""Webb's mid-course corrections: why late is expensive, in a pocket model.

Planar Sun-(Earth+Moon) circular restricted 3-body problem, rotating frame.
A nominal transfer leaves perigee (altitude H) with exactly the speed that puts
it on the boundary between 'falls back to Earth' and 'transits past L2'
(i.e. on the stable manifold of some L2 Lyapunov orbit; one scalar condition).
A launch short by dv0 at perigee is repaired at time t by a single burn along
the velocity (the only cheap direction allowed: Webb can push away from the
Sun but never toward it). We find the burn size by bisection on the fate.

Checks against Petersen, Richon & Stringer (NTRS 20220010207):
  MCC-1a at L+12.5 h = 20.0 m/s, launch biased low on purpose;
  -3 sigma launch would cost 'an additional 10 m/s';
  +-3 sigma total MCC 13.5-35.4 m/s around 24.25 nominal.
Unknown in the sources: perigee altitude and separation time. Webb separated
~27 min after launch; I put perigee at L+0.45 h and vary H.
"""
import numpy as np
from scipy.integrate import solve_ivp

AU = 1.495978707e11
GM_S = 1.32712440018e20
GM_E = 3.986004418e14 * (1 + 1 / 81.30056)  # Earth + Moon
mu = GM_E / (GM_S + GM_E)
n = np.sqrt((GM_S + GM_E) / AU**3)  # rad/s
VU = AU * n  # velocity unit, m/s
TU = 1 / n   # time unit, s
RE = 6378.137e3

xE = 1 - mu


def L2():
    x = xE + (mu / 3) ** (1 / 3)
    for _ in range(50):
        r1, r2 = x + mu, x - xE
        f = x - (1 - mu) / r1**2 - mu / r2**2
        df = 1 + 2 * (1 - mu) / r1**3 + 2 * mu / r2**3
        x -= f / df
    return x


xL2 = L2()


def rhs(t, s):
    x, y, vx, vy = s
    r1 = np.hypot(x + mu, y)
    r2 = np.hypot(x - xE, y)
    ax = 2 * vy + x - (1 - mu) * (x + mu) / r1**3 - mu * (x - xE) / r2**3
    ay = -2 * vx + y - (1 - mu) * y / r1**3 - mu * y / r2**3
    return [vx, vy, ax, ay]


ESC = 2.5e9 / AU         # 2.5 million km from Earth: left the Hill region
BACK = 0.6e9 / AU        # back within 600,000 km of Earth after leaving


def ev_esc(t, s): return np.hypot(s[0] - xE, s[1]) - ESC
ev_esc.terminal = True


def ev_back(t, s):
    return np.hypot(s[0] - xE, s[1]) - BACK
ev_back.terminal = True
ev_back.direction = -1


def fate(s0, t0=0.0, T=400 * 86400):
    """+1 leaves the Hill region (via L2 in practice), -1 falls back
    (returns within 600,000 km), 0 undecided."""
    sol = solve_ivp(rhs, (t0, t0 + T / TU), s0, method="DOP853",
                    rtol=1e-11, atol=1e-14, events=[ev_esc, ev_back])
    if sol.t_events[0].size:
        return 1
    if sol.t_events[1].size:
        return -1
    return 0


def perigee_state(H, theta, v):
    """Perigee at altitude H (m), Earth-centred angle theta from +x (rotating
    frame), prograde inertial speed v (m/s), converted to rotating frame."""
    r = (RE + H) / AU
    x = xE + r * np.cos(theta)
    y = r * np.sin(theta)
    # inertial velocity perpendicular to radius, prograde (counterclockwise)
    vin = v / VU
    vx_i, vy_i = -vin * np.sin(theta), vin * np.cos(theta)
    # rotating-frame velocity relative to Earth (which is at rest there):
    # v_rot = v_in - omega x (r - r_E), omega = z-hat in these units
    vx = vx_i + y
    vy = vy_i - (x - xE)
    return np.array([x, y, vx, vy])


def leave(s, t0, dt):
    """Propagate state s from time t0 by dt (seconds)."""
    sol = solve_ivp(rhs, (t0, t0 + dt / TU), s, method="DOP853",
                    rtol=1e-12, atol=1e-15)
    return sol.y[:, -1]


def critical(f, lo, hi, tol=1e-6):
    """Bisection: f(lo)=-1 (falls back), f(hi)=+1 (transits)."""
    flo, fhi = f(lo), f(hi)
    assert flo == -1 and fhi == 1, (lo, hi, flo, fhi)
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        if f(mid) == 1:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def vcrit(H, theta):
    """Critical perigee speed (m/s, inertial, Earth-relative)."""
    vesc = np.sqrt(2 * GM_E / (RE + H))
    return critical(lambda v: fate(perigee_state(H, theta, v)),
                    vesc - 60, vesc + 20, tol=1e-5)


def mcc(H, theta, vstar, dv0, t_burn_h, T_SEP_H=0.45):
    """Burn along velocity at launch time t_burn_h (hours after launch) that
    repairs a perigee deficit dv0 (m/s). Returns burn size (m/s)."""
    s0 = perigee_state(H, theta, vstar - dv0)
    dt = (t_burn_h - T_SEP_H) * 3600
    s = leave(s0, 0.0, dt)
    v = s[2:]
    u = v / np.linalg.norm(v)

    def f(db):
        s1 = s.copy()
        s1[2:] = v + u * db / VU
        return fate(s1, dt / TU)
    return critical(f, 0.0, 200.0, tol=1e-4), s


def describe(s):
    r = np.hypot(s[0] - xE, s[1]) * AU / 1e3
    # inertial Earth-relative speed: v_rot + omega x (r - rE)
    vx = s[2] - s[1]
    vy = s[3] + (s[0] - xE)
    return r, np.hypot(vx, vy) * VU


def gto_apogee_shift(dvp, hp=250e3, ha=35786e3):
    """Apogee-height change of an Ariane-style GTO for a perigee speed error."""
    rp, ra = RE + hp, RE + ha
    a = (rp + ra) / 2
    vp = np.sqrt(GM_E * (2 / rp - 1 / a))
    v2 = vp + dvp
    a2 = 1 / (2 / rp - v2**2 / GM_E)
    return 2 * a2 - rp - ra


if __name__ == "__main__":
    SK = 2.5  # m/s per year of station-keeping (Petersen+ 2022)
    print(f"mu={mu:.6e}  L2 at {(xL2 - xE) * AU / 1e9:.4f} million km")
    th = np.radians(200)
    for H in (180e3, 300e3, 600e3):
        vs = vcrit(H, th)
        vesc = np.sqrt(2 * GM_E / (RE + H))
        print(f"H {H/1e3:4.0f} km: v* = {vs:.3f} m/s, {vesc - vs:.2f} below "
              "local escape")
    H = 300e3
    vs = vcrit(H, th)
    # calibrate the perigee deficit so the 12.5 h burn is the flown 20.03 m/s
    lo, hi = 3.0, 5.0
    for _ in range(25):
        mid = (lo + hi) / 2
        b, _ = mcc(H, th, vs, mid, 12.5)
        lo, hi = (mid, hi) if b < 20.033 else (lo, mid)
    dv0 = (lo + hi) / 2
    print(f"\nperigee deficit giving a 20.03 m/s MCC-1a at L+12.5 h: "
          f"{dv0:.3f} m/s ({dv0 / vs * 1e6:.0f} ppm of {vs:.0f} m/s)")
    print(f"{'t (h)':>6} {'r (km)':>9} {'v (m/s)':>8} {'burn':>7} "
          f"{'v_p*dv0/v':>9} {'extra':>6} {'SK yr':>6}")
    base = None
    for tb in (1, 2, 4, 7.5, 11.5, 12.5, 13.5, 14.5, 19.5, 24, 28.5, 36, 60, 96):
        b, s = mcc(H, th, vs, dv0, tb)
        r, v = describe(s)
        if tb == 12.5:
            base = b
        print(f"{tb:6.1f} {r:9.0f} {v:8.1f} {b:7.2f} {vs * dv0 / v:9.2f}"
              + (f" {b - base:6.2f} {(b - base) / SK:6.2f}" if base else ""))
    # launch accuracy
    k = 20.033 / dv0
    print(f"\nMCC-1a per m/s of perigee error at 12.5 h: {k:.2f}")
    s3 = (35.387 - 24.253) / k, (24.253 - 13.478) / k
    print(f"paper's 3-sigma MCC spread -> perigee 3 sigma {s3[0]:.2f}/{s3[1]:.2f}"
          f" m/s, 1 sigma ~{np.mean(s3) / 3:.2f} m/s")
    print(f"'additional 10 m/s' for -3 sigma -> {10 / k:.2f} m/s at perigee")
    print(f"flown launch +0.08 sigma -> {0.08 * np.mean(s3) / 3 * 100:.1f} cm/s")
    sig = np.mean(s3) / 3
    print(f"GTO-equivalent: 1 sigma {sig:.2f} m/s -> apogee "
          f"{gto_apogee_shift(sig) / 1e3:.1f} km")
    print(f"nominal bias {dv0:.2f} m/s = {dv0 / sig:.1f} sigma below critical")
