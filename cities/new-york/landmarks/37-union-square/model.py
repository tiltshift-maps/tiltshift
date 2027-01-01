"""Union Square West, between the low shop and the brick loft."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="37 Union Square West", at=[-73.99084786, 40.73701148],
             angle=0, group="building", view=[11, -6, 14, 19.84, 38, -54],
             detail=52, replace=[[0, 0, 2, 2]])

# Near-collinear intermediate survey vertices retained on the long walls and rear.
PLAN = [(16.8486, -14.5256), (21.2681, -6.5212), (-7.8505, 9.5569),
        (-16.8486, 14.5252), (-18.2175, 12.0458), (-21.268, 6.5209),
        (-16.7302, 4.0153)]
BRONZE = metal("60483f")
EDGE = metal("947767")
DARK = metal("392e2c")
ZINC = metal("aaa9a1")


def build(m):
    m.prism(PLAN, 0, 23.84, brick("967367"), cap="bcbab0")
    front = m.wall(*PLAN[:2])
    rear = m.wall(PLAN[3], PLAN[5])
    mid = front.length / 2
    # The narrow bronze frame closes across the top with a squared return.
    front.panel(mid, 0, 9.14, 23.84, DARK)
    front.box(mid, 23.27, 9.14, .38, .57, BRONZE, .17)
    front.box(mid, 23.81, 9.14, .46, .09, EDGE, .18)
    for x, w in ((.29, .58), (3.22, .34), (5.92, .34), (8.85, .58)):
        front.box(x, 0, w, .36, 23.27, BRONZE, .16)
        if m.detail:
            front.panel(x-w/2+.044, 0, .055, 23.27, EDGE, .35)
            for z in (4.92, 9.56, 14.34, 18.76, 22.55):
                front.panel(x, z, w, .045, DARK, .36)

    for i, x in enumerate((1.815, 4.57, 7.325)):
        w = 2.36 if i == 1 else 2.47
        # Cream infill, paired lights and short vertical blades crossing each sill.
        for low, high in ((4.92, 6.55), (8.44, 11.43), (13.27, 16.03),
                          (17.84, 20.05), (21.89, 23.27)):
            front.box(x, low, w, .12, high-low, "efd8b5", .106)
        for j, (z, h) in enumerate(((6.55, 1.89), (11.43, 1.84),
                                    (16.03, 1.81), (20.05, 1.84))):
            color = ("435863", "607582", "93a8ae", "79929e")[j]
            pane = (window if (i, j) in ((0, 1), (2, 3)) else glass)(color)
            front.panel(x, z+.08, w-.09, h-.16, pane, .10)
            front.box(x, z-.68, .115, .16, h+1.36, DARK, .22)
            for line in (z, z+h-.085):
                front.box(x, line, w, .14, .085, BRONZE, .16)
            if m.detail:
                front.panel(x-.025, z-.66, .036, h+1.32, EDGE, .307)
                front.panel(x, z+.09, w-.1, .055, ZINC, .13)
                for side in (-1, 1):
                    front.box(x+side*(w/2-.026), z, .052, .09, h, DARK, .14)

        # Left lobby beneath a sea-green fascia, two taller retail bays.
        head = 2.94 if i == 0 else 4.92
        if i == 0:
            front.box(x, head, w, .18, 4.92-head, metal("75a5a3"), .17)
            front.box(x, head-.13, w, .69, .13, ZINC, .39)
        front.panel(x, .12, w-.09, head-.18, glass("365460"), .11)
        front.box(x, 0, w, .3, .12, ZINC, .17)
        front.box(x, 2.66, w, .12, .1, ZINC, .17)
        front.box(x, .12, .09, .12, head-.13, BRONZE, .17)
        if m.detail:
            for side in (-1, 1):
                front.panel(x+side*(w/2-.06), .12, .065, head-.18, EDGE, .21)
                if i != 1:
                    front.box(x+side*.16, .91, .04, .08, .63, ZINC, .24)
            if i:
                front.panel(x, 4.03, w, .08, BRONZE, .19)

    # Unadorned party walls. Secondary punched openings inferred at the back.
    for x in (1.52, 4.57, 7.62):
        for z in (6.55, 11.43, 16.03, 20.05):
            rear.panel(x, z, 1.62, 2, DARK)
            rear.panel(x, z+.1, 1.43, 1.8, room_window("596877", *rear.pt(x, z)), .08)
            if m.detail:
                rear.box(x, z-.08, 1.83, .19, .11, "b59e88", .07)
                rear.panel(x, z+1, 1.45, .08, DARK, .12)

    # Roof coordinates use positive distance back from the front wall.
    def roof(x, back, w, d, h, paint, z=23.84):
        front.box(x, z, w, d, h, paint, -back)

    for x in (.105, 9.035):
        roof(x, 21.77, .19, 43.52, .32, "927e70")
    for back in (.12, 43.41):
        roof(mid, back, 8.76, .2, .32, "927e70")
    roof(2.34, 38.7, 3.55, 6.32, 2.38, brick("826259"))
    roof(2.34, 38.7, 3.81, 6.56, .16, ZINC, 26.22)
    roof(7.12, 6.2, 3, 3.48, .37, DARK)
    for x in (6.48, 7.76):
        roof(x, 6.2, 1.1, 2.67, .92, ZINC, 24.21)
        for back in (5.63, 6.77):
            m.column(*front.xy(x, -back), 25.13, .41, .07, DARK, 10)
            if m.detail:
                m.column(*front.xy(x, -back), 25.2, .14, .05, ZINC, 8)
    for back in (24, 27, 30):
        roof(5.85, back, 1.95, 1.38, .28, "827f76")
        roof(5.85, back, 1.74, 1.18, .13, metal("adb8b6"), 24.12)
    if m.detail:
        roof(7.92, 19, .25, 22, .14, ZINC)
        for back in (12, 18, 34):
            m.column(*front.xy(.75, -back), 23.84, .19, .7, BRONZE, 8)
