# <img src="skills/tree-page/assets/icon.svg" width="34" alt=""> Tronco 'e Family

**One trunk of a family.** Research your family with Claude and turn it into a page of your own.

![The page with an invented family: the tree, the fan of ancestors, a card, a story with its map, and the curious facts](docs/sample.png)

*In the Spanish of Colombia's Caribbean coast, "¡tronco 'e familia!" means one heck of a family. A tronco is also the trunk of a tree.*

[En español](#español)

## What you get

A tree you can move with a finger, a fan of ancestors, and a card for each person with the source of every fact. If you like, also photos, the stories of your surnames, a map and curious facts. A button changes the whole page between English and Spanish.

By default the tree holds you, your ancestors, and your children and grandchildren. Brothers, sisters, uncles, aunts, cousins and the cousins' own trees go in if you ask.

## Install

**Claude, on the web or in the desktop app.** Open **Customize > Plugins > Add > Add marketplace** and enter `dbohorquez8/tronco-e-family`. Then find Tronco 'e Family in the list and add it. It stays on your account, for chat, Cowork and Claude Code.

**Claude Code.**

```
claude plugin marketplace add dbohorquez8/tronco-e-family
claude plugin install tronco-e-family@tronco-e-family
```

**Claude Duet.** Add it to Claude on the web first, with the account you use in Duet. If it doesn't show, download this repository as a zip, attach it in the chat and write "Use the instructions in this file to make my family tree".

**Anywhere else.** The skills are plain text and the page is built by one Python file with nothing to install. Give the folder to an assistant that can read files and run Python 3.8 or later. No internet is needed to build the page. Where no code can run, Claude can still ask, research and keep your notes, and the page is built later somewhere else.

## Start

Write **"I want to make my family tree"**. Claude explains how it works and then asks what you already know. The names of your parents and grandparents are enough to begin. To see how it looks first, ask **"Show me an example of the page"**.

| Skill | What for |
|---|---|
| `start-family-tree` | Explains, asks, and sets up the project |
| `find-records` | Where to look, how to read a document, and when to believe it |
| `familysearch` | Open the free account, search, and take out the facts |
| `tree-page` | The page: tree, fan, cards and photos |
| `surname-stories` | Optional: the story of each surname |
| `story-maps` | Optional: the map of those stories |
| `curious-facts` | Optional: what ties relatives to each other |

## Your family's data

The page is a file of yours. It calls no outside service and has no password: where to put it and how to protect it is up to you. Anyone who opens it can read all of it, names of living relatives included. FamilySearch is a separate site, with its own account and terms.

**Working inside a copy of this repository?** Don't publish your family by accident. `.gitignore` leaves out the `family-tree/` folder and files with the usual names (`family.json`, `notes.md`, `photos/`, `.ged`, the finished page). It can't recognize a file with another name, so look at `git status` before each commit. The safest place for your family is a folder outside this one.

## Your own site

Colors, icon, texts, and anything you want to add, such as your own buttons or a server that keeps the data, go in your family's folder. You never have to change the code: see [your-own-site.md](skills/tree-page/references/your-own-site.md).

## Credits and license

MIT, except the photos, fonts and maps, which keep their own licenses: [CREDITS.md](CREDITS.md). The family in the example is invented: names, dates, documents and stories. **Its nine faces of today were made with AI and belong to nobody.** The eight old photos are real, of unknown people, in the public domain.

---

## Español

*En costeño, "¡tronco 'e familia!" es tremenda familia. Y el tronco es también el del árbol.*

Investiga tu familia con Claude y conviértela en una página propia: un árbol que se mueve con el dedo, un abanico de ancestros y una ficha por persona, con la fuente de cada dato. Si quieres, también fotos, la historia de tus apellidos, un mapa y datos curiosos. Un botón cambia toda la página entre español e inglés.

Por defecto el árbol te lleva a ti, a tus ancestros, y a tus hijos y nietos. Hermanos, tíos, primos y los árboles de los primos entran si los pides.

### Instalar

**Claude, en la web o en el computador.** Abre **Customize > Plugins > Add > Add marketplace** y escribe `dbohorquez8/tronco-e-family`. Después busca Tronco 'e Family en la lista y agrégalo. Queda en tu cuenta, para el chat, Cowork y Claude Code.

**Claude Code.** Corre los dos comandos que están arriba, en *Install*.

**Claude Duet.** Agrégalo primero en Claude, en la web, con la misma cuenta que usas en Duet. Si no te aparece, descarga este repositorio como zip, adjúntalo en el chat y escribe: "Usa las instrucciones de este archivo para hacer mi árbol".

**En otra parte.** Los skills son texto y la página la arma un solo archivo de Python, sin instalar nada y sin internet. Donde no se pueda correr código, Claude igual pregunta, investiga y guarda tus notas, y la página se arma después en otro lado.

### Empezar

Escribe **"Quiero hacer mi árbol familiar"**. Claude primero te explica cómo funciona y después te pregunta lo que ya sabes. Con los nombres de tus papás y tus abuelos basta para comenzar. Para ver cómo queda, pide **"Muéstrame un ejemplo de la página"**.

### Los datos de tu familia

La página es un archivo tuyo. No llama a ningún servicio de afuera y no trae contraseña: tú decides dónde ponerla y cómo protegerla. Quien la abra puede leer todo, también los nombres de familiares vivos. FamilySearch es un sitio aparte, con su propia cuenta y sus propias condiciones.

**¿Trabajas dentro de una copia de este repositorio?** No publiques a tu familia sin querer. El `.gitignore` deja por fuera la carpeta `family-tree/` y los archivos con los nombres de siempre (`family.json`, `notes.md`, `photos/`, `.ged`, la página terminada). No reconoce un archivo con otro nombre, así que mira `git status` antes de cada commit. Lo más seguro es tener a tu familia en una carpeta fuera de esta.

### Créditos y licencia

MIT, menos las fotos, las letras y los mapas, que conservan su licencia: [CREDITS.md](CREDITS.md). La familia del ejemplo es inventada. **Sus nueve caras de hoy están hechas con IA y no son de nadie.** Las ocho fotos antiguas son reales, de personas desconocidas y de dominio público.
