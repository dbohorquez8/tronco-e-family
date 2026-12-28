#!/usr/bin/env python3
"""Check a family's data and build its page.

  python3 build.py FOLDER            check, then write FOLDER/tree.html
  python3 build.py FOLDER --check    only check
  python3 build.py FOLDER -o FILE    write the page somewhere else
  python3 build.py FOLDER --apart    the data in a file of its own, tree.json, for a site with a server

FOLDER holds family.json and, if there are any, photos/, map.json, an icon of its own (icon.svg, icon.png or icon.ico) and site/. The page is one file with everything inside, so it opens with a double click.
Everything about a family comes from FOLDER. Nothing in this kit has to be changed for it.
Python 3.8 or later, nothing to install, no internet. With Pillow, photos are also cropped and made smaller.
references/data-format.md explains family.json."""
import base64, datetime, difflib, html, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'assets')
SIDES = ('father', 'mother')
ICONS = {'birth', 'death', 'doc', 'land', 'war', 'child', 'school', 'road', 'pin'}
LOOKS = {'list': (), 'chain': (), 'arc': (), 'quote': (), 'sides': ('sides',), 'cross': ('sides',), 'kin': ('maybeKin',), 'trip': ('trips',)}
NOW = datetime.date.today().year
OLDEST = 110  # someone born later than this many years ago may be alive
YS = re.compile(r'^(~?\d{4}|\?) - ?(~?\d{4}|\?)?$')
PICTURES = ('jpg', 'jpeg', 'png', 'webp')

# The fields of each thing: s a text, l a list, d an object, b true or false
FIELDS = {
    'family': dict(lang='s', langs='l', title='s', updated='s', root='s', askWho='b', people='l', sources='d', missing='l', note='s', stories='l', places='d', mapLabels='l', mapRivers='l', ownStories='b', facts='l'),
    'person': dict(id='s', name='s', short='l', father='s', mother='s', g='s', link='s', why='s', whySrc='l', living='b', ys='s', born='d', years='s', place='s', headline='s', life='l', also='s', gap='s', caution='s', cautionSrc='l', maybe='b', unnamed='b', photo='d', ref='s'),
    'born': dict(when='s', place='s'),
    'photo': dict(file='s', by='s', src='l'),
    'life': dict(when='s', title='s', text='s', k='s', src='l', by='s', at='s', kin='b'),
    'source': dict(title='s', short='s', url='s'),
    'place': dict(n='s', s='s', at='l', wide='b'),
    'missing': dict(what='s', why='s'),
    'label': dict(n='s', at='l', far='b'),
    'story': {'name': 's', 'from': 's', 'intro': 's', 'chapters': 'l', 'origin': 'd'},
    'origin': dict(chapters='l', jump='d'),
    'jump': dict(n='s', text='s'),
    'chapter': dict(when='s', title='s', text='s', at='l', go='l', who='l', src='l', by='s', gap='s'),
    'fact': dict(title='s', text='s', who='l', look='s', trips='l', sides='l', proof='d', maybe='l', maybeKin='s', src='l', by='s', left='l'),
}
KINDS = {'s': (str, 'a text in quotes, or one for each language, as {"es": "...", "en": "..."}'), 'l': (list, 'a list, in [ ]'), 'd': (dict, 'an object, in { }'), 'b': (bool, 'true or false')}


def year(t):
    m = re.search(r'\d{4}', t or '')
    return int(m.group()) if m else None


def ends(p):
    m = YS.match(p.get('ys') or '')
    return (year(m.group(1)), year(m.group(2)), m.group(2)) if m else (None, None, None)


def spoken():
    """The languages the page has words for."""
    with open(os.path.join(ASSETS, 'template.html'), encoding='utf8') as f:
        return re.findall(r'^(\w+):\{lang:', f.read(), re.M)


def each(v, languages):
    """Is v one text written in several languages?"""
    return isinstance(v, dict) and bool(v) and all(k in languages and isinstance(x, str) for k, x in v.items())


def pick(x, lang, first, languages):
    """The data as someone reading in one language sees it. What isn't translated stays in the first one."""
    if each(x, languages):
        return x.get(lang) or x.get(first) or next(iter(x.values()))
    if isinstance(x, dict):
        return {k: pick(v, lang, first, languages) for k, v in x.items()}
    return [pick(v, lang, first, languages) for v in x] if isinstance(x, list) else x


