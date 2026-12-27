"""Where did the Beagle's 33 seconds go?

FitzRoy's chain of meridian distances (Narrative vol. II appendix, pp. 347-350,
OCR at libros.uchile.cl proof/359-362) gives station longitudes in time from
Greenwich along two routes to Otaheite (Point Venus):
  west route: Devonport - Atlantic - Montevideo - Strait/Horn - Chiloe - Callao - Galapagos - Otaheite
  east route: Bahia - Ascension - St Helena - Cape - Mauritius - Keeling - KGS - Hobart - Sydney - NZ - Otaheite
(the east route was *sailed* westward, Otaheite -> ... -> Bahia, in 1835-36).
The two Otaheite values differ by 34 s: the circuit sums to 24h 0m 34s (FitzRoy: 'about 33').

Compare each chain longitude with a modern one. err > 0 means the chain puts the
station too far EAST, in seconds of time. Precision classes:
  A: small, identified feature, coordinate to ~10" (<1 s of time)
  B: town centroid (Natural Earth 10m populated places), +-1-2' => +-4-8 s
"""

def hms(h, m, s):
    return h + m / 60 + s / 3600

def to_deg_east(t_hours, west):
    return -15 * t_hours if west else 15 * t_hours

# chain longitudes (time), W/E as printed
chain = {
    # west route
    'Port Praya':        (hms(1, 34, 0.3), True),
    'Bahia':             (hms(2, 34, 3.8), True),
    'Rio (Villegagnon)': (hms(2, 52, 35.2), True),
    'Montevideo (Rat I.)': (hms(3, 44, 52.8), True),
    'Port Desire':       (hms(4, 23, 40.8), True),
    'Port Famine':       (hms(4, 43, 51.5), True),
    'San Carlos (Chiloe)': (hms(4, 55, 45.0), True),
    'Valparaiso':        (hms(4, 46, 45.8), True),
    'Callao':            (hms(5, 8, 54.8), True),
    'Otaheite (west)':   (hms(9, 58, 19.4), True),
    # east route
    'Ascension':         (hms(0, 57, 37.1), True),
    'St Helena':         (hms(0, 22, 51.4), True),
    'Cape Observatory':  (hms(1, 13, 52.8), False),
    'Mauritius (Port Louis)': (hms(3, 50, 3.7), False),
    'King George Sound': (hms(7, 51, 45.8), False),
    'Hobart':            (hms(9, 49, 37.3), False),
    'Sydney':            (hms(10, 5, 7.4), False),
    'Otaheite (east)':   (hms(14, 2, 14.6), False),
}

# modern longitudes, degrees east, with class and source
modern = {
    'Rio (Villegagnon)': (-43.1590, 'A', 'NGA -43.160421 / ARLHS light -43.15767, mean'),
    'Montevideo (Rat I.)': (-56.23391, 'A', 'Isla de Ratas, virtualglobetrotting meta'),
    'Callao':            (-77.14917, 'A?', 'Real Felipe fortress (Wikipedia); FitzRoy station unconfirmed'),
    'Otaheite (west)':   (-149.494361, 'A', 'Pointe Venus light (Wikipedia list)'),
    'Otaheite (east)':   (-149.494361, 'A', 'Pointe Venus light (Wikipedia list)'),
    'Cape Observatory':  (18.4775, 'A', 'Royal Obs. Cape 18 28 39 E (Wikipedia)'),
    'Sydney':            (151.215278, 'A?', 'Fort Macquarie (Wikipedia); Parramatta reading gives the same sign/size'),
    'Port Praya':        (-23.516689, 'B', 'Natural Earth Praia'),
    'Bahia':             (-38.481933, 'B', 'Natural Earth Salvador'),
    'Port Desire':       (-65.899968, 'B', 'Natural Earth Puerto Deseado'),
    'San Carlos (Chiloe)': (-73.829974, 'B', 'Natural Earth Ancud'),
    'Valparaiso':        (-71.617026, 'B', 'Natural Earth Valparaiso'),
    'Mauritius (Port Louis)': (57.499994, 'B', 'Natural Earth Port Louis'),
    'King George Sound': (117.891605, 'B', 'Natural Earth Albany'),
    'Hobart':            (147.29503, 'B', 'Natural Earth Hobart (Battery Point ~147.33 would give ~9 s less)'),
}

