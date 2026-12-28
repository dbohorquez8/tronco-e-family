#!/usr/bin/env python3
"""Draw the map behind the stories of a family tree page.

  python3 make_map.py FOLDER

FOLDER holds family.json. Reads the places used by its stories and facts, and writes FOLDER/map.json, which build.py puts in the page.
Run it again after adding or moving a place. Python 3.8 or later, nothing to install, no internet.
The outlines are Natural Earth (public domain), reduced: 1:10m near the family's places, 1:50m for the wide view."""
import gzip, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'assets')
NEAR, WIDE = 10, 45  # degrees kept around each place in the close drawing, and around all of them in the wide one


def load(name):
    with gzip.open(os.path.join(DATA, name + '.json.gz'), 'rt', encoding='utf8') as f:
        d = json.load(f)
    return d['q'], d['f']


def decode(flat, q):
    out, x, y = [], 0, 0
    for i in range(0, len(flat), 2):
        x += flat[i]
        y += flat[i + 1]
        out.append((x / q, y / q))
    return out


def clip_ring(p, b):
    """Sutherland-Hodgman: a closed ring cut by a box."""
    for axis, limit, sign in ((0, b[0], 1), (0, b[2], -1), (1, b[1], 1), (1, b[3], -1)):
        if not p:
            return p
        out, a = [], p[-1]
        for c in p:
            ina, inc = (a[axis] - limit) * sign >= 0, (c[axis] - limit) * sign >= 0
            if ina != inc:
                t = (limit - a[axis]) / (c[axis] - a[axis])
                out.append((a[0] + (c[0] - a[0]) * t, a[1] + (c[1] - a[1]) * t))
            if inc:
                out.append(c)
            a = c
        p = out
    return p


def clip_line(p, b):
    """The runs of a line inside a box, each with one point beyond its edge."""
    runs, run = [], []
    inside = lambda q: b[0] <= q[0] <= b[2] and b[1] <= q[1] <= b[3]
    for i, q in enumerate(p):
        if inside(q) or i and inside(p[i - 1]) or i + 1 < len(p) and inside(p[i + 1]):
            run.append(q)
        elif run:
            runs.append(run)
            run = []
    if run:
        runs.append(run)
    return [r for r in runs if len(r) > 1]


