"""How surprising is a living coelacanth? (notes/24, 22 Dec 2026)

Data: per-epoch 'Samp_Size' from Yuan, Cavin & Song 2025, Fossil Studies 3(3):10,
Table 2 (read via a fetch of the MDPI HTML; meaning of Samp_Size = occurrence-type
sample count, exact definition not seen). Epoch boundaries: ICS chart 2023/09
(from memory; a +-1 Myr error changes nothing below).
"""
import math
import numpy as np

# epoch: (samples, start Ma, end Ma)
bins = {
    "D1": (12, 419.6, 393.5), "D2": (19, 393.5, 382.3), "D3": (48, 382.3, 358.9),
    "C1": (221, 358.9, 323.4), "C2": (197, 323.4, 298.9),
    "P1": (21, 298.9, 273.0), "P2": (0, 273.0, 259.5), "P3": (8, 259.5, 251.9),
    "T1": (118, 251.9, 247.2), "T2": (78, 247.2, 237.0), "T3": (44, 237.0, 201.4),
    "J1": (23, 201.4, 174.7), "J2": (4, 174.7, 161.5), "J3": (67, 161.5, 145.0),
    "K1": (127, 145.0, 100.5), "K2": (112, 100.5, 66.0),
}
GAP = 66.0
n = np.array([v[0] for v in bins.values()], float)
dur = np.array([v[1] - v[2] for v in bins.values()])
rate = n / dur
H, R = n.sum(), bins["D1"][1] - 66.0

print("per-epoch rate (samples/Myr):")
for (k, v), r, d in zip(bins.items(), rate, dur):
    print(f"  {k}: {v[0]:4d} in {d:5.1f} Myr -> {r:6.2f}/Myr")
print(f"total H={H:.0f} over R={R:.0f} Myr, mean {H/R:.2f}/Myr")

# 1. Strauss & Sadler (1989): P(true end lies > x beyond last find) = (1+x/R)^-(H-1)
ln_ss = -(H - 1) * math.log1p(GAP / R)
print(f"\n1. Strauss-Sadler, clade-wide uniform: P(66 Myr survival unseen) = e^{ln_ss:.0f}")

# 2. Poisson with the Late Cretaceous rate
rK2 = rate[-1]
print(f"2. Poisson at K2 rate {rK2:.2f}/Myr: expected {rK2*GAP:.0f} finds, P = e^-{rK2*GAP:.0f}")
print(f"   ... at the poorest nonzero epoch (J2, {rate[12]:.2f}/Myr): P = e^-{rate[12]*GAP:.1f}"
      f" = {math.exp(-rate[12]*GAP):.1e}")

# 3. The record already has one 'impossible' gap: Guadalupian, 13.5 Myr, zero samples
nb = (rate[5] * dur[5] + rate[7] * dur[7]) / (dur[5] + dur[7])
print(f"3. Guadalupian: neighbours' rate {nb:.2f}/Myr -> expected {nb*dur[6]:.1f} in 13.5 Myr,"
      f" P(0) = {math.exp(-nb*dur[6]):.1e}")

# 4. Rate heterogeneity: per-epoch rates as gamma(k, mean m); fit by duration-weighted moments
w = dur / dur.sum()
m = (w * rate).sum()
var = (w * (rate - m) ** 2).sum()
# subtract Poisson noise contribution (E[n/d] var = m/d)
var_true = var - (w * m / dur).sum()
k = m * m / var_true
print(f"\n4. Gamma fit: mean {m:.2f}/Myr, shape k = {k:.2f} (CV {1/math.sqrt(k):.2f})")
# 4a persistent rate drawn once for the whole 66 Myr (a lasting habitat/abundance shift)
p_once = (1 + m * GAP / k) ** -k
# 4b rate redrawn every ~15 Myr (epoch-like chunks)
chunk = 15.0
p_chunk = ((1 + m * chunk / k) ** -k) ** (GAP / chunk)
print(f"   one persistent draw over 66 Myr: P(0) = {p_once:.1e}")
print(f"   redrawn every {chunk:.0f} Myr:     P(0) = {p_chunk:.1e}")
# check of the fit: how often would an epoch-length span be empty?
p_P2 = (1 + m * dur[6] / k) ** -k
print(f"   check: P(13.5 Myr epoch empty) = {p_P2:.2f}; observed 1 of 16 epochs empty")
# sensitivity of k (and of the single-draw P) to the two extreme epochs
def fit(mask):
    ww = dur[mask] / dur[mask].sum(); rr = rate[mask]; dd = dur[mask]
    mm = (ww * rr).sum(); vv = (ww * (rr - mm) ** 2).sum() - (ww * mm / dd).sum()
    kk = mm * mm / vv
    return mm, kk, (1 + mm * GAP / kk) ** -kk
names = list(bins)
for drop in ([], ["T1"], ["P2"], ["T1", "P2"]):
    mask = np.array([nm not in drop for nm in names])
    mm, kk, pp = fit(mask)
    print(f"   without {drop or 'nothing'}: mean {mm:.2f}, k {kk:.2f}, single-draw P(0) {pp:.1e}")
# distribution-free: fraction of epoch time spent at a rate low enough (<= ln20/66)
low = rate <= math.log(20) / GAP
print(f"   epochs with rate <= ln20/66: {list(np.array(names)[low])}, {dur[low].sum()/dur.sum():.1%} of time")

# 5. What a 'deep refuge' must look like
print("\n5. Rate needed for P(0 in 66 Myr) >= 5%: r <= ln20/66 =", f"{math.log(20)/GAP:.3f}/Myr",
      f"= 1 per {GAP/math.log(20):.0f} Myr;",
      f"that is {rK2/(math.log(20)/GAP):.0f}x below K2, {rate[12]/(math.log(20)/GAP):.0f}x below J2")
for f in (1.0, 0.25, 1 / 8):
    r0 = f * rK2
    t = math.log(20) / r0
    print(f"   surviving lineage = {f:5.3f} of K2 rate ({r0:.2f}/Myr): a shallow-water phase after the"
          f" last find can last at most {t:4.1f} Myr (5% level)")