def untranslated(d, langs, languages):
    """Which texts of the family are missing in one of the languages of the button, and which don't say the same years in both."""
    lacks, odd, words = {}, [], lambda v: isinstance(v, str) and re.search(r'[^\W\d_]', v)

    def look(who, x, *keys):
        for k in keys:
            v = (x or {}).get(k)
            if each(v, languages):
                if any(not v.get(c) for c in langs):
                    lacks.setdefault(who, []).append(k)
                if len({tuple(sorted(re.findall(r'\d{4}', s))) for s in v.values()}) > 1:
                    odd.append(f'{who}: the years in "{k}" are not the same in each language')
            elif words(v) and (k != 'by' or v[0].islower()):  # a name, as "Kate" or an archive, is the same in both
                lacks.setdefault(who, []).append(k)

    look('the page', d, 'title', 'note')
    for p in d.get('people') or []:
        look(p.get('id'), p, 'why', 'years', 'place', 'headline', 'gap', 'caution', *(['name'] if p.get('unnamed') else []))
        look(p.get('id'), p.get('born'), 'when')
        for e in p.get('life') or []:
            look(p.get('id'), e, 'when', 'title', 'text', 'by')
    for k, s in (d.get('sources') or {}).items():
        look('source ' + k, s, 'short')
    for m in d.get('missing') or []:
        look('missing', m, 'what', 'why')
    for m in d.get('mapLabels') or []:
        look('mapLabels', m, 'n')
    for s in d.get('stories') or []:
        n, o = f'story {pick(s.get("name"), langs[0], langs[0], languages)}', s.get('origin') or {}
        look(n, s, 'intro')
        look(n, o.get('jump'), 'n', 'text')
        for c in (o.get('chapters') or []) + (s.get('chapters') or []):
            look(n, c, 'when', 'title', 'text', 'gap', 'by')
    for c in d.get('facts') or []:
        n = f'fact "{pick(c.get("title"), langs[0], langs[0], languages)}"'
        look(n, c, 'title', 'text', 'by', 'maybeKin')
        look(n, c.get('proof'), *(c.get('proof') or {}))
    return lacks, odd


def position(a):
    return isinstance(a, list) and len(a) == 2 and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in a) and -180 <= a[0] <= 180 and -90 <= a[1] <= 90


def shape(d):
    """Every field known and of the right kind. The rest of the checks count on it."""
    bad = []

    def form(who, x, kind):
        if not isinstance(x, dict):
            bad.append(f'{who}: must be an object, in {{ }}')
            return {}
        for k, v in x.items():
            want = FIELDS[kind].get(k)
            if not want:
                near = difflib.get_close_matches(k, FIELDS[kind], 1)
                bad.append(f'{who}: there is no field "{k}"' + (f'. Is it "{near[0]}"?' if near else ''))
            elif v is not None and not isinstance(v, KINDS[want][0]):
                bad.append(f'{who}: "{k}" must be {KINDS[want][1]}')
        return {k: v for k, v in x.items() if k in FIELDS[kind] and isinstance(v, KINDS[FIELDS[kind][k]][0])}

    def texts(who, x, *keys):
        for k in keys:
            if any(not isinstance(v, str) for v in x.get(k) or []):
                bad.append(f'{who}: "{k}" is a list of texts in quotes')

    top = form('family.json', d, 'family')
    for n, p in enumerate(top.get('people') or [], 1):
        w = (p.get('id') if isinstance(p, dict) else None) or f'person number {n}'
        p = form(w, p, 'person')
        texts(w, p, 'short', 'whySrc', 'cautionSrc')
        form(f'{w}, "born"', p.get('born') or {}, 'born')
        texts(f'{w}, "photo"', form(f'{w}, "photo"', p.get('photo') or {}, 'photo'), 'src')
        for e in p.get('life') or []:
            texts(f'{w}, "life"', form(f'{w}, "life"', e, 'life'), 'src')
    for k, s in (top.get('sources') or {}).items():
        form(f'source {k}', s, 'source')
    for k, s in (top.get('places') or {}).items():
        form(f'place {k}', s, 'place')
    for m in top.get('missing') or []:
        if not form('missing', m, 'missing').get('what'):
            bad.append('missing: each needs "what"')
    for a in top.get('mapRivers') or []:
        if not (isinstance(a, list) and len(a) == 2 and all(isinstance(x, (int, float)) for x in a)):
            bad.append('mapRivers: each one is a point on a river, [longitude, latitude]')
    for m in top.get('mapLabels') or []:
        m = form('mapLabels', m, 'label')
        if not m.get('n') or not position(m.get('at')):
            bad.append('mapLabels: each needs "n" (name) and "at" ([longitude, latitude])')
    for s in top.get('stories') or []:
        n = f'story {s.get("name") if isinstance(s, dict) else "?"}'
        s = form(n, s, 'story')
        o = form(f'{n}, "origin"', s.get('origin') or {}, 'origin')
        form(f'{n}, "jump"', o.get('jump') or {}, 'jump')
        for c in (o.get('chapters') or []) + (s.get('chapters') or []):
            texts(f'{n}, a chapter', form(f'{n}, a chapter', c, 'chapter'), 'at', 'go', 'who', 'src')
    for c in top.get('facts') or []:
        n = f'fact "{c.get("title") if isinstance(c, dict) else "?"}"'
        c = form(n, c, 'fact')
        texts(n, c, 'who', 'maybe', 'src', 'left')
        for k in ('trips', 'sides'):
            if any(not isinstance(v, list) for v in c.get(k) or []):
                bad.append(f'{n}: "{k}" is a list of lists')
        if c.get('look') == 'sides' and not all(isinstance(v, list) and len(v) == 2 and isinstance(v[0], str) and isinstance(v[1], list) and v[1] for v in c.get('sides') or []):
            bad.append(f'{n}: each of "sides" is ["name of the side", ["id", "id"]]')
    return bad


