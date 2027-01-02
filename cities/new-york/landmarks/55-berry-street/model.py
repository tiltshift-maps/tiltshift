"""Berry Street Lofts. Local north is towards North 11th Street."""
from art import brick, metal, glass, room_window, warm, leaf, pavers

PLACE = dict(name="Berry Street Lofts", at=[-73.95664912, 40.7205112],
             angle=-39.01, group="building", replace=[[0, 0, 3, 3]],
             view=[-1, 5, 12, 18.94, 55, 164])

BUFF = "cd9e70"
STONE = "dbb384"
SASH = metal("eee9df")
COPING = metal("82776a")
DECK = pavers("cbbfae")
MAIN = [(-13.174, -9.215), (16.388, -9.216), (16.381, 20.766), (-13.18, 20.768)]
WING = [(-13.171, -26.661), (-10.957, -26.661), (3.656, -26.516),
        (3.653, -13.407), (1.159, -13.406), (1.159, -9.215), MAIN[0]]


def glazing(m, wall, s, z, width, height, cols, tint):
    assert width > .22 * cols and height > .5
    wall.panel(s, z, width, height, SASH, .05)
    wall.panel(s, z+.09, width-.18, height-.18, tint, .09)
    for j in range(1, cols):
        if m.detail or j == cols//2:
            wall.panel(s+width*(j/cols-.5), z+.06, .095, height-.12, SASH, .13)
    if m.detail:
        for j in (1, 2):
            wall.panel(s, z+height*j/3, width-.1, .078, SASH, .16)
        wall.box(s, z-.1, width+.12, .3, .1, "ede1cb", .11)


def lobby(m, w, s):
    glazing(m, w, s, .05, 2.05, 2.48, 2, glass("394851"))
    for sign in (-1, 1):
        k = s+sign*1.21
        w.box(k, 0, .32, .46, 3.45, STONE, .19)
        w.box(k, 3.1, .45, .54, .32, "c19463", .22)
        w.box(k, 2.56, .22, .22, .22, warm("ffe5af"), .49)
        x, y = w.xy(s+sign*1.89, .54)
        m.column(x, y, 0, .28, .61, "524e46", 8, .4)
        m.ellipsoid(x, y, 1, .46, .46, .65, leaf("547648"), 7, 4)
        if m.detail:
            m.beam(w.pt(k, 4.93), w.pt(k, 3.86, 1.79), .028, COPING)
    w.box(s, 2.54, 2.11, .35, .86, STONE, .14)
    w.box(s, 3.43, 3.16, .68, .21, "e6bd90", .3)
    w.box(s, 3.69, 3.06, 1.85, .12, glass("94b2b7"), .9)
    w.box(s, 3.65, 3.12, .11, .26, SASH, 1.85)
    if m.detail:
        for i in range(7):
            w.box(s+(i-3)*.49, 3.66, .055, 1.76, .2, COPING, .89)


def street(m, w, berry):
    span = (w.length-.48)/5
    for i in range(6):
        s = .24+i*span
        w.box(s, 5, .76, .36, 16.45, BUFF, .14)
        if i % 2 == (1 if berry else 0):
            w.box(s, 19.78, .52, .55, 1.42, STONE, .26)
            w.box(s, 22, .51, .32, 4.62, BUFF, .13)
            if m.detail:
                for z in (20.68, 25.73):
                    w.box(s, z, .69, .51, .33, "e5bb87", .3)
                    w.box(s, z-.68, .33, .19, .7, STONE, .54)
        if i == 5:
            break
        c = s+span/2
        width = span-.85
        for j in range(6):
            z = 1.63 if j == 0 else 5.51+(j-1)*4.08
            if not j and berry and i == 3:
                lobby(m, w, c-1)
                continue
            tint = room_window(("758f9e", "60798a", "8aa3ac", "526b79")[(i+3*j+berry)%4],
                               *w.pt(c, z))
            glazing(m, w, c, z, width, 2.83 if not j else 2.61, 5, tint)
            if not j:
                for offset in (-1.83, 0, 1.83):
                    w.panel(c+offset, .23, 1.13, .48, glass("736854"), .06)
                if (berry and i in (0, 1)) or (not berry and i == 1):
                    k = c-.94
                    w.box(k, 0, 1.06, .25, 2.49, SASH, .16)
                    w.panel(k, .26, .85, 2.05, glass("52626a"), .31)
            elif j < 4:
                w.panel(c, z+2.66, span-.77, 1.24, brick("cd9877"), .04)
                if m.detail:
                    for offset in (-1.57, 0, 1.57):
                        w.box(c+offset, z+2.93, .145, .13, .14, "604f40", .1)
    for z, thick, depth, color in [(4.97,.26,.62,STONE), (21.18,.36,.82,STONE),
                                    (21.54,.47,1.29,BUFF), (22.01,.14,1.49,STONE),
                                    (25.45,.2,.42,STONE), (26.13,.14,.5,COPING)]:
        w.box(w.length/2, z, w.length, depth, thick, color, depth*.36)


