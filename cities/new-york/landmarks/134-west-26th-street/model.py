"""Chelsea Arts Building. The street is at positive local Y."""
from art import ashlar, brick, circle, glass, metal, room_window

PLACE = dict(name="Chelsea Arts Building", at=[-73.99308033, 40.74527863],
             angle=-28.98132, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 6, 25, 18.94, 24, -150], frame=350)

stone = ashlar("dfcfb4")
buff = brick("bc9971")
cream = "f1dfbe"
iron = metal("414344")
bronze = metal("645249")
slate = metal("777c7a")
roof = "cac7be"
Y = 13.188


def build(m):
    # East party face follows the quarter-block tile's fine grid at the front.
    ring = [(-12.382, -Y), (12.38, -Y), (12.38, 4.4), (12.36, Y), (-12.382, Y)]
    m.prism(ring, 0, 46.99, brick("a37c60"), cap=roof)
    front = m.wall((12, Y), (-12, Y))
    rear = m.wall((-12, -Y), (12, -Y))
    front.panel(12, 0, 24.72, 8.8, stone, .03)
    front.panel(12, 8.8, 24.72, 38.19, buff, .03)

    for i in range(6):
        s = i * 4.8
        front.box(s, 8.8, .65, .42, 37.8, stone if i in (0, 5) else buff, .16)
        for z in (9, 38.25, 45.7):
            front.box(s, z, .72, .56, .42, stone, .21)
        if m.detail:
            front.panel(s, 10, .34, 27.9, "d1b087", .39)
            for z in (9.48, 38.72, 45.16):
                front.box(s, z, .49, .53, .43, cream, .26)
                front.panel(s, z+.08, .32, .25, "b49978", .55)

    for floor in range(10):
        z = 9.53 + floor*3.67
        for bay in range(5):
            s = 2.4 + bay*4.8
            front.panel(s, z-.12, 4.18, 2.98, iron, .068)
            front.box(s, z-.24, 4.2, .34, .15, stone, .15)
            for pane in range(3):
                u = s + (pane-1)*1.34
                tint = ("52707b", "66818a", "425b69")[(bay+pane+floor*2)%3]
                front.panel(u, z, 1.23, 2.7, room_window(tint, *front.pt(u, z)), .11)
                if m.detail:
                    front.panel(u, z+1.27, 1.25, .075, iron, .14)
                    if (floor*13 + bay*7 + pane*4) % 11 < 2:
                        front.box(u, z, .92, .52, .48, "b6b4a7", .24)
                        front.panel(u, z+.07, .74, .31, slate, .53)
            if m.detail and floor < 9:
                front.panel(s, z+2.98, 3.91, .36, "977556", .08)
                for k in (-1, 0, 1):
                    front.panel(s+k*1.28, z+3.03, 1.14, .26, "c7a57c", .12)

    for z, depth, height, paint in ((5.66,.32,.16,cream), (8.38,.45,.23,stone),
                                    (8.61,.71,.24,cream), (38.55,.52,.2,stone),
                                    (46.1,.62,.25,stone), (46.35,.85,.36,cream),
                                    (46.71,.99,.28,stone)):
        front.box(12, z, 24.72, depth, height, paint, depth/2-.025)
    if m.detail:
        for i in range(60):
            front.box(.2+i*.4, 45.83, .2, .53, .27, cream, .23)
            front.box(.2+i*.4, 8.21, .15, .31, .17, cream, .14)

    for row in range(12):
        z = 1.15 if not row else 5.87+(row-1)*3.67
        for i in range(11):
            u = 1.25+2.15*i
            rear.panel(u, z, 1.36, 2.48, room_window("506570", *rear.pt(u, z)), .05)
            if m.detail:
                rear.panel(u, z+1.16, 1.38, .095, iron, .09)
                rear.box(u, z-.15, 1.55, .25, .15, "c0ae93", .1)
    shops(m, front)
    rooftop(m)


