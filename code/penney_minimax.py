"""Penney's game, worst-case edge for the second player.
Conjecture (notes/04): for n >= 4, min over A of max over B of P(B first) has odds (2^(n-1)+1):(2^(n-2)+1).
This script checks the two halves separately (see notes/05):
  lower half: for every A, one of the two candidates c + A[:-1] reaches the target odds  (n = 4..14)
  upper half: against A = H T^(n-3) H H, no B at all beats the target                     (n = 4..16)
It also checks the closed-form decomposition of the candidates' Conway numbers (notes/05, Lemma 1)."""
import sys; sys.path.insert(0, 'code')
from penney import corr
from itertools import product
from fractions import Fraction as F

def ov(w):
    return [j for j in range(1, len(w)) if w[-j:] == w[:j]]

def lemma1(a, c):
    """(AA-AB, BB-BA) for B = c + a[:-1], from overlaps of a and a[:-1] only."""
    n = len(a); x = 2 ** (n - 2); ap = a[:-1]
    N = 2 * x - (a[-1] == c) + sum(2 ** (j - 1) - 2 ** j * (a[n - 1 - j] == c) for j in ov(a))
    D = x + (a[n - 2] == c) + sum(2 ** j * (a[n - 2 - j] == c) - 2 ** (j - 1) for j in ov(ap))
    return N, D

def target(n):
    x = 2 ** (n - 2); return F(2 * x + 1, 3 * x + 2)

if __name__ == '__main__':
    for n in range(4, 15):
        below = 0; minbest = 1
        for a in map(''.join, product('HT', repeat=n)):
            if len(set(a)) == 1: continue
            best = 0
            for c in 'HT':
                b = c + a[:-1]; N, D = lemma1(a, c)
                if n <= 10: assert (N, D) == (corr(a, a) - corr(a, b), corr(b, b) - corr(b, a))
                best = max(best, F(N, N + D))
            minbest = min(minbest, best); below += best < target(n)
        print(f'lower n={n}: min over A of best candidate = {minbest}, target {target(n)}, A below target: {below}')
    for n in range(4, 17):
        a = 'H' + 'T' * (n - 3) + 'HH'
        top = 0
        for b in map(''.join, product('HT', repeat=n)):
            if b == a: continue
            x, y = corr(a, a) - corr(a, b), corr(b, b) - corr(b, a)
            top = max(top, F(x, x + y))
        print(f'upper n={n}: best of all B against {a} = {top}  {"== target" if top == target(n) else "!! differs"}')
