"""Audit of the Christmas Carol accounts (Forster, Life of Dickens, vol II ch III, fn 71).
All money in integer pence. Alternative commission (148 16 9) from charlesdickenspage.com."""
from fractions import Fraction as F
def d(l, s=0, p=0): return 240*l + 12*s + p
def f(x):
    x = round(x); return f"£{x//240} {x%240//12}s {x%12}d"
A = dict(printing=d(74,2,9), paper=d(89,2), drawings=d(49,18), steel=d(1,4), plates=d(15,17,6),
         platepaper=d(7,12), colouring=d(120), binding=d(180), advertising=d(168,7,8), commission=d(99,4,6))
B = dict(printing=d(58,18), paper=d(103,19), plates=d(17,10), platepaper=d(8,17,4),
         colouring=d(140), binding=d(199,18,2), advertising=d(83,5,8), commission=d(107,18,10))
balA, balB, balC = d(186,16,7), d(349,12), d(189,11,5)
alt = d(148,16,9)
TA, TB = sum(A.values()), sum(B.values())
assert TA == d(805,8,5) and TB == d(720,7) and balA+balB+balC == d(726)
print("printed totals all check")
RA, RB = TA+balA, TB+balB
for n, R, c, N in (("1st", RA, A['commission'], 6000), ("2-7", RB, B['commission'], 7000)):
    print(f"{n}: receipts {f(R)}; commission/receipts {float(F(c,R)):.5f}; copies at 3s6d = {F(R,42)} of {N}")
print("alt commission / receipts", float(F(alt, RA)), " alt/printed", F(alt, A['commission']))
print("balance under alt commission:", f(RA - (TA - A['commission'] + alt)), " total costs", f(TA-A['commission']+alt))
print("2-7: base implied by commission at 10%:", f(10*B['commission']), "=", 10*B['commission']/42, "copies at 3s6d")
print("   10% of 6168 copies:", f(F(6168*42,10)), "; excess base over receipts:", f(6168*42-RB), "=", 6168-RB//42, "copies")
# which wholesale prices give whole numbers of copies in BOTH accounts?
ok = [p/2 for p in range(60, 121) if (2*RA) % p == 0 and (2*RB) % p == 0]
print("trade prices 30d-60d (1/2d steps) dividing both receipts:", ok)
print("\nshares of first-edition cost (printed account)")
for k, v in A.items(): print(f"  {k:12s}{v/TA:6.1%}   {v/6000:5.2f} d/copy")
print("plates+colouring+drawings total", f"{sum(A[k] for k in ('drawings','steel','plates','platepaper','colouring'))/TA:.1%}")
# counterfactuals on 13,000 copies
prof = balA+balB; col = A['colouring']+B['colouring']
print("\n13,000 copies: receipts", f(RA+RB), "profit", f(prof), f"= {prof/13000:.2f} d/copy")
print("  no colouring:", f(prof+col))
allpl = sum(X.get(k,0) for X in (A,B) for k in ('drawings','steel','plates','platepaper','colouring'))
print("  no illustrations at all:", f(prof+allpl))
charged = 5670+6114
need = d(1000)
def price_for(profit_now, copies): return 42 + F(need-profit_now, copies)*F(10,9)
print("  trade price for £1000 on first 6000:", float(price_for(balA,5670)), "d; on 13,000:", float(price_for(prof,charged)), "d")
for nm,X,N,b in (("1st",A,6000,balA),("2-7",B,7000,balB)):
    var = sum(X.get(k,0) for k in ('printing','paper','plates','platepaper','colouring','binding'))
    print(f"  {nm}: making cost per copy {var/N:.2f} d, colouring {X['colouring']/N:.2f} d, binding {X['binding']/N:.2f} d")
print("  13,000, no colouring and no advertising:", f(prof+col+A['advertising']+B['advertising']))
print("  first 6000, same:", f(balA+A['colouring']+A['advertising']))
bc = A['binding']+A['colouring']
print(f"binding+colouring: {bc/TA:.1%} of total; {bc/(TA-A['commission']-A['advertising']):.1%} excluding commission and advertising")
print(f"year: {d(726)/14930:.2f} d/copy = {d(726)/14930/60:.1%} of 5s; on 13,000: {prof/13000/60:.1%}")
