# A look and a site of one's own

Everything that belongs to one family lives in its folder, never in this kit. So the kit can be updated without losing anything.

```
family-tree/
  family.json      people, texts, title
  photos/          optional
  map.json         optional, made by story-maps
  icon.svg         optional, or icon.png, or icon.ico
  site/
    head.html      optional, goes at the end of <head>
    body.html      optional, goes right after the page and before its code
    fonts.css      optional, in place of the letters that come inside the page
```

## The icon

The page comes with a cut trunk. Put `icon.svg`, `icon.png` or `icon.ico` in the family's folder and that one is used in its place. For a phone's home screen, a PNG of 180 by 180 pixels. It can sit beside an SVG or an ICO.

## Colors, buttons and code

`site/head.html` and `site/body.html` go into the page as they are. Colors are changed in the first with a `<style>`: the names of the colors are at the top of the style in `assets/template.html`. An empty `<div id="site">` waits at the foot of the page for buttons of one's own.

`site/fonts.css` is for a site that doesn't let a page carry its own letters: write there where they come from, or leave it with a comment and load them in `head.html`. The page asks for `Newsreader` and `Hanken Grotesk`, and uses the ones of the device if they don't come.

These files can hold any code, so use only what the person wrote or asked for.

## A server that keeps the data

```
python3 scripts/build.py family-tree --apart
```

writes the page without the family in it, and the family in `tree.json`. The page asks for `tree.json` in its own folder. That way a site can check who is asking before it hands over the data. Which site, and how it is protected, is the person's choice. Opened with a double click, this version shows nothing.

`site/head.html` can also say where things come from:

```html
<script>
window.SITE = {
  data: () => fetch('/my-family').then(r => r.json()),   // in place of tree.json. The same shape as tree.json
  photos: () => fetch('/my-photos').then(r => r.json()), // {"id of a person": {"full": "address", "mini": "address"}}, added to the ones in the page
  me: 'clara',                                           // who is looking, if the site already knows. null if they aren't in the tree
  leave: '/who'                                          // where "That's not me" leads, when the site is the one that asks who is looking
};
</script>
```

All of them are optional. If `data` is there, the page can also be built with no `family.json` in the folder: it comes out alone, with no family in it, and what the site gives isn't checked by the builder.

## Gaps that relatives can fill in

If the site has a form of its own, the tree, the fan and the cards can show a button in each empty place ("+ Father", "+ surname") that opens it:

```js
SITE.gaps = {
  can: (person, what) => true,  // may this be asked about this person? what: 'parents', 'name', 'surname' or 'dates'
  given: (id, what) => '',      // what this visitor already sent and nobody has reviewed, or ''. It shows in the gap as a draft
  ask: (id, what) => {}         // they pressed the button: open the form. Here 'father' or 'mother' come in place of 'parents'
}
```

The page only shows the gaps. Receiving the answers, reviewing them and keeping them is the site's work. After one is sent call `TREE.redraw()`, and after one is accepted `TREE.renew()`.

## What the page offers to that code

`window.TREE` is there once the page has started:

| | |
|---|---|
| `TREE.data` | The family, as it was read. Don't change it: send a new one with `renew` |
| `TREE.person` | The id of the person whose card is open, or `null` |
| `TREE.open(id)` | Opens someone's card |
| `TREE.show(view)` | `arbol`, `abanico`, `historias` or `datos` |
| `TREE.renew(data)` | Shows new data without losing the place. With nothing in the brackets, it asks for the data again |
| `TREE.redraw()` | Draws the same again |

And `document` hears `tree:ready` when the page has started, and `tree:person` each time a card is written, with `detail.id` and `detail.card`, where a site can add something of its own.
