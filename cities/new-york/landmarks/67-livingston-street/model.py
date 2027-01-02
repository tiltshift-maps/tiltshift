"""Livingston Street faces local south. Dimensions in metres."""
from art import brick, ashlar, metal, glass, room_window, warm, leaf

PLACE = dict(name="67 Livingston Street", at=[-73.99181579, 40.69196727],
             angle=-19.9, group="building", replace=[[0, 0, 3, 4]],
             frame=320, view=[0, -12.65, 10, 20.32, 54, 24])

buff = brick("ceb18d")
stone = ashlar("ebe0cd")
edge = "f1e5d1"
iron = metal("423e3a")
coping = metal("887e70")
roof = "867c72"
west = -3.75
east = 4.01


def build(m):
    def block(l, r, a, b, z, top, paint, cap=None):
        assert r > l and b > a and top > z
        m.box((l+r)/2, (a+b)/2, z, r-l, b-a, top-z, paint, top=cap)

    def front(y):
        return m.wall((0, y), (1, y))

    def bay(w, s, z, width, h, bars=1):
        assert width > .24 and h > .3
        tint = room_window("536c79", *w.pt(s, z))
        w.panel(s, z, width, h, tint, .06)
        if m.detail:
            w.panel(s, z-.07, width+.14, h+.14, iron, .027)
            w.panel(s, z+h*.72, width, .065, iron, .085)
            for j in range(1, bars+1):
                w.panel(s-width/2+width*j/(bars+1), z, .065, h, iron, .09)
            w.box(s, z-.115, width+.2, .18, .09, edge, .06)

    def balcony(y, z, width, d):
        half = width/2
        block(-half, half, y-d, y+.06, z, z+.18, "ab9984", stone)
        def rail(x, a, u, b):
            m.wire((x,a,z+1.22), (u,b,z+1.22), .047, "3d3631")
            count = round((abs(x-u)+abs(a-b))/.21) if m.detail else 4
            for j in range(count):
                p = x+(u-x)*j/count, a+(b-a)*j/count
                m.wire((*p,z+.15), (*p,z+1.22), .022, "423b35")
        rail(-half,y,-half,y-d)
        rail(-half,y-d,half,y-d)
        rail(half,y-d,half,y)

    # Step around 75's projecting ornament. Each course runs to the
    # adjoining wall except in the depth intervals occupied by relief.
    def course(a, b, z, top, limit, relief=(), paint=buff, cap=None, start=west):
        for lo, hi, x in relief:
            if hi <= a or lo >= b:
                continue
            if lo > a:
                block(start,limit,a,lo,z,top,paint,cap)
            block(start,min(limit,x),max(a,lo),min(b,hi),z,top,paint,cap)
            a = min(b,hi)
        if a < b:
            block(start,limit,a,b,z,top,paint,cap)

    base = ((-11.03,-10.86,3.87),(-9.14,-8.52,3.74),
            (-6.81,-6.64,3.87),(-4.92,-4.30,3.74),
            (-2.59,-2.42,3.87),(-.70,-.08,3.74),(1.63,1.80,3.87))
    ribs = ((-9.03,-8.55,3.85),(-4.90,-4.42,3.85),
            (-.77,-.29,3.85),(3.36,3.84,3.85))

    # Open forecourt, with the outer posts on the surveyed street line.
    block(west,3.99,-17.30,-8.1,0,.13,"b5aea5")
    for side in (-1,1):
        x = side*3.14
        block(x-.22,x+.22,-17.3,-16.86,.13,1.85,stone)
        block(x-.26,x+.26,-17.3,-16.8,1.85,1.95,edge)
        block(x-.33,x+.33,-16.3,-13.2,.13,.68,"dfdacf")
        block(x-.29,x+.29,-16.24,-13.26,.68,1.12,leaf("628051"))
        if side < 0:
            block(west,-2.59,-12.64,-8.1,.13,5.9,stone)
        block(side*2.58-.06,side*2.58+.06,-12.45,-8.1,.32,2.85,"915438")
        if m.detail:
            for j in range(7):
                front(-12.64).panel(x,.65+j*.65,1.1,.035,"978b79")
    # Elliptical arch soffit and jointed limestone facing.
    for i in range(12):
        def arch(j):
            x = (j-6)*2.59/6
            return x, 5.23-1.05*(x/2.59)**2
        x, h = arch(i)
        u, k = arch(i+1)
        m.quad((x,-12.64,h),(u,-12.64,k),(u,-12.64,5.9),(x,-12.64,5.9),
               edge if i%2 else stone)
        m.quad((x,-12.64,h),(x,-8.1,h),(u,-8.1,k),(u,-12.64,k),"c3b6a6")
    for lo, hi, limit in ((.13,4.04,3.92),(4.04,4.23,3.83),(4.23,5.9,3.92)):
        course(-12.64,-8.1,lo,hi,limit,base,stone,start=2.59)
        course(-8.1,-7.53,lo,hi,limit,paint=stone)
    block(west,3.99,-8.1,-7.53,0,.13,stone)
    lobby = front(-8.1)
    for x in (-1.86,0,1.86):
        width = .89 if x else 1.76
        lobby.panel(x,.13,width,2.28,iron if x else warm("a78b64"))
        bay(lobby,x,3.23,width,1.36,1 if x else 3)
    lobby.panel(0,.13,.09,2.28,iron,.085)

    # Narrow clearance for the continuous impost on the lower arches.
    course(-7.53,3.84,0,.34,3.99)
    course(-7.53,3.84,.34,4.04,3.92,base)
    course(-7.53,3.84,4.04,4.23,3.83,base)
    course(-7.53,3.84,4.23,5.9,3.92,base)
    course(-12.64,3.84,5.9,7.29,3.92,base)
    course(-12.64,3.84,7.29,7.47,3.99)
    course(-12.64,3.84,7.47,7.82,3.69)
    course(-12.64,3.84,7.82,24.8,3.99,ribs,cap=roof)
    block(west,3.84,-12.76,-12.62,23.14,24.8,stone)
    block(west,3.83,-12.9,-12.55,24.6,24.84,edge)
    for j in range(6):
        z = 5.94+j*2.88
        for x in (-2.37,0,2.37):
            bay(front(-12.64),x,z+.76 if x else z+.18,
                1.27 if x else 3.3,1.61 if x else 2.19,0 if x else 3)
        balcony(-12.64,z,3.52,1.03)
    if m.detail:
        for x in (-1.23,1.23):
            block(x-.16,x+.16,-13.34,-12.57,5.49,5.94,stone)

    # Stair-stepped shoulders and rear dogleg from registered roof zones.
    course(-7.53,3.84,24.8,46.49,3.99,ribs)
    course(-7.53,3.84,46.49,47.03,3.78,((3.55,3.84,3.73),))
    course(-7.53,3.84,47.03,47.71,3.78)
    block(west,east,3.84,4.12,0,46.49,buff)
    block(west,3.73,3.84,4.12,46.49,47.03,buff)
    block(west,east,3.84,4.12,47.03,47.71,buff)
    block(west,east,-7.53,4.12,47.71,64.2,buff,roof)
    block(west,east,-5.93,4.12,64.2,69.4,buff,roof)
    block(west,east,-4.46,4.12,69.4,72.5,buff,stone)
    block(west,east,4.12,4.97,0,72.5,buff,stone)
    block(west,east,4.97,9.35,0,75.6,buff,stone)
    block(west,1.02,9.35,14.07,0,75.6,buff,stone)
    block(west,1.44,14.07,18.87,0,69.2,buff,roof)
    block(1.02,east,9.35,13.6,0,9.3,buff,roof)
    block(1.02,1.44,13.6,14.07,0,9.3,buff,roof)

    # Upper balcony spine changes from small to broad projecting trays.
    for i in range(17):
        y = -7.53 if i<14 else (-5.93 if i<16 else -4.46)
        z = 24.84+2.78*i
        bay(front(y),0,z+.2,3.05,2.16,3)
        for x in (-2.36,2.36):
            w = front(y)
            if 6 <= i < 14 and x < 0:
                w = m.wall((-3.02,y),(-1.7,y-.61))
                bay(w,.73,z+.79,1.43,1.54,0)
                block(-1.72,-1.57,y-.62,y+.03,z,z+2.78,buff)
                m.prism([(-3.02,y),(-1.72,y-.61),(-1.72,y)],z,z+.77,buff)
                m.prism([(-3.02,y),(-1.72,y-.61),(-1.72,y)],z+2.35,z+2.78,buff)
            else:
                bay(w,x,z+.79,1.17,1.54,0)
        if i < 14:
            balcony(y,z,2.62 if i<6 else 3.17,1.13 if i<6 else 1.56)
    for y,z in ((-7.53,64.2),(-5.93,69.4),(-4.46,72.5)):
        block(west,east,y-.14,y+.16,z-.39,z+.04,edge)
    for x in (-3.34,3.5):
        block(x-.21,x+.21,-7.66,-7.49,24.8,64.12,stone)

    # Light courts on the long sides and narrower north rooms.
    left = m.wall((west,0),(west,-1))
    right = m.wall((east,0),(east,1))
    back = m.wall((0,18.87),(-1,18.87))
    for i in range(24):
        z = 1.04+2.84*i
        if i >= 8:
            for y in (-5.8,-3.54,6.31,8.11,12.18,16.55):
                if y < -5 and i>=22:
                    continue
                bay(left,-y,z,1.25,1.78)
        for x in (.01,1.38,2.83):
            bay(back,x,z,1.07,1.8,0)
        if i>=4:
            bay(right,7.51,z,1.62,1.69)
            bay(m.wall((1.02,0),(1.02,1)),11.8,z,1.62,1.69)
    for x in (-2.63,-.21):
        for z in (70,72.96):
            bay(m.wall((0,14.07),(-1,14.07)),-x,z,1.52,1.85)

    # Rooftop terrace, tall off-centre service head and louvred cap.
    block(west,2.33,-.45,4.97,72.5,85.68,buff)
    block(west,2.33,-.45,4.97,85.68,86.9,stone,roof)
    for z in (74.1,77.12,80.14,83.16):
        bay(front(-.45),.85,z,1.24,1.72)
        front(-.45).panel(-1.68,z,2.36,1.56,coping)
        if m.detail:
            for j in range(8):
                front(-.45).panel(-1.68,z+.08+j*.19,2.36,.072,iron,.07)
    for x in (-3.66, .92):
        block(x-.09,x+.09,5,13.91,75.6,76.63,buff,edge)
    block(west,1.02,13.91,14.07,75.6,76.63,buff,edge)
    for y in (6,8,10,12):
        block(-3.38,-2.64,y-.33,y+.33,75.6,76.23,iron)
        block(-3.34,-2.68,y-.3,y+.3,76.23,76.98,leaf("72854d"))
    block(1.54,3.63,5.8,8.72,75.6,76.86,coping,edge)
    for y in (6.54,7.96):
        m.column(2.6,y,76.86,.55,.13,iron,12)
