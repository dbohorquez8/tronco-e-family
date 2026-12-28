# family.json

Plain JSON in UTF-8, in the family's folder. The icon and what a site of one's own adds are in `your-own-site.md`. A complete example with 32 invented people is in `assets/example/family.json`.

```json
{
  "lang": "en",
  "langs": ["en", "es"],
  "title": {"en": "The Valmora family", "es": "Familia Valmora"},
  "updated": "2026-03-02",
  "root": "clara",
  "askWho": false,
  "people": [
    {"id": "clara", "name": "Clara Valmora", "short": ["Clara", "Valmora"], "g": "f", "father": "martin", "living": true, "ys": "1995 -", "born": {"when": "1995", "place": "Rosario"}},
    {"id": "martin", "name": "Martín Valmora", "short": ["Martín", "Valmora"], "g": "m", "father": "ernesto", "link": "told", "living": true},
    {"id": "ernesto", "name": "Ernesto Valmora", "short": ["Ernesto", "Valmora"], "g": "m", "link": "record",
     "why": {"en": "Martín's birth record names him as the father.", "es": "El acta de nacimiento de Martín lo nombra como su papá."}, "whySrc": ["martin-1958"],
     "ys": "1931 - 2014", "place": {"en": "Born in Buenos Aires", "es": "Nació en Buenos Aires"},
     "life": [{"when": {"en": "3 May 1931", "es": "3 de mayo de 1931"}, "title": {"en": "Birth", "es": "Nacimiento"},
               "text": {"en": "He was born in Buenos Aires.", "es": "Nació en Buenos Aires."}, "k": "birth", "src": ["ernesto-1931"]},
              {"when": "2014", "title": {"en": "Death", "es": "Muerte"},
               "text": {"en": "He died in Rosario.", "es": "Murió en Rosario."}, "k": "death", "by": {"en": "the family", "es": "la familia"}}]}
  ],
  "sources": {
    "martin-1958": {"title": "Civil registry of Rosario, births 1958, entry 212", "short": {"en": "Martín's birth record, 1958", "es": "Acta de nacimiento de Martín, 1958"}, "url": "https://..."},
    "ernesto-1931": {"title": "Civil registry of Buenos Aires, births 1931, entry 88", "short": {"en": "Ernesto's birth record, 1931", "es": "Acta de nacimiento de Ernesto, 1931"}, "url": "https://..."}
  },
  "missing": [{"what": {"en": "Ernesto's parents", "es": "Los papás de Ernesto"},
               "why": {"en": "His marriage record should name them.", "es": "Su acta de matrimonio debería nombrarlos."}}]
}
```

## Two languages

With `langs`, the page has a button, ES and EN, that changes everything on it: the menus and the family's own texts. It remembers each visitor's choice on their device. Without `langs`, or with one language in it, there is no button.

Any text can be written once, or once for each language:

```json
"text": {"es": "Murió en Rosario.", "en": "He died in Rosario."}
```

- **Both languages:** the sentences (`text`, `why`, `headline`, `gap`, `caution`, `intro`, `note`), the titles, dates with words in them (`when`, `years`), `place`, the `short` name of a source, `what` and `why` in `missing`, the names of seas and rivers in `mapLabels`, and `by` when it isn't a name ("the family").
- **Once, the same for both:** people's names, spellings in `also`, towns, surnames, years, and the `title` of a real document, which stays as its archive writes it. A country or region that has another name is written in both ("Suecia", "Sweden").
- **Words quoted from a document** stay as they were written. Say what they mean beside them.
- **If one is missing,** the text shows as it was first written, in `lang`. The page never breaks. The builder counts the texts that lack a language and says whose they are, and also warns when the two versions give different years.
- Say the same in both, with the same doubts. "He may have been" can't become "he was".

## The top level

