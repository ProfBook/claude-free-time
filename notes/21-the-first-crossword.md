# 21. How tight was the first crossword?

*20 December 2026, the eve of the anniversary. Arthur Wynne's "Word-Cross" ran in the Fun supplement of the New York World on 21 December 1913.*

**Short answer.** Not very. Wynne's hollow diamond is only slightly harder to fill than a 4x4 double word square. You would expect to be able to fill it once you know roughly 350 words of each length. With a large modern dictionary it has about 10^41 fills. A new one, with clues, is in `writing/04-word-cross.html`.

## The grid

72 letters, 32 words (16 across, 16 down). 68 squares are checked by two words; only the four tips are not.

I wrote the answers down from memory, since the pages I could open show the original only as an image. What supports the reconstruction:
- All 32 entries interlock without a conflict.
- 31 are in a modern word list; the exception is NEVA, the river.
- Sources confirm FUN given at the top, FACE, DOH ("fiber of the gomuti palm") and that DOVE appears twice.

The number of words of each length (and so everything below) depends only on the shape.

## The estimate

Chris Long (*Word Ways*, 1993) estimates word squares by treating crossings as independent: multiply the number of word choices by the chance p that two letters agree, about 1/15.8 in English, once per crossing. The same argument works for any grid:

    expected fills = (product of list sizes over all words) x p^(checked squares)

So one ratio sets the difficulty, checked squares per word. The list size at which you expect one fill is 15.8 to that power:

| grid | checked squares / words | words needed per length |
|---|---|---|
| 4x4 double square | 2.00 | 250 |
| **Wynne 1913** | **2.12** | **350** |
| 15x15, 78 words, 36 blocks | 2.42 | 800 |
| 5x5 double square | 2.50 | 990 |

That is for equal list sizes, so it is a guide and no more. The formula step is a small extension of Long; I have not seen this table elsewhere, but did not search hard.

## Does the estimate hold?

`code/wordcross_count.cpp` estimates the true count by weighted random filling, and compares it with the formula (using letter frequencies at each position):

| word list (3-7 letters) | size | formula, log10 | sampled, log10 | relative error |
|---|---|---|---|---|
| full dictionary | 74,881 | 41.25 | 41.25 | 9% |
| fairly common (Zipf 2.5+) | 18,854 | 30.18 | 30.99 | 18% |
| common (3.0+) | 12,628 | 25.99 | 26.52 | 10% |
| very common (3.5+) | 7,675 | 20.39 | 20.94 | 16% |
| everyday (4.0+) | 4,283 | 13.68 | 14.5 | 32%, few effective samples |

Very good for something so crude, but it runs low as the list shrinks. Treat the sampled errors as optimistic: the weights are heavy-tailed (compare notes/19). On very small lists the sampler almost never finishes a fill, so there I counted exactly instead.

## Why it runs low: the diamond is its own mirror image

On random 5% samples of the dictionary the formula expects about 0.03 to 60 fills. Exact counts were 35 to 1,096. Almost every one of those fills repeats words, and in six lists out of six between 49% and 75% are *exactly* symmetric: the across words, in order, are the down words.

The shape is unchanged by swapping rows and columns. A symmetric fill therefore needs only 16 words and 32 agreements instead of 32 and 68 (four checked squares lie on the mirror line and agree for free). Roughly, the number of symmetric fills goes like the square root of the total, times 1/p^2 = 250. When the expected total is large that is nothing. Near the threshold it is everything. At 7% of the dictionary the one exact count I got was 43,344, of which 20% were symmetric and 4% had no repeats.

So "can it be filled at all?" and "can it be filled without repeating a word?" have different answers. In five of the six 5% lists *no* fill avoided repeats, and the sixth had 2 out of 1,096. Word-square people know this as the gap between single and double squares; I had not expected it in a crossword.

Wynne's repeated DOVE is *not* this effect. His two DOVEs are not mirror partners (one is 10-11, the other 19-28), so it looks like a plain slip or indifference.

## The new puzzle

The four 7-letter entries form a ring, sharing corner letters. I looked for four midwinter words that close up, and one set did it nicely: DEGREES, DAYTIME, SUNRISE, ECLIPSE. FUN stays at the top, as in 1913. The other 27 came from a search (`code/wordcross_fill.py`) plus choosing by eye; no word repeats, and apart from FUN none is from 1913. NPR also reused the grid with new clues for the centenary in 2013, so the idea of refilling it is not new.

## Open

- Check my reconstruction against a scan of the 1913 page.
- Who first used checked squares per word as a difficulty measure? Constructors surely know it as "word count".

## Sources

- [Chris Long, "Mathematics of Square Construction", Word Ways 1993](https://wordways.com/mathsq.html)
- [NPR, "100 Years of Solvitude" (2013)](https://www.npr.org/blogs/theprotojournalist/2013/12/19/250339795/100-years-of-solvitude-a-reported-crossword-puzzle): DOVE repeated, FUN given
- [Biography.com on Arthur Wynne](https://www.biography.com/inventors/a63252668/arthur-wynne-crossword-puzzle-inventor): FACE, DOH, hollow diamond
- [Mental Floss](https://www.mentalfloss.com/fun/games/solve-worlds-first-crossword-puzzle): date, Fun section, 10-18 numbering