def shops(m, f):
    for i in range(10):
        s = 1.2+2.4*i
        f.panel(s, 5.85, 2.14, 2.44, iron, .08)
        f.panel(s, 5.96, 1.94, 2.18, room_window("475d65", *f.pt(s, 6)), .12)
        f.panel(s, 7.61, 2, .105, iron, .17)
    for s in (4.8, 19.2):
        f.box(s, 0, 8.97, .24, 5.52, iron, .11)
        for j in range(5):
            u = s+(j-2)*1.75
            f.panel(u, .12 if j == 2 else .62, 1.64, 2.75 if j == 2 else 2.25,
                    glass("486273"), .28)
        f.panel(s, .1, .09, 2.83, slate, .32)
        f.box(s, 3.83, 8.88, .28, 1.52, bronze, .2)
        parts = 15 if s < 12 else 1
        for j in range(parts):
            a = s-4.5+j*9/parts
            b = a+9/parts
            color = ("35598b" if j%2 else "f3efe2") if parts > 1 else "465453"
            m.quad(f.pt(a,3.28,1.25), f.pt(b,3.28,1.25),
                   f.pt(b,4.2,.29), f.pt(a,4.2,.29), color)
            f.panel((a+b)/2, 2.94, b-a, .34, color, 1.25)
    f.box(12, 0, 4.3, .24, 3.98, bronze, .1)
    for k in (-1, 1):
        f.panel(12+k*1.57, .23, .93, 2.79, glass("35444b"), .26)
        f.box(12+k*.48, 0, .93, .29, 2.75, "78462b", .18)
        f.panel(12+k*.48, .79, .7, 1.78, glass("283941"), .36)
    f.box(12, 2.92, 2.34, .92, .19, iron, .43)
    for j in range(12):
        a, b = j/6-1, (j+1)/6-1
        for low, high, paint, out in ((0, 1, glass("37474f"), .26), (1, 1.22, cream, .32)):
            def p(u, t):
                return f.pt(12+2.15*u, 3.53+t*(1.12-.66*u*u), out)
            m.quad(p(a,low), p(b,low), p(b,high), p(a,high), paint)
    f.box(12, 4.64, .65, .52, 1.02, stone, .21)
    if m.detail:
        for i in (-1,0,1):
            f.panel(12+.18*i, 4.83, .075, .65, "b39f83", .5)


def rooftop(m):
    for y in (-13.04, 13.04):
        m.box(0, y, 46.99, 24.69, .29, 1.71, stone)
    for x in (-12.21, 12.20):
        m.box(x, 0, 46.99, .29, 25.79, 1.71, buff)
    m.prism([(-12.35,-.81),(-9.4,-.81),(-9.4,2),(-7.96,2),(-7.96,8.06),
             (-12.35,8.06)], 46.99, 51.9, brick("947564"), cap=roof)
    for y,d,w,h in ((-5,9.93,3.46,51.9),(4.9,6.23,4.28,52)):
        m.box(12.33-w/2,y,46.99,w,d,h-46.99,brick("92705a"),top=roof)
        if m.detail:
            for u in (-1,1):
                m.box(12.33-w-.08,y+u*1.22,48, .25, 1.53, 1.74, slate)
    for x in (-2.45, 2.48):
        m.box(x, 0, 46.99, 3.28, 5.92, .38, slate)
        m.box(x, 0, 47.37, 3, 5.64, .27, glass("aec2c1"))
        if m.detail:
            for i in range(-3,4):
                m.box(x, .8*i, 47.64, 3, .065, .08, "ede9dc")
    for x,y,r in ((-8.68,-6.14,1.65),(5.15,5.04,2.13)):
        n = 16 if m.detail else 10
        a = .74*r
        for i in (-1,1):
            for j in (-1,1):
                m.box(x+i*a,y+j*a,46.99,.23,.23,4.95,iron)
            if m.detail:
                for j in (-1,1):
                    m.beam((x+i*a,y+j*a,47.14),(x+i*a,y-j*a,51.85),.07,iron)
                    m.beam((x+j*a,y+i*a,47.14),(x-j*a,y+i*a,51.85),.07,iron)
        m.box(x,y,51.94,2*r,2*r,.39,iron)
        m.column(x,y,52.33,r,4.32,"675649",n,cap=False)
        if m.detail:
            for i in range(6):
                m.column(x,y,52.44+.79*i,r+.045,.09,iron,n)
        m.column(x,y,56.65,r+.12,.9,"adaeaa",n,upper=.16)
        m.cap(circle(x,y,r+.12,n)[::-1],56.65,slate)
