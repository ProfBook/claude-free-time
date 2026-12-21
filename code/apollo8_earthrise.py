"""Apollo 8 Earthrise geometry (24 Dec 1968, ~16:39 UT).

Questions: how big and how lit was the Earth seen from lunar orbit, how fast
does it rise over the limb from a ~112 km circular orbit, and what does the
~58 s gap between the b/w frame AS08-13-2329 and the colour AS08-14-2383
imply?  Photo times are derived from NASA SVS 4129 frame numbers (30 fps),
so +-1 s.  Orbit: post-LOI-2, roughly 112 x 110 km (from memory; flagged).

Uses astropy's built-in ephemeris (no download).  Moon-centred vectors.
"""
import numpy as np
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, solar_system_ephemeris
import astropy.units as u

solar_system_ephemeris.set("builtin")

R_MOON = 1737.4      # km
GM_MOON = 4902.80    # km^3/s^2
R_EARTH = 6371.0     # km (mean); equatorial 6378.1
H = 111.0            # km, mean orbit altitude (assumption)

T_BW = Time("1968-12-24 16:38:42", scale="utc")
T_COL = Time("1968-12-24 16:39:40", scale="utc")


def geometry(t):
    e = get_body_barycentric("earth", t).xyz.to(u.km).value
    m = get_body_barycentric("moon", t).xyz.to(u.km).value
    s = get_body_barycentric("sun", t).xyz.to(u.km).value
    me = e - m                       # Moon -> Earth
    es = s - e                       # Earth -> Sun
    d = np.linalg.norm(me)
    # phase angle at Earth between Sun and observer (Moon)
    cosang = np.dot(es, -me) / (np.linalg.norm(es) * d)
    phase = np.degrees(np.arccos(cosang))
    frac = (1 + np.cos(np.radians(phase))) / 2   # illuminated fraction
    return d, phase, frac


d, phase, frac = geometry(T_COL)
diam = np.degrees(2 * np.arcsin(R_EARTH / d))
print(f"Moon-Earth distance (centre-centre): {d:,.0f} km")
print(f"Earth angular diameter from lunar orbit: {diam:.3f} deg "
      f"({diam*60:.0f} arcmin; Moon from Earth is ~{np.degrees(2*R_MOON/(d-R_EARTH))*60:.0f}')")
print(f"Earth phase angle {phase:.1f} deg, illuminated fraction {frac:.3f}")

# Lunar phase seen from Earth (complement)
print(f"=> Moon seen from Earth was {1-frac:.3f} lit (waxing, ~{(1-frac)*100:.0f}%)")

# Orbit
a = R_MOON + H
T = 2 * np.pi * np.sqrt(a**3 / GM_MOON)
rate = 360 / (T / 60)
dip = np.degrees(np.arccos(R_MOON / a))
print(f"\nOrbit a={a:.0f} km, period {T/60:.1f} min, angular rate {rate:.2f} deg/min")
print(f"Horizon dip below local horizontal: {dip:.1f} deg")
print(f"=> Earth rises at the limb when spacecraft is {90+dip:.1f} deg from the sub-Earth point")

# Earth is not exactly in the orbit plane; vertical rise rate = rate*cos(beta).
for beta in (0, 5, 10, 15):
    r = rate * np.cos(np.radians(beta))
    print(f"  beta={beta:2d} deg: rise {r:.2f} deg/min; full disc clears limb in "
          f"{diam / r * 60:.0f} s")

gap = (T_COL - T_BW).to(u.s).value
for beta in (0, 10):
    r = rate * np.cos(np.radians(beta))
    print(f"\nb/w -> colour gap {gap:.0f} s: Earth climbs {r*gap/60:.2f} deg "
          f"= {r*gap/60/diam:.2f} Earth diameters (beta={beta})")

# Lens: Hasselblad 500EL, 70 mm film (image ~55 mm square), 250 mm Sonnar
fov = np.degrees(2 * np.arctan(27.5 / 250))
print(f"\n250 mm lens on 55 mm frame: field {fov:.1f} deg; Earth spans "
      f"{diam/fov*100:.0f}% of frame width ({diam/fov*55:.1f} mm on film)")
