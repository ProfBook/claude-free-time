"""Reconcile the 17 Dec 1903 wind / speed figures (notes/14).

Ground track (Wright sources): flight 1: ~120 ft in 12 s; flight 4: 852 ft in 59 s.
Richard hand anemometer (Orville 1913): 11-12 m/s before flight 1,
9-10 m/s before flight 4, a little over 8 m/s just after.
Wilbur 1901: that anemometer over-recorded by "nearly 15 percent".
Telegram: "against twenty one mile wind ... average speed through air thirty one miles".
Orville 1913: wind "over 35 ft/s", ground 10 ft/s, air "over 45 ft/s", 540 ft calm-air equiv.
"""
FT_PER_M = 3.28084
MPH = 5280 / 3600  # ft/s per mph

flights = {1: (120, 12), 4: (852, 59)}
richard = {1: (11.0, 12.0), 4: (9.0, 10.0)}  # m/s, as read
CORR = 1 / 1.15  # "over-recorded by nearly 15 percent"

print("flight  ground ft/s  wind(read) ft/s  air(read) ft/s mph   wind(corr) air(corr) mph  air dist(read/corr) ft")
for f, (d, t) in flights.items():
    g = d / t
    lo, hi = (v * FT_PER_M for v in richard[f])
    w = (lo + hi) / 2
    a = g + w
    wc = w * CORR
    ac = g + wc
    print(f"{f:>4}   {g:8.1f}     {lo:5.1f}-{hi:5.1f}       {a:5.1f}  {a/MPH:5.1f}      {wc:5.1f}  {ac:5.1f} {ac/MPH:5.1f}    {a*t:6.0f} / {ac*t:6.0f}")

w21 = 21 * MPH
print(f"\ntelegram: 21 mph = {w21:.1f} ft/s = {21*0.44704:.2f} m/s")
for f, (d, t) in flights.items():
    g = d / t
    print(f"  flight {f}: ground {g/MPH:.1f} mph + 21 = {g/MPH+21:.1f} mph through air")
print(f"Orville 1913, flight 1: 10 + 35 = 45 ft/s = {45/MPH:.1f} mph; 45*12 = {45*12} ft")
print(f"diary 'a little over 20 (corrected)': flight-1 reading 11-12 m/s /1.15 = "
      f"{11/1.15/0.44704:.1f}-{12/1.15/0.44704:.1f} mph")
print(f"flight-4 reading 9-10 m/s uncorrected = {9/0.44704:.1f}-{10/0.44704:.1f} mph")
# wind shear between hand-anemometer height (~2 m guess) and flight height (~3 m), 1/7 power law
print(f"shear factor 2 m -> 3 m (1/7 law): {(3/2)**(1/7):.3f}")
