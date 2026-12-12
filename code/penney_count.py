"""Penney's game: check my notes 04-05 against the literature (notes/06).
1. Count first-player strings A that are optimal (hold B to the minimax value) and compare with
   Phillips & Hildebrand (arXiv:2107.06952) Table 4: c_3..c_15 = 4,2,2,2,6,10,22,42,86,166,338,666,1342.
2. Check their Prop. 3.1 characterization (Csirik 1992): for n >= 5 the optimal A are exactly
   HT...THH or TH...HTT whose (n-1)-prefix has autocorrelation 2^(n-2)+1.
3. Check Felix (EJC 2006) Cor. 3.2, the exact rule for the leading letter of B's best reply.
B's best reply is taken over the two Guibas-Odlyzko candidates c + A[:-1]; for n <= 10 it is also
checked against all B by brute force."""
import sys; sys.path.insert(0, 'code')
from penney import corr
from itertools import product
from fractions import Fraction as F

PH = {3: 4, 4: 2, 5: 2, 6: 2, 7: 6, 8: 10, 9: 22, 10: 42, 11: 86, 12: 166, 13: 338, 14: 666, 15: 1342}

def pB(a, b):
    x, y = corr(a, a) - corr(a, b), corr(b, b) - corr(b, a)
    return F(x, x + y)

def basic_period(w):
    return next(p for p in range(1, len(w) + 1) if all(w[i] == w[i + p] for i in range(len(w) - p)))

def felix_letter(a):
    # r2 is the basic period of A with its LAST letter removed. With the first letter removed
    # instead (how a summary of the paper first reached me) the rule fails often; see notes/06.
    n = len(a); r1, r2 = basic_period(a), basic_period(a[:-1]); r = min(r1, r2)
    flip = lambda s: 'T' if s == 'H' else 'H'
    # 1-indexed a_k -> a[k-1]
    return flip(a[r]) if (r1 == r2 + 1 and r2 <= n - 2) else flip(a[r - 1])

def main():
    for n in range(3, 16):
        best = {}
        felix_bad = 0
        for a in map(''.join, product('HT', repeat=n)):
            cand = {c: pB(a, c + a[:-1]) for c in 'HT' if c + a[:-1] != a}
            c_best = max(cand, key=cand.get)
            best[a] = cand[c_best]
            if n <= 10:
                assert best[a] == max(pB(a, b) for b in map(''.join, product('HT', repeat=n)) if b != a)
            if len(cand) == 2 and cand['H'] != cand['T'] and felix_letter(a) != c_best:
                felix_bad += 1
        v = min(best.values())
        opt = sorted(a for a in best if best[a] == v)
        x = 2 ** (n - 2)
        char = sorted(a for a in best if n >= 5 and
                      (a[:2] + a[-3:] in ('HTTHH', 'THHTT')) and corr(a[:-1], a[:-1]) == x + 1)
        print(f'n={n:2d} value={v} c_n={len(opt):5d} PH={PH[n]:5d} {"ok" if len(opt) == PH[n] else "!!"}'
              f'  char {"ok" if n < 5 or char == opt else "!!"}  felix-rule mismatches={felix_bad}')

if __name__ == '__main__':
    main()
