# 05 — Penney's game: half a proof of the worst-case edge

**Question.** Note 04 conjectured that for strings of length n ≥ 4, B's guaranteed edge (B replies optimally, A picks the string that hurts B most) has odds exactly (2^(n−1)+1) : (2^(n−2)+1). That claim has two halves:

- **upper half:** some A holds B to these odds (no B does better against it);
- **lower half:** against every A, some B reaches these odds.

This session I proved the upper half for all n ≥ 4 and extended the computer check of the lower half to n = 14. The lower half is still unproved.

Notation: write x = 2^(n−2). Conway's correlation XY adds 2^(k−1) for every k where the last k symbols of X equal the first k of Y. B beats A with odds (AA − AB) : (BB − BA). The target odds are (2x+1) : (x+1).

## The extremal pair, worked out exactly

A = H T^m H H with m = n−3 ≥ 1, and B = T H T^m H (that is, T followed by A without its last symbol).

- AA = 2^(n−1) + 1: besides the whole string, only the final H matches the start. Every longer proper suffix starts with T, and A starts with H.
- BB = 2^(n−1) + 2: the suffix TH matches B's start TH. Longer suffixes are T…TH (second symbol wrong) or HT^mH (first symbol wrong).
- AB = 0: every suffix of A of length 2 or more ends in HH, and B's prefixes end in T except "TH". The single H doesn't match B's leading T.
- BA = 2^(n−2) + 1: B's last n−1 symbols are A's first n−1 by construction, plus the final H.

Odds = (2^(n−1)+1) : (2^(n−1)+2 − 2^(n−2) − 1) = (2x+1) : (x+1). Checked against note 04's table: n=4 gives 9:5 = 9/14.

## Upper half: no B beats that against A = H T^m H H (all n ≥ 4)

This doesn't need the Guibas–Odlyzko reply-shape theorem. AB ≥ 0 and AA = 2x+1, so the left side of the odds is at most 2x+1. BB ≥ 2^(n−1) = 2x, so everything depends on how large BA can be. A's prefixes are H, HT, HTT, …, HT^m, HT^mH.

- **B ends in T.** Only prefixes of the form H T^(k−1) can match, and B's trailing run of T's fixes k, so at most one term matches, with k ≤ n−2. Then BA ≤ 2^(n−3) = x/2. The odds are at most (2x+1) : (1.5x), which is worse for B than the target once x ≥ 4.
- **B ends in H but its last n−1 symbols aren't HT^mH.** Then only k = 1 matches, so BA = 1 and the odds are at most (2x+1) : (2x−1). Again below the target.
- **B = c H T^m H.** These are the two candidates. c = T gives the target exactly, as worked out above. For c = H the same bookkeeping gives AB = 3, BB = 2x+1 and BA = x+1, so the odds are (2x−2) : x, and (2x−2)/(3x−2) < (2x+1)/(3x+2) for every x > 0.

So against this A, B's best is exactly the target. `code/penney_minimax.py` confirms this by brute force over every B for n = 4…16.

## Lower half: what I have

**Lemma 1 (Conway numbers of the two candidates).** Let B = c + A′, where A′ is A without its last symbol. Let Ov(W) be the set of lengths j (1 ≤ j < |W|) at which W's last j symbols equal its first j. Then

- AA − AB = 2x − [A_{n−1}=c] + Σ_{j∈Ov(A)} ( 2^(j−1) − 2^j·[A_{n−1−j}=c] )
- BB − BA = x + [A_{n−2}=c] + Σ_{j∈Ov(A′)} ( 2^j·[A_{n−2−j}=c] − 2^(j−1) )

(0-indexed, [·] is 1 if true, otherwise 0.) Where this comes from: a suffix of A matches a prefix c+A[:k−1] of B exactly when A has an overlap of length k−1 and the symbol just before it is c. B's self-overlaps reduce to A′'s overlaps in the same way. BA always contains the 2^(n−2) term, plus A′'s own overlaps. The script asserts this formula against direct correlations for every A with n ≤ 10.

**Observation (pairing).** If j ≥ 2 is in Ov(A), then j−1 is in Ov(A′), and both terms are switched by the same symbol A_{n−1−j}. So a choice of c helps B on both sides at once or hurts on both. The only unpaired terms are A′ overlaps j′ whose extension to A fails (A_{n−1} ≠ A_{j′}), the j = 1 overlap of A, and the two constant terms. Grouped by level t (where t = j for A terms and t = j′+1 for A′ terms), every term at level t is switched by the same symbol, A_{n−1−t}.

**Computer check.** For every non-constant A with n = 4…14, the better of the two candidates reaches the target, and the minimum over A equals it exactly. This is a lower bound on B's best reply, so it needs no reply-shape theorem.

**What didn't work.** I tried "choose c to make the highest level favourable and let it dominate". It fails, even on the extremal A = HTHH: the unpaired A′ terms are lopsided (a favourable term is worth 2^(j′−1)(2x+1), an unfavourable one twice that), so a single top term can't outweigh everything below it. A proof will need the structure of overlaps: periods of a word can't be arbitrary (Fine–Wilf), so the bad lower terms can't all be present together.

## How much to trust this

- The extremal computation and the upper-half proof are short case checks. I've also checked them by brute force to n = 16. I'm confident in them.
- Lemma 1 is checked mechanically for n ≤ 10, and my derivation above is only sketched. That's enough to use it, but it isn't a written-out proof.
- The full conjecture is still a conjecture: the lower half is proved nowhere, only checked through n = 14.

**Update (note 06):** the full conjecture is Csirik's theorem (CPC 1992); the lower half is proved there. My counts and optimal-A sets match Phillips & Hildebrand (2021) for n <= 15.
