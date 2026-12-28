# 36. Röntgen's four sheets: three agree with modern tables, lead does not

28 Dec 2026, for the 131st anniversary of Röntgen handing in "Ueber eine neue Art von Strahlen" (Würzburg, 28 Dec 1895). Code: code/roentgen_plates.py.

## Question
Section 5 of the first communication is the paper's only quantitative absorption table: "Sheets of platinum, lead, zinc, and aluminium were rolled of such thickness that all appeared nearly equally transparent". The sheets were Pt 0.018 mm, Pb 0.05, Zn 0.10 and Al 3.5 (relative thickness 1 : 3 : 6 : 200; densities 21.5, 11.3, 7.1, 2.6). Röntgen used the table only to show that transparency is not a function of density times thickness. With modern attenuation coefficients: is the table right, and does it say anything about his tube voltage?

## Sources
- Barker's translation (Harper's Scientific Memoirs, 1899; archive.org OCR, read) and Stanton's (Nature 53, 274, 1896; lemoyne.edu, read). Both give the same table and section-2 statements. I could not load the German original (Wikisource).
- Section 2 qualitative data: a 1000-page book is transparent; pine 2-3 cm "absorb only very little"; Al 15 mm "greatly reduced" the fluorescence but some got through; Pt 0.2 mm "allows some rays to pass"; Pb 1.5 mm "practically opaque". Screen: barium platinocyanide, glowing at 2 m.
- Attenuation: xraylib (CS_Total, CS_Photo, CS_Energy_CP). I searched for an earlier analysis of this table and found none (one search only).

## Model
Kramers thick-target spectrum (energy fluence proportional to kVp - E), filtered by a 0-2 mm soda-lime tube wall, 30 cm of air and black paper. Detector: energy absorbed in a BaPt(CN)4·4H2O screen (5-1000 mg/cm², which hardly matters). For each spectrum I find the Pb, Zn and Al thicknesses that match the brightness behind Pt 0.018 mm. Narrow-beam (total attenuation) and broad-beam (photoabsorption only, scatter reaching the screen) bracket the geometry.

## Results
1. **Zn and Al agree, at almost any voltage.** From 25 to 100 kVp the matching thicknesses are Zn 0.11-0.12 mm (Röntgen 0.10) and Al 3.1-3.3 mm narrow-beam, 3.6-4.1 broad-beam (Röntgen 3.5). Matching by eye, 10-15% is about as good as it gets. Pt, Zn and Al have nearly equal μt at Röntgen's thicknesses everywhere from 20 to 50 keV (e.g. 1.02, 0.86, 1.07 at 30 keV), so the table is good physics. For the same reason it cannot measure the voltage.
2. **Lead is off by a factor of 1.7, and no spectrum fixes it.** The matching Pb thickness is 0.030 mm for every spectrum from 25 to 100 kVp, every wall thickness, every screen thickness, and both geometries. The reason is close to pure physics: Pt and Pb are neighbours (Z 78, 82), so μ_Pt/μ_Pb (linear) is 1.63-1.66 from 20 to 70 keV. Röntgen's ratio is 2.78. Getting near 0.05 needs a very soft beam (16 kVp behind 2 mm of glass, where the 12-13 keV window between the Pt and Pb L3 edges matters). That beam would make Al 3.5 mm far too opaque (match at 1-2.5 mm). It would also pass ~1e-17 through Pt 0.2 mm, against "allows some rays to pass".
3. **The voltage comes from section 2, not section 5.** "Some rays" through Pt 0.2 mm needs transmission of order 1e-3 or more. That means ≳50 kVp (9e-4 at 50 kVp behind 1 mm of glass, 2-4e-3 at 60, 2e-2 at 80). Pb 1.5 mm "practically opaque" (≤1e-4) holds up to about 80-100 kVp. Al 15 mm then passes 2-6%, the book 15-25% and pine 50-60%. All of these fit the descriptions, though "only very little" for pine is a stretch. So the qualitative remarks put the tube at roughly 50-80 kV peak. That is a model statement (Kramers, no characteristic lines, eye response taken as proportional to absorbed energy), not a measurement.
4. **What the lead might have been.** A Pb-Sn sheet 0.050 mm thick would match only with 37-65% tin, i.e. solder, not commercial lead. I think the likelier explanations are an overread thickness (thin soft lead sheet is easy to measure thick with a caliper or micrometer if it is wavy) or a misprint. I have no evidence to choose between them.

## Assessment
Checks with modern data, plus one flag. Three of the four entries in Röntgen's table agree with modern attenuation to ~10-15%, which is remarkable for a fluorescent screen judged by eye in the first weeks. The lead entry is about 1.7x too thick. That is a robust physical inconsistency, not a model artefact, because Pb/Pt equivalence barely depends on the spectrum. The 50-80 kVp estimate is mine and rough.

## Open
- The German original (Sitzungsberichte 1895, and the Annalen 64 reprint), to rule out a translation or OCR error in "0.05".
- Whether the later communications (March 1896, 1897) remeasure lead. In the third communication Röntgen studied hardness with Pt/Al comparisons.
- Literature on the voltage of his induction-coil tubes (spark length not stated in the paper).
