"""Julian-calendar date of the astronomical December solstice, 45 BC - AD 400.

Question (notes/13): Roman almanacs (Columella, Pliny) put bruma on 25 Dec (VIII Kal. Ian.).
Where did the real solstice fall in the Julian calendar when the Christmas date appears?
Method: astropy apparent geocentric ecliptic longitude of the Sun (true equinox of date)
= 270 deg, found by bisection. Time scale TT; Delta-T (~2-3 h in antiquity) ignored,
irrelevant at the 1-day level. Output: Julian calendar date (astropy 'jd' -> Julian cal).
"""
import numpy as np
import erfa
from astropy.time import Time
from astropy.coordinates import get_sun, GeocentricTrueEcliptic
import astropy.units as u

def lam(jd):
    t = Time(jd, format="jd", scale="tt")
    return get_sun(t).transform_to(GeocentricTrueEcliptic(equinox=t)).lon.deg

def julian_cal(jd):
    # Meeus ch.7, Julian calendar (no Gregorian switch)
    jd = jd + 0.5; Z = int(jd); F = jd - Z
    A = Z; B = A + 1524; C = int((B - 122.1) / 365.25)
    D = int(365.25 * C); E = int((B - D) / 30.6001)
    day = B - D - int(30.6001 * E) + F
    month = E - 1 if E < 14 else E - 13
    year = C - 4716 if month > 2 else C - 4715
    return year, month, day

def solstice(year):  # astronomical year numbering (0 = 1 BC)
    # start from Julian-calendar Dec 15 of that year
    jd0 = 1721057.5 + 365.25 * year  # rough; refine
    y, m, d = julian_cal(jd0)
    jd0 += (year - y) * 365.25 + (12 - m) * 30.5 + (15 - d)
    a, b = jd0, jd0 + 15
    fa = (lam(a) - 270 + 180) % 360 - 180
    for _ in range(40):
        c = 0.5 * (a + b); fc = (lam(c) - 270 + 180) % 360 - 180
        if np.sign(fc) == np.sign(fa): a, fa = c, fc
        else: b = c
    return 0.5 * (a + b)

if __name__ == "__main__":
    for Y in [-44, 1, 100, 200, 243, 274, 300, 336, 354, 400]:
        y, m, d = julian_cal(solstice(Y))
        lbl = f"{-Y+1} BC" if Y <= 0 else f"AD {Y}"
        print(f"{lbl:>8}: solstice = Julian {m:02d}-{d:05.2f} (year {y})")