def used_places(d):
    ids = []
    for s in d.get('stories') or []:
        for c in ((s.get('origin') or {}).get('chapters') or []) + (s.get('chapters') or []):
            ids += (c.get('at') or []) + (c.get('go') or [])
    for c in d.get('facts') or []:
        for t in c.get('trips') or []:
            ids += t[1:]
    return list(dict.fromkeys(ids))


def pictures(d, folder):
    """The photo file of each person, by "photo.file" or by their id in photos/, and what to say about the files left over."""
    there = os.path.join(folder, 'photos')
    files = sorted(os.listdir(there)) if os.path.isdir(there) else []
    by_id, out, said, ids = {}, {}, [], {p['id'] for p in d['people']}
    named = {os.path.basename((p.get('photo') or {}).get('file') or '') for p in d['people']}
    for f in files:
        stem, _, end = f.rpartition('.')
        if f.startswith('.') or f in named:
            continue
        if end.lower() in ('heic', 'heif', 'avif', 'tif', 'tiff', 'bmp', 'gif'):
            said.append(f'photos/{f}: this kind of picture is not used. Save it as JPG')
        elif end.lower() in PICTURES and stem.lower() in ids:
            by_id.setdefault(stem.lower(), 'photos/' + f)
        elif end.lower() in PICTURES:
            said.append(f'photos/{f}: no one has the id "{stem}", so it is not used')
    for p in d['people']:
        f = (p.get('photo') or {}).get('file') or by_id.get(p['id'])
        if f:
            out[p['id']] = f
    return out, said


