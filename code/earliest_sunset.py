"""Earliest sunset / latest sunrise vs latitude (December side).

Sun's declination and equation of time from astropy (2026, hourly is overkill; daily
at local noon is enough). Sunset in local mean solar time:
    T_set = 12h - E + H/15,  cos H = (sin h0 - sin phi sin d)/(cos phi cos d),
h0 = -0.833 deg (refraction + semidiameter). Declination evaluated near sunset
by iterating once. Compares the exact minimum date with the small-tau formula
    tau* = |E'| / K,  K = 4*(180/pi) * 2a * tan(phi) sec^2(eps) / sin(H)   [min/day^2]
"""
import numpy as np
from astropy.time import Time
from astropy.coordinates import get_sun, GeocentricTrueEcliptic
import astropy.units as u
from astropy.coordinates import solar_system_ephemeris

t0 = Time("2026-01-01T00:00:00", scale="utc")
hours = np.arange(0, 366 * 24 + 1, 1.0)  # hourly samples, UT
t = t0 + hours * u.hour
# get_sun returns GCRS, whose equator is the J2000 one; by 2026 precession moves
# the equinox ~0.36 deg, enough to shift the solstice by ~9 h and E by ~1.4 min.
# Use the true equator and equinox of date (TETE), which is what GAST refers to.
from astropy.coordinates import TETE
sun = get_sun(t).transform_to(TETE(obstime=t))
ra = sun.ra.rad
dec = sun.dec.rad
# equation of time: E = GMST-based mean sun minus apparent sun hour angle.
# Hour angle of sun at Greenwich = GAST - RA; mean sun HA = UT - 12h.
gast = t.sidereal_time("apparent", "greenwich").rad
ha_app = (gast - ra)
ha_mean = (hours % 24 - 12) / 24 * 2 * np.pi
E = (ha_app - ha_mean + np.pi) % (2 * np.pi) - np.pi  # rad
E_min = E * 720 / np.pi  # minutes (2pi = 1440 min)

def interp(x, xp, fp):
    return np.interp(x, xp, fp)

h0 = np.radians(-0.833)
days = np.arange(0, 365)

def sun_events(phi_deg, lon_deg=0.0):
    phi = np.radians(phi_deg)
    sets, rises = [], []
    for d in days:
        out = []
        for sign in (+1, -1):
            T = 12 * 60 + sign * 6 * 60.0  # guess in minutes local mean time
            for _ in range(4):
                ut_h = d * 24 + (T - 4 * lon_deg) / 60
                dd = interp(ut_h, hours, dec)
                ee = interp(ut_h, hours, E_min)
                c = (np.sin(h0) - np.sin(phi) * np.sin(dd)) / (np.cos(phi) * np.cos(dd))
                if abs(c) > 1:
                    T = np.nan
                    break
                H = np.degrees(np.arccos(c))
                T = 720 - ee + sign * 4 * H
            out.append(T)
        sets.append(out[0]); rises.append(out[1])
    return np.array(sets), np.array(rises)

def date(d):
    return (t0 + d * u.day).iso[:10]

if __name__ == "__main__":
    # solstice day index
    sol = days[np.argmin(np.interp(days * 24 + 12, hours, dec))]
    Ep = np.gradient(np.interp(days * 24.0 + 12, hours, E_min))  # min/day
    print("Dec solstice (daily sample):", date(sol), " E'(sol) = %.3f min/day" % Ep[sol])
    eps = np.radians(23.44); a = eps * (2 * np.pi / 365.2422) ** 2 / 2
    print("lat  earliest_set  set(LMT)  latest_rise  rise(LMT)  gap_set  gap_rise  approx_gap")
    for lat in [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 64, 66]:
        s, r = sun_events(lat)
        # restrict to Sep-Mar window around Dec solstice for the 'December' extrema
        win = (days >= 243) | (days <= 60)
        ds = days[win][np.nanargmin(s[win])]
        dr = days[win][np.nanargmax(r[win])]
        dsol = lambda d: (d - sol + 182) % 365 - 182
        phi = np.radians(lat)
        if lat > 0:
            c = (np.sin(h0) + np.sin(phi) * np.sin(eps)) / (np.cos(phi) * np.cos(eps))
            sH = np.sin(np.arccos(np.clip(c, -1, 1)))
            K = 4 * 180 / np.pi * 2 * a * np.tan(phi) / np.cos(eps) ** 2 / sH
            approx = abs(Ep[sol]) / K
        else:
            approx = np.inf
        fm = lambda m: "%02d:%02d" % divmod(int(round(m)), 60)
        print(f"{lat:3d}  {date(ds)}    {fm(s[ds])}    {date(dr)}   {fm(r[dr])}   {dsol(ds):+5d}   {dsol(dr):+5d}   {approx:6.1f}")

def refined_gap(lat, Ep, sol):
    """Same small-tau balance, but with exact declination curvature at the solstice
    (d''= tan(eps) * lambda'^2, lambda' = Sun's December ecliptic speed, faster near
    perihelion) and E' taken at the extremum itself (fixed point), not at the solstice."""
    eps = np.radians(23.44)
    lam_dot = np.radians(1.019)  # deg/day in late December
    dpp = np.tan(eps) * lam_dot ** 2
    phi = np.radians(lat); h0 = np.radians(-0.833)
    c = (np.sin(h0) + np.sin(phi) * np.sin(eps)) / (np.cos(phi) * np.cos(eps))
    sH = np.sin(np.arccos(c))
    K = 4 * 180 / np.pi * dpp * np.tan(phi) / np.cos(eps) ** 2 / sH
    tau = abs(Ep[sol]) / K
    for _ in range(20):
        tau = abs(np.interp(sol - tau, days, Ep)) / K
    return tau

if __name__ == "__main__":
    sol = days[np.argmin(np.interp(days * 24 + 12, hours, dec))]
    Ep = np.gradient(np.interp(days * 24.0 + 12, hours, E_min))
    print("\nrefined small-tau gap (sunset side):")
    print("  ".join(f"{lat}:{refined_gap(lat, Ep, sol):.1f}" for lat in [20, 30, 40, 45, 50, 55, 60, 66]))
