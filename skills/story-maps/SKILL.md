---
name: story-maps
description: Optional part of Tronco 'e Family. Add a map to the surname stories that moves from town to town with each chapter, for any country, drawn on this computer with no map service. Use when someone wants a map of where their ancestors lived or migrated. "Un mapa de mi familia", "por dónde pasó mi familia", "migration map", "add maps".
---

# The map behind the stories

It needs stories first (`surname-stories`). The outlines come with this skill and cover the whole world, so nothing is sent to a map service and nobody learns which towns are looked at.

1. Give each chapter its place in `at`, and `go` when someone moved.
2. Describe each place in `family.json`:
   ```json
   "places": {
     "camogli": {"n": "Camogli", "s": "Liguria, Italy", "at": [9.155, 44.348]},
     "buenos-aires": {"n": "Buenos Aires", "s": "Argentina", "at": [-58.382, -34.604]}
   }
   ```
   `n` is the name, `s` the line under it, and `at` is **longitude first, then latitude**. West and south are negative. Take the position from GeoNames, OpenStreetMap or an encyclopedia, not from memory, unless it is a capital or another city known all over the world. Many towns share a name: check region and country.
   For a town that changed its name, use the name of the time in `n` and today's in `s` ("today Villa Nueva, Chile").
3. If you like, name seas and rivers near the family. The name begins at the point and runs to the right, so put `at` where the name should start. `far` puts it only on the wide view, for journeys across a continent or an ocean; without it, only on the close one:
   ```json
   "mapLabels": [{"n": "Atlantic Ocean", "at": [-28, 8], "far": true}, {"n": "Paraná river", "at": [-60.1, -31.9]}]
   ```
   When the page has two languages, names of seas and rivers and of countries go in both: `"n": {"en": "Atlantic Ocean", "es": "Océano Atlántico"}`, `"s": {"en": "Liguria, Italy", "es": "Liguria, Italia"}`. Towns are written once.
   Two more, only if they help. `mapRivers` draws a river brighter, for a story that goes along it: give a point on it, or one for each stretch, because a long river comes in several (`"mapRivers": [[-60.6, -31.8]]`). And `"wide": true` in a place shows its chapter from farther away, for a place far from the rest of the story, so that its country is recognized.
4. Draw it, then build the page with `tree-page`:
   ```
   python3 ${CLAUDE_SKILL_DIR}/scripts/make_map.py family-tree
   ```
   (The script is `scripts/make_map.py` in this skill's folder.) It writes `family-tree/map.json` and says which countries it found. A warning about the sea nearly always means that longitude and latitude are swapped, or a minus sign is missing.
5. Open each story and go through its chapters. Is the point in the right place? Do two names lie on each other?

Run it again whenever a place, a name of the sea or a point of `mapRivers` is added or moved, and then build. The builder says so if you forget.

The dotted line joins two places. It isn't the road they took, and the page says so. Borders are today's. If the family lived under other borders, say it in the text. Don't put a living person's address on the map: the town is the smallest unit.