def check(d, folder):
    bad, warn = shape(d), []
    if bad:
        return bad, warn
    people = d.get('people') or []
    ids = [p.get('id') for p in people]
    M = {p.get('id'): p for p in people}
    src, places = d.get('sources') or {}, d.get('places') or {}
    if not people:
        return ['"people" is empty'], warn
    for i in sorted({i for i in ids if ids.count(i) > 1}, key=str):
        bad.append(f'{i}: two people have this id')
    if d.get('root') not in M:
        bad.append(f'"root" is {d.get("root")!r}, which is not the id of anyone')
    for p in people:
        if not re.match(r'^[a-z0-9][a-z0-9-]*$', str(p.get('id') or '')):
            bad.append(f'{p.get("id")!r}: an id is lower case letters, numbers and hyphens')
        for s in SIDES:
            if p.get(s) and p[s] not in M:
                bad.append(f'{p.get("id")}: {s} "{p[s]}" is not in "people"')
    if bad:
        return bad, warn

    def loops(i, trail):
        if i in trail:
            bad.append('someone is their own ancestor: ' + ' > '.join(trail[trail.index(i):] + [i]))
            return True
        return any(loops(M[i][s], trail + [i]) for s in SIDES if M[i].get(s))

    if any(loops(i, []) for i in M):
        return bad, warn

    languages = spoken()
    if str(d.get('lang') or '').split('-')[0] not in languages:
        warn.append(f'"lang" is {d.get("lang")!r}. The page speaks {" and ".join(languages)}, and will show in English')
    for c in d.get('langs') or []:
        if str(c).split('-')[0] not in languages:
            warn.append(f'"langs" has {c!r}, and the page speaks only {" and ".join(languages)}')
    try:
        if d.get('updated'):
            datetime.datetime.strptime(d['updated'], '%Y-%m-%d')
    except ValueError:
        warn.append(f'"updated" is {d["updated"]!r}. Write it as {datetime.date.today()}')

    def cited(who, keys):
        for k in keys or []:
            if k not in src:
                bad.append(f'{who}: the source "{k}" is not in "sources"')

    for k, s in src.items():
        if not s.get('title'):
            bad.append(f'source {k}: needs a title')
        if not re.match(r'https?://', s.get('url') or ''):
            bad.append(f'source {k}: needs a url that starts with https://')

    kids = {i: [q['id'] for q in people if i in (q.get('father'), q.get('mother'))] for i in M}
    known = {}

    def about(i):
        """The year someone was born, or a fair guess from their descendants, 25 years to a generation."""
        if i not in known:
            p = M[i]
            below = [y for y in map(about, kids[i]) if y]
            known[i] = ends(p)[0] or year((p.get('born') or {}).get('when')) or (min(below) - 25 if below else NOW - 30 if p.get('living') else None)
        return known[i]

    def apart(a):
        """How many steps everyone is from a, through parents and children."""
        far, line = {a: 0}, [a]
        for i in line:
            for q in [M[i][s] for s in SIDES if M[i].get(s)] + kids[i]:
                if q not in far:
                    far[q] = far[i] + 1
                    line.append(q)
        return far

    faces, _ = pictures(d, folder)
    for p in people:
        i = p['id']
        if not p.get('name') or not p.get('short') or not p['short'][0]:
            bad.append(f'{i}: needs "name" and "short" (["given name", "surnames"])')
        if p.get('father') and p.get('father') == p.get('mother'):
            bad.append(f'{i}: father and mother are the same person')
        if i != d['root'] and p.get('link') not in ('told', 'record', 'likely'):
            bad.append(f'{i}: "link" must be told, record or likely')
        if p.get('link') in ('record', 'likely') and not p.get('why'):
            bad.append(f'{i}: a link marked {p["link"]} needs "why"')
        if p.get('link') == 'record' and not p.get('whySrc'):
            bad.append(f'{i}: a link marked record needs its document in "whySrc"')
        cited(i, p.get('whySrc'))
        cited(i, p.get('cautionSrc'))
        cited(i, (p.get('photo') or {}).get('src'))
        if p.get('g') not in (None, 'm', 'f'):
            bad.append(f'{i}: "g" is m or f, or is left out')
        if p.get('ys') and not YS.match(p['ys']):
            bad.append(f'{i}: "ys" looks like "1872 - 1947", "? - 1990", "~1819 - ?", "? - ?" or "1986 -", not "{p["ys"]}"')
        for e in p.get('life') or []:
            what = (e.get('text') or e.get('title') or '')[:40]
            if not e.get('text'):
                bad.append(f'{i}: a life entry has no text')
            if e.get('k') not in ICONS:
                bad.append(f'{i}: life entry "{what}" needs "k", one of {", ".join(sorted(ICONS))}')
            if not e.get('src') and not e.get('by'):
                bad.append(f'{i}: life entry "{what}" does not say where it comes from (src or by)')
            cited(i, e.get('src'))
        # years, and people who may be alive
        born, died, mark = ends(p)
        born = born or year((p.get('born') or {}).get('when'))
        dead = mark or any(e.get('k') == 'death' for e in p.get('life') or [])
        if born and died and died < born:
            bad.append(f'{i}: died in {died}, before being born in {born}')
        if max(born or 0, died or 0) > NOW:
            bad.append(f'{i}: {max(born or 0, died or 0)} has not come yet')
        if p.get('living'):
            if dead:
                bad.append(f'{i}: is marked as living and has a death')
            over = [k for k in ('life', 'years', 'place', 'headline', 'also', 'gap', 'caution') if p.get(k)]
            if over:
                bad.append(f'{i}: is living, so no {", ".join(over)}. Name, relation and, if they agree, the year of birth in "ys" and the town in "born"')
            if (p.get('born') or {}).get('when') and not re.match(r'^\D*\d{4}$', p['born']['when']):
                bad.append(f'{i}: is living, so "born" takes only the year, never the day or month')
            if born and NOW - born < 18:
                warn.append(f'{i}: is under 18. Leave out the year, the town and the photo')
        elif not dead and (about(i) or NOW) > NOW - OLDEST:
            bad.append(f'{i}: ' + (f'born {born} with no death' if born else 'has no dates') + ', so may be alive. Add "living": true or, if the family knows they died, "ys" ending in "- ?", as in "? - ?"')
        for s in SIDES:
            q = M.get(p.get(s))
            if q:
                b2, d2, _ = ends(q)
                if born and b2 and born - b2 < 13:
                    warn.append(f'{i}: born {born}, ' + (f'only {born - b2} years after' if born >= b2 else 'before') + f' {s} {q["id"]} ({b2})')
                if born and d2 and born > d2 + 1:
                    warn.append(f'{i}: born {born}, after {s} {q["id"]} died ({d2})')
        if i in faces and not os.path.exists(os.path.join(folder, faces[i])):
            bad.append(f'{i}: the photo {faces[i]} is not there')

    for s in d.get('stories') or []:
        n = f'story {s.get("name")}'
        if s.get('from') not in M:
            bad.append(f'{n}: "from" must be the id of the oldest person of that surname')
        elif not (M[s['from']]['short'] + [''])[1].startswith(s.get('name') or '?'):
            bad.append(f'{n}: starts with {s["from"]}, whose surname is another')
        else:
            for q in (M[s['from']].get(x) for x in SIDES):
                if q and (M[q]['short'] + [''])[1].startswith(s['name']):
                    warn.append(f'{n}: starts with {s["from"]}, but {q} is older and has the same surname')
        if not s.get('chapters'):
            bad.append(f'{n}: has no chapters')
        if not s.get('intro'):
            bad.append(f'{n}: needs "intro", one sentence for the start')
        o = s.get('origin') or {}
        if o.get('chapters') and not ((o.get('jump') or {}).get('n') and o['jump'].get('text')):
            bad.append(f'{n}: "origin" needs "jump" (n and text): how far that beginning is from the family, and that no line joins them')
        for c in (o.get('chapters') or []) + (s.get('chapters') or []):
            t = f'{n}, chapter "{c.get("title")}"'
            if not c.get('title') or not c.get('text'):
                bad.append(f'{t}: needs a title and a text')
            if not c.get('src') and not c.get('by'):
                bad.append(f'{t}: does not say where it comes from (src or by)')
            cited(t, c.get('src'))
            bad += [f'{t}: {w} is not in "people"' for w in c.get('who') or [] if w not in M]
            bad += [f'{t}: {k} is not in "places"' for k in (c.get('at') or []) + (c.get('go') or []) if k not in places]
            if c.get('go') and len(c['go']) != 2:
                bad.append(f'{t}: "go" is two places, from and to')
    for c in d.get('facts') or []:
        n, look, who = f'fact "{c.get("title")}"', c.get('look'), list(c.get('who') or [])
        if look not in LOOKS:
            bad.append(f'{n}: "look" must be one of {", ".join(LOOKS)}')
            continue
        lacks = [k for k in LOOKS[look] if not c.get(k)]
        bad += [f'{n}: needs "{k}" for the look {look}' for k in lacks]
        named = who + [w for s in c.get('sides') or [] for w in (s[1] if look == 'sides' else s)] + [t[0] for t in c.get('trips') or [] if t]
        gone = [w for w in named if w not in M]
        bad += [f'{n}: {w} is not in "people"' for w in gone]
        least = 3 if look == 'kin' else 2
        if len(set(who)) < least:
            bad.append(f'{n}: needs at least {least} people in "who"')
        if not c.get('title') or not c.get('text'):
            bad.append(f'{n}: needs a title and a text')
        if not c.get('src') and not c.get('by'):
            bad.append(f'{n}: does not say where it comes from (src or by)')
        cited(n, c.get('src'))
        if look in ('sides', 'cross') and c.get('sides') and (len(c['sides']) != 2 or not all(c['sides'])):
            bad.append(f'{n}: "sides" is two groups, each with someone in it')
            continue
        for t in c.get('trips') or []:
            if len(t) != 3:
                bad.append(f'{n}: each of "trips" is [person, from, to]')
            bad += [f'{n}: {k} is not in "places"' for k in t[1:] if k not in places]
        if not lacks and not gone and len(set(who)) >= least and look in ('arc', 'kin', 'cross'):
            a, b = (c['sides'][0][0], c['sides'][1][0]) if look == 'cross' else (who[0], who[1])
            far = apart(a)
            if b not in far:
                bad.append(f'{n}: no line in the tree joins {a} and {b}, so there is nothing to draw. Use another look')
            elif look == 'kin' and far.get(who[2], 999) + apart(who[2]).get(b, 999) != far[b]:
                bad.append(f'{n}: {who[2]}, the third in "who", is not on the way between {a} and {b} in the tree')
    for k, v in places.items():
        if not v.get('n') or not position(v.get('at')):
            bad.append(f'place {k}: needs "n" (name) and "at" ([longitude, latitude], two numbers without quotes)')
    return list(dict.fromkeys(bad)), list(dict.fromkeys(warn))


