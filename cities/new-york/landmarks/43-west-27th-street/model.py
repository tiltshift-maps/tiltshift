"""Louis C. Maurer's narrow loft house, looking up from West 27th."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="43 West 27th Street", group="building",
             at=[-73.98985059, 40.7451973], angle=-28.983,
             view=[.16, -14.4, 15, 20.57, 25, 43], frame=340,
             replace=[[0, 0, 3, 4]])

# Retain the survey west edge. East joints follow the registered hotel skin.
plan = [(-3.598, -13.923), (3.922, -13.923), (3.926, -1.262),
        (2.376, -1.262), (2.378, 5.708), (3.928, 5.708),
        (3.930, 13.118), (3.920, 14.149), (-3.595, 14.149)]
stone = ashlar("d2bda3")
cream = "eddbc0"
shadow = "a18d7b"
iron = metal("39343a")
bronze = metal("514441")
zinc = metal("938f86")


def build(m):
    m.prism(plan, 0, 30.98, brick("a57660"), cap="837c76")
    # Full-depth returns bracket the four-light recessed center.
    def front(x, z, w, h, reach, paint, start=13.92):
        m.box(x, -start-reach/2, z, w, reach, h, paint)

    for x in (-3.05, 3.37):
        front(x, 0, 1.08, 30.98, .26, stone)
        front(x, 0, 1.09, .84, .32, "897a71")
        front(x, .84, 1.12, .12, .36, cream)
        front(x, 7.32, 1.14, .41, .38, cream)
        front(x, 23.16, 1.14, .44, .36, cream)
        if m.detail:
            front(x, 8.33, .78, 14.83, .06, "c4ae96", 14.18)
            for j in range(5):
                front(x-.4+.2*j, 23.22, .085, .31, .09, shadow, 14.28)
            for j in range(1, 10):
                front(x, .96+j*.61, 1.04, .024, .025, shadow, 14.18)

    # Narrow apartment door, display window and shop door with high transoms.
    front(.16, 0, 5.34, 4.48, .09, bronze)
    for x, w in ((-1.91, .97), (.1, 2.81), (2.01, 1.07)):
        front(x, .26, w, 2.65, .045, room_window("475054", x, -14, .26), 14.01)
        front(x, 3.08, w, .86, .065, glass("655f46"), 14.01)
        if m.detail:
            front(x, .08, w, .12, .07, iron, 14.01)
            front(x, 2.94, w, .08, .11, iron, 14.01)
            if w < 2:
                front(x+.32, 1, .05, .55, .09, "c3a877", 14.055)
    front(.16, 4, 5.34, .47, .24, iron)
    front(.16, 4.47, 5.34, .32, .28, stone)

    for i in range(8):
        sill = 4.79 + 3.20*i
        front(.16, sill, 5.34, 2.39, .065, bronze)
        for j in range(4):
            x = .16+(j-1.5)*1.30
            pane = room_window(("53606a", "64717a", "505d66")[(j+i)%3], x, -14, sill)
            front(x, sill+.08, 1.16, 2.22, .035, pane, 13.985)
            front(x, sill+1.31, 1.16, .095, .06, iron, 14.02)
            if m.detail:
                front(x, sill+2.19, 1.16, .065, .07, bronze, 14.02)
                for edge in (-.56, .56):
                    front(x+edge, sill+.09, .04, 2.10, .035, bronze, 14.02)
        for x in (-1.14, .16, 1.46):
            front(x, sill, .115, 2.39, .15, bronze, 13.985)
            if m.detail:
                front(x, sill, .045, 2.39, .045, "96877a", 14.135)
        z = sill+2.39
        front(.16, z, 5.34, .81, .23, stone)
        if i not in (0, 5, 7):
            front(.16, z+.68, 5.46, .13, .35, cream)
            if m.detail:
                for j in range(4):
                    x = .16+(j-1.5)*1.3
                    front(x, z+.1, 1.20, .49, .035, shadow, 14.15)
                    front(x, z+.15, 1.10, .39, .04, "c3ab93", 14.185)
        # Rear apartment windows facing the block interior.
        for x in (-2.45, -.94, 1.04, 2.58):
            m.box(x, 14.18, sill+.12, 1.03, .07, 1.94,
                  room_window("51606a", x, 14.15, sill))
            if m.detail:
                m.box(x, 14.245, sill+1.12, 1.04, .06, .08, bronze)
                m.box(x, 14.235, sill, 1.19, .19, .12, stone)
                m.box(x, 14.205, sill+2.06, 1.17, .13, .15, shadow)

    # Eared architrave with a faceted central keystone and flanking scrolls.
    front(.16, 7.18, 7.45, .42, .39, stone)
    front(.16, 7.6, 7.48, .13, .52, cream)
    front(.16, 7.73, 7.50, .18, .64, cream)
    front(.16, 7.01, .51, .67, .24, cream, 14.31)
    if m.detail:
        for j in range(34):
            front(-3.47+j*.22, 7.47, .115, .13, .095, cream, 14.31)
        for side in (-1, 1):
            for j in range(3):
                front(.16+side*(.34+j*.17), 7.13+j*.1, .16, .28, .19, cream, 14.31)
        front(.16, 7.16, .30, .39, .055, shadow, 14.55)

    for z in (23.53, 30.02):
        front(.16, z, 7.46, .29, .43, bronze)
        front(.16, z+.29, 7.50, .16, .65, iron)
    front(.16, 30.47, 7.50, .32, 1.08, bronze)
    front(.16, 30.79, 7.50, .19, 1.17, iron)
    for j in range(8):
        x = -3.2+j*.96
        front(x, 30.06, .23, .41, .54, iron, 14.35)
        if m.detail:
            front(x, 29.88, .20, .18, .38, bronze, 14.18)
            front(x, 30.33, .35, .14, .32, "826f61", 14.62)

    escape(m)
    roof(m)


def escape(m):
    m.box(1.84, -14.70, 4.64, 3.56, 1.32, .15, iron)
    for x in (.14, 1.84, 3.54):
        m.wire((x, -15.29, 4.65), (x, -14.04, 3.84), .055, iron)
        m.wire((x, -15.32, 4.77), (x, -15.32, 5.91), .04, iron)
        m.wire((x, -15.32, 5.91), (x, -14.06, 5.91), .035, iron)
    m.wire((.14, -15.32, 5.91), (3.54, -15.32, 5.91), .04, iron)
    for y in (-15.28, -14.61):
        m.wire((-3.25, y, 3.74), (1.84, y, 4.76), .087, iron)
        m.wire((-3.25, y, 4.34), (1.84, y, 5.36), .032, iron)
        for i in range(6):
            x, z = -3.25+i*1.018, 3.74+i*.204
            m.wire((x, y, z), (x, y, z+.6), .027, iron)
    if m.detail:
        for i in range(20):
            m.box(-3.13+i*.25, -14.945, 3.76+i*.05, .19, .67, .046, iron)
        for i in range(1, 20):
            m.wire((.14+i*.17, -15.32, 4.79), (.14+i*.17, -15.32, 5.91), .018, iron)


def roof(m):
    # Low coping returns around the court, then an open terrace at the back.
    for a, b in zip(plan, plan[1:]+plan[:1]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, 30.98, wall.length, .17, .23, zinc, out=-.09)
    m.box(-1.95, -.18, 30.98, 2.88, 5.58, 2.95, brick("967060"), top="c3b9a8")
    m.box(-.46, .25, 31.06, .1, 1, 2.06, iron)
    m.box(2.86, 10.64, 30.98, .84, 1.16, 2.17, brick("ae775b"))
    m.box(2.86, 10.64, 33.15, 1, 1.32, .19, cream)
    m.box(.05, 8.05, 30.98, 5.32, 9.74, .14, "b79880")
    if m.detail:
        for i in range(21):
            m.box(-2.45+.25*i, 8.05, 31.12, .026, 9.68, .012, "907560")
    for x in (-2.95, 2.99):
        for y in (4.6, 7.55, 12.25):
            m.box(x, y, 30.98, .65, 1.85, .55, bronze)
            m.box(x, y, 31.53, .55, 1.7, .38, "65704b")
    m.box(-.76, 11.4, 31.12, .78, 1.95, .66, cream)
    for x in (-1.74, .22):
        m.box(x, 11.4, 31.12, .52, 2.1, .41, "806455")
    for x in (-3.28, 3.57):
        m.wire((x, 3, 32.14), (x, 13.65, 32.14), .04, iron)
        for i in range(7):
            y = 3+i*1.775
            m.wire((x, y, 30.98), (x, y, 32.14), .036, iron)
    m.wire((-3.28, 13.65, 32.14), (3.57, 13.65, 32.14), .04, iron)
    for x in (-1.6, .15, 1.9):
        m.wire((x, 13.65, 30.98), (x, 13.65, 32.14), .036, iron)
    for x, y in [(-1.9, -10), (.19, -10), (2.3, -10), (2.3, -6.9), (1.14, -.12)]:
        m.box(x, y, 30.98, 1.48, 2.38, .86, zinc, top="cbc5b9")
        if m.detail:
            for dy in (-.55, .55):
                m.column(x, y+dy, 31.84, .45, .06, iron, 10)
                m.column(x, y+dy, 31.90, .17, .04, zinc, 8)
    m.box(-2.17, -5.6, 30.98, .68, 5.24, .48, "b6ac9e")
