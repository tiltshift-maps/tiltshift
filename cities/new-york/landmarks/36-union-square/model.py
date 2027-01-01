"""36 Union Square East. Local X runs down East 16th toward Irving Place."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="36 Union Square East", at=[-73.98889187, 40.73602114],
             angle=-29.059429, group="building", replace=[[0, 0, 4, 4]],
             view=[0, -2, 11, 19.02, 46, 77])

# Split the municipal outline along the stepped back of the apartment floors.
BACK = [(23.108, -4.414), (19.45, -4.414), (19.45, 5.45),
        (12.18, 5.45), (12.18, 6.89), (-14.65, 6.89), (-14.65, 11.441)]
HIGH = [(-22.497, -14.956), (5.836, -14.956), (23.108, -14.956),
        *BACK, (-22.498, 11.441), (-22.498, 4.898)]
LOW = [*BACK[:0:-1], (22.525, -4.414), (22.525, 13.978), (15.336, 13.978),
       (15.336, 15.254), (-18.115, 15.254), (-22.322, 15.254),
       (-22.322, 11.532), (-22.322, 11.441)]
IRON = metal("333234")
SILL = "dfcfb9"
COPING = metal("97897e")


def escape(m, wall, s):
    # Open fronts and returns with paired stair stringers between each pair of decks.
    for i in range(6):
        z = 4.12 + i*2.87
        wall.box(s, z, 4.35, 1.02, .13, IRON, .5)
        wall.box(s, z+.99, 4.35, .07, .075, IRON, .99)
        for d in (-2.13, 2.13):
            wall.box(s+d, z+.12, .075, .075, .88, IRON, .99)
            if m.detail:
                wall.box(s+d, z+.99, .065, 1, .075, IRON, .5)
        if m.detail:
            for j in range(-8, 9):
                wall.panel(s+j*.237, z+.12, .047, .88, IRON, 1)
        if i:
            for depth in (.84, .25):
                def p(x, h):
                    return wall.pt(s+x, z+h, depth)
                m.quad(p(-1.26, -2.87), p(-1.09, -2.87),
                       p(1.26, .04), p(1.09, .04), IRON)
            if m.detail:
                for j in range(1, 12):
                    wall.box(s-1.17+j*.195, z-2.87+j*.239, .23, .6, .055, IRON, .55)


def apartments(m, wall, bays, bands=()):
    for i in range(6):
        z = 4.86 + 2.87*i
        for j, bay in enumerate(bays):
            s, wide = abs(bay), bay > 0
            w = 1.94 if wide else .92
            pane = room_window(("506174", "677783", "465563")[(2*j+i+j*i)%3],
                               *wall.pt(s, z))
            wall.panel(s, z, w, 1.76, IRON, .03)
            wall.panel(s, z+.08, w-.16, 1.6, pane, .062)
            if wide:
                wall.panel(s, z+.06, .09, 1.64, IRON, .094)
            if m.detail:
                wall.panel(s, z+.84, w-.12, .075, IRON, .1)
                if not any(a < s < b for a,b in bands):
                    wall.panel(s, z-.09, w+.14, .1, SILL, .07)
                if wide and (i*7+j*3)%11 < 3:
                    wall.box(s-.45, z-.41, .76, .21, .38, "766e62", .1)
                    wall.panel(s-.45, z-.34, .62, .21, IRON, .22)
        for a,b in bands:
            wall.panel((a+b)/2, z-.1, b-a, .11, SILL, .08)
            if i == 5:
                wall.panel((a+b)/2, z+1.76, b-a, .11, SILL, .08)


def shop(m, wall, a, b, color, door=False):
    s, w = (a+b)/2, b-a
    wall.panel(s, .04, w, 3.94, "514d48")
    wall.panel(s, .24, w-.28, 3.04, glass("355161"), .075)
    if door:
        wall.panel(s, .05, 1.86, 2.78, window("526372") if color == "443a32" else glass("223843"), .11)
    for x in (-.96, 0, .96):
        wall.panel(s+x, .07, .075, 3.22, "bbb6a9", .14)
    wall.box(s, 3.29, w-.04, .32, .64, color, .15)
    if m.detail:
        wall.panel(s, 2.74, w-.16, .075, "c8c3b8", .145)
        wall.box(s, 3.18, w-.05, .62, .11, IRON, .3)


def build(m):
    clay = brick("a45643")
    m.prism(HIGH, 0, 21.34, clay, cap="d9d7cc")
    m.cap(LOW, 5.2, "877e73")
    for wall in m.walls(LOW)[6:-1]:
        wall.panel(wall.length/2, 0, wall.length, 5.2, clay, 0)
    for wall in m.walls(HIGH):
        wall.box(wall.length/2, 21.34, wall.length, .26, .75, clay, -.13)
        wall.box(wall.length/2, 22.09, wall.length, .33, .11, COPING, -.13)
    west = m.wall(HIGH[-2], HIGH[0])
    south = m.wall(HIGH[0], HIGH[2])
    apartments(m, west, [2.05,-4.9,7.78,11.04,14.74,-17.81,20.85,24.32])
    apartments(m, south, [3.58,-5.91,9.12,13.3,16.59,20.6,-23.56,26.71,
                          30.39,33.74,-36.64,39.85,-42.07,44.12],
               [(2.55,10.15),(19.55,27.76),(38.82,45.17)])
    escape(m, west, 9.41)
    escape(m, south, 14.95)
    escape(m, south, 32.07)
    apartments(m, m.wall(BACK[5], BACK[6]), [2.15])
    apartments(m, m.wall(BACK[4], BACK[5]), [1.85,4.87,-7.34,10,13.18,16.1,-19,21.75,25])
    apartments(m, m.wall(BACK[2], BACK[3]), [1.75,5.38])
    apartments(m, m.wall(BACK[1], BACK[2]), [2.1,-4.72,7.51])
    for i,color in enumerate(("813732","bc623d","315454","343f45","343f45","343f45")):
        shop(m, west, i*4.39, (i+1)*4.39, color, i in (0,1,2,4))
    for i in range(2):
        shop(m, south, i*3.74, (i+1)*3.74, "343f45")
    # Broken stone courses at the lobby and garage jambs.
    for s,w in [(10,4.8),(16.1,5.8),(38.4,9.8)]:
        south.panel(s, .05, w, 1.27, "674237")
        south.panel(s, 1.32, w, .12, SILL)
    shop(m, south, 19.35, 23.95, "443a32", True)
    south.box(21.65, 3.04, 5, 2.6, .24, "d4bfa0", 1.27)
    for s in (19.4,23.9):
        south.box(s, .02, .11, .11, 3.02, IRON, 2.4)
    south.panel(29.9, .03, 6.12, 3.63, "523932")
    south.panel(29.9, .05, 5.59, 3.34, "353638", .07)
    south.panel(36.2, .05, 1.5, 2.57, "573e36", .055)
    south.panel(36.2, 1.4, 1.18, .85, glass("394652"), .085)
    if m.detail:
        for i in range(9):
            south.panel(29.9, .32+i*.35, 5.56, .046, "66615a", .11)

    # CityGML six-corner bulkhead shifted with the roof onto the BUILDING perimeter.
    hut = [(-2.8,-2.7),(-2.66,-6.05),(2.31,-5.86),(2.02,.33),(-1.33,.19),(-1.18,-2.66)]
    m.prism(hut, 21.34, 24.7, "998879", cap="ebe6d9")
    m.box(6.5, -2.4, 21.34, 3.05, 5.3, 1.08, COPING, top="b6b3a9")
    for y in (-3.62,-1.18):
        m.column(6.5, y, 22.42, .91, .11, IRON, 10)
        if m.detail:
            m.column(6.5, y, 22.53, .32, .09, COPING, 8)
    for x,y in [(-17,8),(-9,-9),(14,-10),(17,2),(-11,4),(-6,-10),(-3,1),(3.2,3),(-15,-4),(11,-8)]:
        m.column(x, y, 21.34, .28, .67, COPING, 6)
        m.column(x, y, 22.01, .38, .11, IRON, 6)
    if m.detail:
        for x in (-8, 11):
            m.box(x, -4, 21.34, .16, 20, .055, "c2bfb6")
        m.box(4.38, -3, 21.34, 2.1, .76, .38, "ada99d")
