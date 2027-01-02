from art import brick, metal, glass, room_window

PLACE = dict(name="359 West 22nd Street", at=[-74.00113364, 40.74575458],
             angle=-28.761595, group="building", replace=[[0, 0, 2, 3]],
             view=[0, -9.8, 9, 21.05, 39, 35], frame=320)

iron = metal("302f32")
patina = metal("45625e")
edge = metal("759088")
stone = "ae8774"
shadow = "392f30"
F = -9.60069
R = 9.60127
plan = [(-2.92742, F), (2.92531, F), (2.92706, R), (-2.92568, R)]


def sash(m, wall, x, z, h, back):
    w = .94 if back else 1.04
    pane = room_window("516068" if z < 8 else "61747e", *wall.pt(x, z))
    wall.box(x, z-.06, w+.16, .08, h+.14, shadow, .04)
    wall.box(x, z, w, .02, h, pane, .085)
    wall.box(x, z-.12, w+.24, .19, .09, "895944" if not back else stone, .095)
    wall.box(x, z+h*.49, w+.02, .04, .065, iron, .105)
    if not m.detail:
        return
    wall.box(x, z+h+.08, w+.17, .07, .13, "a26049" if not back else "905e4c", .035)
    for s in (-1, 1):
        wall.box(x+s*(w/2-.022), z, .05, .04, h, iron, .103)
        if not back:
            wall.box(x+s*(w/2-.158), z, .024, .024, h, iron, .098)
    if not back:
        for a in (.14, h-.14):
            wall.box(x, z+a, w, .027, .028, iron, .1)
        if z < 1:
            for i in range(-4,5):
                wall.box(x+i*.11, z-.04, .026, .09, h+.09, iron, .116)


def entry(m, wall):
    x = 1.85
    wall.box(x, 2, 1.42, .13, 3.07, shadow, .065)
    wall.box(x, 2.08, 1.21, .02, 2.89, "50302a", .14)
    wall.box(x, 4.55, 1.08, .02, .33, glass("495457"), .16)
    for s in (-1, 1):
        a = x+s*.287
        wall.box(a, 2.89, .428, .02, 1.49, glass("344247"), .16)
        if m.detail:
            wall.panel(a, 2.23, .425, .5, "734635", .16)
            wall.box(x+s*.101, 2.94, .038, .065, .27, metal("cb9657"), .18)
            wall.box(x+s*.65, 2.04, .09, .13, 2.96, iron, .126)
    wall.box(x, 5.07, 1.55, .17, .16, "97533d", .085)
    # Landing and individual risers. The iron rake follows the tread noses.
    wall.box(x, 0, 1.8, 1.08, 2.04, stone, .54)
    for i in range(11):
        d = 1.08+.258*(i+.5)
        h = .17*(11-i)
        wall.box(x, 0, 1.8, .258, h, "9a7363", d)
        if m.detail:
            wall.box(x, h, 1.814, .278, .034, "c69d84", d+.01)
    for a in (1.04, 2.66):
        wall.box(a, 2.91, .064, 1.08, .06, iron, .54)
        m.beam(wall.pt(a, 2.94, 1.08), wall.pt(a, 1.07, 3.918), .044, iron, 6)
        for i in range(12):
            if m.detail or i in (0,5,11):
                wall.box(a, 1.99-i*.17, .047, .047, .96, iron, 1.08+i*.258-.02)
        wall.box(a, 2, .055, .055, .95, iron, .17)
    # Low area fence, with returns to the house and stair.
    wall.box(-1.04, 0, 3.68, .21, .19, stone, 3.54)
    for z in (.34, 1.12):
        wall.box(-1.04, z, 3.68, .05, .045, iron, 3.54)
        for a in (-2.84, .76):
            wall.box(a, z, .047, 3.51, .047, iron, 1.755)
    n = 28 if m.detail else 6
    for i in range(n+1):
        wall.box(-2.84+3.6*i/n, .18, .034, .034, 1.04, iron, 3.54)
    for a in (-2.84, .76):
        for i in range(1,n):
            wall.box(a, 0, .032, .032, 1.21, iron, 3.54*i/n)


def crown(m, wall):
    wall.box(0, 13.99, 5.84, .2, .1, edge, .1)
    wall.box(0, 14.09, 5.84, .16, .5, patina, .08)
    for x in (-1.85, 0, 1.85):
        wall.box(x, 14.18, 1.46, .02, .29, "304a49", .17)
        wall.box(x, 14.22, 1.36, .02, .21, patina, .19)
    for x in (-2.75, -.925, .925, 2.75):
        wall.box(x, 14.05, .21, .21, .54, edge, .24)
        wall.box(x, 14.32, .26, .23, .27, patina, .325)
    if m.detail:
        for i in range(24):
            wall.box((i-11.5)*.23, 14.49, .103, .14, .1, edge, .22)
    wall.box(0, 14.59, 5.84, .46, .13, patina, .23)
    wall.box(0, 14.72, 5.84, .54, .09, edge, .27)


def roof(m):
    for x in (-2.831, 2.831):
        m.box(x, 0, 14.8, .18, 19.2, .24, "b1a9a0", top="dad1c3")
    m.box(0, -9.49, 14.8, 5.48, .21, .24, edge)
    m.box(0, 9.49, 14.8, 5.48, .21, .18, "baafa2")
    m.box(1.54, -.78, 14.8, 2.08, 3.76, 1.98, "b6afa5")
    m.box(1.54, -.78, 16.78, 2.23, 3.91, .13, "ede6d7")
    m.box(1.51, -2.69, 14.8, .95, .06, 1.84, patina)
    for y in (4.75, 7.65):
        m.box(2.48, y, 14.8, .48, .82, 1.14, brick("955e4a"))
        m.box(2.48, y, 15.94, .58, .92, .11, stone)
        for dy in (-.21, .21):
            m.column(2.48, y+dy, 16.05, .15, .28, iron, 8)
    for y in (2.56, 5.34):
        m.column(1.36, y, 14.8, .12, .56, patina, 8)
        m.column(1.36, y, 15.36, .18, .09, edge, 8)


def build(m):
    m.prism(plan, 0, 14.8, brick("b66b50"), cap="ded9ca")
    front = m.wall((0,F),(1,F))
    rear = m.wall((0,R),(-1,R))
    front.box(0, 2.09, 5.84, .077, .075, "c69376", .0385)
    for wall in (front, rear):
        for z,h in ((.32,1.37),(2.62,2.36),(6.37,2.03),(9.57,1.78),(12.4,1.35)):
            for x in (-1.85, 0, 1.85):
                if wall is front and x > 1 and z < 3:
                    continue
                sash(m, wall, x, z, h, wall is rear)
    entry(m, front)
    crown(m, front)
    roof(m)
