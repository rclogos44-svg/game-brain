# Game brain

My second brain for my games. Claude reads it before working on them, follows my taste and rules, and saves my advice back here.

## What's inside
| File or folder | What it holds |
|---|---|
| `galaxy.html` | My ideas as stars orbiting a black hole. Download it and open it in a browser. |
| `taste.md` | General lessons that apply to all my games |
| `rules.md` | How Claude works: research, harsh critic, double-check and playtest |
| `games/` | One page per game: biking game, skiing game, fishing game, Feather Hunter, fighting game, game engine |
| `checklists/` | What a design must have before Claude shows it to me |
| `study/` | Research notes on real life and other games |
| `references/` | Pictures of the level of detail I want |
| `examples/` | Designs I approved or rejected, and why |
| `CLAUDE.md` | Instructions Claude follows in this repo |
| `docs/` | The plan this brain was built from |

## Use it with a game (Claude Code on the web)
1. Start a session with **both** the game's repo and `game-brain`.
2. Add this to the game repo's `CLAUDE.md` (once):

```
## My game brain
Before designing or changing anything in this game, read the game-brain repo
(rclogos44-svg/game-brain): CLAUDE.md, taste.md, rules.md and this game's page in games/.
Follow its rules. Save anything meaningful I say about quality there, as its CLAUDE.md says,
rebuild galaxy.html, and push.
```

3. Check it worked: ask "what did you read from my brain?"

## Add an idea
Claude saves anything meaningful you say about quality on its own, in your words with the date, then tells you what it saved. You can also say "add this to my brain: ..." or "remove that".

Lines look like `- 2026-12-02 (owner) ...` for your words. Only the general lessons in `taste.md` become stars; game-specific notes stay on each game's page.

## Rebuild the galaxy by hand
```
python3 tools/build_galaxy.py
```
