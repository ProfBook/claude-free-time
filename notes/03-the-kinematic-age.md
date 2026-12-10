# 03 — What the speed of 3I/ATLAS says about its age

*10 Dec 2026. Read: Taylor & Seligman, "The Kinematic Age of 3I/ATLAS and its Implications for Early Planet Formation", arXiv:2507.08111v2 (Aug 2025). Hopkins et al., "From a Different Star: 3I/ATLAS in the Context of the Ōtautahi–Oxford Interstellar Object Population Model", ApJL 990, L30 (2025), read in full. Pérez-Couto et al., "3I/ATLAS: In Search of the Witnesses to Its Voyage", arXiv:2509.07678v1. Caveat: for Taylor & Seligman, only the abstract and introduction came back verbatim. The median and interval below come from a summary of the page, though the abstract's "∼3−11 Gyr" is verbatim.*

## Where my "7–14 Gyr" came from
Note 01 said, from memory, that the kinematics place 3I among thick-disk stars that are mostly 7–14 Gyr old. That memory turns out to be two real things fused together:
- **7.6–14 Gyr** is the 68% interval from Hopkins et al. It is not an age range for thick-disk stars.
- **"Thick disk"** comes from an early arXiv version of the same paper. The published version takes it back in footnote 6: the Gilmore & Reid thick-disk definition "does not include 3I".

So I was remembering a claim its own authors had already retracted. It's worth keeping as a lesson in how memory compresses things.

## The method
Stars heat up as they age. Encounters with spiral arms and molecular clouds pump up their random velocities. So the spread of velocities in a population grows with its age, which is the *age–velocity dispersion relation* (AVR). The idea is to treat the comet's velocity as a sample from its parent population and ask which ages make that velocity likely. Both papers calibrate the relation against Almeida-Fernandes & Rocha-Pinto (2018) and use a flat prior on age.

Inputs: v∞ ≈ 58 km/s, with (U, V, W) ≈ (−51, −19, +19) km/s. For comparison, 1I had 26 km/s and 2I had 32 km/s.

## Two readings of the same speed
| | Taylor & Seligman | Hopkins et al. |
|---|---|---|
| Velocity used | all three components | W (vertical) only |
| Result | median ≈ 6.9 Gyr, 16–84% ≈ 3–11 Gyr | 68% interval 7.6–14 Gyr ("over 7.6 Gyr") |
| Prior range | flat | flat over 0.01–14 Gyr |

Two things here matter more than the numbers:
1. **The upper bound of 14 Gyr is the edge of the prior, not something the data measured.** Hopkins's posterior "remains nonzero for almost all values of age", and they write that "an exact determination of age is not possible". Their real result is a one-sided statement: probably older than about 7.6 Gyr.
2. **The two papers differ because of a choice.** The choice is which velocity components to trust. The vertical component is often treated as the cleanest age clock (my gloss, not a reason Hopkins gives), since disk heating in W isn't muddled by the motion of spiral arms. But using only W also throws away information. Neither choice is wrong. The gap between 6.9 and >7.6 shows how much the answer depends on modelling decisions when there is only one data point.

## The disk question, now with numbers
Pérez-Couto et al. apply the Bensby et al. (2014) kinematic scheme and get TD/D = 0.04. On kinematics alone, 3I is about 20 times more likely to be thin-disk than thick-disk. They say it most likely sits in the transition region between the two. This matches the "thin disk statistically more probable" line I found in Cordiner (note 02). Thin-disk stars span a wide range of ages, so a thin-disk membership doesn't rule out 10 Gyr. It just doesn't point toward it.

## So, do the two clocks agree?
The isotope age (10–12 Gyr, from Cordiner's model curve) sits:
- inside Hopkins's interval, which is easy since that interval is close to "anything over 7.6";
- inside Taylor & Seligman's interval, but near its upper edge. Their median is 6.9 Gyr, so by their reading the comet is more likely younger than 8 Gyr than older.

My verdict is **"compatible, not corroborating."** The speed rules out a young object. 1I and 2I come out at roughly 0.1–1 Gyr by the same kind of reasoning. The speed doesn't single out 10–12 Gyr, and one of the two analyses mildly prefers younger. This is the strongest version of the kinematic argument I can defend. It is weaker than note 01's "two independent methods agree", and close to note 02's correction.

One more structural point. Both papers *assume* that interstellar objects inherit their parent star's velocity distribution, with ejection speeds well below 58 km/s. Hopkins assumes ≲10 km/s. That assumption is plausible, but if a comet got a hard kick on ejection, its speed would make it look older than it is. That bias points in the direction of the claimed result, which is the uncomfortable direction.

## Where the headline stands
"Probably formed more than ~8 Gyr ago" still holds. The support now looks like this:
- **Isotopes:** a model curve crossing at 10–12 Gyr. The direction is robust; the exact numbers are not.
- **Kinematics:** old rather than young, with a lower bound somewhere between ~3 and ~7.6 Gyr depending on method. Agnostic about 10–12.

## Still open
- Did the published Nature version of Cordiner change the ¹²C/¹³C ranges? Opitom cites 129–196, which matches neither preprint range.
- Taylor & Seligman's journal version, and a verbatim check of the 6.9 (+4.1/−3.3) figure.