def in_ring(x, y, p):
    hit = False
    for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def merge(boxes):
    """Boxes that touch become one, so that nothing is drawn twice."""
    boxes = [list(b) for b in boxes]
    again = True
    while again:
        again = False
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]:
                    boxes[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                    del boxes[j]
                    again = True
                    break
            if again:
                break
    return boxes


def used_places(d):
    ids = []
    for s in d.get('stories') or []:
        for c in ((s.get('origin') or {}).get('chapters') or []) + (s.get('chapters') or []):
            ids += (c.get('at') or []) + (c.get('go') or [])
    for c in d.get('facts') or []:
        for t in c.get('trips') or []:
            ids += t[1:]
    return list(dict.fromkeys(ids))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    try:
        with open(os.path.join(folder, 'family.json'), encoding='utf-8-sig') as f:
            d = json.load(f)
    except FileNotFoundError:
        sys.exit(f'There is no family.json in {folder}')
    except json.JSONDecodeError as e:
        sys.exit(f'family.json is not valid JSON: line {e.lineno}, column {e.colno}: {e.msg}')
    ids, places = used_places(d), d.get('places') or {}
    if not ids:
        sys.exit('No story or fact names a place yet, so there is nothing to draw.')
    lost = [i for i in ids if i not in places]
    if lost:
        sys.exit('These places are used but not described in "places": ' + ', '.join(lost))
    at = {i: places[i].get('at') for i in ids}
    for i, a in at.items():
        if not (isinstance(a, list) and len(a) == 2 and all(isinstance(x, (int, float)) for x in a) and -180 <= a[0] <= 180 and -80 <= a[1] <= 83):
            sys.exit(f'{i}: "at" must be [longitude, latitude], two numbers without quotes, for instance [-58.38, -34.60]. Got {a}')

    lon0, lat0 = [(min(v) + max(v)) / 2 for v in zip(*at.values())]
    k = 100 * math.cos(math.radians(lat0))  # one unit is about 1.1 km in the middle of the map
    merc = lambda y: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(y) / 2)))
    m0 = merc(lat0)

    def path(points, closed, step):
        out, last = [], None
        for x, y in points:
            q = (round((x - lon0) * k / step) * step, round((m0 - merc(max(-84, min(84, y)))) * k / step) * step)
            if q != last:
                out.append(q)
                last = q
        if len(out) < (4 if closed else 2):
            return ''
        s = [f'M{out[0][0]:g} {out[0][1]:g}l']
        s.append(' '.join(f'{b[0] - a[0]:g} {b[1] - a[1]:g}' for a, b in zip(out, out[1:])))
        return ''.join(s) + ('z' if closed else '')

    def around(margin):
        w = {i: margin / max(.35, math.cos(math.radians(p[1]))) for i, p in at.items()}
        return merge([[p[0] - w[i], p[1] - margin, p[0] + w[i], p[1] + margin] for i, p in at.items()])

    def layer(name, boxes, closed, step, only=None):
        q, features = load(name)
        out = []
        for title, rings in features:
            if only is not None and title not in only:
                continue
            for bb, flat in rings:
                pts = None
                for b in boxes:
                    if bb[0] > b[2] or bb[2] < b[0] or bb[1] > b[3] or bb[3] < b[1]:
                        continue
                    pts = pts or decode(flat, q)
                    for run in ([clip_ring(pts, b)] if closed else clip_line(pts, b)):
                        out.append(path(run, closed, step))
        return ''.join(out)

    q, countries = load('countries-near')
    home = set()
    for i, (x, y) in at.items():
        best = None
        for title, rings in countries:
            for bb, flat in rings:
                if bb[0] - .3 <= x <= bb[2] + .3 and bb[1] - .3 <= y <= bb[3] + .3:
                    ring = decode(flat, q)
                    far = 0 if in_ring(x, y, ring) else min(math.hypot(a - x, b - y) for a, b in ring)
                    if best is None or far < best[0]:
                        best = (far, title)
        if best and best[0] < .4:  # a port can fall just outside the reduced coastline
            home.add(best[1])
        else:
            print(f'warning: {i} falls in the sea. Check that "at" is [longitude, latitude].')
    xs, ys = zip(*at.values())
    near, wide = around(NEAR), [[min(xs) - WIDE * 1.4, min(ys) - WIDE, max(xs) + WIDE * 1.4, max(ys) + WIDE]]
    m = {
        'frame': [round(lon0, 5), round(lat0, 5), round(k, 4)],
        'land': layer('countries-near', near, True, .5),
        'home': layer('countries-near', near, True, .5, home),
        'regions': layer('regions', near, False, 1, home),
        'rivers': layer('rivers', near, False, .5),
        'lakes': layer('lakes', near, True, .5),
        'world': layer('countries-far', wide, True, 2),
        'worldHome': layer('countries-far', wide, True, 2, home),
        'labels': d.get('mapLabels') or [],
        'places': at,  # so that build.py can tell when the map is out of date
    }
    if d.get('mapRivers'):  # the rivers the stories go along, drawn brighter: each point takes the line nearest to it
        q, features = load('rivers')
        lines, bright = [(bb, decode(flat, q)) for _, rings in features for bb, flat in rings], []
        for p in d['mapRivers']:
            near1 = [(min(math.hypot(a - p[0], b - p[1]) for a, b in pts), n) for n, (bb, pts) in enumerate(lines) if bb[0] - .5 < p[0] < bb[2] + .5 and bb[1] - .5 < p[1] < bb[3] + .5]
            if not near1 or min(near1)[0] > .5:
                print(f'warning: mapRivers: no river of the map is near {p}, so nothing was drawn brighter there')
            elif min(near1)[1] not in bright:
                bright.append(min(near1)[1])
        m['bright'], m['brightAt'] = ''.join(path(run, False, .5) for n in bright for b in near for run in clip_line(lines[n][1], b)), d['mapRivers']
    out = os.path.join(folder, 'map.json')
    with open(out, 'w', encoding='utf8') as f:
        json.dump(m, f, ensure_ascii=False, separators=(',', ':'))
    print(f'map.json: {os.path.getsize(out) // 1024} KB, {len(ids)} places, in', ', '.join(sorted(home)))


if __name__ == '__main__':
    main()
