"""Hubble's 1929 M31 distance vs modern: where did the factor 2.8 go?

Sourced inputs (see notes/38):
  Hubble 1929 abstract: d = 273,000 pc, "about 8.5 times more distant than the SMC",
      using Shapley's value for the Cloud.
  V1: Hubble max 18.2 (1925 listing, via Templeton+ 2011), median 18.5 (Pommier 2022),
      light-curve range ~1.5 mag (Templeton); P = 31.39 d.
  Modern: M31 mu0 = 24.407 +- 0.032 (Li+ 2021); SMC 18.977 +- 0.03 (Graczyk+ 2020);
      V1 V ~ 19.4, V-R ~ 0.6 (Massey+ 2006 via Templeton+ 2011).
Assumed (NOT sourced this run, recalled): Galactic V-band Leavitt law
  M_V = -2.43 (logP - 1) - 4.05 (Benedict+ 2007); intrinsic (B-V)_0 = 0.85-1.05 at P~31 d;
  E(B-V) to V1 0.06-0.15; R_V = 3.1; m_pg - B = -0.1 .. +0.1.
"""
import numpy as np

mu = lambda d_pc: 5*np.log10(d_pc) - 5

mu_H31 = mu(273e3)
mu_HS = mu(273e3/8.5)
mu_31, mu_S = 24.407, 18.977
print(f"Hubble M31 {mu_H31:.2f}  implied Shapley SMC {mu_HS:.2f} ({273e3/8.5/1e3:.1f} kpc)")
tot = mu_31 - mu_H31
smc = mu_S - mu_HS
rat = tot - smc
print(f"total gap {tot:.2f} mag (x{10**(tot/5):.2f});  SMC distance part {smc:.2f} (x{10**(smc/5):.2f});"
      f"  M31/SMC ratio part {rat:.2f} (8.5 -> {10**((mu_31-mu_S)/5):.2f}, x{10**(rat/5):.2f})")

# V1 on its own
rng = np.random.default_rng(1)
N = 200000
logP = np.log10(31.39)
V = rng.uniform(19.3, 19.5, N)
BV0 = rng.uniform(0.85, 1.05, N)
E = rng.uniform(0.06, 0.15, N)
pgB = rng.uniform(-0.1, 0.1, N)
mH = rng.uniform(18.5, 18.95, N)       # Hubble's mean-ish pg mag of V1 (median 18.5 .. max+half range)
B = V + BV0 + E
pg_true = B + pgB
MV = -2.43*(logP-1) - 4.05
MB = MV + BV0
mu_V1 = V - 3.1*E - MV
e_H = mH - pg_true                      # Hubble's M31 photometric error at V1 (neg = too bright)
MH = mH - mu_H31                        # absolute pg mag Hubble's scale assigns V1
dM = MH - (MB + pgB)                    # Shapley/Hubble calibration error at P=31 d (pos = too faint)
# Hubble's M31 modulus = mu_true + e_H - (mu_S_true - mu_HS)... decompose with SMC photometric error e_S:
# mu_H31 - mu_HS = (mu_31 - mu_S) + e_H - e_S  ->  e_S = e_H - (mu_H31-mu_HS) + (mu_31-mu_S)
e_S = e_H + rat
def q(x):
    a = np.percentile(x, [5, 50, 95]); return f"{a[1]:+.2f} [{a[0]:+.2f},{a[2]:+.2f}]"
A31 = 4.1*E                              # R_B = 4.1
ES = rng.uniform(0.04, 0.08, N); AS = 4.1*ES   # SMC foreground+internal (assumed)
print("PL law (Benedict) only as a sanity check; M_pg(P=31d) =", q(MB+pgB), " V1 actual", q(pg_true-mu_31-A31))
print("V1 modern self-check: mu0 from V1 alone", q(mu_V1), " (Li+ 24.41)")
print("V1 modern pg mean (V+colour)", q(pg_true), " predicted from Li+ and PL", q(mu_31 + A31 + MB + pgB))
print("Hubble's pg for V1", q(mH))
# Identity on the M31 side, using Li+ mu:  mu_31 - mu_H31 = (M_H - M_true) - e_H - A31
# V1's true absolute pg mag from its OWN modern photometry + Li+ distance (no PL law needed)
Mtrue = pg_true - mu_31 - A31
e_H = mH - pg_true                       # Hubble's photometric error at V1, measured directly
MH = mH - mu_H31
dM = MH - Mtrue
print("\nM31 side, three terms that sum to the 2.23 mag gap:")
print("  calibration: his M at 31 d too faint by", q(dM))
print("  photometry : his V1 mags too bright by  ", q(-e_H))
print("  extinction : ignored, A_B (pulls the other way) -", q(A31))
print("  sum", q(dM - e_H - A31))
# SMC side: mu_S - mu_HS = dM - e_S - A_S
e_S = dM - AS - smc
print("\nSMC side: Shapley's SMC modulus short by %.2f = dM - e_S - A_S ->" % smc)
print("  implied error of the SMC Cepheid mags Hubble/Shapley used (neg = too bright)", q(e_S))
print("  (with A_S", q(AS), ")")
