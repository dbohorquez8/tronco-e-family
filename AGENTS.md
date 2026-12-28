# Working in this repository

For whoever changes the plugin, person or assistant. Someone who only wants to make their own tree doesn't need this file: `skills/start-family-tree/SKILL.md` is their beginning.

## Never put a real family here

- The only family in this repository is the invented one in `skills/tree-page/assets/example/`. No real names, documents, photos or places of a family that exists, not in the code, a comment, a test, an issue or a commit message.
- Someone's own tree goes in a folder outside this one. If it has to be inside, call it `family-tree/`, which `.gitignore` leaves out. Run `git status` before a commit and read what is going in.
- A photo needs a license that allows sharing it, and a line in `CREDITS.md`. No drawings in place of people. A face made with AI is said to be one, in `CREDITS.md`, in the README and on its card (`photo.by`).

## What is where

| | |
|---|---|
| `.claude-plugin/` | `plugin.json`, and `marketplace.json` so that the repository can be added by its address |
| `skills/*/SKILL.md` | What Claude reads. `start-family-tree` leads to the others |
| `skills/tree-page/assets/template.html` | The whole page: style, words in each language (`LANGS`) and code, with no library |
| `skills/tree-page/scripts/build.py` | Checks `family.json` and writes the page |
| `skills/story-maps/scripts/make_map.py` | Draws `map.json` from the outlines in `assets/` |
| `README.md`, `README.es.md` | The same page in two languages. Change both |
| `docs/` | Their pictures: real captures of the example, never of a real family. Take them again when the page changes |

## Rules of the code

- **Nothing about one family in the template or the scripts.** Title, texts, photos, icon and additions come from the family's folder. If a site needs something new, give it a place in `references/your-own-site.md`.
- **One file, no outside service.** The page never asks another address for anything. No library, no web font, no analytics.
- **Python 3.8, nothing to install, no internet.** Pillow is used if it is there, and never needed.
- **Every word on the page in each language**, in `LANGS`. Spanish and English say the same.
- **The skills work outside Claude Code too.** Say what to do in plain words, not with the name of one app's tool. Name a script by its path in the skill's folder as well.
- **A fill always brings its own letters** (`tint()`), and text stays at 4.5 to 1 or better. No cards with a colored border.
- Write for someone who has never seen genealogy or code.

## Before a commit

```
python3 skills/tree-page/scripts/build.py skills/tree-page/assets/example -o /tmp/example.html
claude plugin validate .
```

Open the page and try both languages, the tree, the fan, a card, a story and the curious facts, at the size of a computer and of a phone. Then try a small family: one person with two parents.

When something changes for the people who use it, raise `version` in `.claude-plugin/plugin.json`. Without that, those who already have it don't get the change.
