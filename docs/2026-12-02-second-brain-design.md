# Design: a game second brain (first try)

Status: approved by the owner on 2026-12-02 ("can you just make the brain in this chat").

## Intent and why
The owner wants a second brain that Claude reads so it can make their games better, to their preference.
The long-term wish is that it holds everything they have said about their games.

## Goals
- Claude reads the owner's taste and the current game's page before working on a game.
- After working, Claude adds what the owner newly said, with the date.
- The newer opinion wins when two clash.
- The owner installs nothing.
- The owner can browse the brain as a galaxy of their ideas.

## Non-goals (first try)
- Importing past chats.
- Editing notes from inside the galaxy view.

## Anti-goals
- Recording Claude's guesses as the owner's opinions.
- Putting anything unrelated to the games into the brain.

## Constraints
- The brain gets its own new repo, as the owner asked. Private is Claude's recommendation.

## Approaches considered
- A. Full history plus taste guide. Most detail with usable preferences; needs a data export. Claude recommended it.
- B. Raw dump of chats. Simple; easy to miss things or follow outdated opinions.
- C. Start from saved notes and grow. No export; little past detail. **Chosen by the owner, to try it.**

## Design (Claude's proposal)
- Location: a new repo, suggested name `game-brain`.
- `README.md`: rules for reading and adding notes.
- `taste.md`: preferences that apply to all games.
- `games/`: one page each for the biking game, Feather Hunter, the fighting game and the engine,
  linked with `[[links]]` so the folder can be browsed like a notes vault.
- Seeded only from the saved notes about these projects.
- A short instruction in `CLAUDE.md` of `game-engine` and of the biking game's repo tells Claude to read
  and update the brain.

- Galaxy view (Claude's proposal): one `galaxy.html` file in the repo, opened in a web browser. All ideas are
  stars orbiting one black hole, not grouped by game; clicking a star shows its note.
  Claude rebuilds the file from the notes after changing them.

- Look (as the owner asked: like their Nova space chat mockup): pure black, white only, thin Inter type,
  wide-spaced NOVA heading, a realistic black hole
  with light bending around it and a spinning glowing disk.

- Quality rules in the brain (the owner wants less blobby, more realistic, more detailed designs; the
  steps are Claude's proposal): collect reference pictures; render each design from several angles and
  look at it; check it against a written checklist and the references; fix and render again before
  showing the owner; save the owner's verdict. If rendering is unavailable, Claude says so.
  This replaces the engine plan's non-goal about highly detailed or realistic art. Web builds must
  still run smoothly.

- Saving: owner's advice and feedback saved in their words with the date, general taste in `taste.md`,
  game-specific advice on the game's page; Claude's ideas labeled as suggestions; Claude says what it saved.
- First sections: reference pictures, approved and rejected examples, quality checklists. Others fill in later.
- Research (chosen by the owner): when asked for something like a game or real thing, read written sources
  (technique guides, developer interviews, breakdowns) and look for still pictures such as photo sequences,
  where tools can open images. Save a study note. State what was actually read or seen; never claim to have
  watched a video. Make an original version; copy no assets, characters, names or levels.
- The owner dislikes screen recording, and the Chrome extension is blocked for them. Do not depend on either.
- Connection: read the brain for game work, via an instruction in each game's `CLAUDE.md`. No API key.

- Harsh critic (asked for by the owner: be a harsh critic, and fix it if it doesn't look good).
  Claude's proposed steps: render and look; list what looks wrong; fix and look again, up to 3 rounds;
  then show the owner and state what still looks weak or could not be checked.

- Double-check and playtest (asked for by the owner: double check all work, make sure nothing is out of
  place, playtest everything). Claude's proposed steps: review changes; run the game and tests; drive the
  controls with scripted input and inspect screenshots; recheck existing features, not only new ones;
  fix and retest; report what passed, what failed and what could not be tested. Feel is the owner's call.

## Done when
In a new Claude Code session on the biking game, Claude reads the brain and follows it without being retold,
and a newly stated preference gets added and appears as a new star.

## Left to the builder
Note layout, wording of the instructions, how game sessions reach the `game-brain` repo.
