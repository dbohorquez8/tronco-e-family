---
name: curious-facts
description: Optional part of Tronco 'e Family. Find and draw the surprising things that tie relatives together, such as a name that repeats, two people on opposite sides of a war, a shared trade or town, for the "Curious facts" view of the page. "Datos curiosos de mi familia", "qué tienen en común", "fun facts about my family".
---

# Curious facts

Look through the tree for what ties together people who aren't close family. Three to eight good ones are plenty.

**Good:** the same war, on two sides. A trade in two branches. A town that joins two lines that didn't know each other. A name in four generations. Two ships in the same year. An object that was handed down.

**Not worth it:** a town shared by brothers and sisters, a shared birthday month, anything that says only "they were family".

Each needs a document or the family's word, and "perhaps" when it isn't certain. Nothing about living people beyond what the page already shows. Leave out what would embarrass someone alive. Ask before using a family anecdote: some are only for the table.

## In family.json

```json
"facts": [
  {"title": "Two ships, one ocean", "text": "Pietro left Camogli and Nils left Kalmar, three years apart.", "who": ["pietro", "nils"], "look": "trip",
   "trips": [["pietro", "camogli", "buenos-aires"], ["nils", "kalmar", "obera"]], "src": ["aurora-1910"], "by": "the family"}
]
```

`title`, `text`, `who` (ids, two or more), `look`, and `src` or `by`. The look is the drawing:

| `look` | Draws | Also needs |
|---|---|---|
| `list` | The people, side by side | |
| `chain` | Steps from parent to child, for a name or trade passed down | `who` from the oldest to the youngest |
| `arc` | Two people and the real way between them in the tree | `who`: the first ends on the right, the second on the left |
| `cross` | Two groups with something in common, and the way between them | `sides`: `[["clara"], ["nils", "greta"]]`; `maybe`: ids that aren't certain |
| `kin` | Two people who may be related by another path | `who`: three, the third someone on the way between the other two in the tree; `maybeKin`: "related?" |
| `sides` | Two sides facing each other | `sides`: `[["Uruguay", ["fermin"]], ["Argentina", ["pietro"]]]`; `proof`, for the words under each name: `{"fermin": "Told by the family"}`. When everyone has one, the line of `by` isn't repeated |
| `quote` | The title in large letters | `who` from the youngest to the oldest: the last stands on the left |
| `trip` | Journeys on a small map | `trips`: person, from, to; `left`: places whose name goes on the left. Needs `story-maps` |

The view opens with the names that repeat most in the family. The page counts those by itself.

When the page has two languages, write `title`, `text`, `by`, `maybeKin`, the names of `sides` and the words of `proof` in both, as `{"es": "...", "en": "..."}`.

Then build with `tree-page` and look at each drawing at phone size. Title, drawing and text should each add something.