def bare(b):
    """A JPEG or PNG without what it says about itself: camera, date, the place where it was taken, a second picture behind the first. (bytes, sideways), or None if it can't be read to the end."""
    if b[:8] == b'\x89PNG\r\n\x1a\n':
        out, i = [b[:8]], 8
        while i + 12 <= len(b):
            end, kind = i + 12 + int.from_bytes(b[i:i + 4], 'big'), b[i + 4:i + 8]
            if kind in (b'IHDR', b'PLTE', b'IDAT', b'IEND', b'tRNS', b'gAMA', b'cHRM', b'sRGB', b'iCCP'):
                out.append(b[i:end])
            if kind == b'IEND':
                return b''.join(out), False
            i = end
        return None
    if b[:3] != b'\xff\xd8\xff':
        return None
    out, i, turned = [b[:2]], 2, False
    while i + 1 <= len(b):
        if b[i] != 0xff:
            return None
        if b[i + 1] == 0xff:  # a filler
            i += 1
            continue
        kind = b[i + 1]
        if kind == 0xd9:
            return b''.join(out) + b'\xff\xd9', turned
        end = i + 2 + int.from_bytes(b[i + 2:i + 4], 'big')
        body = b[i + 4:end]
        if kind == 0xe1 and body[:6] == b'Exif\0\0':
            t = body[6:]
            order = 'little' if t[:2] == b'II' else 'big'
            n = lambda p, s: int.from_bytes(t[p:p + s], order)
            first = n(4, 4)
            turned = turned or any(n(p, 2) == 0x112 and n(p + 8, 2) > 1 for p in range(first + 2, first + 2 + 12 * n(first, 2), 12))
        if not (0xe0 <= kind <= 0xef or kind == 0xfe) or kind == 0xee and body[:5] == b'Adobe' or kind == 0xe2 and body[:11] == b'ICC_PROFILE':
            out.append(b[i:end])
        i = end
        if kind == 0xda:  # the picture itself goes on until a mark that is not part of it
            start = i
            while i + 1 < len(b) and not (b[i] == 0xff and b[i + 1] not in (0, 0xff) and not 0xd0 <= b[i + 1] <= 0xd7):
                i += 1
            out.append(b[start:i])
    return None


