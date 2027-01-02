"""40 Main at Howard Alley. Local east looks out onto Main."""
from art import glass, metal, room_window

PLACE = dict(name="40 Main Street", at=[-73.99086352, 40.70280272],
             angle=-2.558, group="building", replace=[[0, 0, 3, 3]],
             view=[3.7, 0, 8.7, 20.65, 30, -123], detail=44, frame=320)

GOLD, OXIDE, BASE = "e8a237", "b74e35", "504748"
IRON, ZINC = metal("34393b"), metal("b9b9ae")
DECK = "807d76"
X, Y = 7.203, 3.448


def build(m):
    box = m.box
    # Three full-width CityGML steps, with the alley colour break above the podium.
    box(0, 0, 0, 2*X, 2*Y, 3.65, BASE, top=False, bottom=False)
    for left, right, height, paint in [(-X, -3.44, 8.2, GOLD),
                                       (-3.44, 1.63, 19.9, OXIDE),
                                       (1.63, X, 17.7, GOLD)]:
        box((left+right)/2, 0, 3.65, right-left, 2*Y, 4.37, GOLD,
            top=False, bottom=False)
        if height > 8.2:
            box((left+right)/2, 0, 8.02, right-left, 2*Y, height-8.2,
                paint, top=False, bottom=False)
        box((left+right)/2, 0, height-.18, right-left, 2*Y, .18, paint,
            top=DECK, bottom=False)

    front = m.wall((X, 0), (X, Y))
    alley = m.wall((0, Y), (-X, Y))
    rear = m.wall((-3.44, 0), (-3.44, -Y))

    def light(wall, s, z, w, h, color="709099", pane=None, split=False):
        assert w > .24 and h > .24
        pane = pane or room_window(color, *wall.pt(s, z))
        wall.panel(s, z, w, h, IRON, .025)
        wall.panel(s, z+.085, w-.16, h-.17, pane, .055)
        if m.detail:
            wall.box(s, z-.045, w+.04, .19, .065, ZINC, .05)
            if split:
                wall.panel(s, z+h*.62, w-.1, .07, IRON, .09)
            elif w > 1.1:
                wall.panel(s, z+.06, .055, h-.12, IRON, .09)

    # Dark shop surround, residential door and raised restaurant entrance.
    for s, w, z in [(-2.42, .99, .12), (-.14, 2.15, .93), (2.04, 1.42, .53)]:
        light(front, s, z, w, 3.09-z, "537680", split=True)
        if m.detail and s != -.14:
            front.box(s, z, w, .14, .22, IRON, .06)
            front.box(s-.32, 1.22, .047, .12, .39, ZINC, .14)
    light(alley, -6.49, .57, 1.16, 2.52, split=True)
    # Inclined access walk across the storefront, behind a rising handrail.
    a, b = -1.82, 1.29
    x = X+1.04
    m.quad((x,a,0), (x,b,0), (x,b,.53), (x,a,.055), "997f71")
    m.quad((X,a,.055), (X+1.04,a,.055), (X+1.04,b,.53), (X,b,.53), "cabfae")
    m.quad((X,a,0), (X+1.04,a,0), (X+1.04,a,.055), (X,a,.055), "997f71")
    box(X+.52, 2.22, 0, 1.04, 1.86, .53, "b19e8d")
    for i in range(5):
        s = a+(b-a)*i/3 if i < 4 else 3.1
        z = .055+.475*min(1, i/3)
        box(X+.98, s, z-.03, .06, .06, .99, ZINC)
    for dz in ([.95, .46] if m.detail else [.95]):
        m.beam((X+.98,a,dz+.055), (X+.98,b,dz+.53), .036, ZINC)
        m.beam((X+.98,b,dz+.53), (X+.98,3.1,dz+.53), .036, ZINC)

    for s in (-2.42, -.14, 2.04):
        light(front, s, 3.69, 1.05, 2.83, "95a7aa", split=True)
        if m.detail:
            front.panel(s, 3.79, .88, .35, IRON, .1)
            front.panel(s, 4.14, .89, .07, ZINC, .11)
    light(alley, -6.36, 3.73, 1.05, 2.77, split=True)
    for z in (7.52, 9.89, 12.32, 14.95):
        for s in (-2.2, -.27):
            light(front, s, z, 1.49, .56, "a4b6b8")

    # Wrap the four stacked panes around a projecting dark corner.
    box(6.72, 2.76, 7.26, 1.87, 2.06, 9.58, IRON)
    for z in (6.98, 16.84):
        box(6.37, 2.04, z, 2.91, 3.86, .28, IRON)
    for j in range(4):
        z = 7.41+j*2.39
        pane = room_window("74919a", 7.65, 2.76, z)
        for wall, s, w in [(m.wall((7.655,0),(7.655,4)), 2.76, 1.71),
                           (m.wall((7,3.79),(0,3.79)), .28, 1.5)]:
            wall.panel(s, z, w, 2.04, pane)
            if m.detail:
                wall.panel(s, z+1.54, w, .058, IRON, .07)
                wall.panel(s, z, .055, 2.04, IRON, .09)

    # Sparse alley slots, grilles, service door and rear exhaust riser.
    for s in (-4.53, -.78, 2.86):
        light(alley, s, 6.72, 1.45, .46)
    for z, h in [(4.62, 1.53), (8.53, 1.68), (12.53, .68), (16.66, .71)]:
        light(alley, 1.41, z, .85, h)
    light(alley, 5.4, .14, 1.3, 2.65, split=True)
    box(-5.4, Y+.42, 2.9, 1.89, 1.03, .38, "325a60")
    box(-3.84, Y+.24, 0, .73, .61, 18.84, metal("998f83"))
    m.column(-3.84, Y+.24, 18.84, .34, .25, IRON, 10)
    for z in (9.01, 12.21, 15.41):
        for s in (-1.79, 1.45):
            light(rear, s, z, 1.35, 1.85, split=True)
    if m.detail:
        for s, z in [(-2.62,6.64), (3.93,6.53), (-3.64,12.12)]:
            alley.box(s,z,.85,.29,.55,ZINC,.1)
            for i in range(4):
                alley.panel(s,z+.08+i*.12,.71,.06,IRON,.27)
        for z in range(3,19,3):
            box(-3.84, Y+.24, z, .79, .68, .085, IRON)
        for s in (-5.37, -2.65):
            alley.box(s, 4.62, .34, .28, .24, "e3dfcb", .12)
        for z in (7.11, 11.77):
            front.panel(-.73, z, 5.3, .036, "b87932")

    # Guard at the street terrace and low mechanical curbs on the upper roof.
    for i in range(6):
        box(7.04, -3.2+i*1.28, 17.7, .065, .065, .88, ZINC)
    for z in (18.52, 18.14):
        box(7.04, 0, z, .07, 6.49, .06, ZINC)
    for x in (-2.46, -1.13, .38):
        box(x, .49, 19.9, .98, 1.1, .43, "b6b2a6")
        if m.detail:
            m.column(x, .49, 20.33, .37, .05, IRON, 10)
            m.column(x, .49, 20.38, .13, .045, ZINC, 8)
        else:
            box(x, .49, 20.33, .58, .58, .095, IRON)
