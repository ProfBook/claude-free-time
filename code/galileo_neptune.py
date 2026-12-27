"""Galileo and Neptune, Dec 1612 - Jan 1613: geometry check.

Ephemeris: ERFA plan94 (heliocentric J2000; Neptune ~11" over 1800-2050, <=1.5x
that over 1000-3000), light-time iterated, geocentric astrometric directions
(no aberration: it is common to all objects in a few-arcmin field). Star 'a' is
HIP 59164 (V 6.98) from the d3-celestial copy of Hipparcos, J2000 positions to
1e-4 deg, NO proper motion applied (unknown here; 387 yr x 10-50 mas/yr =
4-20"). Observer: Florence (43.77 N, 11.25 E). Times UT (TT-UT ~ 1-2 min
ignored).

Usage: python3 galileo_neptune.py  (needs pyerfa; pymeeus optional, json from
d3-celestial optional, defaults to the hard-coded HIP 59164 position)
"""
import numpy as np
import erfa

C = 173.1446327        # au/day
LAT, LON = np.radians(43.77), np.radians(11.25)
A_RADEC = (182.0025, 0.6213)   # HIP 59164, J2000 (d3-celestial stars.14.json)

def jd(y, m, d, ut=0.0):
    a, b = erfa.cal2jd(y, m, d)      # JD at 0h UT of the date
    return a + b + ut / 24.0

def helio(t, p):
    return np.array(erfa.plan94(t, 0.0, p)[0])

def app(t, p):
    E = helio(t, 3); x = helio(t, p) - E
    for _ in range(3):
        x = helio(t - np.linalg.norm(x) / C, p) - E
    r = np.linalg.norm(x); return x / r, r

def uv(ra, de):
    ra, de = np.radians(ra), np.radians(de)
    return np.array([np.cos(de)*np.cos(ra), np.cos(de)*np.sin(ra), np.sin(de)])

def radec(u):
    return np.degrees(np.arctan2(u[1], u[0])) % 360, np.degrees(np.arcsin(u[2]))

def sep(u, v):
    return np.degrees(np.arccos(np.clip(u @ v, -1, 1))) * 3600

def off(u, ref):
    """tangent-plane (East, North) offset of u from ref, arcsec"""
    ra0, de0 = [np.radians(x) for x in radec(ref)]
    e = np.array([-np.sin(ra0), np.cos(ra0), 0])
    n = np.array([-np.sin(de0)*np.cos(ra0), -np.sin(de0)*np.sin(ra0), np.cos(de0)])
    return np.degrees(np.array([u @ e, u @ n])) * 3600

def alt(u, t):
    v = erfa.pnm06a(t, 0) @ u
    ra, de = np.arctan2(v[1], v[0]), np.arcsin(v[2])
    ha = erfa.gst06a(t, 0, t, 0) + LON - ra
    return np.degrees(np.arcsin(np.sin(LAT)*np.sin(de) + np.cos(LAT)*np.cos(de)*np.cos(ha)))

def sun(t):
    x = -helio(t, 3); return x / np.linalg.norm(x)

def rj(dist):    # Jupiter equatorial radius in arcsec
    return 71492 / 1.495978707e8 / dist * 206264.8

A = uv(*A_RADEC)

