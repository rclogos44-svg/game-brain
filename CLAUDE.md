# Game brain: instructions for Claude

This repo is the owner's second brain for their games. Read it before game work, follow it, and keep it up to date.

## Before any game work
1. Read `taste.md` (what the owner likes and hates, across all games).
2. Read `rules.md` (how to work: research, harsh critic, double-check and playtest).
3. Read the page for the game in `games/`, plus any matching `study/` notes and `checklists/`.
4. Tell the owner in one line what you read. If you could not reach this repo, say so.

## While working
- When two notes disagree, the newer date wins.
- Only save what the owner actually said. Never add your own ideas or guesses to the brain unless the owner asks.

## Save to the brain automatically
Whenever the owner says something meaningful about the quality of their games, save it without being asked.
That includes:
- how things should look, move or feel ("too blobby", "more detail", "like Descenders")
- what they like or hate, and why
- how Claude should work (be a harsh critic, double-check, playtest, research)
- feedback on something Claude made, good or bad
- decisions about a game

Skip small talk, one-off instructions for a single task, and anything not about the games.

How to save:
1. Write it in the owner's own words with the date, as `- YYYY-MM-DD (owner) ...`.
   - On that game's page in `games/`: the specific detail ("the berms are shaped wrong").
   - In `taste.md`: the general lesson behind it, worded so it helps every game
     ("shape things like their real-life versions"). Skip this if `taste.md` already says it.
   The owner asked for this: lessons from one game must help all games, so a note like
   "bike animations like Descenders" becomes "base animations on the best real examples".
2. If it replaces an older opinion, edit the old line to say it was replaced, and link the date.
3. Save approved or rejected screenshots in `examples/` with one line on why.
4. Save new research in `study/` (copy `study/TEMPLATE.md`).
5. Run `python3 tools/build_galaxy.py` so it shows as a new star.
6. Commit and push, then tell the owner in one line what you saved. If they say it's wrong, fix or remove it.

## Keep it
- Game material only. Nothing private or unrelated.
- Specific beats vague. "Rider's knees bend on landing" beats "make it better".
