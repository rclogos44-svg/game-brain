# Skiing game (SUMMIT)

Links: [[taste]] · [[rules]]

Repo: rclogos44-svg/code-skiing-game. A park-skiing game (Godot, web build).

## Looks
- 2026-12-04 (owner) Remove the mountain backdrop too.

## Gameplay
- 2026-12-04 (owner) Add some trick assist: if I stop flipping a little short, the game makes me land well.
- 2026-12-04 (owner) Sometimes it doesn't let me jump, for some reason.

## Decisions
- 2026-12-04 (owner) Delete all the parks and make a blueprint for a park with large, large terrain-park-style jumps, not like before.

## Playtest log
- 2026-12-04 (Claude) Missed jumps: three ways an arrow press was swallowed were fixed (a tap under 0.1 s did nothing; an arrow pressed in the 0.25 s after a landing was dropped until pressed again; a bump while loading a jump cancelled it). Each now pops, with a test for each. Trick assist: on Easy and Normal, in the last 0.45 s before touchdown, a flip up to 75 deg short or a spin up to 55 deg off is finished by landing; 150 deg short still crashes. Physics tests 179/179. Not yet tested by a human.
- 2026-12-04 (Claude) Blueprint for the new park sent for approval (one line of five tables, 15-35 m): https://claude.ai/artifact/YcFaaoxyF38zLJKG2myPNQ. Research note: [[study/large-park-jumps]].
