"""Western house of the pair at 132–134. Local north points into 23rd Street."""
from art import glass, metal, room_window, brick

PLACE = dict(name="134 West 23rd Street", group="building",
             at=[-73.99424412, 40.74321699], angle=-28.984466,
             replace=[[0, 0, 2, 3]], frame=320, view=[0, 13.3, 8.4, 21.12, 45, -143])

F = 13.558
W = 5.919
iron = metal("29282b")
edge = metal("49474a")
sand = "e3b97f"
drip = "f3d29e"


def build(m):
    b = m.box
    # Two CityGML levels, registered to the lot edges.
    b(0, -7.799, 0, W, 11.518, 9.3, brick("947565"), top="908b81", bottom=False)
    b(0, 5.759, 0, W, 15.598, 14.93, brick("997765"), top="807b75", bottom=False)
    b(0, F-.06, 0, W-.01, .16, 7.98, iron)
    b(0, F-.07, 7.98, W-.01, .19, 6.36, sand)

    def front(x, z, w, h, out, paint):
        b(x, F+out/2, z, w, out, h, paint)

    # Shopfront, inset central leaf, narrow separate residential door to the west.
    for x, w in [(-.82, 1.32), (.45, 1.12), (1.94, 1.76)]:
        front(x, .13, w, 3.28, .065, glass("779499" if x != .45 else "405258"))
        if m.detail:
            front(x, 2.83, w, .05, .092, edge)
            front(x, .08, w, .09, .10, metal("bfab88"))
    front(-2.21, .04, 1.03, 2.63, .09, edge)
    front(-2.21, .52, .79, 1.99, .12, glass("394552"))
    for x in (-2.825, -1.60, 2.886):
        front(x, 0, .135, 3.56, .18, iron)
    if m.detail:
        for x in (-2.56, .02):
            front(x, 1.01, .043, .54, .145, metal("e1bd80"))
        front(-2.21, 2.65, 1.07, .065, .16, edge)
        front(-2.21, 3.24, .34, .13, .28, iron)
    front(0, 3.53, 5.89, .17, .36, edge)

    # Tall canted loft oriel with five lights and a moulded head.
    outline = [(-2.90,F-.02),(2.90,F-.02),(2.90,F+.12),
               (1.62,F+.46),(-1.62,F+.46),(-2.90,F+.12)]
    m.prism(outline, 3.70, 7.77, iron, bottom=True)
    for i, count in enumerate((1, 3, 1)):
        wall = m.wall(outline[2+i], outline[3+i])
        span = wall.length/count
        for j in range(count):
            a = span*(j+.5)
            wall.panel(a, 3.88, span-.095, 3.45,
                       room_window("577887", *wall.pt(a, 3.88)))
            wall.box(a, 6.70, span-.02, .07, .069, iron, .05)
            if m.detail:
                wall.box(a, 7.43, span-.02, .12, .09, edge, .06)
                for k in range(5):
                    wall.box(a+span*(k-2)/5, 7.55, .086, .14, .105, edge, .07)
    for z, h, d, color in [(3.70,.13,.54,iron),(7.77,.14,.55,edge),
                            (7.91,.12,.59,iron),(14.26,.13,.23,edge),
                            (14.39,.49,.32,iron),(14.88,.14,.55,edge),
                            (15.02,.10,.59,iron)]:
        front(0, z, 5.895, h, d, color)
    for x in (-2.66, 0, 2.66):
        front(x, 14.41, .22, .47, .49, edge)
        if m.detail:
            front(x, 14.30, .135, .32, .405, iron)

    for z in (8.59, 11.66):
        for x in (-1.5, 1.5):
            front(x, z-.10, 1.62, 2.15, .071, "c59a69")
            front(x, z-.045, 1.37, 2.025, .094, iron)
            front(x, z, 1.20, 1.90, .115, room_window("536d82", x, F, z))
            front(x, z+.83, 1.26, .063, .15, iron)
            front(x, z-.16, 1.86, .12, .24, drip)
            front(x, z+2.02, 1.82, .12, .19, drip)
            if m.detail:
                for side in (-.76, .76):
                    front(x+side, z-.04, .105, 2.06, .123, drip)
                front(x, z+2.14, 1.92, .052, .216, "b28c5c")
    escape(m)

    # Secondary windows facing the yard and lower wing.
    for y, floors in ((-F, (1.24,4.35,7.19)), (-2.04, (10.01,12.62))):
        for z in floors:
            for x in (-1.46, 1.46):
                b(x, y-.028, z-.08, 1.36, .10, 1.78, iron)
                b(x, y-.071, z, 1.18, .08, 1.58, room_window("58707b", x,y,z))
                if m.detail:
                    b(x, y-.11, z+.74, 1.24, .062, .064, iron)
                    b(x, y-.082, z-.15, 1.52, .23, .105, "c4ad91")
    for y, length, z in ((5.759,15.598,14.93),(-7.799,11.518,9.3)):
        for x in (-2.864, 2.864):
            b(x, y, z, .18, length, .26, "a18b74")
        b(0, y-length/2+.09, z, 5.53, .18, .26, "a18b74")
    for x,y,z in ((.58,4,14.93),(-.56,-7.4,9.3)):
        b(x,y,z,1.66,2.39,.26,edge)
        b(x,y,z+.26,1.48,2.19,.09,glass("95a5ab"))
        if m.detail:
            for dy in (-.54,0,.54):
                b(x,y+dy,z+.35,1.5,.052,.048,edge)
    b(-1.85,.13,14.93,1.12,1.53,.78,"bcb8ab")
    if m.detail:
        m.column(-1.85,.13,15.71,.42,.07,iron,12)
        for y in (-10,-11):
            m.column(2,y,9.3,.16,.64,edge,8)


