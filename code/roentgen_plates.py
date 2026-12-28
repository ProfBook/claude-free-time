"""Röntgen 1895, section 5: four metal sheets 'rolled of such thickness that all
appeared nearly equally transparent': Pt 0.018, Pb 0.050, Zn 0.100, Al 3.5 mm.
For a model tube spectrum (Kramers, kVp, soda-lime glass wall, 30 cm air,
black paper) and a barium platinocyanide screen (absorbed energy), find the
thickness of Pb, Zn, Al that gives the same screen brightness as Pt 0.018 mm.
Also qualitative checks from section 2 (Al 15 mm, Pt 0.2 mm, Pb 1.5 mm, book,
pine). Attenuation: xraylib (pip install xraylib).
Run: python3 code/roentgen_plates.py
"""
import numpy as np, xraylib as x
from scipy.optimize import brentq

E = np.arange(5, 150.01, 0.25)  # keV

def mu_lin(spec, rho, photo_only=False):
    try:
        z = x.SymbolToAtomicNumber(spec)
        f = (lambda e: x.CS_Photo(z, e)) if photo_only else (lambda e: x.CS_Total(z, e))
    except Exception:
        f = lambda e: x.CS_Total_CP(spec, e)
    return np.array([f(e) for e in E]) * rho  # 1/cm

METALS = {'Pt': 21.45, 'Pb': 11.35, 'Zn': 7.13, 'Al': 2.70}
ROENTGEN = {'Pt': 0.018, 'Pb': 0.050, 'Zn': 0.100, 'Al': 3.5}  # mm
glass = 0.75*mu_lin('SiO2', 2.5) + 0.15*mu_lin('Na2O', 2.5) + 0.10*mu_lin('CaO', 2.5)
air = 0.78*mu_lin('N2', 1.2e-3) + 0.22*mu_lin('O2', 1.2e-3)
paper = mu_lin('C6H10O5', 1.0)
SCR = 'BaPtC4N4H8O4'
scr_tot = np.array([x.CS_Total_CP(SCR, e) for e in E])
scr_en = np.array([x.CS_Energy_CP(SCR, e) for e in E])

def weight(kv, glass_cm, screen_gcm2=0.05):
    S = np.clip(kv - E, 0, None)                       # Kramers energy fluence
    S = S*np.exp(-glass*glass_cm - air*30 - paper*0.02)
    return S*(1 - np.exp(-scr_tot*screen_gcm2))*scr_en/scr_tot

def bright(w, mu, t_cm):
    return np.trapezoid(w*np.exp(-mu*t_cm), E)

def equiv(w, mus, ref='Pt'):
    tgt = bright(w, mus[ref], ROENTGEN[ref]/10)
    return {m: 10*brentq(lambda t: bright(w, mus[m], t) - tgt, 1e-7, 5)
            for m in ('Pb', 'Zn', 'Al')}

def main():
    mus = {m: mu_lin(m, r) for m, r in METALS.items()}
    mus_ph = {m: mu_lin(m, r, photo_only=True) for m, r in METALS.items()}
    print("monochromatic mu*t at Röntgen's thicknesses (equal transparency => equal values)")
    for e in (12.5, 20, 30, 50, 80):
        print(f"  {e:5.1f} keV", {m: round(x.CS_Total(x.SymbolToAtomicNumber(m), e)*r*ROENTGEN[m]/10, 2)
                                   for m, r in METALS.items()})
    print("\nkVp glass(mm) | equal-to-Pt-0.018: Pb Zn Al (mm) | rms log err | "
          "T(Al15) T(Pt0.2) T(Pb1.5) T(book 4 g/cm2) T(pine 2.5cm)")
    extra = {'Al15': (mus['Al'], 1.5), 'Pt02': (mus['Pt'], 0.02), 'Pb15': (mus['Pb'], 0.15),
             'book': (mu_lin('C6H10O5', 0.8), 5), 'pine': (mu_lin('C6H10O5', 0.5), 2.5)}
    for kv in (16, 20, 25, 30, 40, 50, 60, 80, 100):
        for g in (0.0, 0.1, 0.2):
            w = weight(kv, g)
            eq = equiv(w, mus)
            r = np.sqrt(np.mean([np.log(eq[m]/ROENTGEN[m])**2 for m in eq]))
            B0 = np.trapezoid(w, E)
            T = [bright(w, mu, t)/B0 for mu, t in extra.values()]
            print(f"{kv:4d} {g*10:4.1f} | {eq['Pb']:.3f} {eq['Zn']:.3f} {eq['Al']:.2f} | {r:.2f} | "
                  + ' '.join(f"{t:.1e}" for t in T))
    print("\nbroad-beam bound (photoabsorption only), glass 1 mm:")
    for kv in (30, 50, 80):
        print(" ", kv, {m: round(v, 4) for m, v in equiv(weight(kv, 0.1), mus_ph).items()})
    print("\nPb/Pt thickness ratio at equal transparency is ~(rho mu/rho)_Pt/(rho mu/rho)_Pb:")
    for e in (20, 30, 50, 70):
        a = x.CS_Total(78, e)*21.45; b = x.CS_Total(82, e)*11.35
        print(f"  {e} keV: {a/b:.2f}   (Röntgen: {0.050/0.018:.2f})")
    print("\nSn mass fraction needed for a 0.050 mm Pb-Sn sheet to match Pt 0.018 mm:")
    musn = mu_lin('Sn', 7.29)
    for kv in (30, 50, 80):
        w = weight(kv, 0.1); tgt = bright(w, mus['Pt'], 0.0018)
        def f(fs):
            rho = 1/(fs/7.29 + (1-fs)/11.35)
            return bright(w, (musn/7.29*fs + mus['Pb']/11.35*(1-fs))*rho, 0.005) - tgt
        print(f"  {kv} kV: {brentq(f, 0, 1):.2f}")

if __name__ == '__main__':
    main()
