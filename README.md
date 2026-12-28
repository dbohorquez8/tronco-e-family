<img src="docs/en/cover.webp" width="100%" alt="Tronco 'e Family. One trunk of a family. A cut trunk with two leaves, beside a family tree on a computer and one person's card on a phone">

Tronco 'e Family is a plugin for Claude. It helps you find your ancestors and puts your family tree on a page.

In the Spanish of Colombia's Caribbean coast, *¡tronco 'e familia!* means one heck of a family. A *tronco* is also the trunk of a tree.

[Leer en español](README.es.md)

## The page

Select a person in the **Tree** to read about their life. Each fact shows its source.

<img src="docs/en/tree.gif" width="100%" alt="The tree of an invented family, coming closer to a great-grandfather. His card opens with his years, his story and the record behind each event">

The **Fan** shows the ancestors of one person. The gaps are the people you haven't found yet.

<img src="docs/en/fan.webp" width="100%" alt="A fan chart with Clara in the middle and five generations of ancestors around her, in one color for each grandparent">

**Stories** follow a surname across a map. **Curious facts** show what relatives have in common, such as a name that repeats. Both are optional.

<img src="docs/en/story.webp" width="100%" alt="A chapter of a story: in 1910 Pietro crosses the sea, with a dotted line on the map from Camogli to Buenos Aires">

The page works on computers and phones, in English and Spanish.

## Install

**Claude on the web or desktop**

1. Open **Customize > Plugins > Add > Add marketplace**.
2. Enter `dbohorquez8/tronco-e-family`.
3. Add Tronco 'e Family from the list.

**Claude Code**

```
claude plugin marketplace add dbohorquez8/tronco-e-family
claude plugin install tronco-e-family@tronco-e-family
```

**Claude Duet**

Add the plugin on the web first, with the same account. If Duet doesn't find it, download this repository as a zip file and attach it to your chat.

**Other agents**

This plugin is made and tested for Claude. It will probably work fine with other agents that can read files and run Python 3.8 or later. Give the agent this folder.

## Start

Write "I want to make my family tree". Claude asks what you know and makes a first page from your answers. Then it helps you look for records, mostly on FamilySearch. FamilySearch is free, but you need an account.

The tree includes you, your ancestors, your children and your grandchildren. If you want other relatives in it, ask Claude to add them.

To see a sample first, write "Show me an example of the page".

## Privacy

The page is a file, and you decide where to put it. **It has no password.** Anyone who opens it can read everything, including the names of living relatives.

If you work in a copy of this repository, keep your family's files in a folder called `family-tree`. Git ignores that folder.

## License

MIT. The photos, fonts and maps have their own licenses, listed in [CREDITS.md](CREDITS.md).

The family in the pictures is invented. The modern faces were made with AI. The old photos show real people whose names are unknown.
