# Fishing game (Bellwater Cove)

Links: [[taste]] · [[rules]]

Repo: rclogos44-svg/gpt-fishing-game. A harbor fishing game (Godot, web build).

## Looks
- 2026-12-08 (owner) Make the sea fade to the horizon.
  - 2026-12-08 (owner) By fade I meant the water just loses texture, because I don't want the hill to just be floating.
- 2026-12-08 (owner) Right now the water appears to be rising. Make the hill go down; it should fade. Do something that looks realistic but good and leaves nothing floating.

- 2026-12-09 (owner) Make the render distance a little longer.
- 2026-12-09 (owner) There are bushes in the walkway where they shouldn't be; remove them.

- 2026-12-10 (owner) Give the town more depth: a circle of the same buildings with a fountain in the middle.
- 2026-12-10 (owner) Make the fish more scattered instead of in packs, deeper underwater with varying depth.
- 2026-12-10 (owner) The paving texture in the town square is bugged out (overlapping, flickering tiles).
- 2026-12-10 (owner) The FISH HOUSE sign text is floating off its board.
- 2026-12-10 (owner) The weird green thing by the rocks is all lagged out; remove it and replace it with normal background.
- 2026-12-10 (owner) Give the town square more liveliness: a few NPCs and some little booths and stalls that don't sell anything.
- 2026-12-10 (owner) The bigger cooler's hotbar picture has a weird texture; make it look the same as the one I hold in my hand.
- 2026-12-12 (owner) Expand the seaside town and just make it more like Italian and have more detail (replaces the British seaside look of 2026-12-10). (Replaced later 2026-12-12: remove the town.)
- 2026-12-12 (owner) On one side of the stone road next to the boat, the road is kinda just floating and you can see the inside of it.
- 2026-12-12 (owner) The door of the bait shop is still glitching, like a texture glitch (after the animation fix of 2026-12-10).
- 2026-12-12 (owner) Update the walking animation.
- 2026-12-10 (owner) Make the scales less prominent, they kinda look weird on the fish; and they aren't everywhere on the fish. Give more scales and make them look less weird.

## Controls
- 2026-12-09 (owner) Instead of moving the camera around with right click, just let me move my mouse to look around.
- 2026-12-09 (owner) Make it so I can still pick up the fish even though moving the mouse moves the camera.
- 2026-12-09 (owner) Actually, put the controls back to where you have to right click to look around. (Replaces mouse look above.)

- 2026-12-10 (owner) Tell me where I can dock with just an [E] cue near my inventory; same for the cooler.
- 2026-12-10 (owner) Near both my cooler and my boat, E should only pick up the cooler, not board.
- 2026-12-10 (owner) The cooler shouldn't drop when I take out the rod ashore; drop it with another key, shown with the [ ] style hint.
- 2026-12-10 (owner) The guy really struggles getting over curbs; make it so he walks over curbs easily and can walk on angled slopes too.
- 2026-12-10 (owner) The camera can't noclip into anything; right now it clips into buildings when I move it around.
- 2026-12-10 (owner) When the scales were everywhere, it was hard to scale the red gurnard and the velvet moonfish: the scales were hard to click on, you had to perfectly click or they wouldn't get scaled.
- 2026-12-12 (owner) Does it work on mobile? Can you make it work on mobile please.

## Gameplay
- 2026-12-09 (owner) Make the fishing rod a slot in your inventory so it isn't always out.
- 2026-12-09 (owner) When you leave the boat you grab the cooler and it goes into an inventory slot. When fishing off the boat,
  taking out the rod drops the cooler on the ground, so fish caught on the shore go in your cooler, not onto the boat.
- 2026-12-09 (owner) When you click on a fish, instead of it going into your inventory it goes into your cooler. When you place your cooler down you can open it and grab the fish out of it. You should just be able to drag the fish into the cooler without it being in your hand.
- 2026-12-09 (owner) There shouldn't be a box thingy when you are about to put the fish into the cooler; the cooler should just open.