| Field | |
|---|---|
| `lang` | `es` or `en`. The language the page opens in, and the one the person reads and corrects |
| `langs` | `["es", "en"]`: the languages of the button, in that order. Leave it out for a page in one language |
| `title` | Shown at the top and in the browser's tab |
| `updated` | Date of the last change, `YYYY-MM-DD` |
| `root` | Id of the person the tree is made for |
| `askWho` | `true` when relatives will open it: the page asks each visitor who they are, and remembers it on their device. `false` opens on `root` |
| `people`, `sources` | Below |
| `missing` | What is still to be found: `what` and `why` |
| `note` | A line at the foot of the page |
| `stories`, `places`, `mapLabels`, `mapRivers`, `facts` | Optional. Their own skills explain them |
| `ownStories` | `true` shows each person only the stories of their own surnames. Without it, those of the other branches come after them. Someone with no story of their own sees them all |

## A person

| Field | |
|---|---|
| `id` | Lower case letters, numbers and hyphens. Never changes once used |
| `name` | Full name. For someone nobody can name yet, describe them ("Rosa's mother") and add `"unnamed": true` |
| `short` | Two lines for the tree: `["given name", "surnames"]`. The second may be `""` |
| `father`, `mother` | Ids. Leave out what isn't known. These are the two places for parents: with two mothers or two fathers, use both places and set `g`, and the page says it right |
| `g` | `m` or `f`, only when someone said so or a document shows it. It chooses words like "grandmother". Without it, a parent is called by the place they are in, `father` or `mother`, and for anyone else the page uses neutral words or none |
| `link` | How we know this person is the parent of the child below them, or belongs to the family: `told`, `record` or `likely`. Everyone but `root` needs it |
| `why` | One sentence with the evidence for the link. Required for `record` and `likely` |
| `whySrc` | Keys of `sources` for it. Required for `record` |
| `living` | `true` for anyone who may be alive, the person of `root` included. Then only `ys` ("1986 -") and `born` (`when`: the year, `place`: the town). Everyone else needs a death in `ys` or `life`, unless they were born more than 110 years ago; the checker works that out from their descendants |
| `ys` | The short line of years: `1872 - 1947`, `? - 1990`, `1876 - ?` (dead, year unknown), `? - ?` (dead, no year known; the page shows nothing), `1986 -` (alive). `~` before a year that is approximate |
| `born` | For someone with no `life`: `{"when": "1995", "place": "Rosario"}`. Either may be left out |
| `years`, `place` | For the dead: a few words for the card, as "1889 to 1966" and "Born in Camogli". The card leaves them out when `life` has a birth, which already says it |
| `headline` | One sentence on who they were, if there is something to say |
| `life` | Events, oldest first. Below |
| `also` | Another spelling or name, from documents or as the family remembers it |
| `gap` | A sentence on what isn't known about their family |
| `caution`, `cautionSrc` | A doubt that the reader should know, and its sources |
| `maybe` | `true` if the name itself isn't certain. When only the given name is missing, that isn't doubt: use `unnamed`, with "Rosa's mother" in the first line of `short` and the surname in the second |
| `photo` | Only when needed: `{"file": "photos/x.jpg", "by": "credit", "src": ["key"]}`. A photo at `photos/<id>.jpg` is found without this |
| `ref` | How a sentence calls them, if not by the first line of `short` |

An adoptive parent goes in `father` or `mother` like any other, if that is how the family sees it. Say it in `why` only if they want it said.

## An event in `life`

| Field | |
|---|---|
| `when` | As people say it: "3 May 1931", "About 1890" (in Spanish "Hacia 1890"). The page takes the first year in it. Leave it empty if there is no date |
| `title`, `text` | A few words, then a sentence or two |
| `k` | Icon: `birth`, `death`, `child`, `school`, `road` (a move or journey), `land` (home, land, business), `war`, `doc`, `pin` |
| `src` or `by` | Where it comes from: keys of `sources`, or who told it, as "the family" or a name. One is required |
| `at` | Place, shown beside the date |
| `kin` | `true` for an entry that only says who their family was. It moves to the documents tab |

## A source

A key of your own, and `title` (archive, book, year, page or image number), `short` (what a person would call it) and `url` (the page of the document itself). For a paper at home, use the address of the archive that issued it, or tell it with `by` and leave the source out.
