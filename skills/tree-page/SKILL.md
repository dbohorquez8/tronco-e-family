---
name: tree-page
description: Build, change or fix the family tree page from Tronco 'e Family. An interactive tree, a fan chart of ancestors and a card for each person with photo, family, timeline and documents, all in one HTML file. Use to add or correct people, add photos, change the language, see an example of the page, or show the tree. "Agrega a mi abuela", "muéstrame el árbol", "abanico de ancestros", "pon esta foto", "fan chart", "show me an example".
---

# The tree page

`build.py` turns the folder `family-tree/` into one file, `tree.html`, that opens with a double click and works on a phone and a computer. The data, photos, letters and map are inside the file, and it asks nothing of any outside site.

## Steps

1. Edit `family-tree/family.json`. Read `references/data-format.md` before the first edit: it lists every field, with an example to copy.
2. Check and build:
   ```
   python3 ${CLAUDE_SKILL_DIR}/scripts/build.py family-tree
   ```
   (The script is `scripts/build.py` in this skill's folder.) It needs only Python 3.8 or later. It names each problem in plain words and builds nothing until they are fixed. Read the lines that start with "look at": they are often a real mistake, such as a child born before their mother turned 13.
   Where Python can't run, don't write the page by hand. Keep `family.json` up to date, show the family as a list by generations in the chat, and say that the page is built where Claude can run code.
3. Look at the page before you show it, in a browser if you have one: open the tree, tap a person who changed, open the fan. Check it at phone size too.
4. Show it the way this place shows files: attach `tree.html`, or publish it as a private artifact if the person wants a page to open. Publish it anywhere else only if they ask, and tell them first who could see it.

To show an example first, build the invented family that comes with the kit, and say that it is invented:
```
python3 ${CLAUDE_SKILL_DIR}/scripts/build.py ${CLAUDE_SKILL_DIR}/assets/example -o example.html
```

## What the person sees

- **Tree:** everyone, the youngest at the left and ancestors to the right. Dragging moves it, a wheel or two fingers zoom.
- **Fan:** one person in the middle and their ancestors around them. Every place in a generation is the same size, known or not.
- **A card for each person:** parents, children, brothers and sisters; the line of their life; and how each thing is known, with its documents.
- **Stories** and **Curious facts** appear only when there are some. `surname-stories`, `story-maps` and `curious-facts` add them. Offer them; don't add them unasked.
- **ES and EN**, at the top, change the whole page to the other language, where the reader is.
- **Colors** belong to whoever is selected: one for each of their four grandparents' lines. **Stripes** mark what is still to be confirmed, and everyone who hangs from it.

## Rules for the data

- **Who goes in** is what the person chose: by default they, their ancestors, and their own children and grandchildren. Don't add anyone they left out, not even as a side effect of a document.
- **`link` is a promise.** `record` only if you read a document that names the parent. `told` if the family says so. `likely` for everything else, with the reason in `why`.
- **Living people:** name, relation, and at most the year and town of birth, with their agreement. The checker refuses more. Under 18, only the name.
- **Leave out what you don't know.** A missing parent already shows as an empty place. Put what you are looking for in `missing`.
- **Say it once, in simple words,** in each language of the page. One or two sentences for each life event. Copy names and dates exactly from the document.
- The page shows parents and children only. It doesn't say who was married to whom. The two parents of someone stand together because of the child.

## Photos

Ask whose photo it is and, for living people, whether they agree. Save it as `photos/<id>.jpg`: the page finds it by the person's id. A square with the face in the upper half works best. The builder removes hidden data such as the place where it was taken. If Pillow is installed, it also crops the photo, makes it smaller and turns it upright; without it, a photo taken with the phone on its side can show sideways, and WebP pictures are left out. HEIC photos from an iPhone have to be saved as JPG first. If the photo came from a site or an archive, check that its license allows this and put the credit in `photo.by`. Don't use images of FamilySearch documents.

Don't invent a face for someone with no photo. Their initials show instead. The faces of today in the example were made with AI, because that family is invented: say so when you show it.

## Languages

The page has a button that changes all of it between Spanish and English: `"lang": "es"` for the one it opens in, and `"langs": ["es", "en"]` for the button. That is the default. If the person wants only one language, leave `langs` out.

The button needs each of the family's texts in both. Write a new text in the two at once, as `{"es": "...", "en": "..."}`; `data-format.md` says which ones and which stay the same. Show the person the version in their language and correct that one with them; when they change it, change the other too. To add the button to a tree that already exists, add `langs`, build with `--check`, and go down the list of what lacks a translation. Then press the button and read a few cards, a story and the curious facts in each language.

## Another language, and the look

For a language that isn't there, copy `assets/template.html`'s block `en` inside `LANGS`, translate it, give it its own code, and use that code in `lang` or `langs`. Do it in a copy of this skill's folder if the original can't be changed.

Colors, an icon of the family's own, extra buttons and a server that keeps the data all go in the family's folder, without changing the template: `references/your-own-site.md`. Text must stay readable on each color: at least 4.5 to 1.

## Putting it online

The page is a file with no server and no password. Hosting it and protecting it are the person's choice. If they ask, explain what they need to decide: who should be able to open it, whether the service they like can limit that, and that a secret link can be forwarded. Before it goes to relatives, say which living people it names, and ask whether each child should be in it. Before it goes anywhere public, offer a version without the living people.

## If something looks wrong

| What | Why |
|---|---|
| Someone stands far from the family | No line joins them: a `father` or `mother` is missing |
| A relation isn't named, or goes through a parent | `g` isn't set for someone. Ask; never guess it from the name |
| The stories have no map, or a new town isn't on it | Run `story-maps`, then build again |
| The whole line has stripes | One `likely` link below them. Confirm that one first |
