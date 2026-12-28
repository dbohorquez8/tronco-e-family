---
name: surname-stories
description: Optional part of Tronco 'e Family. Write the story of a surname as short chapters on the page, from the oldest known ancestor to today, and research where the surname comes from. Use when someone asks for the story or origin of a surname, or to add stories to their tree. "La historia de mi apellido", "de dónde viene mi apellido", "surname origin", "add stories".
---

# Stories of the surnames

A story follows one surname through the tree in 2 to 8 short chapters. Each has a date, a title, two or three sentences, the people in it, and where it comes from. It goes in the "Stories" view.

First ask which surnames they want. The four grandparents' are the usual choice. Then ask whether they want only the family's own story, or also where the surname comes from. Offer a map as well (`story-maps`).

## The family's chapters

Only from what is already in the tree and in `notes.md`. A chapter needs a document or the family's word. If a line has only two facts, write two chapters. Say what isn't known in `gap`, since a reader trusts a story that admits its holes.

Good chapters: the oldest person known; a move to another town; a trade, a war, a school, a piece of land; the first one born where the family lives now. Leave out anything about living people beyond their name and town, and tell a living person's move only if they agree.

## Where the surname comes from

This is a different question, and most of what the web says about it is invented. Coats of arms sold online and "all people named X descend from Y" are not evidence.

1. Look for a dictionary of surnames by a scholar, a university or a language academy, and for the oldest document that carries the name.
2. For each claim note: document, scholar's opinion, or only repeated.
3. Tell at most four things: what the name means, the oldest record with its year and place, how it reached the country, and nothing more.
4. **Show the distance.** Between those chapters and the family goes `jump`: how many years lie between, and that no line joins them. Many families took the same surname without being related. Never let the reader think they descend from the first bearer.

If scholars disagree, say so in one sentence. If nothing solid turns up, leave the origin out. If the person wants a repeated claim in anyway, write it as what it is: "Some websites say the name comes from Dalmatia. No document was found that shows it."

If the surname changed along the way, tell the story under the name used today, start it from the oldest person who carried it, and give the change a chapter of its own. The earlier name goes in that person's `also`.

## In family.json

```json
"stories": [
  {"name": "Valmora", "from": "luca", "intro": "From a port in Liguria to a watchmaker's shop in Rosario.",
   "chapters": [
     {"when": "1856", "title": "Giovanni, shipwright", "text": "Born in Camogli, he spent his life repairing fishing boats.", "at": ["camogli"], "who": ["giovanni"], "src": ["giovanni-1856"]},
     {"when": "1910", "title": "Pietro crosses the sea", "text": "He reached Buenos Aires at 21 with his father's toolbox.", "at": ["buenos-aires"], "go": ["camogli", "buenos-aires"], "who": ["pietro"], "src": ["aurora-1910"]}
   ],
   "origin": {
     "chapters": [{"when": "1482", "title": "A valley called Valmora", "text": "...", "at": ["camogli"], "src": ["land-1482"], "gap": "We don't know whether the family comes from that valley."}],
     "jump": {"n": "343 years", "text": "No direct line joins that valley and the family."}
   }}
]
```

- `name`: the surname, exactly as the second line of `short` begins for the person in `from`.
- `from`: the id of the oldest person of that surname. The story shows for everyone who descends from them.
- `when`: a year or a few words. Empty shows "No date".
- `at`: where it happens, and `go`: from and to, when someone moved. When nobody knows where they came from, leave `go` out and say so in the text. Both use keys of `places` and both are optional. Without them the story shows with no map.
- `who`: ids. `src` or `by`: one is required.
- `origin` is optional. When it is there, `jump` is required.

When the page has two languages (`langs`), write each title, text, `intro`, `gap`, `jump` and date with words in both, as `{"es": "...", "en": "..."}`. The example above shows one language to keep it short. `name` and `from` are written once.

Then build with `tree-page` and read each story as a stranger would. Heading, map and text should each say something different. Short, simple sentences, no drama, nothing that a document or the family didn't say.
