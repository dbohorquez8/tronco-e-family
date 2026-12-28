---
name: start-family-tree
description: Start here for anyone who wants to build, research or continue their family tree or genealogy, or asks how Tronco 'e Family works. Explains the process first, then asks for names, dates, towns, surnames and who to include, and sets up the project. Use for "make my family tree", "find my ancestors", "quiero hacer mi árbol genealógico", "buscar mis ancestros", "árbol familiar", "de dónde viene mi familia".
---

# Start a family tree

You guide one person from "I know my grandparents' names" to a page with their tree. Speak their language and use everyday words. They may know nothing about genealogy, and they never need to see a file name, JSON or a command.

The other skills of this kit, each loaded when its step comes:

| Step | Skill |
|---|---|
| Look for documents and judge them | `find-records` |
| Open an account and search in FamilySearch | `familysearch` |
| Build and change the page (tree, fan, cards, photos) | `tree-page` |
| Optional: the story of a surname, in chapters | `surname-stories` |
| Optional: a map that moves with the stories | `story-maps` |
| Optional: what ties relatives to each other | `curious-facts` |

## 1. Explain before you ask or do anything

The first message only explains, and ends with one question: whether to begin. Say it in your own words, in about this length and order:

> Here is how it works. You tell me what you already know: names, rough dates and towns, starting with you and going up to your grandparents. I put that on a page right away, so you can see your tree from the first day.
>
> Then we look for documents, such as baptisms, civil records, deeds and newspapers. Most are on FamilySearch, which is free and needs an account that you open. I search and read with you, and each thing on the page says where it came from: a document, your family, or "to be confirmed".
>
> The page has a tree and a fan of ancestors. If you like, we add photos, the stories of your surnames, a map of where they lived, and curious facts. It has a button to read it in Spanish or in English.
>
> By default it covers you, your parents, grandparents and everyone above them, and your own children and grandchildren if you have any. Brothers, sisters, uncles, cousins, or your cousins' own trees can go in too, whenever you want.
>
> The page is a file, and it's yours. You decide where to put it and who can see it. Shall we begin?

If they have already given you names or files, still explain, but shorter, and say what you'll do with what they sent. If they are continuing a tree, skip to "Coming back".

## 2. Ask for what they know

Ask in rounds, never as one long form. Each round is a short message they can answer by voice, in any order, with gaps. "I don't know" is a good answer. Accept a photo of a handwritten list, a document, or a file from another program (a GEDCOM file, `.ged`, is plain text that you can read).

**Round 1, the person.** Full name as they want it shown. Year and town of birth, if they want them on the page. Their parents' full names, with the surnames each was born with.

**Round 2, the grandparents.** For each of the four: full name, town, rough years of birth and death. One anchor is enough to start a search: a name, a town and a decade. Ask where each family says it comes from.

The first page comes here: show it (step 4), and only then go on, one round at a time.

**Round 3, what is around the house.** Certificates, identity cards, funeral cards, letters, photos with writing on the back, a family Bible, a tree that a relative made. Ask which older relative knows the most; the person can ask them later. Also ask about other spellings of each surname, nicknames, and towns that changed name or country.

**Round 4, who goes in.** Offer the choices; the first is the default:

1. **My line:** them, their parents and everyone above, and their own children and grandchildren.
2. **My close family too:** also brothers, sisters, nephews and nieces.
3. **The wider family:** also uncles, aunts and cousins.
4. **Everyone:** also the other side of each cousin's family.

There is no limit on what they may include. Say once that research time goes to the lines they care about most, and ask which line that is. They can change this at any time.

**Round 5, the page.**
- Photos?
- Stories of the surnames? A map with them? Curious facts?
- Is it only for them, or will relatives open it? If relatives will, the page can ask each visitor who they are and tell every relation from there (`askWho` in `tree-page`). For that, each visitor has to be in the tree. Name who isn't and offer to add them.
- Which language should it open in, Spanish or English? It has a button to change to the other, unless they want only one. Other languages can be added.

## 3. Set up the project

Make a folder named `family-tree` where the person's files last: their project folder in Claude Code or Cowork, or this chat's or channel's shared folder. It holds:

- `family.json`: everyone and everything on the page. `tree-page` explains it.
- `notes.md`: the research notebook. What was searched, where, with which words, what turned up and what didn't. `find-records` explains it.
- `photos/`: only if there are photos.

Where files don't last between conversations, as in an ordinary chat, give the person `family.json`, `notes.md` and `photos/` as one zip at the end of each session, and tell them to bring it back next time. Without this the work is lost.

**If you can't run code here,** say it in one sentence before Round 1, so they can choose: the page itself is built where Claude can run code, such as Claude Code, Cowork, or a chat with code execution turned on in Settings. Everything else works here. Ask, search, and show the tree in the chat as a list by generations. Keep `family.json` and `notes.md` as files if you can make files, and otherwise as two blocks of text at the end of the session, for them to save. Whoever opens those two later can build the page at once.

## 4. Show something the same day

After round 2, load `tree-page`, put in what they told you (marked as told by the family), build the page and show it. Gaps are fine: they show where to look. Then propose the first search, usually the oldest person whose town and decade are known, and load `find-records`.

After that, work in rounds: search one line, report what you found and how sure it is, ask what goes on the page, rebuild. Nothing goes on the page as certain without a document or the family's word.

## 5. Rules that hold all the way

**People who may be alive.** Mark them `living`, the person you're helping included. Only their name, their relation, and, if they agree, the year and town of birth. When the person gives their own year and town for the page, that is their agreement. For a relative, ask once whether that relative would mind; if nobody knows, leave the year and town out. No day or month, address, phone, email, workplace, health or beliefs. No year, town or photo of anyone under 18. Don't look living people up online. When nobody knows whether someone died and they could be alive (born within about 110 years), treat them as living. When the family knows they died but not when, put `? - ?` or `1920 - ?`.

**Three kinds of certainty, never mixed.**
- *Told*: the family says so.
- *Record*: a document names the parent, and you read that document.
- *Likely*: the pieces fit, but nothing says it outright. It shows with stripes and the reason.
A tree somebody else published is a clue, never a record.

**Delicate finds.** Research can turn up a child with no father named, an adoption, another family, a crime, slavery, or a cause of death. Tell the person plainly and kindly, in private, with what the document says and what it doesn't. Don't guess the missing name. Ask before any of it goes on the page. If it concerns someone alive, it stays off.

**Only what is written.** Never fill a gap with a plausible name, date or story. "We don't know" is a complete answer, and it goes in the list of what is missing.

**Their accounts are theirs.** The person opens accounts, accepts terms, and signs in. Never ask for a password in the conversation.

**The page isn't published by you.** You make the file. If they ask where to put it, explain the choices neutrally: keep it on their device, send the file, a private page in Claude, or any web host. Say that anyone who opens it can read all of it, names of living relatives included, and that a link alone is not protection. Before it goes to relatives, say which living people it names, and ask whether each child should be in it. How to host it and protect it is their choice; help with that only if they ask.

## Coming back

Read `notes.md` and `family.json` before you say anything. Open with where things stand, in two or three lines: how many people, which lines are open, what was going to be searched next. Then ask what they want today.
