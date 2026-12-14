"""Compare Reinsch (2003, astro-ph/0201074, Eq. 1) with the exact computation in
earliest_sunset.py, with and without refraction (Reinsch ignores it)."""
import numpy as np
import earliest_sunset as es

Ny, al, ecc, psi = 365.2564, np.radians(23.44), 0.01672, 1.92 * np.pi
dl = 2 * np.pi * np.sqrt(1 - ecc**2) / (Ny * (1 - ecc * np.cos(psi)) ** 2)

def reinsch(lat):
    l = np.radians(lat)
    return ((dl - 2 * np.pi / Ny * np.cos(al)) * np.sqrt(np.cos(2 * al) + np.cos(2 * l))
            / (np.sqrt(2) * dl**2 * np.tan(al) * np.sin(l)))

# continuous (sub-day) extremum: fit parabola around the discrete max of sunrise time
sol_jd = 354 + 20.83 / 24  # 2026 Dec solstice 21 Dec 20:50 UT as day index from 1 Jan (approx)
def gap(lat, h0deg):
    es.h0 = np.radians(h0deg)
    s, r = es.sun_events(lat)
    out = []
    dd = np.concatenate([np.arange(300, 365), np.arange(365, 425)])  # Oct 28 .. Feb 28, continuous
    for arr, sgn in ((r, +1), (s, -1)):
        y = np.concatenate([arr[300:], arr[:60]])
        i = np.nanargmax(y) if sgn > 0 else np.nanargmin(y)
        y0, y1, y2 = y[i - 1], y[i], y[i + 1]
        x = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
        out.append(dd[i] + x + 0.5 - sol_jd)   # +0.5: samples are noon-ish local
    return out

print("lat  Reinsch   exact(no refr) rise/set     exact(refr) rise/set")
for lat in [10, 20, 24.55, 30, 37.77, 40, 45, 50, 55, 60, 61.22, 64.82, 66]:
    a = gap(lat, 0.0); b = gap(lat, -0.833)
    print(f"{lat:5.2f}  {reinsch(lat):6.1f}    {a[0]:+6.1f} {a[1]:+6.1f}          {b[0]:+6.1f} {b[1]:+6.1f}")