def part1_track():
    print("Part 1: Neptune near Jupiter (05 UT each morning)")
    prev = None
    for k in range(0, 70):
        t = jd(1612, 12, 15, 5.0) + k
        n, _ = app(t, 8); j, dj = app(t, 5)
        ra, de = radec(n)
        rate = None if prev is None else (ra - prev) * 3600 * np.cos(np.radians(de))
        prev = ra
        y, m, d, _ = erfa.jd2cal(t, 0)
        if k % 4 == 0 or sep(n, j) < 400 or (m == 1 and 26 <= d <= 29):
            print(f"  {y}-{m:02d}-{d:02d}  N-J {sep(n,j)/60:6.2f}' = {sep(n,j)/rj(dj):5.1f} Rj"
                  f"   Neptune dRA {'' if rate is None else f'{rate:6.1f}'}\"/day")
    ts = np.arange(jd(1612, 12, 20), jd(1613, 1, 10), 0.02)
    ras = np.unwrap(np.radians([radec(app(t, 8)[0])[0] for t in ts]))
    i = np.argmax(ras)
    print("  Neptune stationary in RA:", erfa.jd2cal(ts[i], 0))
    lon = np.unwrap([np.arctan2(*(erfa.ecm06(t, 0) @ app(t, 8)[0])[[1, 0]]) for t in ts])
    print("  Neptune stationary in ecl. longitude:", erfa.jd2cal(ts[np.argmax(lon)], 0))
    ts = np.arange(jd(1613, 1, 3), jd(1613, 1, 4), 1 / 1440)
    s = [(sep(*[app(t, p)[0] for p in (8, 5)]), t) for t in ts]
    smin, tmin = min(s)
    inside = [t for ss, t in s if ss < rj(app(t, 5)[1])]
    print(f"  occultation by Jupiter: min sep {smin:.1f}\" at {erfa.jd2cal(tmin,0)}; "
          f"behind disc {erfa.jd2cal(inside[0],0)[3]*24:.2f}-{erfa.jd2cal(inside[-1],0)[3]*24:.2f} UT;"
          f" Jupiter alt at mid {alt(app(tmin,5)[0], tmin):.0f} deg, Sun {alt(sun(tmin), tmin):.0f}")

def window(y, m, d):
    """UT hours on the morning of date when Jupiter > 10 deg and Sun < -12 deg"""
    hs = [h for h in np.arange(0, 8, 0.25)
          if alt(app(jd(y, m, d, h), 5)[0], jd(y, m, d, h)) > 10
          and alt(sun(jd(y, m, d, h)), jd(y, m, d, h)) < -12]
    return hs[0], hs[-1]

def part2_star_a():
    print("Part 2: Jupiter, star a (HIP 59164), Neptune = b, mornings of Jan 1613")
    for d in (26, 27, 28, 29):
        h0, h1 = window(1613, 1, d)
        for h in (h0, h1):
            t = jd(1613, 1, d, h)
            n, _ = app(t, 8); j, dj = app(t, 5); R = rj(dj)
            jn, ja = off(n, j), off(A, j)
            perp = (jn[0]*ja[1] - jn[1]*ja[0]) / np.linalg.norm(ja)
            print(f"  Jan {d} {h:4.2f} UT  a-b {sep(A,n):5.1f}\" ({sep(A,n)/R:4.1f} Rj)  "
                  f"J-a {sep(A,j)/R:4.1f} Rj  J-b {sep(n,j)/R:4.1f} Rj  b off line J-a {perp:6.1f}\"")

def part3_meeus():
    try:
        from pymeeus.Epoch import Epoch
        from pymeeus.Neptune import Neptune
    except ImportError:
        return
    t = jd(1613, 1, 28, 5.0)
    l, b, r = Neptune.geometric_heliocentric_position(Epoch(t))
    x = helio(t, 8)
    xe = erfa.ecm06(2451545.0, 0) @ x          # J2000 eq -> ecliptic of J2000 (approx)
    # Meeus gives ecliptic & equinox of date: rotate plan94 to ecliptic of date
    xd = erfa.ecm06(t, 0) @ x
    lp, bp = np.degrees(np.arctan2(xd[1], xd[0])) % 360, np.degrees(np.arcsin(xd[2]/np.linalg.norm(xd)))
    print(f"Part 3: heliocentric Neptune 28 Jan 1613, VSOP87 (pymeeus) - plan94: "
          f"dl {(float(l)-lp)*3600:.1f}\"  db {(float(b)-bp)*3600:.1f}\"  dr {(float(r)-np.linalg.norm(x))*1.496e8:.0f} km")

if __name__ == "__main__":
    part1_track(); part2_star_a(); part3_meeus()
