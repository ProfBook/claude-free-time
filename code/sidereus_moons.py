"""Galileo's Sidereus Nuncius (Jan-Mar 1610) Jupiter-satellite distances vs a modern theory.

Satellites: Lieske E5 as given in Meeus ch. 44 (pymeeus.JupiterMoons), Jupiter VSOP87.
Observer: Padua (45.408 N, 11.877 E). Time: Galileo's hours counted from sunset
(apparent, h0 = -0.833 deg, astropy), plus a global offset dt that is fitted.
Distances: Carlos 1880 translation (Gutenberg #46036), paraphrased by a fetch
agent; positions signed west = +, arcminutes, built cumulatively from his gaps.

Usage: python3 sidereus_moons.py
"""
import itertools
import math
import warnings

import numpy as np
from astropy import units as u
from astropy.coordinates import AltAz, EarthLocation, get_sun
from astropy.time import Time
from pymeeus.Epoch import Epoch
from pymeeus.JupiterMoons import JupiterMoons as JM

warnings.filterwarnings("ignore")
PADUA = EarthLocation(lat=45.408 * u.deg, lon=11.877 * u.deg, height=12 * u.m)
DT_SEC = 120.0  # Delta T around 1610 (~2 min; negligible at this level)
NAMES = ["I", "II", "III", "IV"]

# (month, day, hours after sunset, positions in arcmin W+, note)
# hour=None means no hour printed; we use 1.0 and flag it.
OBS = [
    (1, 12, 1.0, [-2, 2], ""),
    (1, 13, None, [-2, 1, 2, 3], "first 4"),
    (1, 15, 3.0, [2, 4, 6, 10], ""),
    (1, 15, 7.0, [3, 4, 8.5], ""),
    (1, 16, 1.0, [-2 / 3, 2 / 3, 8], ""),
    (1, 17, 0.5, [-3, 11], ""),
    (1, 18, 1 / 3, [-8, 10], ""),
    (1, 19, 2.0, [-6, 5, 9], ""),
    (1, 21, 0.5, [-5 / 6, -10 / 6, -15 / 6, 4], "E spacing 'about 50s' est."),
    (1, 22, 2.0, [-5, 1, 5 / 3, 7], ""),
    (1, 22, 6.0, [-5, 4 / 3, 8 / 3, 4], ""),
    (1, 23, 2 / 3, [-29 / 3, -8 / 3, 10 / 3], ""),
    (1, 24, None, [-11.5, -2.5, -2], ""),
    (1, 24, 6.0, [-5, -3], "two merged"),
    (1, 25, 5 / 3, [-6, -1], ""),
    (1, 26, 2 / 3, [-34 / 3, -16 / 3, 3], ""),
    (1, 27, 1.0, [-7], ""),
    (1, 30, 1.0, [-2.5, 3, 4], ""),
    (1, 31, 2.0, [-17 / 6, -7 / 3, 10], ""),
    (2, 1, 2.0, [-6, -1 / 3, 8], ""),
    (2, 2, None, [-6, 4, 12], ""),
    (2, 2, 7.0, [-17 / 3, -5 / 3, 6, 14], ""),
    (2, 3, 7.0, [-1.5, 2, 12], ""),
    (2, 4, 2.0, [-11 / 3, -2 / 3, 4, 10], ""),
    (2, 4, 7.0, [-2.5, -2, 4, 7], ""),
    (2, 6, None, [-2, 3], ""),
    (2, 7, None, [-2, -1], ""),
    (2, 8, 1.0, [-17 / 3, -16 / 3, -4 / 3], ""),
    (2, 9, 0.5, [-11, -7, 4], ""),
    (2, 10, 1.5, [-10, -1 / 3], ""),
    (2, 11, 1.0, [-12, -4, 4], ""),
    (2, 12, 2 / 3, [-10, -2 / 3, 1, 8], ""),
    (2, 13, 0.5, [-6, -2, 4], ""),
    (2, 15, 1.0, [-19 / 6, -7 / 6, -5 / 6], ""),
    (2, 16, 6.0, [-7, 5, 8], ""),
    (2, 17, 1.0, [-3, 10], ""),
    (2, 17, 6.0, [-5 / 6, 12], ""),
    (2, 18, 1.0, [-3, 2, 10], ""),
    (2, 18, 6.0, [-29 / 6, -11 / 6, 3, 10], ""),
    (2, 19, 2 / 3, [7, 13], ""),
    (2, 21, 1.5, [-2, 3, 10], ""),
    (2, 25, 1.5, [-8, -4, 2], ""),
    (2, 26, 0.5, [-10, 6], ""),
    (2, 26, 5.0, [-11, 1, 6], "W 6 assumed kept"),
    (2, 27, 1 + 4 / 60, [-10, -0.5, 2.5, 3.5], ""),
    (2, 28, 1.0, [-9, 2], ""),
    (3, 1, 2 / 3, [-22 / 3, -10 / 3, -3, -2], ""),
    (3, 2, 2 / 3, [-7, -6.5, 2], ""),
]

