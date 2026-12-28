<img src="docs/en/cover.webp" width="100%" alt="Tronco 'e Family. One trunk of a family. A cut trunk with two leaves, beside a family tree on a computer and one person's card on a phone">

Tell Claude what you know about your family. It looks for the rest with you, and makes a page of it that is yours.

**[Install](#install)** · **[Your family's data](#your-familys-data)** · **[En español](README.es.md)**

<sub>In the Spanish of Colombia's Caribbean coast, "¡tronco 'e familia!" means one heck of a family. A tronco is also the trunk of a tree.</sub>

## Everyone in one tree

Tap someone to follow their line and read their life, with the source of each fact.

<img src="docs/en/tree.gif" width="100%" alt="The tree of an invented family, coming closer to a great-grandfather. His card opens with his years, his story and the record behind each event">

## A fan for each person

Put anyone in the middle. The empty places show who is still to be found.

<img src="docs/en/fan.webp" width="100%" alt="A fan chart with Clara in the middle and five generations of ancestors around her, in one color for each grandparent">

## The story of a surname

The map moves with each chapter. It is drawn on your computer, with no map service.

<img src="docs/en/story.webp" width="100%" alt="A chapter of a story: in 1910 Pietro crosses the sea, with a dotted line on the map from Camogli to Buenos Aires">

## What ties them together

<img src="docs/en/facts.webp" width="100%" alt="Curious facts: the names that repeat the most, four generations with the same tools, and a sewing machine that crossed the sea">

## Two languages, one button

<img src="docs/languages.webp" width="100%" alt="The same card in Spanish and in English, with the record that shows whose father he was">

## On a phone too

<img src="docs/en/phone.webp" width="100%" alt="The tree, the fan and a card on the screen of a phone">

<br>

## How it begins

> **You:** I want to make my family tree.
>
> **Claude:** You tell me what you already know, and I put it on a page right away. Then we look for documents. Shall we begin?
>
> **You:** Yes. I'm Clara. My dad is Martín, and his dad was Ernesto, born in Buenos Aires around 1930.
>
> **Claude:** Here is your first page. Next I'd look for Ernesto's birth record, because it should name his parents.

To see one before you start, ask **"Show me an example of the page"**.

By default it covers you, your ancestors, and your children and grandchildren. Brothers, sisters, uncles, aunts and cousins go in if you ask.

## Install

**Claude, on the web or in the desktop app**

1. Open **Customize > Plugins > Add > Add marketplace**.
2. Enter `dbohorquez8/tronco-e-family`.
3. Find Tronco 'e Family in the list and add it.

**Claude Code**

```
claude plugin marketplace add dbohorquez8/tronco-e-family
claude plugin install tronco-e-family@tronco-e-family
```

**Claude Duet:** add it to Claude on the web first, with the same account. If it doesn't show, download this repository as a zip, attach it in the chat and write "Use the instructions in this file to make my family tree".

<details>
<summary>Somewhere else, or without code</summary>

<br>

The skills are plain text, and one Python file builds the page: Python 3.8 or later, nothing to install, no internet. Give the folder to an assistant that can read files and run it. Where no code can run, Claude can still ask, research and keep your notes, and the page is built later somewhere else.

</details>

<details>
<summary>The seven skills</summary>

<br>

| Skill | What for |
|---|---|
| `start-family-tree` | Explains, asks, and sets up the project |
| `find-records` | Where to look, how to read a document, and when to believe it |
| `familysearch` | Open the free account, search, and take out the facts |
| `tree-page` | The page: tree, fan, cards and photos |
| `surname-stories` | Optional: the story of each surname |
| `story-maps` | Optional: the map of those stories |
| `curious-facts` | Optional: what ties relatives to each other |

</details>

## Your family's data

- **The page is a file of yours.** It calls no outside service. You decide where to put it.
- **It has no password.** Anyone who opens it can read all of it, names of living relatives included.
- **FamilySearch is a separate site,** with its own account and terms.
- **Working inside a copy of this repository?** `.gitignore` leaves out the `family-tree/` folder and the usual names (`family.json`, `notes.md`, `photos/`, `.ged`, the finished page), but it can't recognize a file with another name. Look at `git status` before each commit, or keep your family in a folder outside this one.

Your own icon, colors, buttons or server go in your family's folder, without changing the code: [your-own-site.md](skills/tree-page/references/your-own-site.md).

## License

MIT, except the photos, fonts and maps, which keep their own: [CREDITS.md](CREDITS.md).

The family in these pictures is invented. **Its nine faces of today were made with AI and belong to nobody.** The eight old photos are real, of unknown people, in the public domain.