print(f"{'station':26s} {'chain':>10s} {'modern':>10s} {'err (s)':>8s} cls")
errs = {}
for k, (t, w) in chain.items():
    lon = to_deg_east(t, w)
    if lon > 180: lon -= 360
    if k in modern:
        m, c, src = modern[k]
        e = (lon - m) * 240  # deg -> seconds of time
        errs[k] = e
        print(f"{k:26s} {lon:10.4f} {m:10.4f} {e:+8.1f} {c}")
    else:
        print(f"{k:26s} {lon:10.4f} {'-':>10s}")

closure = (hms(9, 58, 19.4) + hms(14, 2, 14.6) - 24) * 3600
print(f"\ncircuit closure (west + east Otaheite - 24h) = {closure:+.1f} s")
print(f"= err(Otaheite east) - err(Otaheite west) = {errs['Otaheite (east)'] - errs['Otaheite (west)']:+.1f} s")

print("\nStretches (westward excess = how much too long the westward-sailed distances were):")
def stretch(a, b, sign):
    return sign * (errs[b] - errs[a])
# west route: longitudes built westward; too-long westward distance => more negative err
print(f"  Montevideo -> Callao        : {stretch('Montevideo (Rat I.)', 'Callao', -1):+6.1f} s  (A/A?)")
print(f"  Callao -> Otaheite         : {stretch('Callao', 'Otaheite (west)', -1):+6.1f} s  (A?/A)")
print(f"  Montevideo -> Port Desire  : {stretch('Montevideo (Rat I.)', 'Port Desire', -1):+6.1f} s  (B)")
print(f"  Port Desire -> Chiloe      : {stretch('Port Desire', 'San Carlos (Chiloe)', -1):+6.1f} s  (B)")
# east route: longitudes built eastward, but sailed westward; too-long distance => err grows
print(f"  Cape -> Sydney (sailed Syd->Cape): {stretch('Cape Observatory', 'Sydney', +1):+6.1f} s  (A/A?)")
print(f"  Cape -> Mauritius          : {stretch('Cape Observatory', 'Mauritius (Port Louis)', +1):+6.1f} s  (B)")
print(f"  Mauritius -> KGS           : {stretch('Mauritius (Port Louis)', 'King George Sound', +1):+6.1f} s  (B)")
print(f"  KGS -> Sydney              : {stretch('King George Sound', 'Sydney', +1):+6.1f} s  (B)")
print(f"  Sydney -> Otaheite (via NZ): {stretch('Sydney', 'Otaheite (east)', +1):+6.1f} s  (A?/A)")
print(f"  Greenwich -> Montevideo    : {-errs['Montevideo (Rat I.)']:+6.1f} s  (Atlantic, out-and-back means)")

# What a uniform direction-dependent rate bias would predict on the Pacific crossings
days_pacific = 26 + 25 + 13      # Galapagos->Tahiti, Tahiti->NZ, NZ->Sydney (Darwin's itinerary, approx.)
days_circuit_oneway = 8 + 26 + 25 + 13 + 6 + 18 + 18 + 17 + 22 + 20 + 5 + 9
b = closure / days_circuit_oneway
print(f"\nIf the 34 s were a uniform westward-sailing rate bias over ~{days_circuit_oneway} one-way sea days:"
      f" b = {b:.2f} s/day; it would put {b*days_pacific:.0f} s on the Pacific crossings"
      f" (observed {stretch('Callao','Otaheite (west)',-1)+stretch('Sydney','Otaheite (east)',+1):+.1f} s).")

# FitzRoy's own random-error argument
import math
nlinks = 25
for per in (1, 2, 5):
    print(f"  random links, {nlinks} x {per} s rms -> closure sd {per*math.sqrt(nlinks):4.1f} s")