_sunset_cache = {}


def sunset_jd_ut(month, day):
    key = (month, day)
    if key in _sunset_cache:
        return _sunset_cache[key]
    t0 = Time(f"1610-{month:02d}-{day:02d}T15:00:00", scale="ut1")
    ts = t0 + np.linspace(0, 3, 1801) * u.hour
    alt = get_sun(ts).transform_to(AltAz(obstime=ts, location=PADUA)).alt.deg
    i = np.where((alt[:-1] > -0.833) & (alt[1:] <= -0.833))[0][0]
    f = (alt[i] + 0.833) / (alt[i] - alt[i + 1])
    jd = ts[i].jd + f * (ts[i + 1].jd - ts[i].jd)
    _sunset_cache[key] = jd
    return jd


def moons_arcmin(jd_ut):
    """Return list of (name, X arcmin W+, Y arcmin, Z radii, visible) for the 4 moons."""
    e = Epoch(jd_ut + DT_SEC / 86400.0)
    pos = JM.rectangular_positions_jovian_equatorial(e)
    delta = JM.calculate_delta(e)[0]
    rj = 98.44 / delta / 60.0  # arcmin per equatorial radius
    # shadow check: positions as seen from the Sun
    spos = JM.rectangular_positions_jovian_equatorial(e, solar=True)
    out = []
    for k, ((x, y, z), (xs, ys, zs)) in enumerate(zip(pos, spos)):
        r_persp = math.hypot(x, y * 1.071374)
        occ = r_persp < 1.0 and z > 0
        transit = r_persp < 1.0 and z < 0
        ecl = math.hypot(xs, ys * 1.071374) < 1.0 and zs > 0
        out.append((NAMES[k], x * rj, y * rj, z, not (occ or transit or ecl),
                    "occ" if occ else "tr" if transit else "ecl" if ecl else ""))
    return out, rj


def match(gal, model):
    """Best order-preserving assignment of Galileo's list to visible model moons."""
    vis = sorted([m for m in model if m[4]], key=lambda m: m[1])
    g = sorted(gal)
    best = None
    if len(g) > len(vis):
        return None
    for comb in itertools.combinations(range(len(vis)), len(g)):
        sse = sum((g[i] - vis[j][1]) ** 2 for i, j in enumerate(comb))
        if best is None or sse < best[0]:
            best = (sse, [vis[j] for j in comb])
    return best[1]


def residuals(dt_h, scale=1.0, verbose=False):
    gs, ms, rows = [], [], []
    for (mo, d, h, gal, note) in OBS:
        hh = 1.0 if h is None else h
        jd = sunset_jd_ut(mo, d) + (hh + dt_h) / 24.0
        model, rj = moons_arcmin(jd)
        mt = match(gal, model)
        if mt is None:
            rows.append((mo, d, h, gal, None, model, note))
            continue
        for gv, m in zip(sorted(gal), mt):
            gs.append(gv)
            ms.append(m[1])
        rows.append((mo, d, h, gal, mt, model, note))
    return np.array(gs), np.array(ms), rows


def fit_scale(g, m):
    # model = s * galileo, least squares through origin
    return float(np.dot(g, m) / np.dot(g, g))


