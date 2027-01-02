"""The infilled former clothing store at Fulton and Lawrence."""
from art import brick, metal, glass, window

PLACE = dict(name="469 Fulton Street", group="building",
             at=[-73.98646917, 40.69131809], angle=0,
             replace=[[0, 0, 2, 2]], frame=350, view=[.5, -4.6, 10, 19.85, 48, -15])

W = (-7.3141, -5.0123)
TIP = (3.4631, -10.5477)
N = (4.2899, 11.1736)
RING = [W, TIP, (4.1345, 7.0926), N, (-.2108, 11.3412), (-.3111, 8.6418)]
iron = metal("413839")
bronze = metal("574440")
stone = "d4c2a6"
sill = "927058"


def build(m):
    front, side = m.wall(W, TIP), m.wall(TIP, N)
    # Cut back the acute point only at the entry.
    left, right = front.xy(front.length-2.35), side.xy(2.35)
    m.prism([W, left, right, *RING[2:]], 0, 3.08, bronze, cap=False)
    m.prism(RING, 3.08, 4.5, "483538", cap=False, bottom=True)
    m.prism(RING, 4.5, 8.26, stone, cap=False)
    m.prism(RING, 8.26, 21.1, brick("a18063"), cap="d6d1c5")
    for wall, count, lit_bays in [(m.wall(W, left), 5, {1}),
                                  (m.wall(left, right), 2, set()),
                                  (m.wall(right, side.xy(13.8)), 6, {0, 4})]:
        width = (wall.length-.3)/count
        assert width > .25
        for i in range(count):
            s = .15+(i+.5)*width
            pane = window("73949b") if i in lit_bays else glass("54727a")
            wall.panel(s, .19, width-.09, 2.78, pane)
            if m.detail:
                wall.box(s, 2.49, width-.05, .09, .07, bronze, .05)
                wall.box(s-width/2, .12, .065, .115, 2.92, iron, .05)
                if count == 2:
                    wall.box(s+(.29 if i == 0 else -.29), .85, .04, .14, .64, stone, .09)
        wall.box(wall.length/2, 0, wall.length, .14, .16, iron)

    for wall, spans in [(front, [5.35, 5.35]), (side, [5.12, 4.66, 3.92, 3.2, 2.55, 1.35])]:
        length = wall.length
        fascia = length if wall is front else 13.85
        wall.box(fascia/2, 3.08, fascia, .44, 1.39, "38272a", .12)
        if m.detail:
            for z in (3.09, 4.38):
                wall.box(fascia/2, z, fascia, .49, .06, bronze, .16)
        wall.box(length/2, 8.08, length, .39, .18, sill, .09)
        if m.detail:
            wall.box(length/2, 8.26, length, .54, .095, stone, .13)
        start = .72
        for i, span in enumerate(spans):
            s = start+span/2
            width = span-.58
            assert width > .45 and start+span <= length
            if wall is front or i < 3:
                wall.panel(s, 4.61, width, 2.66, glass("756c67"), .045)
                if m.detail:
                    for j in (-1, 1):
                        wall.box(s+j*width/2, 4.55, .11, .2, 2.83, sill, .075)
                        wall.panel(s+j*width*.24, 4.73, width*.45, 2.4,
                                   ("958578", "53616a")[(i+j//2)%2], .085)
            else:
                wall.panel(s, .06, width, 4.36, iron, .06)
                if m.detail:
                    for j in range(12):
                        wall.panel(s, .3+j*.33, width-.08, .065, bronze, .1)
            for level in range(4):
                z = 8.58+level*3.12
                # Masonry plugs replace the original multi-light factory sash.
                tint = "b99e80" if level == 0 else ("dac4a4", "d2b999")[(level+i)%2]
                if wall is side and i == 3:
                    tint = "79614f"
                wall.panel(s, z, width, 1.94, tint, .04)
                wall.box(s, z-.09, width+.08, .16, .09, sill, .04)
                if m.detail:
                    wall.panel(s, z+1.94, width, .08, "81634f", .055)
                    for edge in (-1, 1):
                        wall.panel(s+edge*(width/2-.035), z, .07, 1.94, "ae9073", .08)
            if i:
                wall.box(start, 8.36, .29, .2, 12.74, brick("957154"), .06)
                if m.detail:
                    wall.box(start, 8.4, .13, .22, 12.66, "b59473", .12)
            start += span
    escape(m, side)
    roof(m, side)


def escape(m, wall):
    for k in range(5):
        z = 4.54 if k == 0 else 8.48+(k-1)*3.12
        a, b = (9.85 if k in (1, 2) else 14.48), 17.99
        mid = (a+b)/2
        wall.box(mid, z-.14, b-a, 1.29, .14, iron, .61)
        wall.box(mid, z+.94, b-a, .07, .07, iron, 1.21)
        n = round((b-a)/(.24 if m.detail else .94))
        for i in range(n+1):
            wall.box(a+.04+(b-a-.08)*i/n, z, .045, .05, .95, iron, 1.21)
        for s in (a+.045, b-.045):
            wall.box(s, z+.94, .066, 1.18, .07, iron, .59)
            if m.detail:
                m.beam(wall.pt(s, z-.85), wall.pt(s, z-.1, 1.13), .049, iron, 4)
        if k:
            top = z+3.12
            for out in (1.22, 1.97):
                m.beam(wall.pt(14.6, z-.05, out), wall.pt(17.88, top, out), .079, iron, 4)
            if not m.detail:
                for i in range(6):
                    wall.box(14.6+3.28*i/6, z+3.12*i/6, .52, .82, .09, iron, 1.59)
            else:
                for i in range(15):
                    wall.box(14.6+3.28*i/15, z+3.12*i/15, .24, .8, .06, iron, 1.59)
                m.beam(wall.pt(14.6, z+.94, 1.97), wall.pt(17.88, top+.94, 1.97), .035, iron, 4)
                for i in range(6):
                    wall.box(14.6+3.28*i/5, z+3.12*i/5, .05, .05, .96, iron, 1.97)
    wall.box(17.88, 20.82, .4, 1.38, .2, iron, .65)


def roof(m, side):
    for a, b in zip(RING, RING[1:]+RING[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 21.1, w.length, .19, .36, sill, -.1)
    # Low plant along the party wall, narrow stair housing and corner aerials.
    party = m.wall(RING[-1], W)
    for s, width in [(6.35, 2.2), (12.3, 1.15)]:
        party.box(s, 21.1, width, 1.26, .79, metal("858177"), -.99)
        if m.detail:
            party.box(s, 21.89, width+.08, 1.32, .09, "bcb9ae", -.99)
            m.column(*party.xy(s, -.99), 21.98, .42, .06, iron, 10)
    side.box(19.03, 21.1, 3.54, 2.45, 1.17, "baaf9c", -2.44)
    if m.detail:
        side.box(19.03, 22.27, 3.68, 2.6, .13, metal("ddd8cd"), -2.44)
    side.box(2.84, 21.1, 1.79, 1.19, .48, iron, -1.04)
    for i in range(3):
        s = 2.19+i*.65
        side.box(s, 21.58, .09, .09, 2.18, iron, -.89)
        side.box(s, 22.04, .29, .25, 1.56, metal("dad4c8"), -.77)