- 2026-12-10 (owner) I should be able to dock my boat anywhere on the town dock.
- 2026-12-10 (owner) The bobber must not go through my boat: no fishing into your own boat.
- 2026-12-10 (owner) Bug: invisible walls stopped my boat on the way to town and kept me out of the town.
- 2026-12-10 (owner) You can enter the shop building: E plays a door animation and a super quick animation of your character walking in.
- 2026-12-10 (owner) In the shop you can see the baits in cases or on shelves; clicking one tells you its stats and price, and you can buy it.
- 2026-12-10 (owner) Add an NPC at the fish house that buys the fillets.
- 2026-12-10 (owner) I can't cut the octopus: lay it out on the cutting board.
- 2026-12-10 (owner) Add better scale textures on the fish with scales when they are on the cutting board; don't give them any scales when you catch them.
- 2026-12-10 (owner) Make the scaling like the game Scale the Depths (research it), but don't do its parasites thing, just the scaling part.
- 2026-12-10 (owner) Bug: when I bought a boat (the most expensive one) it got stuck with my other boat and I couldn't move it.
- 2026-12-10 (owner) The door animation (tackle shop) is very bugged.
- 2026-12-11 (owner) Add rods and rod progression. Also add giant squids and stuff that can only be caught by super hard rods (only-with-hard-rods replaced later the same day, see the next line) (like OG Fisch with the colossal squid), and a giant tuna or something that has a super small meter and is super hard to catch.
- 2026-12-11 (owner) Make it so you can catch the squid and the tuna with any rod; it is just very difficult.