def garden_side(m, w):
    for i in range(5):
        s = (i+.5)*w.length/5
        w.box(s-2.58, 5.2, .7, .36, 20.88, BUFF, .13)
        if not i:
            continue
        for j in range(5):
            z = 5.56+j*4.08
            tint = room_window("68818c", *w.pt(s, z))
            for k in (-1, 0, 1):
                glazing(m, w, s+k*1.56, z, 1.23, 2.53, 1, tint)
            if m.detail:
                w.box(s, z+2.91, 5.1, .24, .35, STONE, .09)
        if i >= 3:
            glazing(m, w, s, 1.42, 4.3, 2.72, 4, glass("576974"))


def roof(m):
    # The two front stairs, rear lift head and an elbow of plant at the party side.
    for x, y, width, depth, z in [(-5.38,18.91,2.8,3.7,28.6),
                                  (.07,17.84,3.35,5.84,29.3),
                                  (-4.72,-7.48,5.7,3.46,29.7)]:
        m.box(x, y, 26.2, width, depth, z-26.2, "b3a18f", top="f0ece2")
        if m.detail:
            m.box(x, y, z-.13, width+.2, depth+.2, .12, COPING)
    plant = [(11.26,2.56),(13.12,2.56),(13.12,5.42),(14.68,5.42),
             (14.68,7.65),(11.26,7.65)]
    m.prism(plant, 26.2, 28.9, "787771", "d7d7d0")
    for a, b in zip(MAIN, MAIN[1:]+MAIN[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 26.2, w.length-.23, .21, .57, "af977f", -.13)
    for x,y,width,depth in [(-3.45,6.4,.15,16), (7.42,10,.16,21),
                            (-8.23,12,9.5,.15),(-8.23,5.7,9.5,.15),
                            (2,0,10.9,.16),(1,-3.14,.16,6.2)]:
        m.box(x,y,26.2,width,depth,1.26,"826957")
    for x,y in [(-10,-4),(-1,4),(3,10),(3,17),(10,-1),(5,-6)]:
        m.box(x,y,26.2,2.02,3.6,1.64,"b5aba1",top="f6f4eb")
    for x,y in [(9.5,10),(9.5,13),(9.5,16),(13,-5)]:
        m.box(x,y,26.2,1.8,2.5,1.16,"807f79",top="acaba3")
        if m.detail:
            m.column(x,y,27.36,.67,.11,"535757",10)
    for x,y in [(-12,16),(-10,19),(5,18),(14,13),(-11,-23),(-2,-16)]:
        z = 26.2 if y > 0 else 5.2
        m.box(x,y,z,1.05,2.6,.57,"84624d")
        m.box(x,y,z+.57,1,2.52,.66,leaf("687e45"))


def build(m):
    m.prism(MAIN, 0, 26.2, BUFF, DECK)
    m.prism(WING, 0, 5.2, "bd926d", DECK)
    street(m, m.wall(MAIN[3], MAIN[0]), True)
    street(m, m.wall(MAIN[2], MAIN[3]), False)
    garden_side(m, m.wall(MAIN[0], MAIN[1]))
    side = m.wall(MAIN[1], MAIN[2])
    for i in range(3):
        for j in range(5):
            s, z = 1.87+i*3.43, 5.51+j*4.08
            glazing(m, side, s, z, 2.46, 2.6, 2, room_window("728692", *side.pt(s,z)))
    base = m.wall(WING[-1], WING[0])
    for i in range(4):
        glazing(m, base, 2.18+i*4.24, 1.35, 3.16, 2.76, 3, glass("61747b"))
    for a,b in zip(WING, WING[1:]+WING[:1]):
        w = m.wall(a,b)
        w.box(w.length/2,5.2,w.length-.12,.18,.91,"b3977e",-.1)
    for x in (-7, .2):
        for dx in (-1.94,1.94):
            for dy in (-1.65,1.65):
                m.box(x+dx,-20+dy,5.2,.18,.18,2.54,"694e40")
            m.box(x+dx,-20,7.74,.22,4,.17,"604b3e")
        for i in range(-4,5,1 if m.detail else 2):
            m.box(x,-20+i*.46,7.91,4.52,.17,.15,"896e57")
    # Tapered factory flue on garden podium.
    n = 18 if m.detail else 10
    m.column(-10.6,-10.92,5.2,1.62,25.3,brick("a6543d"),n,1.27,False)
    m.column(-10.6,-10.92,30.5,1.39,.55,"984934",n,cap="473932")
    if m.detail:
        for i in range(7):
            m.column(-10.6,-10.92,7+i*3.55,1.65-i*.049,.09,COPING,n)
    roof(m)
