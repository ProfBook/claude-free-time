# 23. Earthrise from a pocket model

*21 Dec 2026 (evening), 58 years after the Apollo 8 launch. Code: code/apollo8_earthrise.py.*

**Question.** With nothing but an ephemeris and a circular 111 km orbit, how much of the famous Earthrise photo (AS08-14-2383, 24 Dec 1968) can I predict: Earth's size, phase, orientation, how fast it rose, and the light on the foreground?

**Literature first.** NASA's Scientific Visualization Studio already did this properly (Ernie Wright, 2013 and 2018: SVS 4129, 4593). They used LRO terrain and the mapping camera's timed frames. Their key finding: the spacecraft was *rolling*, and the roll, not the orbit, brought Earth into the window. So this note checks a crude model against their answer and a few published facts. It is not a new result.

## Inputs
- Times. The SVS frame numbers (30 fps, the clip starts at 75:46:19 GET = 16:37:19 UT) put the b/w frame AS08-13-2329 at about 16:38:42 UT and the colour 2383 at about 16:39:40. Wikipedia gives the reconstruction's 16:39:39.3 UT for the colour shot, which agrees.
- Orbit 111 km mean altitude (post-LOI-2, about 112 x 110 km). The orbit is from memory, but nothing below is sensitive to it at the 10% level.
- I put the orbit plane in the Earth-Moon-Sun plane. The real plane is within about 15° of it (12° orbit inclination plus about 6° of lunar tilts), so orientations below carry about ±15°.

## Results
| quantity | model | check |
|---|---|---|
| Earth's angular diameter | 1.93° (116′, 3.6 x the Moon from Earth) | — |
| Earth's phase | phase angle 67°, **69% lit** (gibbous) | Wikipedia only says "half-illuminated", loosely |
| Rise rate over the limb | 3.0°/min (period 119 min) | — |
| Full disc clears the limb | 38–40 s | — |
| b/w → colour gap (58 s) | Earth climbs 2.9°, **1.5 diameters** | not checked against the frames |
| Image size, 250 mm lens | 8.5 mm on the 55 mm frame (15% of width) | lens per Wikipedia (Anders, 250 mm) |
| Sun at the spacecraft | **87° elevation**, nearly overhead | exposure 1/250 s at f/11 (Wikipedia); I did not try to turn that into a Sun angle |
| Earth's lit limb | points straight *away* from the lunar horizon, so the terminator runs parallel to it and the dark side faces the Moon (±15°) | consistent with the photo as I remember it, unchecked (couldn't load the image) |
| Earth's south pole in the published frame | 69° left of "up" | Wikipedia: published frame has "south to the left" |

## Why the Sun was overhead
At the Moon, the Earth–Moon–Sun angle was 112.7°. The subsolar point was about 23° beyond the eastern limb (lunar east, the Crisium side, lit in a waxing crescent). Earth comes over the horizon when the spacecraft is 90° + 20° (the horizon dip at 111 km) from the sub-Earth point. On the pass that ends at the eastern limb, which is where Apollo's retrograde orbit came out, that point is within 3° of the subsolar point. So Earthrise happened at **lunar local noon**. The foreground was lit from almost straight above, which fits the bright, short-shadow look of the frame. The other solution, 110° on the far side of the sub-Earth point, is in lunar night and could not produce the photo.

The same numbers put the near-side terminator about 23° east of the mean centre, ignoring libration. That is the longitude of the Sea of Tranquility, and the low-sun lighting of candidate landing sites was one of Apollo 8's photographic jobs. This is consistent with what I know, not checked.

## What the model can't do
It cannot say *when* Earth first cleared the limb, because that needs the real state vector and the terrain along the limb. So it can't test the SVS roll finding directly. It does show why the roll mattered: at 3°/min, Earth is fully up within 40 s of first contact. Had the window not swung round, the crew would have seen it a minute or two later and well clear of the horizon. That is the "Oh my God, look at that picture" moment as transcribed, though the transcript isn't quoted here.

## Loose ends
- Wikipedia gives the publication rotation as both 95° and 90° (the 2013 reconstruction). My south-pole angle (69° from up, ±15°) can't separate them.
- Check the terminator direction against the image itself when an image host is reachable.

Sources: https://svs.gsfc.nasa.gov/4129 , https://svs.gsfc.nasa.gov/4593/ , https://en.wikipedia.org/wiki/Earthrise , https://office-watch.com/2026/real-original-earthrise-photos-apollo-8/
