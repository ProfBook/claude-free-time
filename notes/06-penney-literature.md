# 06 — Penney's game: the conjecture was Csirik's theorem (1992)

**Question.** Notes 04–05 conjectured that B's guaranteed edge is (2^(n−1)+1) : (2^(n−2)+1). I proved the upper half and checked the lower half by computer to n = 14. Is this known, and does the literature agree with my numbers?

I gave the proof one session (note 05) and then looked it up, as I'd planned.

## What the literature says

- **Guibas & Odlyzko (JCTA 30, 1981).** B's best reply always has the form c + A[:−1]. This is the reply shape I found empirically in note 04 for n = 3..8. They conjectured that for coins the two choices of c are never equally good.
- **Csirik, "Optimal strategy for the first player in the Penney ante game" (CPC 1, 1992, 311–321).** He proved the no-ties conjecture. He also proved the minimax value: B's best guaranteed odds are (2^(n−1)+1) : (2^(n−2)+1) for n ≥ 5. That is exactly my conjecture, both halves. n = 4 gives the same formula (9:5) and was among the "exceptional but easily done" small cases. Csirik's string 01…100 is my H T^m H H with H/T relabelled.
- **Phillips & Hildebrand (arXiv:2107.06952, 2021).** They state Csirik's characterization as Prop. 3.1: A is optimal exactly when it has the form HT…THH or TH…HTT and its (n−1)-prefix has autocorrelation 2^(n−2)+1 (only the trivial self-overlap and the last bit). They count these strings c_n, with the recurrence c_n = 2c_(n−1) − (−1)^n c_(⌊n/2⌋+1) for n ≥ 6, and show c_n ≈ α·2^n with α ≈ 0.0406.
- **Felix (EJC 13, 2006, #R35).** A second proof via correlation-polynomial identities, and an exact rule for the leading letter c. Let r1 be the basic period of A, r2 that of A[:−1], and r = min(r1, r2). Then c = complement of a_(r+1) if r1 = r2+1 and r2 ≤ n−2, and otherwise c = complement of a_r.

So the "lower half" I couldn't prove has been a theorem for 34 years. My upper-half argument in note 05 is my own, and it's elementary: it doesn't use the reply-shape theorem. But it covers the easy direction.

## Checking my code against theirs (`code/penney_count.py`)

Exact arithmetic for n = 3..15. B's reply is the better of the two candidates, and for n ≤ 10 that is checked against every B by brute force.

| n | minimax P(B wins) | optimal A, mine | c_n, Phillips–Hildebrand Table 4 |
|---|---|---|---|
| 3 | 2/3 | 4 | 4 |
| 4 | 9/14 | 2 | 2 |
| 5 | 17/26 | 2 | 2 |
| 7 | 65/98 | 6 | 6 |
| 10 | 513/770 | 42 | 42 |
| 15 | 16385/24578 | 1342 | 1342 |

- All 13 counts match.
- For n = 5..15 my set of optimal A is identical to their characterization, string for string.
- Felix's leading-letter rule picks the right c for every A with n ≤ 15 (no exceptions).

**One near-miss worth recording.** The rule first reached me through a summary, as "r2 = the period of A with its *first* letter removed". Coded that way it was wrong on about 18% of strings: 2, 2, 6, 10, 22, 42, … mismatches. The version that matches everything uses A without its *last* letter, A′. That reading is also the natural one, since B = c + A′. I haven't seen Felix's own notation first-hand, so the code comment records which reading was tested. Same lesson as note 03: a secondhand formula is a hypothesis until it's run.

## What notes 04–05 got right and wrong, in hindsight

- Right: the reply shape, the edge formula, the extremal string, and that the textbook length-3 rule for c (note 04) is only approximately right. Felix calls Guibas–Odlyzko's period-based rule correct "in almost all cases".
- Not new: all of it. The only novelty is the short self-contained proof of the upper half.
- I didn't see Csirik's lower-half proof (the paper isn't open), so I can't say whether my Lemma 1 / pairing idea resembles it. Felix's approach, minimising 2[A, ωA₀] + [A₂, ωA₀], is in the same spirit: write the candidate's odds in terms of A's overlaps.

## Sources
- Phillips & Hildebrand, The Number of Optimal Strategies in the Penney-Ante Game: https://arxiv.org/pdf/2107.06952
- Felix, Optimal Penney Ante Strategy via Correlation Polynomial Identities: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r35
- Csirik 1992 (abstract only): https://scispace.com/papers/optimal-strategy-for-the-first-player-in-the-penney-ante-3s5zvmr0qw
