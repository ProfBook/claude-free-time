"""How much radium was in the Curies' Dec 1898 '60x' and '900x uranium' chlorides?

Model of the Curie plate apparatus: a thick layer of powder on one plate, air gap d
to the other; saturation current proportional to alpha energy deposited in the gap.
 - air range (Geiger): R_air(E) = 0.318 E^1.5 cm (E in MeV)
 - range in source (Bragg-Kleeman): R_src[g/cm2] = 3.2e-4 sqrt(A_eff) R_air[cm]
   with 1/sqrt(A_eff) = sum_i w_i/sqrt(A_i)  (w = mass fractions)
 - isotropic emission in a semi-infinite layer; betas and gammas ignored.
Comparison standard: metallic uranium (as stated in C.R. 127, 1215 for the 60x figure).
"""
import numpy as np

LN2, NA, YR = np.log(2), 6.02214e23, 3.15576e7
def spec_act(T_yr, A):            # Bq per gram of nuclide
    return LN2 / (T_yr * YR) * NA / A

def R_air(E): return 0.318 * np.maximum(E, 0) ** 1.5
def E_of_R(R): return (np.maximum(R, 0) / 0.318) ** (2 / 3)

def sqrtA_eff(comp):               # comp: {A: mass fraction}
    return 1.0 / sum(w / np.sqrt(A) for A, w in comp.items())

# per-gram-of-air-cm deposit for one alpha line, thick source, gap d (cm)
mu = np.linspace(1e-4, 1, 801); 
def deposit(E0, d):
    R = R_air(E0); s = np.linspace(0, R, 801)
    r = R - s                                   # residual air path when entering gap
    tot = []
    for m in mu:
        dep = E_of_R(r) - E_of_R(r - d / m)
        tot.append(m / 2 * np.trapezoid(dep, s))
    return np.trapezoid(tot, mu)                    # MeV * cm(air) per (decay per cm air-eq)

def layer_signal(lines, comp, d):
    """lines: list of (activity Bq/g sample, E MeV, branch). Returns arbitrary units."""
    c = 3.2e-4 * sqrtA_eff(comp)                # g/cm2 of source per cm air
    return sum(a * br * c * deposit(E, d) for a, E, br in lines)

# nuclear data (half-lives yr, alpha lines MeV/branch; main lines only)
aU238 = spec_act(4.468e9, 238.05); aU235 = spec_act(7.04e8, 235.04)
aRa = spec_act(1600, 226.03)
fU238, fU235 = 0.992742, 0.007204          # natural U mass fractions
U238 = [(4.198, .79), (4.151, .21)]; U234 = [(4.775, .714), (4.722, .286)]
U235 = [(4.398, .55), (4.366, .17), (4.215, .06), (4.596, .05), (4.556, .04), (4.502, .13)]
Th230 = [(4.687, .763), (4.621, .234)]; Ra226 = [(4.784, .94), (4.601, .06)]
Rn222 = [(5.490, 1)]; Po218 = [(6.002, 1)]; Po214 = [(7.687, 1)]; Po210 = [(5.304, 1)]
# U-235 series alphas (approx mean lines)
U235chain = [(5.01, 1), (5.98, 1), (5.72, 1), (6.82, 1), (7.39, 1), (6.62, .997)]

def L(act, spec): return [(act, E, b) for E, b in spec]

def uranium_metal(d):
    lines = L(fU238*aU238, U238) + L(fU238*aU238, U234) + L(fU235*aU235, U235)
    return layer_signal(lines, {238: 1.0}, d)

def ra_chloride(f, d, eta=0.0, hydrate=False, salt='Ba'):
    """f = mass fraction of Ra element in the salt; eta = fraction of radon (and its
    short-lived daughters) present relative to equilibrium."""
    a = f * aRa
    lines = L(a, Ra226) + L(eta*a, Rn222) + L(eta*a, Po218) + L(eta*a, Po214)
    M = 137.33 + 70.90 + (36.03 if hydrate else 0)
    comp = {137.33: 137.33/M, 35.45: 70.90/M}
    if hydrate: comp[1.008] = 4.03/M; comp[16.0] = 32.0/M
    return layer_signal(lines, comp, d)

def pitchblende(wU, d, eta=1.0):
    """wU = mass fraction U; matrix = U3O8 + SiO2 gangue; chains in equilibrium,
    radon retention eta."""
    a8 = wU*fU238*aU238; a5 = wU*fU235*aU235
    lines = (L(a8, U238)+L(a8, U234)+L(a8, Th230)+L(a8, Ra226)+L(eta*a8, Rn222)
             +L(eta*a8, Po218)+L(eta*a8, Po214)+L(eta*a8, Po210)+L(a5, U235)+L(a5, U235chain))
    wU3O8 = wU / 0.848
    comp = {238.0: wU, 16.0: wU3O8 - wU + (1 - wU3O8) * 0.533, 28.09: (1 - wU3O8) * 0.467}
    return layer_signal(lines, comp, d)

if __name__ == '__main__':
    print(f"specific activities: U238 {aU238:.4g}, Ra226 {aRa:.4g} Bq/g")
    for d in [1, 2, 3, 5, 100]:
        u = uranium_metal(d)
        pure_fresh = ra_chloride(1, d) / u
        grow = ra_chloride(1, d, eta=1) / ra_chloride(1, d)
        print(f"\n--- gap d = {d} cm ---")
        print(f"Ra (as element, in BaCl2 matrix) per unit mass fraction: fresh {pure_fresh:.3g} x U,"
              f" growth to equilibrium x{grow:.2f}")
        for X in [60, 900]:
            lo = X / (pure_fresh * grow); hi = X / pure_fresh
            print(f"  {X:4d}x U -> Ra mass fraction {lo:.2g} (equilibrium) .. {hi:.2g} (fresh)"
                  f" = {lo*1e6:.0f}-{hi*1e6:.0f} ppm")
        for wU in [0.5, 0.6, 0.7]:
            print(f"  pitchblende wU={wU}: {pitchblende(wU, d)/u:.2f} x U (radon kept),"
                  f" {pitchblende(wU, d, eta=0)/u:.2f} (all radon lost)")
    # Ra in ore and in crude barium (P. Curie 1904: 0.2-0.3 g Ra and 10-15 kg Ba salt per ton residue)
    ratio = (1600/4.468e9) * 226.03/238.05
    print(f"\nRa/U at equilibrium: {ratio:.3g} g/g -> {ratio*0.6e6:.2f} g Ra per tonne of 60%-U ore")
    for ra, ba in [(0.2, 15), (0.25, 12.5), (0.3, 10)]:
        print(f"crude Ba salt: {ra} g Ra in {ba} kg -> {ra/ba/1e3*1e6:.0f} ppm")
    # apparent atomic weight shift (chlorine titration of the anhydrous chloride)
    for f in [1e-5, 1e-4, 1e-3, 1e-2]:
        x = f * 208.23 / 226.03 / (1 - f + f * 208.23 / 296.93)   # mole fraction approx
        print(f"f={f:g}: apparent 'Ba' atomic weight +{x*(226.03-137.33):.3f}")
    # check: infinite gap must give (3/20) R E0
    E0 = 5.0; print(f"\ncheck deposit(5 MeV, inf) = {deposit(E0, 1e3):.4f}, analytic {0.15*R_air(E0)*E0:.4f}")