- 2026-12-12 (owner) Add jumping and a better walking animation, and take out the water and food bars.
- 2026-12-12 (owner) ~~New rods should be on the new islands, unlocked by quests that include catching mutated fish (gold, silver, big, small, giant; kinda rare but common enough that rods aren't super hard to get; rods buff mutation odds).~~ Dropped the same day, see the next line.
- 2026-12-12 (owner) I feel like this game is turning too much into Fisch; I think we should take a different turn.
- 2026-12-12 (owner) It should be a relaxing fishing game with a calm story, not tons of grinding.
- 2026-12-12 (owner) Can you remove the town and just start with an island surrounded by water. (Plan sent, waiting on the owner.)
- 2026-12-12 (owner) I kinda wanna restart most of the mechanics: a calm indie type fishing game with unique fishing mechanics. Keep the scaling and cutting.

## On-screen UI
- 2026-12-08 (owner) Take away all the words in the corner but keep the bars for hunger and thirst. (Bars replaced 2026-12-12: take them out.)
- 2026-12-08 (owner) Instead of F Eat and G Drink in the corner, when you equip the water just put a simple, non-cluttered tip that tells you what key to press. All the other keys should be self-explanatory.

## Ideas
- 2026-12-10 (owner) Add a place where you can scale and cut fish: a town on the mainland, not by the merchant and my house, with a large dock to put boats and stuff.
  - In the town you can buy better coolers, better boats and better baits with your money, as well as scale fish and cut fish.
  - The fish gets scaled with a knife: you drag your mouse while left clicking to descale it. It should be very satisfying.
  - After scaling, you fillet it with a knife and cut it into large portions, shown with a dotted white line that shows where to cut.
  - Scaled and filleted fish should sell for more money.
  - ~~The town should be like a British seaside town that isn't modern (kind of medieval, but not medieval), with a few shops and a large dock.~~ Replaced 2026-12-12: make it more Italian (see Looks).
- 2026-12-10 (owner) Add way more fish, each with a unique, different model. Add sharks, sea snakes and cool stuff.
- 2026-12-10 (owner) Bigger/rarer fish should have a smaller bar, making them harder to catch.
- 2026-12-10 (owner) Only about three baits. They're unlimited once you buy them (a one-time purchase) and they boost luck. You should be able to unequip them if you want to target less rare fish.
- 2026-12-10 (owner) Only a few boats in the boat shop, and they should have the same vibe the game has in their look. So should everything in the new update.
- 2026-12-08 (owner) We need more things to do in the game, like scaling the fish and cutting the fish or something.
- 2026-12-10 (owner) Eventually I want to publish this game, but we need to add more actual gameplay. Help me make a storyline; don't add anything to the game yet.
- 2026-12-10 (owner) My idea: rich people stealing rare endangered fish from the ocean and putting them in aquariums.

- 2026-12-12 (owner) Add more details, and maybe a few more islands around with purposes, not just empty islands, and give them good detail. Keep it like a relaxing fishing game.

## Decisions
- 2026-12-10 (owner) For the town and filleting update, use no Meshy models: build everything in the game's own style, in code.
- 2026-12-10 (owner) (Replaced 2026-12-12: no story, just gameplay.) Story: go with "Restore Brindlemouth" (rebuild the fading town), but make it a little quest based, and fit in my rich-people-stealing-rare-fish idea.
  - Claude's draft of the story, quests and progression, not yet reviewed by the owner: https://claude.ai/artifact/3bvzYZgnKqhrZQo8yVpVWW
    (a collector, working name Lord Ashcombe, pays poachers for rare fish; 4 acts, 23 quests; common and rare fish sell; Ashcombe's super rare fish are catchable only after the ending, and only to release).
- 2026-12-10 (owner) You should be able to sell every fish; it would be weird to have super rare fish you see once and never again.
- 2026-12-10 (owner) But wouldn't it be hypocritical, because the person we are trying to stop also has an aquarium? I kinda like the personal aquarium thing, it sounds cool; fit it into the story without being hypocritical.
- 2026-12-10 (owner) You should also be able to sell rare fish for a lot of money.
  - ~~Agreed with Claude after this: rare fish sell for a lot; only a few endangered fish in the plot are protected; your aquarium is public and its endangered fish go home once well (Ashcombe's is private and stolen); released fish can be caught again; after the story, endangered fish sell in small numbers.~~ Replaced 2026-12-11, see the next line.
- 2026-12-11 (owner) All the fish should be able to be caught and sold, but the bad guy has super rare fish that you can't catch until after you beat the game, and after you beat the game you have to release the super rare ones.
- 2026-12-11 (owner) The lure, boat and cooler progression is super fast. Make it slower but with more content; we could use the lighthouse and the other empty island for places to do stuff.
- 2026-12-12 (owner) Remove the town and just start with an island surrounded by water.
  - Claude reworked the story draft (link above) to match the calm direction and island-only setting: gentle chapters of small favours, gear opened by chapter, shops on the home wharf, no food or water bars. Island layout not yet confirmed by the owner.
- 2026-12-12 (owner) I kinda want to restart most of the mechanics. I want a calm indie type fishing game with unique fishing mechanics. I also want to keep the scaling and cutting.
- 2026-12-12 (owner) I like the fish journal and the hand-tied lures mechanic. You should be able to mix lures to create new lures that let you catch better fish, which fills up your journal.
- 2026-12-12 (owner) The starting island should be pretty big with lots of detail.
- 2026-12-12 (owner) You should build up your shack as you progress: decorate it and expand it, with a personal aquarium in your basement where you can put prized fish.
- 2026-12-12 (owner) You should be able to cook and give people food, and if you give NPCs food they could give you a quest for lure materials.
- 2026-12-12 (owner) No story this time, just gameplay. There should be sub islands that have new fish and new lure materials, and a level system that correlates to what level you are at. (Asked whether third or first person is better; not decided.)
- 2026-12-12 (owner) If third person, the camera should be closer to the fisher.
- 2026-12-12 (owner) The shops were a cool part of the game: add shops like pet shops, clothing shops and lure shops (basic lures there; the better lures through quests). You should be able to enter the shops, with the same feel inside as the original ones; same with the shack.
- 2026-12-12 (owner) No matter what level you are, you should be able to access each island, just not the quests for lures.
- 2026-12-12 (owner) A boat shop with the boats on display; once you buy one, an animation plays of a truck towing your boat into the water, then you can drive it.
- 2026-12-12 (owner) The cooler system is cool, but I want bigger fish, and I'm not sure where the fish should go after you catch them.
- 2026-12-12 (owner) I don't like the release and the tying fish on the boat. You catch the fish, it despawns and gets put into your cooler automatically. You just carry your cooler around in an inventory slot; you can't look in it or open it.
- 2026-12-12 (owner) Inventory: your cooler, a rod, a map and a backpack button. In the backpack you can see your fish and your lures, switch lures, and open the fish journal.
- 2026-12-12 (owner) No mounting fish, just the aquarium. The aquarium should be huge, to fit your sharks.
- 2026-12-12 (owner) The fish should be relatively bigger than last game; the starter fish should still be small.
- 2026-12-12 (owner) The reeling mini game should stay the same.
- 2026-12-12 (owner) Lures are three factors: the first slot is the lure, which determines meter size (bigger fish decrease the meter size); the second slot is the colour, which increases luck; the third slot is special, for multipliers, like a clover for 2x luck, or a gold coin for luck and a bigger meter. The meter size should be a named stat (name not decided). (Named 2026-12-12, see below.)
- 2026-12-12 (owner) The meter-size stat should be called grip. You shouldn't get any special charms for a while; they shouldn't be given out at low level because they would be too OP.
  - Claude turned the story doc (link above) into a plan for this new game. Not yet reviewed by the owner.
- 2026-12-12 (owner) I think it should be called Grip (the meter size stat).
- 2026-12-12 (owner) You shouldn't get any special charms for a while; they shouldn't be given out at low level because they would be too OP.
- 2026-12-12 (owner) Start making the game: just make the starter island and all the components first.

## Playtest log
- 2026-12-08 (Claude) Far water now loses its texture with distance (glints first, then swell) and brightens toward the horizon; a plain outer sea runs to the horizon so far headlands stand in water; land and sea share one distance haze from 45 m out, so a far hill pales with the water around it. The hill floating on a beige haze band (see examples) is gone. Checked with `tools/playtest/run.sh` in the game repo: day, dusk, night, low and high camera, near an island, journal preview and cabin all render with no errors. Not yet seen by the owner.
- 2026-12-09 (Claude) The mouse now turns the camera without a button: the pointer locks on Play, frees for the journal, Esc frees it and a click takes it back ("Click to look around" shows meanwhile). A click casts where the camera faces; press and move with a fish in hand still drags it to the cooler; right click still eats or drinks. Haze starts at 75 m instead of 45 m and thins more slowly; far water keeps its swell to about 135 m. `tools/playtest/run.sh` now also scripts the controls (24 checks) and passed; the web build was checked in Chromium (lock, journal, Esc, click back, turning, an outside release). Not yet seen by the owner.
- 2026-12-09 (Claude) Rod and cooler are hotbar items. The rod shows only in hand; with it away, the first Space or click takes it out and the next casts. Stepping ashore you carry the cooler; taking the rod out sets it down beside you on level ground; shore catches come to hand and drag into it; E picks it up; boarding puts it back on the skiff (even if left elsewhere). Eleven rim bushes and shrubs on the wharf and Lantern Point ramps and the wharf's stone paths were removed from the island model; the playtest now fails if any return. Playtest: 13 views, 38 control checks, walkway check, all passed; web build checked in Chromium. Published to main and the site. Not yet seen by the owner.
- 2026-12-09 (Claude) While the mouse looks around, a click near the skiff picks up a loose deck fish (longest-waiting first) before any cast; holding a fish, press and move still drags it to the cooler. Playtest 40/40 checks passed; published. Not yet seen by the owner.
- 2026-12-09 (Claude) Back to holding right click to look around (a short right click still eats or drinks, now only with bread or water in hand). A click on a loose fish puts it straight in the cooler; a loose fish can also be dragged in without going to your hand. No box any more: the lid opens when the fish is over the cooler, and a fish let go elsewhere slides back. Ashore, catches drop on the ground beside you where the camera sees them. Click the cooler to open it: the camera leans over it, the fish lie on ice inside, one of each kind, and a click takes one out to your hand. Playtest: 13 views, 45 control checks, walkway check, all passed; web build checked in Chromium (right-drag turns, no pointer lock, no context menu, cooler opens and shuts, no errors). Published to main and the site. Not yet seen by the owner.
- 2026-12-10 (Claude) Brindlemouth, a pastel seaside town with slate roofs, is on the mainland north-east (not by the wharf), with a stone quay and a large T-shaped timber jetty. Shops: Tackle & Bait (Ragworm 40, Squid strip 150, Glow spinner 400: bought once, unlimited, raise rare odds; B with the rod changes or removes the bait; Tin-lined cooler 24 fish, Ice chest 40), the Boatyard (Puffin 30% faster 320, Kittiwake 65% faster 850; spare boats lie at the jetty) and the Fish house bench: pick a fish from the cooler, drag the knife to scrape the scales (flecks, rasp sound, done at 85%), then cut along dotted white lines into 2 or 3 portions; scaled sells x1.35, filleted x1.9. Twelve new fish, each its own model: thornback ray, conger, spotted catshark, red gurnard, john dory, cod, monkfish, banded sea snake, octopus, blue shark, hammerhead, ocean sunfish. The reel bar narrows with the fight (sprat 56 deg, hammerhead 22 deg). Cooler now holds 12 to start. Guesses: prices, town name, shop layout. Playtest: 15 views, 71 control checks, walkway check, all passed; web build checked in Chromium locally. Published. Not yet seen by the owner.
- 2026-12-10 (Claude) Fixed the owner's town playtest: the sailable sea now reaches the town (it stopped at x 64, the invisible wall); boats tie up anywhere along the town jetty; a small E keycap beside the hotbar shows when E does something (dock, board, cooler, shops, doors); Q keycap over the cooler slot sets it down ashore (the rod no longer drops it); E picks up a nearby cooler before boarding; barrels moved out of the way; a lane under an arch leads to a round square of ten houses with a two-tier fountain, lamps, benches and flower tubs (the hills behind were lowered and their pines cleared); fish swim alone in loose loops 1 to 3.6 m deep; the float can't land in your boat or a moored one. Playtest: 15 views, 79 checks (sailing route to every side of the jetty, docking anywhere, walking into the square), all passed; published. Not yet seen by the owner.
- 2026-12-10 (Claude) Round 3 from the owner's playtest: the walker eases up and down kerbs and steps and slides along whatever blocks him (the quay kerb is now a real step; the granite steps by the jetty are a walkable slope); the camera sphere-casts against the land, buildings and shop door and pulls in front of them; the square's setts are curved rings that meet edge to edge (the old square ones overlapped); the green slabs beside the town are gone; the Fish House lettering sits on its board. The square has five booths (flowers, seaside rock, a puppet booth, fruit, whelks), four stallkeepers, three strollers round the fountain, a waving child and an old fisherman. A fish buyer in a striped apron stands at the fish house (E: sell fish and fillets). Tackle & Bait: E swings the door in and you walk through a lit doorway into a timber shop room; baits sit in a brass glass case and two coolers on a plinth; pointing lifts one, clicking shows a card (luck, price, Buy / Put on / Take off). Cooler hotbar pictures are now rendered in Godot from the real models. Playtest: 15 views, 89 checks (kerb, slope, camera against a wall, door, cards, buyer), all passed; published. Not yet seen by the owner.
- 2026-12-10 (Claude) The octopus now lies flat on the board (belly down, head to the head end, arms gathered behind it) and its dotted lines cut like any fish; it used to float above the board with its arms in the air. Scales at the bench are overlapping rows of rounded scales (about 26 along any fish, a dark free edge, a little colour play), only on the body: fins and tail stay bare. Caught fish elsewhere show no scales. Playtest: 92 checks including laying and cutting an octopus, all passed; published. Not yet seen by the owner.
- 2026-12-10 (Claude) Scaling reworked after Scale the Depths (scaling only, no parasites): scaly fish at the bench wear real scales, a small curved scale per spot in overlapping rows in the fish's own colours, head and fins bare. Dragging the knife flicks each scale off: it tumbles the way the blade went, lands on the board or the cobbles and fades, with a tick per scale; one firm stroke clears a band. A counter shows scales left; once most are off or after a pause, the stragglers pulse gold; the last couple flick off on their own (room for error), then on to the cuts. Also: a bought or switched boat now waits off the end of the jetty head, bow to sea, and a boat wedged against the jetty or a moored boat can always sail free. Research notes in study/scale-the-depths-scaling.md. Playtest 98 checks, all passed; published. Not yet seen by the owner.
- 2026-12-10 (Claude) Round 6: the tackle shop door is smooth (he walks to the front, turns the short way, the door swings, he steps in; the camera no longer snaps into the doorway). Scales are now painted into the fish's skin: smaller (about 40 along a fish), softer edges, covering the whole body and fins, and each one still flicks off as its own chip. The knife judges scales by where they show on screen, along the whole drag with a generous reach, so raised parts like the gurnard's and moonfin's are as easy as flat ones. Playtest 97 checks, all passed; published as bellwater-3e234eb. Not yet seen by the owner.
- 2026-12-11 (Claude) Rods and giants: four rods, bought in order at Tackle & Bait (Grandad's free, Greenheart 200, Split-cane 900, Brass deep-sea 2,500), lying on pegs on the back wall; each widens the reel bar (x1.15, x1.3, x1.5) and shows in your hands and hotbar. Two giants live only past 31 m: the giant bluefin tuna (mostly by day, needs the Split-cane rod, 420 coins) and the giant squid (night only, needs the brass rod, 650 coins). Their bar is a sliver (about a third of a sprat's even on the brass rod), they gain slowly, and every 5 or 6 seconds they make a short run faster than the reel ("It's running!"). On a lighter rod the line snaps after a moment, with a banner naming the rod it takes. Tuned in a reel simulation: fights take about 15 to 55 s. Other prices and bite times unchanged. Journal now 22 fish. Research in study/giant-catches-and-rods.md. Playtest 106 checks, all passed; published as bellwater-c982e25. Not yet seen by the owner.
- 2026-12-11 (Claude) Giants now bite any rod: no snapped line. A lighter rod leaves a thinner bar, so on Grandad's rod a giant squid is very hard (in the reel simulation, a quick player lands one in about 85 s, a slower one rarely). Playtest 106 checks, all passed; published as bellwater-962e32c. Not yet seen by the owner.
- 2026-12-12 (Claude) Mobile: touch controls appear once the screen is touched (a mouse and keyboard see none). A thumbstick bottom left walks and sails; a drag on the world turns the camera; a tap casts, picks up or opens; a held finger reels; fish drag into the cooler and the knife scales and cuts by finger. Buttons bottom right say what they do (Board, Dock, Go in, Leave, Close, Finish, Set down, Bait, Eat, Drink) and a Map button sits by the journal; upright phones are asked to turn sideways. Checked on an emulated iPhone 13 in Chromium and with 9 new touch checks in the playtest (125 checks, all passed); published as bellwater-3e8f024. Not tried on a real phone yet.
- 2026-12-12 (Claude) Brindlemouth is now an Italian (Ligurian) harbour town: ochre, apricot and rose houses 3 to 4 floors tall with painted window surrounds, green louvred shutters, iron balconies with geraniums, washing lines, bougainvillea, low terracotta roofs; three terraces of houses climb behind the square to a church with a campanile, with olives, cypresses and stone pines; more houses step up the shoulders at each end; a cafe, lemon trees and a red and white harbour light on the jetty head; about half the windows glow after dark. The floating "stone road" was the granite steps by the moored boats (thin slabs with nothing under them): now solid to the sea bed with a cheek wall, and both quay ends have return walls. Shop door glitch: the doorway linings lay in the walls' own planes and the open door lay through the lobby wall; both fixed and checked close up, shut, swinging and open. Walk cycle: hip swing and knee bend, the body dips onto each step, shoulders turn, the cycle follows the ground covered (townsfolk too). New isles with a purpose each: Gull Rock (gulls, a reef: reef fish bite more), Chapel Isle (chapel and bell; E at its spring fills your bottles from the boat), Grandad's camp on Pine Key (E at the fire grills your cheapest fish), Lantern Point's beam turns at night and draws night fish. Guesses: walk angles and cadence, isle names, bonuses. Research in study/ligurian-town-and-walk-cycle.md. Playtest 139 checks, all passed (merged with the touch controls); published as bellwater-4ae0550, web build checked locally. Not yet seen by the owner.
- 2026-12-12 (Claude) Jumping, walk and bars: Space ashore jumps (a click on the water casts ashore now); the legs tuck in the air and the body crouches on landing; you can land on anything a step higher. Walking is slower (2.2 m/s, was 3.3) with a proper stride; Shift (or the thumbstick pushed to its edge) runs at 3.9 m/s with a lean, bent arms and a lift between steps. With empty hands the arms hang and swing against the legs (they used to stay stuck out front); the body leans forward, not back. Hunger, thirst, bread and water are gone; the chapel spring is scenery and Grandad's fire passes the time to nightfall or morning. Rod quests and mutations were planned and dropped (owner's call). Research: lower-limb walking pattern (Wikipedia), Animation Mentor jump tutorial. Guesses: speeds, arm swing, jump height (about 0.6 m). Playtest passed; published as bellwater-b148a7c, web build checked locally. Not yet seen by the owner.