def escape(m):
    b = m.box

    def bar(a, c, r=.032):
        m.beam(a,c,r,iron,4)

    # Grated landings, with full-width intermediate gallery.
    for left, right, z in [(-2.75,-1.72,3.94),(-2.73,2.68,8.28),(.45,2.55,11.52)]:
        mid = (left+right)/2
        b(mid,F+.8,z-.13,right-left,1.29,.13,iron)
        for x in (left+.04,right-.04):
            bar((x,F,z-.72),(x,F+1.35,z-.09),.049)
            bar((x,F+.12,z+.91),(x,F+1.4,z+.91))
            for d in (.2,.8):
                b(x,F+d,z,.05,.05,.92,iron)
        bar((left,F+1.4,z+.91),(right,F+1.4,z+.91),.04)
        n = int((right-left)/(.175 if m.detail else .47))+1
        for i in range(n+1):
            b(left+.04+(right-left-.08)*i/n,F+1.4,z,.039,.039,.91,iron)

    for x, z, end, top in [(-2.14,3.94,1.91,8.28),(-1.57,8.28,1.43,11.52)]:
        for d in (.61,1.27):
            bar((x,F+d,z),(end,F+d,top),.095)
            bar((x,F+d,z+.84),(end,F+d,top+.84),.038)
            n = 10 if m.detail else 4
            for j in range(n+1):
                b(x+(end-x)*j/n,F+d,z+(top-z)*j/n,.047,.048,.86,iron)
        if m.detail:
            for j in range(16):
                b(x+(end-x)*j/16,F+.94,z+(top-z)*j/16,.235,.67,.05,iron)
    for x in (-2.62,-2.10):
        b(x,F+1.33,3.94,.05,.05,4.54,iron)
    for i in range(13 if m.detail else 7):
        b(-2.36,F+1.33,4.13+i*(.32 if m.detail else .64),.52,.046,.04,iron)
    bar((-2.83,F-.04,15.85),(2.83,F-.04,15.85))
    for i in range(15):
        b(-2.8+.4*i,F-.04,14.93,.035,.035,.92,iron)