def photos(d, folder):
    try:
        from PIL import Image, ImageOps
    except ImportError:
        Image = None
    faces, notes = pictures(d, folder)
    out = {}
    for i, f in faces.items():
        with open(os.path.join(folder, f), 'rb') as h:
            raw = h.read()
        if Image:
            try:
                im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert('RGB')
            except Exception:
                notes.append(f'{f}: could not be read as a picture, so it was left out')
                continue
            w, h = im.size
            s = min(w, h)
            x, y = (w - s) // 2, int((h - s) * .2)  # a tall photo keeps its upper part, where the face usually is
            clean = Image.new('RGB', (s, s))  # a new picture, so that nothing the old one said about itself comes along
            clean.paste(im.crop((x, y, x + s, y + s)))
            both = {}
            for name, size, quality in (('full', 600, 82), ('mini', 160, 80)):
                b = io.BytesIO()
                clean.resize((min(size, s),) * 2, Image.LANCZOS).save(b, 'JPEG', quality=quality, optimize=True)
                both[name] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
        else:
            got = bare(raw)
            if not got:
                notes.append(f'{f}: left out. Without Pillow only a sound JPG or PNG can be used. Install Pillow, or save the picture again as JPG')
                continue
            if got[1]:
                notes.append(f'{f}: will show sideways. Install Pillow, or turn it and save it again')
            if len(got[0]) > 400000:
                notes.append(f'{f}: {len(got[0]) // 1024} KB. Make it a square of about 600 pixels')
            uri = f'data:image/{"png" if raw[:1] == bytes([0x89]) else "jpeg"};base64,' + base64.b64encode(got[0]).decode()
            both = {'full': uri, 'mini': uri}
        out[i] = both
    return out, notes


