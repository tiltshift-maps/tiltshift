from art import ashlar, brick, metal, room_window, glass, warm, circle

PLACE = dict(name="133 West 25th Street", at=[-73.99324345, 40.7449973],
             angle=-28.98, group="building", replace=[[0, 0, 3, 3]],
             view=[0, -12.5, 18, 20.15, 30, 10], frame=320)

clay = brick("945444")
stone = ashlar("e4d8be")
sash = metal("38383b")
zinc = metal("777775")
deck = "aca69b"
front = -12.565


def build(m):
    # Party walls follow the footprint even where the temporary tile drifts.
    m.box(0, 0, 0, 15.134, 25.13, 31.32, clay, top=deck, bottom=False)
    box = m.box

    def trim(x, z, w, h, depth, paint, start=0):
        assert min(w, h, depth) > 0
        box(x, front-start-depth/2, z, w, depth, h, paint)

    def pane(x, z, w, h, paint, offset):
        assert min(w, h) > 0
        y = front-offset
        m.box(x, y+.02, z, w, .04, h, paint)

    def lights(x, z, w, h, count, color, split=.5):
        trim(x, z, w, h, .105, sash)
        pane(x, z+.09, w-.18, h-.18, room_window(color,x,front,z), .12)
        for k in range(1, count):
            trim(x-w/2+w*k/count, z+.04, .085, h-.08, .06, sash, .1)
        if m.detail:
            trim(x, z+h*split, w-.08, .082, .09, sash, .095)
            trim(x, z+h, w+.04, .085, .155, brick("643e35"))

    # Two-storey shop surround, fluted jambs and four relief panels.
    trim(0, 0, 15.12, 7.5, .07, stone)
    for s in (-1, 1):
        x = s*4.35
        lights(x, .18, 5.25, 3.25, 4, "536168", .82)
        trim(x, .05, 5.32, .35, .17, sash)
        trim(x, 2.99, 5.39, .65, 1.03, metal("897775" if s<0 else "737681"))
        trim(x, 3.64, 5.38, .17, .87, metal("a29692"))
        trim(s*1.38, .02, .39, 3.92, .31, stone)
        trim(s*1.38, 2.77, .51, .29, .38, "f3e6cd")
        trim(s*1.38, 2.07, .16, .5, .2, sash, .31)
        trim(s*1.38, 2.02, .13, .05, .15, warm("ffc387"), .31)
        if m.detail:
            for dx in (-.11, 0, .11):
                trim(s*1.38+dx, .15, .053, 2.61, .04, "f7e9cc", .31)
            for k in range(14):
                trim(s*(1.82+.39*k), 3.5, .07, .43, .06, "c5bba9", .07)
    trim(0, .01, 2.32, 2.84, .14, sash)
    for s in (-1, 1):
        pane(s*.52, .23, .89, 2.04, glass("786651"), .155)
        trim(s*.125, .86, .04, .77, .115, metal("bd9260"), .14)
    trim(0, 2.85, 2.36, 1.08, .24, stone)
    for x in (-.87,-.29,.29,.87):
        trim(x, 3.29, .42, .43, .08, "c9b9a1", .24)
        if m.detail:
            trim(x, 3.37, .26, .27, .06, stone, .32)
    for i in range(3):
        lights((i-1)*4.66, 4, 4.58, 2.94, 4, "53626b", .72)
    trim(0, 7.25, 15.13, .23, .34, stone)

    # Six industrial loft tiers. The last storey above the shelf is subdivided.
    for row in range(6):
        z = 7.72+3.34*row
        for j, x in enumerate((-4.78, 0, 4.78)):
            lights(x, z, 4.23, 2.49, 3, ("586a74","506370","65777e")[(row+j)%3])
            trim(x, z-.1, 4.32, .1, .22, stone)
            if m.detail:
                trim(x, z+2.59, 4.19, .48, .045, brick("854839"))
                if (row,j) in ((0,0),(1,1),(2,2),(3,1),(4,0),(4,1),(5,2)):
                    u = x+1.39*((row+j)%3-1)
                    trim(u, z+1.84, .82, .58, .55, zinc)
                    trim(u, z+1.92, .7, .38, .03, sash, .55)
                    for k in range(3):
                        trim(u, z+1.95+.12*k, .66, .04, .05, zinc, .58)
    trim(0, 27.26, 15.1, .41, .42, metal("504640"))
    trim(0, 27.67, 15.12, .16, .75, metal("73685d"))
    if m.detail:
        for i in range(32):
            trim(-7.13+i*.46, 27.36, .22, .31, .21, metal("665b50"), .42)
    box(0, front+.19, 31.32, 15.134, .38, 2.38, clay)
    for x in (-4.78,0,4.78):
        if x:
            for dx, w in ((-1.52,.9),(0,1.66),(1.52,.9)):
                lights(x+dx, 28.03, w, 2.38, 1, "54626a")
        else:
            for dx in (-1,1):
                lights(dx, 28.03, 1.86, 2.38, 2, "54626a")
        trim(x, 30.63, 4.18, .12, .27, stone)
        trim(x, 31.27, 1.26, .38, .14, stone)
        trim(x, 31.35, 1.1, .22, .05, clay, .14)
        if m.detail:
            for k in range(10):
                trim(x-1.89+.42*k, 32.44, .2, .42, .15, stone)
                trim(x-1.89+.42*k, 32.28, .1, .16, .12, stone)
    for x in (-7.17,-2.39,2.39,7.17):
        trim(x, 27.9, .39, 5.55, .21, clay)
        trim(x, 31.09, .23, 2.29, .07, stone, .21)
        trim(x, 33.38, .51, .32, .33, zinc)
    trim(0, 33.12, 15.13, .24, .18, stone)

    # Rear sash groups facing the block interior.
    for row in range(8):
        z = 4.35+3.34*row
        for j in range(6):
            x = (j-2.5)*2.36
            box(x,12.62,z,1.62,.11,2.18,room_window("52616a",x,12.62,z))
            if m.detail:
                box(x,12.69,z+.99,1.65,.07,.08,sash)
                box(x,12.64,z-.12,1.8,.22,.12,"c6b7a1")
    roof(m)