if __name__ == "__main__":
    print("Sunset 7 Jan 1610 Padua (UT):", Time(sunset_jd_ut(1, 7), format="jd").iso)
    # Qualitative early nights
    for (mo, d, h, txt) in [(1, 7, 1.0, "2 E, 1 W"), (1, 8, 1.0, "3 W, equal gaps"),
                            (1, 10, 1.0, "2 E, third hidden?"), (1, 11, 1.0, "2 E")]:
        model, rj = moons_arcmin(sunset_jd_ut(mo, d) + h / 24)
        print(f"{mo}/{d} Galileo: {txt:22s} model:",
              ", ".join(f"{n} {x:+.1f}'{'(' + f + ')' if f else ''}" for n, x, y, z, v, f in model))

    print("\nScan of global time offset (h) added to Galileo's hours-after-sunset:")
    for dt in np.arange(-1.0, 1.01, 0.25):
        g, m, _ = residuals(dt)
        s = fit_scale(g, m)
        r0 = m - g
        r1 = m - s * g
        print(f" dt {dt:+.2f}h  n={len(g)}  rms(raw) {np.sqrt(np.mean(r0**2)):.2f}'  "
              f"scale {s:.3f}  rms(scaled) {np.sqrt(np.mean(r1**2)):.2f}'  "
              f"median|res| {np.median(np.abs(r1)):.2f}'")

    dts = np.arange(-1.0, 1.001, 0.05)
    rms = []
    for dt in dts:
        g, m, _ = residuals(dt)
        rms.append(np.sqrt(np.mean((m - fit_scale(g, m) * g) ** 2)))
    dbest = dts[int(np.argmin(rms))]
    g, m, rows = residuals(dbest)
    s = fit_scale(g, m)
    print(f"\nBest dt {dbest:+.2f} h, scale {s:.3f}, rms {min(rms):.2f}'")
    # robust: scale from median ratio for |g|>=3
    big = np.abs(g) >= 3
    print(f"median model/Galileo ratio for |g|>=3': {np.median(m[big] / g[big]):.3f} (n={big.sum()})")
    print(f"same, |g|<3': {np.median(m[~big] / g[~big]):.3f} (n={(~big).sum()})")

    print("\nPer-observation (dt=best; model X arcmin W+, flags: occ/tr/ecl):")
    allres = []
    for (mo, d, h, gal, mt, model, note) in rows:
        hs = "  ?" if h is None else f"{h:3.1f}"
        mstr = " ".join(f"{n}{x:+.1f}{('/' + f) if f else ''}" for n, x, y, z, v, f in
                        sorted(model, key=lambda q: q[1]))
        if mt is None:
            print(f"{mo}/{d:02d} h{hs} G {gal} -> NO MATCH | {mstr}")
            continue
        res = [m_[1] - s * gv for gv, m_ in zip(sorted(gal), mt)]
        allres += res
        gstr = " ".join(f"{gv:+.1f}" for gv in sorted(gal))
        ids = "".join(m_[0].ljust(4) for m_ in mt)
        print(f"{mo}/{d:02d} h{hs} G [{gstr}] ids {ids} res "
              f"{' '.join(f'{r:+.1f}' for r in res)} | {mstr} {note}")
    allres = np.array(allres)
    print(f"\n|res| quantiles 50/80/95%: {np.percentile(np.abs(allres), [50, 80, 95]).round(2)}")

    # Error vs distance: is the error proportional (scale-type) or constant?
    bins = [0, 1.5, 3, 6, 9, 20]
    print("\nResidual (model - Galileo, unscaled) by |Galileo distance|:")
    for a, b in zip(bins[:-1], bins[1:]):
        k = (np.abs(g) >= a) & (np.abs(g) < b)
        if k.sum():
            r = (np.abs(m[k]) - np.abs(g[k]))
            print(f"  {a:>4}-{b:<3}' n={k.sum():2d} mean(|m|-|g|) {r.mean():+.2f}' "
                  f"sd {r.std():.2f}'  mean ratio {np.mean(np.abs(m[k]) / np.abs(g[k])):.2f}")