ICON_KINDS = {'svg': 'image/svg+xml', 'png': 'image/png', 'ico': 'image/x-icon'}


def icon(folder):
    """The small picture of the browser's tab: the family's own, or the trunk that comes with the kit. Never a mix of both."""
    own = [f'icon.{k}' for k in ICON_KINDS if os.path.exists(os.path.join(folder, f'icon.{k}'))]
    out, notes = [], []
    for name in own or ['icon.svg', 'icon-180.png']:
        with open(os.path.join(folder if own else ASSETS, name), 'rb') as f:
            b = f.read()
        kind = name.rpartition('.')[2]
        if kind == 'png':
            got = bare(b)
            if not got:
                notes.append(f'{name}: is not a sound PNG, so it was left out')
                continue
            b = got[0]
        if len(b) > 100000:
            notes.append(f'{name}: {len(b) // 1024} KB is a lot for an icon. 180 by 180 pixels is enough')
        uri = f'data:{ICON_KINDS[kind]};base64,' + base64.b64encode(b).decode()
        if name != 'icon-180.png':
            out.append(f'<link rel="icon" type="{ICON_KINDS[kind]}" href="{uri}">')
        if kind == 'png':
            out.append(f'<link rel="apple-touch-icon" href="{uri}">')
    return '\n'.join(out), notes


def additions(folder, name):
    """What a site of one's own adds to the page, from site/head.html, site/body.html or site/fonts.css. references/your-own-site.md explains it."""
    f = os.path.join(folder, 'site', name)
    if not os.path.exists(f):
        return ''
    with open(f, encoding='utf-8-sig') as h:
        return h.read()


def fonts(text, folder):
    own = additions(folder, 'fonts.css')
    if own:  # a site that brings its letters from somewhere else
        return own
    parts = ['latin'] + (['latin-ext'] if re.search('[\u0100-\u02ff\u1e00-\u1eff]', text) else [])
    ranges = {'latin': 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD', 'latin-ext': 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+1EF2-1EFF,U+20A0-20AB,U+20AD-20C0,U+2C60-2C7F,U+A720-A7FF'}
    css = []
    for part in parts:
        for family, stem, faces in (('Newsreader', 'newsreader', (('400', 'normal'), ('500', 'normal'), ('400', 'italic'))), ('Hanken Grotesk', 'hanken-grotesk', (('400', 'normal'), ('500', 'normal'), ('600', 'normal')))):
            for weight, style in faces:
                with open(os.path.join(ASSETS, 'fonts', f'{stem}-{part}-{weight}-{style}.woff2'), 'rb') as f:
                    b = base64.b64encode(f.read()).decode()
                css.append(f'@font-face{{font-family:"{family}";font-weight:{weight};font-style:{style};src:url(data:font/woff2;base64,{b}) format("woff2");unicode-range:{ranges[part]}}}')
    return '\n'.join(css)


def write(folder, target, lang, title, d, apart):
    """The page. With apart, the family goes to tree.json, or nowhere if there is none: then site/head.html says where it comes from."""
    with open(os.path.join(ASSETS, 'template.html'), encoding='utf8') as f:
        page = f.read()
    plain = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    data = plain.replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    mark, notes = icon(folder)
    for n in notes:
        print('look at:', n)
    fill = {'/*{{FONTS}}*/': fonts(data, folder), '{{LANG}}': html.escape(lang), '{{TITLE}}': html.escape('' if apart else title), '{{DATA}}': '' if apart else data, '{{ICON}}': mark, '{{HEAD}}': additions(folder, 'head.html'), '{{BODY}}': additions(folder, 'body.html')}
    page = re.sub(r'/\*\{\{FONTS\}\}\*/|\{\{(?:LANG|TITLE|DATA|ICON|HEAD|BODY)\}\}', lambda x: fill[x.group()], page)
    if apart and d:
        beside = os.path.join(os.path.dirname(target), 'tree.json')
        with open(beside, 'w', encoding='utf8') as f:
            f.write(plain)
        print(f'{beside}: the data. The page asks for it, so it opens only from a server, not with a double click')
    with open(target, 'w', encoding='utf8') as f:
        f.write(page)


