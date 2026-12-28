"""Check the arithmetic in Feynman's 'There's Plenty of Room at the Bottom'
(29 Dec 1959; Engineering and Science, Feb 1960). notes/37.

Every number Feynman quotes is recomputed from his own stated inputs, plus a
few standard constants (atomic densities, DNA residue formulas, electron
optics). Run: python3 code/feynman_bottom.py
"""
import math

INCH = 0.0254          # m
A = 1e-10              # angstrom, m
SQYD = (36 * INCH) ** 2

print("== 1. Pinhead and Britannica ==")
pin_d = INCH / 16
pin_area = math.pi * (pin_d / 2) ** 2
scaled = pin_area * 25000 ** 2
for w_in, h_in in [(8.5, 11.0), (8.75, 11.25)]:
    page = w_in * h_in * INCH ** 2
    print(f"  pinhead x 25000^2 = {scaled/INCH**2:,.0f} in^2 = "
          f"{scaled/page:,.0f} pages of {w_in}x{h_in} in "
          f"({scaled/page/24:,.0f} per volume of 24)")

print("== 2. Halftone dot ==")
dot = INCH / 120 / 25000
print(f"  1/120 in / 25000 = {dot/A:.1f} A  (Feynman: 80 A)")
print(f"  32 atoms across -> spacing {80/32:.2f} A (Cu nn 2.56 A, Al 2.86 A)")
# atoms in the area: close-packed (111) Cu monolayer, 1.77e19 /m^2
cu111 = 2 / (math.sqrt(3) * (2.556e-10) ** 2)
for d in (80 * A, dot):
    print(f"  disc {d/A:.0f} A: {math.pi*(d/2)**2*cu111:,.0f} atoms in Cu(111) "
          f"monolayer; (pi/4)*32^2 = {math.pi/4*32**2:.0f}  (Feynman: 1,000)")

print("== 3. All the books ==")
vols = 24e6
pinheads = vols / 24
side = math.sqrt(pinheads) * pin_d
print(f"  24e6 vols / 24 per Britannica = {pinheads:,.0f} pinheads")
print(f"  square of {math.sqrt(pinheads):.0f} pins: {side/INCH:.1f} in side, "
      f"{side**2/SQYD:.2f} sq yd  (Feynman: about 3)")
page = 8.5 * 11 * INCH ** 2
print(f"  = {side**2/page:.0f} pages (square packing), "
      f"{pinheads*pin_area/page:.0f} pages (discs only)  (Feynman: 35)")
cal = 120000 / 24
card = 3 * 5 * INCH ** 2
print(f"  Caltech 120,000 vols = {cal:,.0f} pinheads = "
      f"{cal*pin_d**2/INCH**2:.1f} in^2 square-packed, "
      f"{cal*pin_area/INCH**2:.1f} in^2 discs; a 3x5 card is 15 in^2")

print("== 4. Bits and the dust cube ==")
bits = 1e15
atoms = bits * 100
cube = (INCH / 200) ** 3
for name, n in [("Cu", 8.49e28), ("Al", 6.03e28), ("Si", 5.0e28),
                ("C (diamond)", 1.76e29)]:
    need = atoms / n
    print(f"  {name:11s}: 1e17 atoms occupy {need**(1/3)/INCH:.5f} in cube "
          f"= 1/{INCH/need**(1/3):.0f} in  (Feynman: 1/200)")
print(f"  1/200 in cube holds {cube*8.49e28:.2e} Cu atoms")
# implied bits per Britannica volume vs a real 1959 Britannica
per_vol = bits / vols
print(f"  10^15 bits / 24e6 vols = {per_vol:.2e} bits/vol = "
      f"{per_vol/6:.2e} six-bit characters/vol")
eb_words = 38e6   # 14th ed., order of magnitude
print(f"  EB ~{eb_words:.0e} words x 6 chars x 6 bits / 24 vols = "
      f"{eb_words*6*6/24:.2e} bits/vol  -> Feynman's 10^15 treats every "
      f"book as a Britannica volume")
print(f"  ordinary 100,000-word book: {1e5*6*6:.1e} bits; 24e6 of them = "
      f"{24e6*1e5*36:.1e} bits")

print("== 4b. DNA atoms per bit (Feynman: about 50) ==")
# polymer residue formulas (nucleoside monophosphate minus H2O)
res = {"dA": dict(C=10, H=12, N=5, O=5, P=1),
       "dT": dict(C=10, H=13, N=2, O=7, P=1),
       "dG": dict(C=10, H=12, N=5, O=6, P=1),
       "dC": dict(C=9, H=12, N=3, O=6, P=1)}
for pair in [("dA", "dT"), ("dG", "dC")]:
    tot = sum(sum(res[r].values()) for r in pair)
    heavy = sum(sum(v for k, v in res[r].items() if k != "H") for r in pair)
    print(f"  {pair[0]}-{pair[1]} pair: {tot} atoms ({heavy} heavy) for 2 bits"
          f" -> {tot/2:.1f} per bit ({heavy/2:.1f} heavy); one strand "
          f"{tot/4:.1f}")

print("== 5. Electron microscope ==")
h, m, e, c = 6.62607e-34, 9.10938e-31, 1.602177e-19, 2.99792458e8
def lam(V):
    return h / math.sqrt(2 * m * e * V * (1 + e * V / (2 * m * c * c)))
for kV in (50, 60, 75, 100):
    print(f"  {kV:3d} kV: lambda = {lam(kV*1e3)/A:.4f} A")
V = 50e3
while lam(V) > 0.05 * A:
    V += 100
print(f"  lambda = 1/20 A at {V/1e3:.1f} kV")
L = 0.05 * A
for alpha in (1e-3, 1e-2):
    print(f"  aperture {alpha:g} rad: Rayleigh 0.61 lambda/alpha = "
          f"{0.61*L/alpha/A:.1f} A, Abbe lambda/(2 alpha) = "
          f"{L/(2*alpha)/A:.1f} A")
for Cs_mm in (1, 2, 4):
    Cs = Cs_mm * 1e-3
    d = 0.66 * Cs ** 0.25 * L ** 0.75
    a = 1.41 * (L / Cs) ** 0.25
    print(f"  Cs={Cs_mm} mm: Scherzer d = {d/A:.2f} A at alpha_opt "
          f"{a*1e3:.1f} mrad")
print(f"  10 A from Rayleigh needs alpha = {0.61*L/(10*A)*1e3:.1f} mrad;"
      f" with 1e-3 his own numbers give {0.61*L/1e-3/A:.0f} A")
print(f"  100x better than 10 A = 0.1 A; Chen+ 2021 ptychography < 0.20 A"
      f" ({10/0.2:.0f}x)")

print("== 6-7. Machines ==")
print(f"  car 4 m / 4000 = {4/4000*1e3:.1f} mm")
tol = 4e-4 * INCH / 4000
print(f"  4/10,000 in / 4000 = {tol/A:.1f} A = {tol/(2.56*A):.1f} Cu spacings"
      f"  (Feynman: 10 atoms)")
print(f"  billion lathes at 1/4000: {1e9/4000**3*100:.2f}% of one lathe's "
      f"material  (Feynman: less than 2 percent)")
print(f"  machine 100 atoms high, +-1/2 atom: {0.5/100*100:.1f}%")
print(f"  hands: 10 sets at 1/4 each making 10 at 1/16 = {10*10} at 1/16")
