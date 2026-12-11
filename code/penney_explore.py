import sys; sys.path.insert(0, 'code')
from penney import p_b_first_conway as P
from itertools import product
for n in range(3, 9):
    seqs = list(map(''.join, product('HT', repeat=n)))
    shape_ok = 0; rule_bad = []; worst = 1
    for a in seqs:
        best = max(P(a, b) for b in seqs if b != a)
        worst = min(worst, best)
        cands = [c + a[:-1] for c in 'HT' if c + a[:-1] != a]
        if max(P(a, b) for b in cands) == best: shape_ok += 1
        rule = ('T' if a[1] == 'H' else 'H') + a[:-1]
        pr = P(a, rule)
        if pr != best: rule_bad.append((a, rule, pr, best))
    print(n, 'best reply has form c+a[:-1]:', shape_ok, '/', len(seqs), '| worst-case best odds', worst, float(worst),
          '| simple rule suboptimal', len(rule_bad), '| rule loses (<1/2):', sum(r[2] < 0.5 for r in rule_bad))
    if n == 4:
        for r in rule_bad: print('   ', r[0], 'rule', r[1], r[2], 'best', r[3])
