"""Seventh at 23rd. X runs east along 23rd, Y uptown."""
from art import brick, metal, glass, room_window, window

PLACE = dict(name="225 Seventh Avenue (171 West 23rd Street)",
             at=[-73.99526422, 40.74417018], angle=-28.98, group="building",
             replace=[[0, 0, 2, 2]], view=[-1, -1, 7.4, 19.8, 50, 45])

iron = metal("353133")
sill = metal("503c39")
red = "b52827"
gold = "ffc32d"
masonry = brick("c97c69")
stone = "cbbba9"


def apartment(w, s, z, i, floor, detail):
    # Sashes share the room selection even where the lower light has an AC.
    width = 1.03 if i % 3 else .94
    tint = ("53616a", "798487", "45505c", "64727a")[(i + floor * 3) % 4]
    pane = room_window(tint, *w.pt(s, z))
    w.panel(s, z, width + .16, 2.05, iron, .035)
    w.panel(s, z + .09, width, 1.88, pane, .075)
    w.box(s, z - .14, width + .43, .22, .16, sill, .07)
    if not detail:
        return
    w.panel(s, z + 1.13, width, .07, iron, .11)
    w.box(s, z + 2.05, width + .31, .11, .21, brick("d88c74"), .025)
    for k in range(-3, 4):
        w.panel(s + k * .16, z + 2.06, .025, .19, "ab5b49", .11)
    if (i + 3 * floor) % 5 == 1:
        w.box(s, z + .06, .84, .36, .42, metal("635854"), .17)
        for k in range(4):
            w.panel(s, z + .12 + k * .085, .75, .04, iron, .38)
    elif (i + floor) % 4 == 0:
        for k in range(-2, 3):
            w.box(s + k * .22, z, .04, .06, .56, iron, .15)
        for h in (.25, .5):
            w.box(s, z + h, 1.09, .06, .045, iron, .16)


def shop(w, a, b, count, doors, fascia, lights, detail):
    span = (b - a) / count
    assert span > .48
    c = (a + b) / 2
    w.panel(c, .01, b - a, 3.87, iron, .045)
    w.box(c, 3.04, b - a, .69, .91, fascia, .32)
    for j in range(count):
        s = a + span * (j + .5)
        door = j in doors
        z = .19 if door else .61
        if door:
            w.panel(s, .08, span - .06, 2.43, red if fascia == gold else sill, .08)
        paint = window("916f48") if j in lights else glass("46515a")
        w.panel(s, z, span - .23, 2.41 - z, paint, .12)
        w.panel(s, 2.57, span - .17, .41, gold if door and fascia == gold else glass("788383"), .1)
        if detail:
            w.box(s - span / 2 + .04, .02, .075, .19, 3, iron, .085)
            if door:
                w.box(s + span * .26, .9, .055, .12, .43, stone, .16)
                w.box(s, .01, span - .07, .32, .085, stone, .15)
            else:
                w.panel(s, .68, span - .21, .25, "ce8639" if fascia == gold else sill, .16)
                w.box(s, 1.02, span - .1, .1, .06, red, .14)
    if detail:
        w.box(c, 3, b - a, .71, .04, iron, .32)
        w.box(c, 3.95, b - a, .7, .05, metal("82776a"), .32)


