"""182 Ninth Avenue. Local +X runs from the shop to the rear terrace."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="182 Ninth Avenue", at=[-74.00189464, 40.74527035],
             angle=-28.90117, group="building", view=[-6, 0, 7.8, 20.55, 62, 132],
             replace=[[0, 0, 1, 1]])

F, R, W = -9.066, 4.51, 3.758
stone = ashlar("ceaa96")
iron = metal("303139")
sash = "372e30"


def avenue(m, w):
    # Stone facing built around the sash pockets, jambs back to the core.
    def block(s, z, width, h, paint=stone):
        w.box(s, z, width, .19, h, paint, -.095)

    base = 3.38
    for i, (z, h) in enumerate(((3.99, 2.37), (7.64, 2.17), (10.99, 1.88))):
        block(0, base, 2*W, z-base)
        for s, width in ((-3.374, .768), (-1.21, 1.28), (1.21, 1.28), (3.374, .768)):
            block(s, z, width, h)
        for j, s in enumerate((-2.42, 0, 2.42)):
            tint = ("84999a", "627985", "93a7a3")[(i+2*j)%3]
            w.panel(s, z, 1.14, h, sash, -.164)
            w.panel(s, z+.075, 1.0, h-.15, room_window(tint, *w.pt(s, z)), -.13)
            w.box(s, z+h*.5-.048, 1.05, .075, .096, sash, -.087)
            if m.detail:
                for u in (-.166, .166):
                    w.panel(s+u, z+.075, .032, h-.15, sash, -.08)
                for t in (.25, .75):
                    w.panel(s, z+h*t, 1, .033, sash, -.08)
                w.box(s, z-.055, 1.19, .245, .06, "b59280", -.08)
        base = z+h
    block(0, base, 2*W, 13.76-base)
    block(0, 13.76, 2*W, .94, ashlar("ae7862"))
    w.box(0, 14.61, 2*W, .31, .11, "926552", -.04)
    w.box(0, 3.34, 2*W, .34, .09, "dfc3ac", -.05)

    # Shop occupies the left portion. The separate lobby is on the right.
    block(0, 2.89, 2*W, .49)
    for s, width in ((-3.58, .356), (2.41, .23), (3.61, .296)):
        block(s, 0, width, 2.89)
    for s in (-2.23, 1.13):
        w.box(s, .04, 2.34, .2, 2.85, "24232b", -.07)
        w.panel(s, .66, 2.13, 1.64, glass("445963"), .05)
        w.box(s, .55, 2.35, .27, .09, iron, .035)
        for d in (-.55, .55):
            w.panel(s+d, 2.43, 1.01, .34, glass("364650"), .05)
            if m.detail:
                w.panel(s+d, .13, .98, .35, "39373c", .055)
                w.panel(s+d, .17, .9, .27, "24232b", .08)
    for s, paint in ((-.55, "201e27"), (2.995, "695044")):
        w.panel(s, 0, 1.06, 2.89, paint, -.15)
        w.panel(s, .71, .72, 1.54, room_window("736e61", *w.pt(s, .71)), -.106)
        w.panel(s, 2.41, .8, .38, glass("998c76"), -.106)
        w.box(s, .02, 1.04, .38, .09, "ad9f8e", -.01)
        if m.detail:
            for d in (-.2, .2):
                w.panel(s+d, .22, .29, .36, "463d39", -.105)
            w.box(s-.39, .95, .045, .085, .27, metal("c89959"), -.055)
    if m.detail:
        for s in (-2.93, .21, 1.92):
            w.box(s, 0, .43, .43, .45, iron, .33)
            m.column(*w.xy(s, .33), .45, .29, .34, "536b39", 8, upper=.21)


def build(m):
    body = brick("996d5b")
    m.box((F+.19+R)/2, 0, 0, R-F-.19, 2*W, 14.7, body, top="736d67", bottom=False)
    m.box((R+9.066)/2, 0, 0, 9.066-R, 2*W, 4.5, body, top="88817a", bottom=False)
    avenue(m, m.wall((F, 0), (F, -1)))
    rear = m.wall((R, 0), (R, 1))
    for z in (4.64, 7.66, 10.98):
        for s in (-2.35, 0, 2.35):
            door = z < 5 and s == -2.35
            sill = z if door else z+.33
            h = 2.36 if door else 1.79
            rear.panel(s, sill, 1.34, h, sash)
            rear.panel(s, sill+.08, 1.18, h-.16, room_window("647a81", *rear.pt(s, sill)), .07)
            if m.detail:
                rear.panel(s, sill+.08, .056, h-.16, sash, .1)
                rear.box(s, sill-.07, 1.43, .2, .1, "b79b85", .04)

    # Two outdoor levels, with a recessed upper rail behind the plain fascia.
    for x, length, b, z in ((-7.94, 9.28, 3.38, 14.7), (4.52, 4.22, 3.42, 4.5)):
        shade = 2.76 if z > 10 else 0
        if shade:
            m.box(x+shade/2, 0, z, shade, b*2, .1, "746458", bottom=False)
        m.box(x+(length+shade)/2, 0, z, length-shade, b*2, .1, "99816d", bottom=False)
        for y in (-b, b):
            m.box(x+length/2, y, z+.99, length, .07, .07, iron)
            for i in range(7):
                m.box(x+length*i/6, y, z+.1, .055, .055, .89, iron)
        for end in ((x,) if z > 10 else (x+length,)):
            m.box(end, 0, z+.99, .07, b*2, .07, iron)
            for i in range(-4, 5):
                m.box(end, b*i/5, z+.1, .05, .05, .89, iron)
        if m.detail:
            for i in range(1, int(length/.32)):
                m.box(x+i*.32, 0, z+.1, .023, b*2, .022, "746353", bottom=False)
    for y in (-3.66, 3.66):
        m.box((F+R)/2, y, 14.7, R-F, .19, .27, "886658", top="c4b7a7")
        m.box(6.79, y, 4.5, 4.55, .19, .23, "8a7363")
    m.box(2.84, -2.09, 14.7, 2.65, 2.26, 2.27, "897969")
    m.box(2.84, -2.09, 16.97, 2.79, 2.4, .13, metal("b8b5aa"))
    m.wall((1.515, -2), (1.515, -3)).panel(0, 14.75, .92, 1.98, iron)
    for y in (.13, 1.43, 2.73):
        m.box(3.31, y, 14.7, 1.26, .99, .84, metal("b9b6aa"))
        m.column(3.31, y, 15.54, .37, .06, iron, 10)
        if m.detail:
            m.column(3.31, y, 15.6, .11, .04, metal("908e83"), 8)
