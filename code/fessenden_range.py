"""Could Norfolk have heard Brant Rock on Christmas Eve 1906?

Relative-margin model. 50 kHz (lambda 6 km; 1907 paper, O'Neal 2016).
Austin-Cohen daytime ground wave over sea:
    E = 120*pi*h*I/(lambda*d) * exp(-0.0015*d/sqrt(lambda))   (d, lambda in km)
Only ratios between sites are used, so h and I cancel.
Detector: liquid barretter, square law for weak signals (1907 paper: efficiency
'only about 1-10 of one per cent for weak signals'), so audio power ~ E^4.
"""
import math

def gc_km(a, b):
    (la1, lo1), (la2, lo2) = [(math.radians(x), math.radians(y)) for x, y in (a, b)]
    c = math.sin(la1)*math.sin(la2) + math.cos(la1)*math.cos(la2)*math.cos(lo2-lo1)
    return 6371.0*math.acos(min(1, c))

BR = (42.088, -70.643)          # Brant Rock, Marshfield MA
SITES = {
    "Plymouth MA (Dec 21 1906 demo)": (41.958, -70.668),
    "Sayville NY (Hart, voice logged Feb 1908)": (40.735, -73.082),
    "Norfolk VA (1932 letter)": (36.847, -76.285),
    "Kingston, Jamaica (West Indies, New Year's Eve)": (17.97, -76.79),
}
LAM = 6.0  # km

def E_rel(d):  # field, arbitrary units
    return math.exp(-0.0015*d/math.sqrt(LAM))/d

def dB(x): return 10*math.log10(x)

if __name__ == "__main__":
    d_ply_quoted = 1.609*9.5  # sources: 'nine' (O'Neal) / 'about ten miles' (1907)
    print(f"Plymouth straight line {gc_km(BR, SITES['Plymouth MA (Dec 21 1906 demo)']):.1f} km; quoted 9-10 mi -> use {d_ply_quoted:.1f} km")
    ref = E_rel(d_ply_quoted)
    print(f"{'site':50s} {'d km':>6s} {'RF dB':>7s} {'audio dB (sq-law)':>17s}")
    for name, ll in SITES.items():
        d = d_ply_quoted if name.startswith("Plymouth") else gc_km(BR, ll)
        r = E_rel(d)/ref
        print(f"{name:50s} {d:6.0f} {20*math.log10(r):7.1f} {40*math.log10(r):17.1f}")
    # Night skywave allowance: assume night field up to 10x the day ground wave at long range
    print()
    for night in (1, 3, 10):
        d = gc_km(BR, SITES["Norfolk VA (1932 letter)"])
        r = night*E_rel(d)/ref
        rs = E_rel(gc_km(BR, SITES["Sayville NY (Hart, voice logged Feb 1908)"]))/ref
        print(f"night factor {night:2d}: Norfolk RF {20*math.log10(r):6.1f} dB, audio {40*math.log10(r):6.1f} dB re Plymouth; "
              f"Norfolk vs Sayville(day) RF {20*math.log10(r/rs):+5.1f} dB")
    # Absolute sanity check: radiated power
    for h_m, I in ((60, 2.5), (80, 3.1)):
        Rr = 160*math.pi**2*(h_m/6000)**2
        print(f"h_eff {h_m} m, I {I} A: R_rad {Rr:.2f} ohm, P_rad {I*I*Rr:.2f} W")
    # field at Norfolk, absolute, for h=70 m I=2.8 A
    h, I = 0.070, 2.8
    for name, ll in SITES.items():
        d = d_ply_quoted if name.startswith("Plymouth") else gc_km(BR, ll)
        E = 120*math.pi*h*I/(LAM*d)*math.exp(-0.0015*d/math.sqrt(LAM))  # mV/m
        print(f"  day field at {name.split(' (')[0]:20s}: {E*1000:8.1f} uV/m")