def build(m):
    # The back edge follows the three generated faces of the tall building.
    sw, se, nw = (-9.36, -6.78), (8.57, -6.78), (-9.36, 5.63)
    court = (2.74, .92)
    base = [sw, se, (8.55, 5.02), (14.42, 4.99), (14.42, 5.66),
            (9.19, 5.67), (-.79, 5.64), nw]
    m.prism(base, 0, 6.6, masonry, "89817b")
    body = [sw, se, (8.56, .92), court, (2.74, 5.65), (-.79, 5.64), nw]
    m.prism(body, 6.6, 13.6, masonry, "736b68")
    south, west = m.wall(sw, se), m.wall(nw, sw)
    for w, bays, start in [(west, (1.35, 3.64, 6.04, 8.55, 11.09), 0),
                           (south, (1.42, 4.15, 6.79, 9.54, 12.09, 14.48, 16.59), 5)]:
        for f in range(3):
            for j, x in enumerate(bays):
                apartment(w, x, 4.41 + 3.08*f + (.36 if w is west and j < 2 else 0),
                          j + start, f, m.detail)
        mid = w.length / 2
        w.box(mid, 13.6, w.length, .32, .58, masonry, -.16)
        w.box(mid, 14.18, w.length, .42, .11, stone, -.13)
        if m.detail:
            w.box(mid, 13.44, w.length, .16, .14, brick("b26a56"), .04)
            w.box(mid, 14.08, w.length, .35, .09, sill, -.145)
            for x in ([4.75] if w is west else [5.43, 13.27]):
                w.box(x, 4, .046, .065, 9.44, "ecd0ae", .03)

    shop(west, .06, 4.82, 4, [2], iron, [1], m.detail)
    shop(west, 4.82, 12.41, 6, [0, 5], gold, [2, 5], m.detail)
    shop(south, 0, 5.43, 4, [0], gold, [0, 2], m.detail)
    shop(south, 5.43, 11.64, 5, [4], iron, [3], m.detail)
    shop(south, 11.64, 13.29, 1, [0], metal("584039"), [], m.detail)
    shop(south, 13.29, 17.87, 4, [1], metal("445265"), [2], m.detail)
    m.box(-9.692, -7.112, 3.04, .664, .664, .91, gold)
    if m.detail:
        for x in (5.02, 11.97):
            m.wire(west.pt(x, 3.94, .63), west.pt(x, 4.82), .022, "52473a")
        south.box(10.9, 3.24, .19, 1.22, .85, iron, 1.22)
        for z in (3.39, 3.91):
            south.box(10.9, z, .09, 1.25, .065, sill, .65)

    # Light court above the low service wing.
    for w in (m.wall(body[2], court), m.wall(court, body[4])):
        for f in (1, 2):
            for j in (1.3, 3.57):
                apartment(w, j, 4.41 + 3.08*f, 14, f, m.detail)
        w.box(w.length/2, 13.6, w.length, .21, .49, masonry, -.105)
    m.box(5.55, 3.16, 6.6, 2.1, 1.27, .74, metal("aba49b"))
    m.column(5.55, 3.16, 7.34, .49, .12, iron, 10)

    # Surveyed raised surfaces, with a pale pyramidal cover on the terrace.
    m.box(-4.13, 3.27, 13.6, 5.36, 3.94, 4.3, brick("995c4c"), top="797574")
    m.box(5.99, -2.09, 13.6, 5.12, 5.97, 2.3, brick("a66855"), top="cbc7bc")
    for x, y, h in [(-4.13, 3.27, 17.9), (5.99, -2.09, 15.9)]:
        m.box(x, y, h-.11, 5.39 if x < 0 else 5.15, 3.97 if x < 0 else 6,
              .11, metal("9a9389"), top=False)
        m.box(x, y - (1.97 if x < 0 else 2.985), 13.6, 1.09, .12, 2.03, iron)
    for x in (-4.5, .11):
        for y in (-4.1, .65):
            m.box(x, y, 13.6, .14, .14, 1.82, sill)
    m.box(-2.19, -1.72, 15.4, 5, 5.24, .13, stone, top=False)
    corners = [(-4.69, -4.34), (.31, -4.34), (.31, .9), (-4.69, .9)]
    for p, q in zip(corners, corners[1:] + corners[:1]):
        m.tri((*p, 15.53), (*q, 15.53), (-2.19, -1.72, 16.2), "f5e8d4")
    for x, y in [(4.68, -.54), (6.74, -1.48), (5.53, -3.55)]:
        m.box(x, y, 15.9, 1.16, .96, .51, metal("958e85"))
        m.column(x, y, 16.41, .38, .1, iron, 10)
        if m.detail:
            for j in range(-2, 3):
                m.box(x, y+j*.115, 16.51, .55, .04, .025, stone)
    for y in (-4.7, -2.34, .04, 2.52, 4.56):
        m.box(-8.45, y, 13.6, .86, 1.54, .43, "935e47")
        m.box(-8.45, y, 14.03, .76, 1.42, .47, "596842")
        if m.detail:
            for dy in (-.46, .24):
                m.column(-8.45, y+dy, 14.5, .34, .31, "748353", 7, upper=.17)
