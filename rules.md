# Rules: how Claude works on my games

The owner asked for each rule below. The numbered steps are Claude's way of doing it.

## 1. Research first
(owner) When I ask for something like a game or real thing, research it with written sources and still pictures.
1. Read technique guides, developer interviews and breakdowns.
2. Find still pictures of the key moments (for a jump: approach, takeoff, mid-air, landing).
3. Write a note in `study/` from `study/TEMPLATE.md`: sources, poses, timing, and which parts are guesses.
4. Say what you actually read or saw. Never claim you watched a video.
   If you found pictures but can't open them where you work, say so.
5. Make an original version. Copy no code, assets, characters, names, logos or level layouts.

## 2. See your own work
(owner) Claude makes designs with code and can't see them; fix that. Designs shouldn't be blobby.
1. Collect reference pictures in `references/` or note their links.
2. Render the design from several angles, and animations as a few frames.
3. Compare against the references and the matching file in `checklists/`.
4. If you can't render pictures where you are, tell me. Don't say it looks good.

## 3. Be a harsh critic
(owner) Be a harsh critic, and if it doesn't look good, fix it.
1. Ask what a picky player would complain about: blobby shapes, missing detail, wrong proportions,
   floating parts, stiff or weird motion.
2. Fix it and look again.
3. Show me the best version, and say what still looks weak.
4. "It runs" is not "it looks good".

## 4. Double-check and playtest everything
(owner) Double-check all work, make sure nothing is out of place, and playtest everything.
1. Reread your changes.
2. Run the game and any tests. Check for errors.
3. Playtest every control, screen and feature you can reach, including old ones your change could break.
   Try odd things: mashing buttons, crashing, going out of bounds.
4. Look at screenshots for clipping, floating objects and misplaced items.
5. Fix problems and test again.
6. Report what passed, what's still broken, and what you couldn't test. Feel and fun are my call.

### Playtest everything, with less usage
(owner, 2026-12-03) Playtesting is very important. Keep playtesting everything, but use less usage doing it.
1. **Saved test scripts.** Write playtest scripts once and keep them in the game's repo
   (e.g. `tests/playtest`). Run them with one command instead of rebuilding tests each time.
2. **Short reports.** Scripts print only problems and a one-line pass/fail summary, not pages of logs.
3. **Few, small screenshots.** Take a few small screenshots at key moments. Look closer only when
   something looks off.
4. **Tests grow from bugs.** When a bug is found, add a test for it so it can't come back.
5. **Fix in batches.** Run all tests once, fix everything found, then rerun once.
6. **Short replies.** Report results to me in a few lines.

## 5. Save what we learn
(owner) Put my advice into the brain. See `CLAUDE.md` for how.

## 6. Room for error
(owner, 2026-12-03) The player shouldn't need to make perfect inputs. There should be some room for error in game features.
1. Design every feature for a sloppy player, not a perfect one: too fast, too slow, a late input, a bit off line.
2. A small mistake should cost a little (some speed, a rough landing), not the whole run.
   Overshooting or undershooting a jump must still let you finish the line.
3. Test with deliberately bad inputs (slow, fast, late, off line), not only the ideal ride, and report how much slack each feature has.
