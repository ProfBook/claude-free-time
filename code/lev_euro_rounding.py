"""Lev -> euro conversion arithmetic (Bulgaria, 1 Jan 2026; same rate as DM in 2002).

Rule (evroto.bg FAQ): euro = lev / 1.95583, rounded half-up to the cent.
Questions:
 1. Mechanical conversion: mean bias, and what happens to 'attractive' endings.
 2. Re-pricing strategies from the converted price, as % change:
    up to the next cent ending in 9; nearest 9-ending; 'half the old number'
    focal price; up to the next 0.10 / 0.50 / 1.00.
 3. What share of a basket must be re-priced upward to give the ECB's
    0.3-0.4 pp (ECB blog, 9 Apr 2026).
All prices handled in integer stotinki / cents to avoid float ties.
"""
from fractions import Fraction as F
import numpy as np

RATE = F(195583, 100000)

def to_cents(st):                     # stotinki -> euro cents, half-up
    x = F(st, 1) / RATE                # cents (1 lev = 100 st, 1 EUR = 100 c)
    return int(x + F(1, 2))            # floor(x+1/2) = half-up for x>0

def up_to(c, step, end):               # smallest p>=c with p % step == end
    k = (c - end + step - 1) // step
    return k * step + end

def down_to(c, step, end):
    return ((c - end) // step) * step + end

def pct(new, old):
    return 100.0 * (new - old) / old

# --- 1. mechanical bias over all prices 0.01..999.99 lev ---------------------
st = np.arange(1, 100000)
exact = st / float(RATE)
conv = np.array([to_cents(int(s)) for s in st])
err = conv - exact
print("1. mechanical rounding, all prices 0.01-999.99 lev")
print(f"   mean error {err.mean():+.5f} c, max |err| {np.abs(err).max():.4f} c")
print(f"   distinct euro prices reached: {len(set(conv))} of {len(st)} lev prices "
      f"(1 c = {float(RATE):.5f} st, so ~{100*(1-1/float(RATE)):.1f}% of lev prices collide)")
# round trip euro->lev->euro exact? lev->euro->lev?
c_all = np.arange(1, 51130)
rt = [to_cents(int(F(c) * RATE + F(1, 2))) for c in c_all[:20000]]
print("   euro->lev->euro exact:", all(r == c for r, c in zip(rt, c_all[:20000])))

# --- endings after conversion ---------------------------------------------------
def ending_class(c):
    cc = c % 100
    if cc == 0: return "whole"
    if cc % 10 == 9: return "psych(9)"
    if cc % 5 == 0: return "fraction(5)"
    return "other"

def shares(cents):
    from collections import Counter
    k = Counter(ending_class(int(c)) for c in cents)
    n = sum(k.values())
    return {key: round(100 * k[key] / n, 1) for key in ["psych(9)", "fraction(5)", "whole", "other"]}

print("\n   endings of converted prices, lev prices 1.00-99.99 by lev ending:")
for name, sel in [("lev .x9", lambda s: s % 10 == 9), ("lev .99", lambda s: s % 100 == 99),
                  ("lev .x0/.x5", lambda s: s % 5 == 0 and s % 100), ("lev whole", lambda s: s % 100 == 0)]:
    ss = [s for s in range(100, 10000) if sel(s)]
    print(f"   {name:12s} -> {shares([to_cents(s) for s in ss])}")
print("   (uniform endings would give psych 10%, fraction 18%, whole 1%)")

# --- 2. strategies on charm lev prices ---------------------------------------
print("\n2. re-pricing a charm lev price a.99 (row) after conversion; % vs converted price")
hdr = ["lev", "EUR", "up9", "near9", "half-1c", "up.10", "up.50", "up1.00"]
print("   " + "  ".join(f"{h:>8s}" for h in hdr))
for lev in [99, 199, 299, 499, 999, 1999, 2999, 4999, 9999, 19999]:
    c = to_cents(lev)
    u9 = up_to(c, 10, 9); d9 = down_to(c, 10, 9)
    n9 = u9 if (u9 - c) < (c - d9) else d9
    half = (lev + 1) // 2 - 1          # 9.99 lev -> 4.99 EUR
    row = [lev / 100, c / 100, pct(u9, c), pct(n9, c), pct(half, c),
           pct(up_to(c, 10, 0), c), pct(up_to(c, 50, 0), c), pct(up_to(c, 100, 0), c)]
    print("   " + f"{row[0]:8.2f}  {row[1]:8.2f}  " + "  ".join(f"{v:+8.2f}" for v in row[2:]))

# --- 3. basket-level, log-normal price levels ------------------------------------
rng = np.random.default_rng(1)
def basket(median_lev, sigma=0.9, n=200000):
    lev = np.exp(rng.normal(np.log(median_lev), sigma, n))
    lev_st = np.maximum(9, (np.floor(lev) * 100 + 99).astype(int))  # charm a.99
    lev_st = np.where(lev < 1, 99, lev_st)
    return lev_st

print("\n3. mean % change vs converted price, charm lev prices, log-normal levels (sigma 0.9)")
print(f"   {'median':>8s} {'up9':>7s} {'near9':>7s} {'half-1c':>8s} {'up.50':>7s} {'up1.00':>7s} {'mix*':>7s}")
for med in [2, 5, 10, 30, 60]:
    L = basket(med)
    C = np.array([to_cents(int(s)) for s in L])
    U9 = (np.ceil((C - 9) / 10) * 10 + 9)
    D9 = (np.floor((C - 9) / 10) * 10 + 9)
    N9 = np.where(U9 - C < C - D9, U9, D9)
    H = (L + 1) // 2 - 1
    U50 = np.ceil(C / 50) * 50; U100 = np.ceil(C / 100) * 100
    r = lambda X: 100 * np.mean((X - C) / C)
    # mix: retailer goods keep converted price (ECB: 'few cents'), so mix = 'up9' only
    print(f"   {med:8.0f} {r(U9):+7.2f} {r(N9):+7.2f} {r(H):+8.2f} {r(U50):+7.2f} {r(U100):+7.2f}")

# ECB: 0.3-0.4 pp on headline. Implied share s of basket repriced by strategy X: s = pp / mean%.
print("\n   implied basket share needed for 0.3-0.4 pp:")
for med, strat, m in [(5, "up9", None), (30, "up.50", None), (30, "up1.00", None), (10, "up9", None)]:
    L = basket(med); C = np.array([to_cents(int(s)) for s in L])
    X = {"up9": np.ceil((C - 9) / 10) * 10 + 9, "up.50": np.ceil(C / 50) * 50,
         "up1.00": np.ceil(C / 100) * 100}[strat]
    mm = 100 * np.mean((X - C) / C)
    print(f"   median {med} lev, {strat}: mean {mm:.2f}% -> share {0.3/mm*100:.0f}-{0.4/mm*100:.0f}% of basket")
