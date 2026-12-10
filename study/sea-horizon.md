# Study: how a distant sea and coastline look (fading to the horizon)

Date: 2026-12-08
For: [[fishing-game]]

## Sources actually used
- Articles or pages read: none opened in full. Web search summaries only, of:
  - [Aerial perspective (Wikipedia)](https://en.wikipedia.org/wiki/Aerial_perspective)
  - [Making space: aerial perspective (The Eclectic Light Company)](https://eclecticlight.co/2015/04/23/making-space-4-aerial-perspective/)
  - [Adding depth to mountains in landscape painting (Will Kemp Art School)](https://willkempartschool.com/how-to-add-depth-to-your-mountains-in-acrylic-landscape-painting/)
  - [Fading an ocean surface in the distance (Unreal Engine answers)](https://answers.unrealengine.com/t/how-can-i-fade-an-ocean-surface-in-the-distance/296463)
  - [Water shader with distance fade (Unity forum)](https://forum.unity.com/threads/water-shader-with-distance-fade.504447/)
  - [Water appearance (Crest ocean docs)](https://crest.readthedocs.io/en/stable/user/water-appearance.html)
  - [Stylized water shader notes (Alexander Ameye)](https://alexanderameye.github.io/notes/stylized-water-shader)
  - [Ocean Toolkit README (Gustav Olsson)](https://gustavolsson.github.io/projects/ocean-toolkit/README.pdf)
- Pictures actually looked at: none. Only the game's own renders.
- Found but NOT viewed: stock photos of a hazy line of islands on a clear-sky sea horizon.

## What makes it look or feel good
- Distant things are paler and less detailed than near ones (aerial perspective); near the horizon,
  land comes close in value to the sky. Land and water fade together, so neither floats.
- Fine wave detail fades out with distance (start distance plus falloff); far sea that keeps it shimmers.
- At a low angle water reflects more sky, so the far sea lightens toward the horizon (Fresnel).
  One painting source's reader says open sea can look darker at the horizon: it depends on the sky.
- Use the sky's own horizon colour for the water's and land's distance fade, so there is no seam.
- Guesses (not from a source): haze starting about 45 m out and halving clarity every few hundred metres
  suits this small harbor.

## Our version
- What we take as a principle: one shared distance haze for land and sea, the sky's horizon colour,
  wave detail fading first, far water brightening at a low angle, open water under every far hill.
- How ours is different: tuned to this harbor's scale and painted look, checked with the playtest views.
- Never copy: code, assets, characters, names, logos, level layouts.