def main():
    a = [x for x in sys.argv[1:] if x != '--apart']
    apart = '--apart' in sys.argv
    if not a or a[0].startswith('-'):
        sys.exit(__doc__)
    folder, only = a[0], '--check' in a
    if a[-1] == '-o':
        sys.exit('-o needs the name of the file to write')
    target = a[a.index('-o') + 1] if '-o' in a else os.path.join(folder, 'tree.html')
    try:
        with open(os.path.join(folder, 'family.json'), encoding='utf-8-sig') as f:
            d = json.load(f)
    except FileNotFoundError:
        if apart and not only and 'data' in additions(folder, 'head.html'):  # a site that keeps the family on its own server
            write(folder, target, 'en', '', None, True)
            return print(f'{target}: the page alone, with no family in it. site/head.html says where the family comes from')
        sys.exit(f'There is no family.json in {folder}')
    except json.JSONDecodeError as e:
        sys.exit(f'family.json is not valid JSON: line {e.lineno}, column {e.colno}: {e.msg}')
    except UnicodeDecodeError:
        sys.exit('family.json is not saved as UTF-8')
    if not isinstance(d, dict):
        sys.exit('family.json must be one object, in { }, with "root" and "people"')
    languages = spoken()
    code = lambda c: str(c or '').split('-')[0]
    first = code(d.get('lang')) if code(d.get('lang')) in languages else 'en'
    also = [code(c) for c in d['langs'] if code(c) in languages and code(c) != first] if isinstance(d.get('langs'), list) else []
    bad, warn = check(pick(d, first, first, languages), folder)
    for c in also if not bad else []:  # the same rules for what the other languages say, as no birthday of someone living
        bad += [f'in {c}, {b}' for b in check(pick(d, c, first, languages), folder)[0]]
    if also and not bad:
        lacks, odd = untranslated(d, [first] + also, languages)
        warn += odd
        if lacks:
            some = [f'{who} ({", ".join(dict.fromkeys(k))})' for who, k in lacks.items()]
            warn.append(f'{sum(map(len, lacks.values()))} texts are not in every language of the button, and will show as they were first written: ' + '; '.join(some[:12]) + (f'; and {len(some) - 12} more' if len(some) > 12 else ''))
    for w in warn:
        print('look at:', w)
    if bad:
        print('\n'.join('PROBLEM: ' + b for b in bad))
        sys.exit(f'{len(bad)} to fix. The page was not built.')
    links = [p.get('link') for p in d['people'] if p['id'] != d['root']]
    print(f'{len(d["people"])} people. Links: {links.count("record")} with a record, {links.count("told")} told by the family, {links.count("likely")} to be confirmed.')
    if only:
        return
    d['photos'], notes = photos(d, folder)
    for n in notes:
        print('look at:', n)
    m, used = os.path.join(folder, 'map.json'), used_places(d)
    if os.path.exists(m) and used:
        with open(m, encoding='utf8') as f:
            d['map'] = json.load(f)
        drawn = d['map'].pop('places', {})
        if any(drawn.get(k) != d['places'][k]['at'] for k in used) or (d.get('mapLabels') or []) != d['map'].get('labels') or (d.get('mapRivers') or []) != d['map'].pop('brightAt', []):
            print('look at: places changed after the map was drawn. Run make_map.py of the skill story-maps again, then build')
    elif used:
        print('look at: the stories or facts name places, but there is no map.json, so they show without a map. The skill story-maps draws it')
    write(folder, target, first, pick(d.get('title'), first, first, languages) or {'es': 'Árbol familiar'}.get(first, 'Family tree'), d, apart)
    print(f'{target}: {os.path.getsize(target) / 1e6:.1f} MB, {len(d["photos"])} photos{", with the map" if d.get("map") else ""}')


if __name__ == '__main__':
    main()
