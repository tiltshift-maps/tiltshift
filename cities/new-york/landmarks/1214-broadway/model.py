"""Broadway and West 30th. Metres from the surveyed footprint centroid."""
from art import brick, metal, glass, room_window, ashlar

PLACE = dict(name="1214–1216 Broadway", at=[-73.98812456, 40.74646391],
             group="building", view=[-5, 5, 7, 19.81, 44, 139], frame=405,
             replace=[[0, 0, 3, 3]])

# Counterclockwise from the east end of West 30th. Combine straight runs.
PLAN = [(20.9398, -1.5632), (-16.7809, 19.7052), (-18.857, 18.6204),
        (-20.6469, 4.9967), (.652, -6.7603), (-3.092, -13.5412),
        (10.2577, -20.9102)]
BUFF = brick("c8ad8c")
STONE = ashlar("e8d4b0")
IRON = metal("342e30")
DARK = "26262a"
RED = "a22c2a"


def canopy(m, w, x, z, width):
    a, b = x-width/2, x+width/2
    p, q = w.pt(a, z, .12), w.pt(b, z, .12)
    r, s = w.pt(b, z-.32, .96), w.pt(a, z-.32, .96)
    m.quad(s, r, q, p, RED)
    w.panel(x, z-.47, width, .15, "812329", .96)
    m.tri(p, s, w.pt(a, z-.47, .12), RED)
    m.tri(q, w.pt(b, z-.47, .12), r, RED)


def pier(m, w, x, width, crown):
    w.box(x, 4.45, width, .27, 11.72, BUFF, .09)
    w.box(x, 4.48, width*.91, .33, .55, STONE, .14)
    w.box(x, 14.36, width*.74, .37, 2.05, STONE, .14)
    if m.detail:
        for side in (-1, 1):
            w.box(x+side*width*.24, 14.87, .085, .19, 1.39, "cbb48e", .29)
        w.box(x, 5.03, width*.37, .29, .52, STONE, .15)
        w.box(x, 14.15, width*.29, .27, .88, STONE, .16)
    if crown:
        w.box(x, 16.41, width*.65, .36, .21, "f6e6c9", .14)


def street(m, w, spans, shades, lobby=None, corner=False):
    length = w.length
    w.box(length/2, 3.92, length, .28, .52, IRON, .08)
    w.box(length/2, 4.44, length, .49, .14, STONE, .13)
    w.box(length/2, 16.03, length, .35, .16, STONE, -.027)
    widths = [.57 if i in (0, len(spans)) else .69 for i in range(len(spans)+1)]
    x0 = 0
    for i, span in enumerate(spans):
        if not corner:
            pier(m, w, x0+(.285 if i == 0 else 0), widths[i], i in shades)
        x1 = x0+span
        left = x0+(.57 if i == 0 else .345)
        right = x1-(.57 if i == len(spans)-1 else .345)
        x, width = (left+right)/2, right-left
        count = 1 if corner or span < 2.6 else 4
        for row, z in enumerate((4.64, 7.99, 11.34)):
            shade = ("45525a", "586268", "495860")[(row+2*i) % 3]
            w.panel(x, z, width, 2.62, DARK, .04)
            w.panel(x, z+.095, width-.16, 2.42,
                    room_window(shade, *w.pt(x, z)), .083)
            for j in range(1, count):
                w.panel(left+j*width/count, z+.04, .115, 2.54, IRON, .127)
            w.panel(x, z+1.56, width-.06, .092, IRON, .14)
            if m.detail:
                w.box(x, z-.015, width, .26, .085, STONE, .085)
                w.box(x, z+2.62, width, .19, .085, "a38868", .043)
            if i in shades:
                canopy(m, w, x, z+2.77, width+.18)
        if m.detail and count == 4:
            # Alternating recessed spandrel panels, soldiers and attic fluting.
            for j in (-1, 1):
                u = x+j*width*.32
                w.panel(u, 7.43, width*.25, .39, "a08468", .054)
                w.panel(u, 7.49, width*.25-.12, .27, STONE, .096)
            for j in range(9):
                u = left+(j+.5)*width/9
                w.panel(u, 10.76, .058, .51, "997e65", .06)
                w.box(u, 14.28, .105, .145, 1.57, "d9c09e", .058)
                w.panel(u, 15.42, .2, .18, STONE, .147)
        # Black shop portals and a narrower entry to the upper offices.
        door = i == lobby or corner
        center = (x0+x1)/2
        w.panel(center, .01, span, 3.88, DARK, .038)
        w.panel(center, .15, span-.45, 3.03,
                room_window("547077", *w.pt(center, .15)), .085)
        w.panel(center, 3.22, span-.37, .64, "ddd6c6" if i in shades or corner else IRON, .094)
        divisions = 2 if corner or span < 3 else 4 if door else 3
        for j in range(1, divisions):
            w.panel(x0+.225+(span-.45)*j/divisions, .14, .073, 3.06, IRON, .13)
        if door:
            w.panel(center, 2.56, span-.4, .13, IRON, .15)
            if not corner:
                canopy(m, w, center, 3.24, 2.48)
            if m.detail:
                for j in (-1, 1):
                    w.box(center+j*.12, .94, .045, .15, .64, metal("d6b26d"), .14)
        if m.detail:
            w.box(x0+.12, 0, .24, .29, 3.91, IRON, .095)
            w.box(center, 3.85, span, .31, .066, metal("c29b60"), .14)
        x0 = x1
    if not corner:
        pier(m, w, length-.285, widths[-1], False)