fov80 = np.degrees(2 * np.arctan(27.5 / 80))
print(f"80 mm lens: field {fov80:.1f} deg; Earth {diam/fov80*55:.1f} mm on film")

# How far away is the visible limb, and how low does the Earth hug it?
limb = np.sqrt(a**2 - R_MOON**2)
print(f"\nDistance to visible limb: {limb:.0f} km")
# Earthrise as seen standing on the surface: libration only, ~ +-8 deg over a month
print("On the surface: Earth stays within ~ +-8 deg (libration) of a fixed spot; "
      "a near-limb 'earthrise' takes days, not seconds.")

# ---- Lighting at the moment of earthrise, in the Earth-Moon-Sun plane ----
# Approximation: put the spacecraft orbit in the plane spanned by Moon->Earth
# and Moon->Sun (true orbit plane differs by <~15 deg: orbit inclination ~12
# deg to the lunar equator, lunar equator ~1.5 deg to the ecliptic, Moon's
# orbit 5 deg).  Spacecraft at the point 90+dip deg from the sub-Earth point,
# on the side of the subsolar point (the side the far-side pass emerges on;
# the other choice puts it on the night side, contradicting a lit foreground).
t = T_COL
e = get_body_barycentric("earth", t).xyz.to(u.km).value
m = get_body_barycentric("moon", t).xyz.to(u.km).value
s = get_body_barycentric("sun", t).xyz.to(u.km).value
ue = (e - m) / np.linalg.norm(e - m)
us = (s - m) / np.linalg.norm(s - m)
ems = np.degrees(np.arccos(np.dot(ue, us)))
print(f"\nAngle Earth-Moon-Sun at the Moon: {ems:.1f} deg "
      f"(subsolar point {ems-90:.1f} deg beyond the limb)")
n = np.cross(ue, us); n /= np.linalg.norm(n)
w = np.cross(n, ue)                     # in-plane, toward the Sun side
th = np.radians(90 + dip)
pos = a * (np.cos(th) * ue + np.sin(th) * w)   # spacecraft, Moon-centred
up = pos / np.linalg.norm(pos)
sun_el = 90 - np.degrees(np.arccos(np.dot(up, us)))
print(f"Sun elevation at the spacecraft at earthrise: {sun_el:.0f} deg "
      f"(sub-spacecraft point {abs(90+dip-ems):.1f} deg from subsolar)")
# Surface point under the spacecraft: Sun elevation there (sets shadow length)
print(f"=> foreground directly below lit nearly from overhead; at the limb "
      f"631 km away the Sun is ~{sun_el-np.degrees(np.arccos(R_MOON/a)):.0f}-ish deg up "
      "(rough: limb point is 20 deg of arc further on)")
# Position angle of Earth's bright limb relative to 'up' in the image.
los = (e - (m + pos)); los /= np.linalg.norm(los)
sun_from_earth = (s - e) / np.linalg.norm(s - e)
proj = sun_from_earth - np.dot(sun_from_earth, los) * los
up_img = up - np.dot(up, los) * los
ang = np.degrees(np.arccos(np.dot(proj, up_img) /
                           (np.linalg.norm(proj) * np.linalg.norm(up_img))))
print(f"Bright limb of Earth points {ang:.0f} deg from 'away from the lunar horizon'"
      " (0 = lit side up, terminator parallel to horizon)")

# Where does Earth's north pole point in the image (horizon at bottom, as published)?
# Earth's spin axis ~ ICRS +z (precession 1968->J2000 is ~0.4 deg; ignored).
U = up_img / np.linalg.norm(up_img)
R = np.cross(los, U)                    # image right for a camera looking along los
zp = np.array([0, 0, 1.0]) - np.dot([0, 0, 1.0], los) * los
pa = np.degrees(np.arctan2(np.dot(zp, R), np.dot(zp, U)))
tilt = np.degrees(np.arcsin(abs(np.dot([0, 0, 1.0], los))))
print(f"Earth's north pole in the image: {pa:.0f} deg from 'up' toward the right "
      f"(pole {tilt:.0f} deg out of the sky plane)")
print(f"=> south points {((pa+180+180)%360)-180:.0f} deg from up (negative = left)")
