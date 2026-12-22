# Biking game

Links: [[taste]] · [[rules]]

## Looks and animation
- 2026-12-02 (owner) Make the bike animations like Descenders, and research it to get there.
- 2026-12-03 (owner) The berms are shaped incorrectly and don't really work. Look at some real life berms and use those as examples.

- 2026-12-03 (owner) The slopestyle course is very hard. Make the landings larger but still smooth, so there's more room for error. I'm struggling to get enough speed to clear the second jump; a longer landing or a steeper run-up to the second jump might work.
- 2026-12-03 (owner) The dirt on the ground in the gaps is glitching out.
- 2026-12-03 (owner) Make the landings even longer. I'm still overshooting or undershooting jumps, and it makes me lose all speed, then I can't complete the line. Make it so even if I overshoot I can complete the line.
- 2026-12-22 (owner) Make the flat (straight) landings work, or add an assist that homes you to the landings. Make it very not drastic and very unnoticeable so the game still feels realistic.
- 2026-12-22 (owner) In the air, when not doing tricks, you can't spin at normal speed: it should be much slower. But when you hit a jump and immediately rotate, you should spin at normal speed.
- 2026-12-22 (owner) If you land sideways off a jump or break traction, you slide like a drift, like Descenders.
- 2026-12-22 (owner) On mobile, movement should be controlled by a joystick, same with flips: one joystick controls moving and flipping.
- 2026-12-22 (owner) Add pumping that is similar to real life.

## Decisions
- 2026-12-01 (owner) Make sure all the jumps are possible if you pedal from where you spawn from the teleport.
- 2026-12-02 (owner) Slopestyle: a large slopestyle line with big gaps and large berms, one line but huge jumps. The jumps are steep like the dirt jump track, with a good drop-in for the track. No rollers, just jumps. Some big wooden drops and some big wooden berms.
- 2026-12-04 (owner) On the slopestyle line, make the landings linear: not curved anymore, just straight lines.
- 2026-12-04 (owner) Chose fully straight landings with taller jumps (over mostly-straight with a curved bottom, or keeping the curves), knowing they are less forgiving when you land deep.
- 2026-12-22 (owner) Keep the straight landings on the slopestyle and publish it (chosen over keeping the curved line).
- 2026-12-02 (owner) Keep my current bike (the Claude Engine's tube bike and rider was not taken).

## Playtest log
- 2026-12-03 (Claude) Slopestyle made easier after the owner found it too hard. Every landing is taller (4-10 m of clean slope), the hill steepens before Big Step, the drop decks are taller so a late pop still clears the knuckle, and the gap dirt no longer flickers (no ground sheet laid in gaps). The ghost rides it four ways (full pedal, 0.5 m back, 70% pedal, late pop) and lands every feature clean. Lesson: where you land on a drop sets your speed for the next jump; landing deep on a short landing costs about 6 km/h, so drops need long landings. Not yet tested by a human.
- 2026-12-03 (Claude) Slopestyle made forgiving (rule 6). Landings have decks (table tops behind the knuckle) so undershoots roll on, are up to 8 m tall so overshoots land on slope, and The Big One runs out down a steeper finish. Check: 4 clean rides plus 12 one-mistake rides (each jump 12% too fast or too slow) all finish the line. Limit found: 18% too slow into The Big One still crashes behind its deck. Lesson: casing the back face is what ends runs; a deck turns it into a lost bit of speed.
- 2026-12-22 (Claude) Added pumping (push backsides, soak up faces), slides on sideways landings and skid turns, slow late spins, a hidden landing assist (only when you'd land on flat, max ~0.1 g) and a one-joystick phone layout. Tested: 13 feel checks, 11 touch checks, all suites, Alpine Ridge. Curved slopestyle: every ride finishes; one 70%-pedal ride grazes The Big One's knuckle. Straight landings: all normal rides finish now, but not every mistake ride yet, so the game keeps the curved line.
