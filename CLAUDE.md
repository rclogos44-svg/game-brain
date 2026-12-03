# Game brain: instructions for Claude

This repo is the owner's second brain for their games. Read it before game work, follow it, and keep it up to date.

## Before any game work
1. Read `taste.md` (what the owner likes and hates, across all games).
2. Read `rules.md` (how to work: research, harsh critic, double-check and playtest).
3. Read the page for the game in `games/`, plus any matching `study/` notes and `checklists/`.
4. Tell the owner in one line what you read. If you could not reach this repo, say so.

## While working
- When two notes disagree, the newer date wins.
- Lines marked `(owner)` are the owner's own words or decisions. Lines marked `(suggestion)` are Claude's ideas: useful, but the owner never agreed to them.
- Never record your own guesses as the owner's opinions.

## After working: save to the brain
When the owner gives advice, feedback, a like or a dislike about their games:
1. Save it in their own words with the date, as `- YYYY-MM-DD (owner) ...`.
   General taste goes in `taste.md`; game-specific advice goes on that game's page.
2. If it replaces an older opinion, edit the old line to say it was replaced, and link the date.
3. Save approved or rejected screenshots in `examples/` with one line on why.
4. Save new research in `study/` (copy `study/TEMPLATE.md`).
5. Run `python3 tools/build_galaxy.py` so the idea shows as a new star.
6. Commit and push, then tell the owner what you saved.

## Keep it
- Game material only. Nothing private or unrelated.
- Specific beats vague. "Rider's knees bend on landing" beats "make it better".
