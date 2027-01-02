"""449 West 22nd Street. The street runs along the negative Y edge."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="449 West 22nd Street", group="building",
             at=[-74.00324667, 40.74664355], angle=-29,
             replace=[[0, 0, 2, 3]], view=[0, -6.6, 8.4, 20.52, 55, 18])

# Preserve the shared vertices of the full-resolution city tile.
plan = [(-3.061, -8.457), (3.094, -8.475), (3.089, 5.457),
        (3.074, 8.45), (-3.082, 8.468)]
stone = ashlar("976f60")
trim = "c59479"
shade = "60443e"
iron = metal("302f36")
slate = "405063"
lead = metal("606b71")
sash = "292733"


def build(m):
    box = m.box
    m.prism(plan, 0, 2.85, "aa7964", cap=False)
    m.prism(plan, 2.85, 14.46, stone, cap=False)
    upper = [(-3.061, -7.61), (3.094, -7.63)] + plan[2:]
    m.prism(plan, 14.46, 17.51, brick("805951"), roof=upper, cap="d6d2c4")
    m.quad((-3.06, -8.50, 14.46), (3.09, -8.52, 14.46),
           (3.09, -7.67, 17.52), (-3.06, -7.65, 17.52), slate)

    def band(z, h, depth, paint):
        box(.016, -8.45-depth/2, z, 6.14, depth, h, paint)

    band(.1, .24, .12, shade)
    band(2.72, .13, .12, trim)
    band(13.57, .91, .06, "ae7150")
    band(14.4, .12, .19, iron)
    if m.detail:
        band(13.53, .065, .11, shade)
        for i in range(11):
            box(-2.91+i*.58, -8.53, 13.61, .025, .045, .76, "805440")
        # Staggered short slate courses across the inclined cheeks.
        for i in range(12):
            z = 14.58+i*.238
            for j in range(19):
                x = -2.96+j*.32+.16*(i%2)
                if abs(abs(x)-1.05) < .76:
                    continue
                y = -8.55+(z-14.46)*.278
                box(x, y, z, .285, .055, .052, "566777")

    def arc(x, y, z, r, rise, width, paint, fill=None):
        steps = 14 if m.detail else 8
        def point(i, w):
            t = pi*i/steps
            return (x+(r+w)*cos(t), y, z+(rise+w)*sin(t))
        for i in range(steps):
            a, b = point(i, 0), point(i+1, 0)
            m.quad(a, point(i, width), point(i+1, width), b, paint)
            if fill:
                m.tri((x, y, z), a, b, fill)

    def opening(x, z, w, h, y=-8.49, rear=False, dormer=False):
        sign = 1 if rear else -1
        pane = room_window("536676" if rear else "455563", x, y, z)
        box(x, y, z-.045, w+.16, .10, h+.11, sash)
        box(x, y+sign*.066, z, w, .055, h, pane)
        box(x, y+sign*.06, z-.145, w+.31, .25, .105, lead if dormer else trim)
        if not rear and not dormer:
            arc(x, y-.07, z+h, w/2, .105, .075, shade, sash)
        if m.detail:
            box(x, y+sign*.113, z+h*.49, w+.04, .055, .055, sash)
            for side in (-1, 1):
                box(x+side*(w/2+.045), y+sign*.079, z, .065, .108, h,
                    iron if dormer else shade)
            if not rear and z < 1:
                for i in range(5):
                    box(x+(i-2)*.165, y-.16, z, .033, .05, h, iron)
                box(x, y-.18, z+.42, w, .045, .043, iron)

    for x in (-1.94, .02):
        opening(x, .69, .9, 1.33)
        opening(x, 3.27, 1.0, 3.26)
    opening(2, 4.21, 1.0, 2.32)
    for x in (-1.94, .02, 2):
        opening(x, 7.66, .97, 2.06)
        opening(x, 11.03, .94, 1.74)
    for x in (-1.05, 1.05):
        box(x, -8.01, 14.62, 1.36, 1.06, 2.57, iron)
        opening(x, 14.87, .98, 2.01, -8.57, dormer=True)
        arc(x, -8.68, 17.01, .68, .22, .09, lead, iron)
        if m.detail:
            for s in (-1, 1):
                box(x+s*.63, -8.62, 16.82, .12, .22, .21, lead)
            box(x, -8.67, 17.13, .12, .15, .19, lead)
    box(.01, -7.72, 17.46, 6.14, .28, .15, iron)

    # The round-headed garden entrance replaces a high stoop.
    x = 2
    box(x, -8.54, .18, 1.59, .16, 2.57, shade)
    arc(x, -8.68, 2.74, .8, .85, .212, trim, iron)
    arc(x, -8.71, 2.74, .73, .78, .065, shade)
    box(x, -8.7, 3.49, .22, .23, .36, "dfaf8e")
    for s in (-1, 1):
        box(x+s*.9, -8.55, .13, .19, .25, 2.62, trim)
        box(x+s*.9, -8.61, 2.62, .29, .31, .15, "dcaa89")
        box(x+s*.328, -8.655, .21, .62, .085, 2.38, "6d3929")
        box(x+s*.328, -8.72, 1.03, .435, .06, 1.4, glass("354451"))
        if m.detail:
            box(x+s*.328, -8.72, .35, .4, .052, .53, "492722")
            box(x+s*.09, -8.79, 1.1, .045, .075, .31, metal("d39b53"))
    box(x, -8.93, .02, 1.83, .87, .18, "b39885")
    box(x, -10.56, .015, 1.56, 2.46, .07, "b5a18c")
    box(-.98, -10.27, .05, 4.0, 2.65, .24, "55493d")
    for i in range(8):
        box(-2.69+i*.466, -10.76, .29, .47, 1.04, .46+.1*(i%3),
            ("52653a", "657943", "425838")[i%3])
    for z in (.24, 1.04):
        box(-.98, -11.74, z, 4.11, .071, .065, iron)
    for i in range(25 if m.detail else 9):
        box(-3+i*(4.04/(24 if m.detail else 8)), -11.74, .08, .041, .05, 1.13, iron)

    # Quieter courtyard elevation and a pale membrane behind the mansard.
    for z in (.66, 3.74, 7.53, 10.91, 14.72):
        for x in (-1.91, .02, 1.95):
            opening(x, z, .95, 1.65 if z < 1 else 2, 8.50, rear=True)
    for x in (-2.96, 2.96):
        box(x, .4, 17.51, .19, 15.93, .21, "b6afa2")
    box(0, 8.34, 17.51, 6.08, .2, .21, "afa69b")
    box(1.41, -.26, 17.51, 1.25, 1.43, .24, lead)
    box(1.41, -.26, 17.75, 1.05, 1.24, .07, glass("677783"))
    box(-2.49, 3.86, 17.51, .77, 1.38, .77, brick("89594a"))
    box(-2.49, 3.86, 18.28, .87, 1.46, .18, "bda99a")
    if m.detail:
        box(1.41, -.26, 17.82, .05, 1.25, .04, lead)
    for y in (3.52, 4.17):
        m.column(-2.49, y, 18.46, .175, .06, iron, 8)
    if m.detail:
        for y in (-4.6, 5.8):
            m.column(2.32, y, 17.51, .123, .39, lead, 8)