def roof(m):
    # Registered CityGML east to west shoulders and raised lift motor room.
    north = [(5.29, -.12), (3.23, 1.01), (-1.71, 3.76), (-3.96, 5.01)]
    south = [(3.04, -4.18), (.98, -3.05), (-3.96, -.30), (-6.21, .95)]
    for i in range(3):
        high = 22 if i == 1 else 19.6
        ring = [north[i], north[i+1], south[i+1], south[i]]
        m.prism(ring, 15.43, high, "aba196", "ede7d9")
        if m.detail:
            for w in m.walls(ring):
                w.box(w.length/2, high-.22, w.length, .15, .18, metal("d4cec2"))
    w = m.wall(north[1], north[2])
    w.box(1.42, 15.43, 1.25, .16, 2.28, IRON, .04)
    w.panel(3.93, 17.6, 1.77, 1.15, DARK, .067)
    if m.detail:
        for j in range(5):
            w.panel(3.93, 17.7+.2*j, 1.69, .065, "a69c90", .11)

    # Distances along the 30th Street wall, positive offsets toward the street.
    edge = m.wall(*PLAN[:2])
    edge.box(14.4, 15.43, 10.7, 10.3, .09, "978579", -6.4)
    for j in range(3):
        edge.box(13+j*1.6, 15.52, 1.35, 1, .52, "736254", -9.8)
        edge.box(13+j*1.6, 16.04, 1.21, .89, .35, "526752", -9.8)
    for x, d, size in [(35, 9.1, 4), (30.8, 10.8, 2.15), (7.3, 14, 2.6)]:
        edge.box(x, 15.43, size+.34, 2.79, .3, "807971", -d)
        edge.box(x, 15.73, size, 2.55, 1.04, metal("bab7ad"), -d)
        if m.detail:
            for j in range(6):
                edge.box(x, 16.77, size-.28, .19, .08, "676867", -d-1+j*.4)
    if m.detail:
        for x in (5, 8, 29, 37):
            m.column(*edge.xy(x, -6), 15.43, .25, .83, metal("736e68"), 8)


def build(m):
    m.prism(PLAN, 0, 15.43, BUFF, "c6c1b6")
    walls = list(m.walls(PLAN))
    for w in walls:
        w.box(w.length/2, 15.43, w.length, .26, .6, BUFF, -.13)
    for w in walls[3:]:
        w.box(w.length/2, 16.03, w.length, .26, .17, "988479", -.13)
    long, bevel, short = walls[:3]
    street(m, long, [long.length/8]*8, {1, 6}, 4)
    street(m, bevel, [bevel.length], set(), corner=True)
    street(m, short, [5.8, 2.13, short.length-7.93], {2}, 2)
    # Blank wrap over the corner. The commercial artwork changes.
    # Miter the two outside corners so there is no gap in the fascia.
    outer = [long.xy(long.length-5.4, .43), long.xy(long.length+.227, .43),
             short.xy(-.214, .43), short.xy(5.8, .43)]
    inner = [long.xy(long.length-5.4, .025), PLAN[1], PLAN[2], short.xy(5.8, .025)]
    band = outer+inner[::-1]
    m.prism(band, 7.28, 7.4, IRON, cap=False, bottom=True)
    m.prism(band, 7.4, 11.4, "c4b6ac")
    roof(m)