def roof(m):
    for s in (-1,1):
        m.box(s*7.43,.19,31.32,.24,24.75,.54,clay,top=zinc)
    m.box(0,12.42,31.32,14.61,.25,.54,clay,top=zinc)
    # Registered CityGML high roof with two short steps at its rear.
    ring = [(-7.29,-7.25),(-2.18,-7.21),(-2.18,-7.55),(1.07,-7.55),
            (1.07,-2.64),(1.88,-2.64),(1.88,8.13),(-2.13,8.13),
            (-2.13,4.44),(-3.27,4.44),(-3.27,3.82),(-7.29,3.82)]
    m.prism(ring,31.32,37,brick("805849"),cap="c2bbae")
    m.box(-4.72,-9.68,31.32,4.9,4.38,.12,"697b59")
    for x,y in ((-.25,-4.6),(.3,2.2),(4.7,9.4),(5,6.9)):
        z = 37 if x<2 else 31.32
        m.box(x,y,z,1.58,2.07,.68,zinc,top="ccc9b9")
        if m.detail:
            m.column(x,y,z+.68,.59,.09,sash,12)
            m.column(x,y,z+.77,.19,.055,zinc,8)
    for x,y,z,r in ((-4.8,-.3,37,1.68),(-4.89,8.5,31.32,1.39)):
        n = 16 if m.detail else 10
        for dx in (-.59,.59):
            for dy in (-.59,.59):
                m.box(x+dx*r,y+dy*r,z,.21,.21,1.22,sash)
        base = z+1.22
        m.cap(circle(x,y,r, n,0)[::-1],base,sash)
        m.column(x,y,base,r,3.15,"a58a70",n,cap=False)
        for h in ((0,.73,1.62,2.55,3.08) if m.detail else (0,3.08)):
            m.lathe(x,y,[(r,base+h),(r+.045,base+h+.015),
                         (r+.045,base+h+.07),(r,base+h+.07)],sash,n)
        m.column(x,y,base+3.15,r,.62,zinc,n,upper=.13)
