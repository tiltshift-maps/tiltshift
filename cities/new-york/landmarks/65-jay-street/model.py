"""67 Jay, the narrow three-story north section of the former depot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="67 Jay Street", group="building",
             at=[-73.98640691, 40.70273597], angle=-2.697,
             replace=[[0, 0, 2, 2]], view=[-12.4, -.45, 6.3, 21.0, 30, 91],
             frame=320)

# Local X runs back from Jay. Survey rectangle +/-13.32 by +/-3.97.
# Match command 111 along the north, preserving the Jay building line.
front, step, rear = -13.32, 8.86, 13.32
north, south = 3.05, -3.97
iron = metal("423f41")
zinc = metal("87847d")
trim = "d2bfa4"
sash = metal("493837")


def build(m):
    jay = m.wall((front, north), (front, south))
    # Exposed party wall is pale painted masonry. The lower rear roof
    # ends independently of the longer building to the north.
    m.box(-1.70, -.46, 0, 21.12, 7.02, 4.12, "b5afa1", top=False)
    m.box(-2.23, -.46, 4.12, 22.18, 7.02, 7.48, brick("c6bfb1"), top="575858")
    m.box(11.09, -.46, 0, 4.46, 7.02, 7.96, brick("ad9e89"), top="777472")
    jay.panel(3.51, 4.12, 7.02, 7.48, brick("a9674e"))
    shop(m, jay)
    for floor, z in enumerate((4.95, 8.25)):
        for i, s in enumerate((1.25, 3.51, 5.77)):
            h = 1.98 if not floor else 1.84
            pane = room_window(("425360", "62717a", "394c56")[i], *jay.pt(s, z))
            jay.box(s, z-.06, 1.13, .10, h+.14, sash, .083)
            jay.panel(s, z, .93, h, pane, .15)
            jay.panel(s, z+h*.48, .95, .083, sash, .18)
            jay.box(s, z-.18, 1.33, .25, .13, trim, .11)
            jay.box(s, z+h+.09, 1.31, .19, .16, "854935", .09)
            if m.detail:
                jay.panel(s, z, .046, h, sash, .20)
                jay.box(s, z+h+.25, 1.43, .23, .064, "be8566", .105)
                for side in (-.50, .50):
                    jay.panel(s+side, z, .058, h, "ad907a", .17)

    # Projecting sheet-metal cornice with a bracketed frieze.
    for z, h, depth, color in [(10.87,.11,.19,iron), (10.98,.32,.15,"735446"),
                                (11.30,.12,.41,iron), (11.42,.18,.53,zinc),
                                (11.60,.30,.31,iron)]:
        jay.box(3.51, z, 7.02, depth+.08, h, color, (depth-.08)/2)
    if m.detail:
        for i in range(15):
            jay.box(.22+i*.47, 11, .13, .23, .30, iron, .245)
    escape(m, jay)
    roof(m)


def shop(m, w):
    stone = "d6cbb9"
    alu = metal("b9bbb2")
    # Side passage beside the rolling shutter and inset glass entrance.
    for a, b in [(0,.42), (5.40,7.02)]:
        w.box((a+b)/2, 0, b-a, 1.06, 4.12, stone, -.53)
    w.box(1.29, 0, 1.74, 1.06, .22, stone, -.53)
    w.box(4.515, 0, 1.77, 1.06, .22, stone, -.53)
    w.box(2.91, 3.57, 4.98, 1.06, .55, stone, -.53)
    w.box(2.895, 0, 1.47, 1.06, .06, "89847a", -.53)
    w.panel(2.895, .06, 1.47, 3.51, glass("32414c"), -1.02)
    w.panel(6.18, .02, 1, 2.54, iron)
    w.panel(6.18, .08, .88, 2.4, "786e66", .065)
    w.box(2.895, 3.61, 5.17, .36, .34, iron, .15)
    for s, width in [(1.29,1.74),(4.515,1.77)]:
        w.panel(s, .22, width, 3.35, glass("435965"))
        for edge in (s-width/2, s+width/2):
            w.box(edge, .22, .085, .13, 3.35, alu, .065)
        for z in (.96, 2.59, 3.48):
            w.panel(s, z, width-.09, .075, alu, .085)
    for s in (2.16,3.63):
        side = m.wall(w.xy(s), w.xy(s,-1.06)) if s < 3 else m.wall(w.xy(s,-1.06),w.xy(s))
        side.panel(.53, .22, 1.06, 3.35, glass("536568"))
        if m.detail:
            for z in (.96, 2.59):
                side.panel(.53, z, 1.06, .075, alu, .055)
    if m.detail:
        w.panel(2.895, 2.59, 1.47, .09, alu, -.98)
        w.box(3.4, .83, .05, .15, .62, alu, -.94)
        w.box(6.5, 1, .075, .1, .21, alu, .1)
        for i in range(4):
            w.panel(2.895, 3.67+i*.07, 4.92, .022, zinc, .35)


def escape(m, w):
    for z in (4.39, 7.73):
        w.box(2.30, z, 3.59, 1.07, .12, iron, .52)
        w.box(2.30, z+1.01, 3.59, .068, .067, iron, 1.02)
        n = 16 if m.detail else 6
        for j in range(n+1):
            w.box(.54+3.52*j/n, z+.12, .045, .045, .89, iron, 1.02)
        for s in (.54, 4.06):
            w.box(s, z+1.01, .064, 1, .067, iron, .51)
            m.beam(w.pt(s,z-.56), w.pt(s,z,1), .05, iron)
            if m.detail:
                for d in (.28,.53,.78):
                    w.box(s, z+.12, .045, .045, .89, iron, d)
    for s in (1.82,2.43):
        w.box(s, 4.50, .065, .07, 7.97, iron, .76)
        w.box(s, 11.69, .065, .8, .066, iron, .39)
    for i in range(24 if m.detail else 12):
        w.box(2.125, 4.68+i*(.33 if m.detail else .66), .61, .04, .046, iron, .76)


def roof(m):
    for a, b, z, h in [(front+.23,step,11.60,.30),(step,rear,7.96,.24)]:
        for y in (south+.11,north-.11):
            m.box((a+b)/2, y, z, b-a, .22, h, "796659", top="a49a89")
        m.box(b-.11, -.46, z, .22, 6.58, h, zinc)
    m.box(1.56, -.5, 11.6, 12.94, 6.16, .055, "424f48")
    for x, y, r, h in [(-10.6,1.94,.18,.66),(-7.3,-2.45,.12,.45)]:
        m.column(x,y,11.6,r,h,zinc,8)
        m.column(x,y,11.6+h,r+.06,.09,iron,8)
    if m.detail:
        for i in range(7):
            m.box(-12.65+i*1.08, -.46, 11.60, .043, 6.52, .026, "696966")
        for i in range(4):
            m.box(9.45+i, -.46, 7.96, .05, 6.5, .028, "908c84")
