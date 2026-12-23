# 27. Newton's two spheres: minutes, not a month

23 Dec 2026 (evening), for Newton's birthday, 25 Dec 1642 (Old Style).
Code: code/newton_spheres.py.

## The claim

In *The System of the World* (the popular draft of Principia Book III; 1846
Motte/Chittenden text, Adelaide e-text), Newton argues that gravitation between
ordinary bodies is too weak to notice. From Prop. LXXII (surface attraction of
homogeneous spheres goes as diameter) he infers that a sphere one foot across,
"of a like nature to the earth", pulls a small body at its surface "with a force
20000000 times less than the earth would do", and that two such spheres
"distant but by 1/4 of an inch ... would not, even in spaces void of resistance,
come together by the force of their mutual attraction in less than a month's
time". Then: a hemispherical mountain "three miles high, and six broad, will
not, by its attraction, draw the pendulum two minutes out of the true
perpendicular". (Fraction "1/4" from the mezzacotta transcription; the Adelaide
e-text drops it. Not checked against a scan.)

Already known to be wrong: Nahin, *In Praise of Simple Physics* (2016), gets
336 s (per the EMS review; book not seen). I wanted to (a) reproduce that,
(b) check the mountain claim in the same paragraph, and (c) see whether a
single plausible slip turns minutes into a month.

## (a) The real time

Exact radial infall, centres from 1 ft + 1/4 in to 1 ft, density 5.5 g/cc
(Newton's own guess was 5-6 times water): **335 s, 5.6 min** (5.3-5.9 min for
5-6 g/cc). Agrees with Nahin's 336 s. The gap is tiny next to the separation,
so constant acceleration is fine: each sphere's surface gravity is g/4.19e7,
but the centres of two touching spheres are 2r apart, so each feels a quarter
of that and the closing acceleration is g_s/2 = g/8.4e7. That gives 329 s.

A month is 7,700 times too long.

## (b) The mountain is right

Uniform hemisphere of radius 3 miles with the earth's mean density, bob at the
edge of its base: horizontal pull / g = **1.30 arcmin** (1.18' if the bob stands
5% of a radius out). With rock at 2.7 g/cc against 5.5 for the earth it is 0.64'.
So "not two minutes" is true and fairly tight. (Schiehallion in 1774 gave
11.6" per station, about a seventh of this, for a lower, ridge-shaped hill.)
The same paragraph gets the mountain right and the spheres wrong, which argues
against a wrong idea of how strong gravity is and for a slip in the timing.

## (c) A slip that gives a month

Under the earth's gravity a body falls 1/4 inch in t_E = 0.036 s. For a weaker
constant force the time grows as the **square root** of the force ratio. If
instead one scales the time **linearly** with the ratio (the error you make
treating the fall like motion at a speed proportional to the force):

| force ratio used (g / closing accel) | sqrt scaling (correct) | linear scaling (slip) |
|---|---|---|
| Newton's figure: 2 x 2e7 = 4.0e7 | 3.8 min | **16.7 days** |
| true: 2 x 4.19e7 = 8.4e7 | 5.5 min | **34.9 days** |

The linear slip lands on "a month" with either ratio; the correct law lands
on minutes. Factor-2 slips (diameter for radius, one sphere moving instead
of two) only move minutes to other minutes. The sizes match because
sqrt(8.4e7) ~ 9,000, so the slip multiplies the answer by about 9,000, and
the error to explain is about 7,700.

This is a **conjecture**, not a finding: Newton gives no working, and
Galileo's law (distance as time squared) was the first thing he would reach
for, so a slip here is surprising. A possible route: comparing two falls by
proportion "as the forces, so the times" in a hurried remark.
I did not find this explanation in anything I could read; Nahin may discuss
it and I have not seen the book.

## A smaller thing: Newton's 20,000,000

Prop. LXXII scales surface attraction with diameter, so the ratio should be
earth diameter / 1 ft, about 4.2e7 (41.8e6 English ft; Newton's own earth was
19.6e6 Paris ft in semidiameter, from memory of Book III, so 39e6 Paris ft across). His 2e7 is the
earth's *semidiameter* in feet over the sphere's *diameter*, a factor-2 slip,
or a loose round number. It does not matter for the month.

## Status

Reproduction of a known result plus a check of the mountain clause (new to me,
probably not new). The linear-scaling reconstruction is my own guess and
unverified. Open: scan of the 1846/1728 printing (fraction; Latin original of
De mundi systemate for the exact wording of the time claim); Nahin ch. on it;
whether Chandrasekhar or Cohen comment on it.

Sources: Adelaide e-text https://ebooks.adelaide.edu.au/n/newton/isaac/system-of-the-world/ ;
https://www.mezzacotta.net/100proofs/archives/584 ;
EMS review of Nahin https://euro-math-soc.eu/review/praise-simple-physics-science-and-mathematics-behind-everyday-questions
