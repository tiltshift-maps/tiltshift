"""East 16th Street is at the positive Y end of the lot."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="18 East 16th Street", group="building",
             at=[-73.99180542, 40.73662364], angle=-28.66487,
             replace=[[0, 0, 3, 4]], view=[0, 19, 6.5, 20.31, 26, -154],
             frame=320)

iron = metal("293743")
edge = metal("52606a")
cream = "f2e3c8"
stone = ashlar("d9c6aa")
shadow = "968473"
wall = brick("ac8063")
felt = "ada79e"


def build(m):
    # The two eastern contacts stop where the generated court opens.
    outline = [(-5.72, -25.68), (6.275, -25.68), (6.23, -16.85),
               (5.72, -16.85), (5.72, 3.12), (6.28, 3.12),
               (6.24, 18.7), (6.28, 20.85), (6.30, 22.5),
               (6.26, 24.27), (5.72, 24.27), (5.72, 25.34), (-5.72, 25.34)]
    m.prism(outline, 0, 26.6, wall, felt)
    m.prism([(-5.72, -8.12), (5.72, -8.12), *outline[4:]],
            26.6, 26.8, wall, felt)

    def front(x, z, w, h, tint, y, back=25.32):
        assert w > 0 and h > 0 and y > back
        m.box(x, (back+y)/2, z, w, y-back, h, tint)

    def band(x, z, w, h, y, paint):
        assert min(w, h) > 0
        l, r = x-w/2, x+w/2
        m.quad((r,y,z), (l,y,z), (l,y,z+h), (r,y,z+h), paint)

    def arch(cx, radius, peak, rise, thickness, y, color):
        def point(i, dz, depth):
            t = i/8
            return cx+t*radius, depth, peak-rise*t*t+dz
        for i in range(-8, 8):
            a, b = point(i, 0, y), point(i+1, 0, y)
            c, d = point(i+1, thickness, y), point(i, thickness, y)
            m.quad(b, a, d, c, color)
            m.quad(a, b, point(i+1, 0, y-.26), point(i, 0, y-.26), shadow)
            m.quad(d, point(i, thickness, y-.26), point(i+1, thickness, y-.26), c, cream)

    # Shop, roll awning, and the two hooded portals.
    front(0, 0, 11.44, 4.7, stone, 25.39)
    front(0, 0, 5.88, 3.55, iron, 25.47)
    for j in range(4):
        x = (j-1.5)*1.42
        band(x, .22, 1.32, 2.73, 25.49, room_window("52636a", x, 25.49, .22))
        if m.detail:
            front(x, 2.52, 1.34, .073, edge, 25.55, 25.45)
    m.quad((2.98,26.51,3.1), (-2.98,26.51,3.1),
           (-2.98,25.38,3.58), (2.98,25.38,3.58), cream)
    front(0, 2.89, 5.96, .22, "e2d4be", 26.53, 26.43)
    front(0, 4.49, 11.44, .21, cream, 25.86)
    for sign in (-1, 1):
        cx = sign*4.33
        front(cx, 0, 1.81, 3.33, iron, 25.44)
        band(cx, .1, 1.52, 2.46, 25.46, glass("4b4941"))
        band(cx, 2.67, 1.52, .45, 25.46, glass("ac966d"))
        arch(cx, .94, 3.34, .26, .23, 25.83, cream)
        for side in (-1, 1):
            x = cx+side*1.1
            front(x, 0, .45, 3.49, stone, 25.75)
            front(x, 3.43, .67, .19, cream, 26.01)
            m.beam((cx+side*.24,25.9,4.16), (cx+side*1.36,25.9,3.64),
                   .14, cream, 6)
            if m.detail:
                front(x, 2.35, .34, 1.06, cream, 25.9, 25.72)
                for z in (2.3, 3.24):
                    front(x, z, .54, .12, "ccb99c", 25.97, 25.74)
        m.ellipsoid(cx, 25.73, 3.85, .36, .36, .52, stone, 10, 5)
        if m.detail:
            m.ellipsoid(cx, 26, 3.85, .25, .14, .36, cream, 10, 5)

    # Two tripartite bays sharing one segmental head.
    front(0, 4.7, 8.66, 17.93, iron, 25.44)
    front(0, 4.7, .48, 17.93, edge, 25.68)
    front(0, 4.72, .33, 17.83, iron, 25.73, 25.66)
    for sign in (-1, 1):
        pier = sign*5.02
        front(pier, 4.7, 1.4, 18.1, stone, 25.63)
        if m.detail:
            for j in range(35):
                band(pier, 4.96+j*.435, 1.395, .049, 25.65, shadow)
        front(pier, 20.12, 1.38, 1.51, cream, 25.72)
        front(pier, 21.59, 1.4, .18, stone, 25.87)
        m.ellipsoid(pier, 25.71, 20.87, .43, .15, .65, shadow, 10, 5)
        m.ellipsoid(pier, 25.81, 20.87, .34, .12, .53, cream, 10, 5)
        for floor in range(5):
            z = 4.79+floor*3.54
            for j, (a,b) in enumerate(((.29,1.39),(1.52,3.04),(3.17,4.24))):
                x = sign*(a+b)/2
                tint = room_window(("526876","455a68","607381")[(floor+j+sign)%3],
                                   x, 25.47, z)
                def head(u):
                    return 22.47-.91*(u/4.32)**2 if floor == 4 else z+2.65
                l, r = sorted((sign*a,sign*b))
                assert r > l and min(head(l),head(r)) > z
                m.quad((r,25.47,z), (l,25.47,z), (l,25.47,head(l)),
                       (r,25.47,head(r)), tint)
                if m.detail:
                    front(sign*a, z, .075, head(a)-z, edge, 25.54, 25.42)
                    if floor < 4:
                        front(x, z+2.83, b-a, .5, edge, 25.55, 25.43)
                        band(x, z+2.89, b-a-.12, .38, 25.57, iron)
                        band(x, z+2.98, b-a-.28, .23, 25.59, edge)
            if floor < 4:
                for dz in (2.68, 3.39):
                    front(sign*2.28, z+dz, 4.06, .11, edge, 25.6, 25.41)

    front(0, 22.63, 11.44, 3.52, stone, 25.62)
    # Limestone spandrels close the corners above the segmental head.
    for i in range(-8, 8):
        a, b = 4.34*i/8, 4.34*(i+1)/8
        m.quad((b,25.61,22.58-.92*((i+1)/8)**2),
               (a,25.61,22.58-.92*(i/8)**2),
               (a,25.61,22.64), (b,25.61,22.64), stone)
    arch(0, 4.34, 22.51, .92, .38, 25.78, cream)
    if m.detail:
        arch(0, 4.49, 22.95, .99, .09, 25.81, shadow)
        for z,w in ((21.44,.66),(21.62,.55),(22.37,.68)):
            front(0, z, w, .15, edge, 25.84)
    front(0, 22.54, .53, .77, cream, 25.9)
    for x in (-3.66,-1.22,1.22,3.66):
        front(x, 23.27, 1.66, 2.28, iron, 25.68)
        band(x, 23.37, 1.45, 2.06, 25.7, room_window("465b70", x, 25.7, 23.37))
        front(x, 24.37, 1.49, .09, iron, 25.76, 25.66)
        front(x, 23.16, 1.83, .13, cream, 25.8)
    for j in range(-2,3):
        front(j*2.44, 25.08, .44, .55, cream, 25.81)
    front(0, 25.57, 11.44, .65, iron, 25.94)
    for i in range(-6,7):
        front(i*.88, 25.81, .28, .47, edge, 26.27, 25.91)
    front(0, 26.22, 11.44, .31, iron, 26.43)
    front(0, 26.53, 11.44, .27, edge, 26.48)

    # Return windows face the open court only.
    for level in range(7):
        z = 1.12+3.62*level
        for i in range(5):
            x = (i-2)*2.22
            tint = room_window("52626a", x, -25.71, z)
            m.box(x, -25.68, z, 1.28, .09, 2.18, tint)
            if m.detail:
                m.box(x, -25.73, z-.13, 1.52, .21, .13, stone)
                m.box(x, -25.74, z+1.11, 1.32, .07, .09, iron)
        for y in (-15,-12.7,-6.8,-4.5,-.86,1.45):
            m.box(5.72,y,z,.09,1.15,2.14,room_window("55666a",5.72,y,z))
            if m.detail:
                m.box(5.77,y,z-.14,.22,1.38,.14,stone)

    # Registered roof houses, cross-block service penthouse and round cap.
    m.box(0,-10.12,26.6,11.44,4,2.86,brick("996f59"),top="8e8681")
    m.column(2.91,-10.12,29.46,1.92,.64,"696466",12,upper=1.7,cap="938981")
    for sign,y,w,d in ((1,10.98,3.02,7.16),(-1,10.3,2.76,6.4)):
        x = sign*(5.72-w/2)
        ring = [(sign*5.72,y),(sign*(5.72-w),y),(sign*(5.72-w),y+3.5),
                (sign*(6.12-w),y+3.5),(sign*(6.12-w),y+d),(sign*5.72,y+d)]
        m.prism(ring[::-1] if sign>0 else ring,26.8,29,stone,"94857c")
        if m.detail:
            for j in range(3):
                m.box(x,y+1+j*1.65,29,1.9,1.28,.09,metal("b0a197"))
    m.box(-1.33,1.32,26.8,1.91,9.6,.74,"756760",top="b49780")
    for j in range(3):
        m.box(2.37,-5.4+j*1.97,26.8,2.18,1.79,.36,cream)
        if m.detail:
            m.box(2.37,-5.4+j*1.97,27.16,1.95,1.55,.08,metal("b8c2c0"))
    for y,z in ((20,26.8),(-22,26.6)):
        m.box(-2.8,y,z,1.42,1.84,.88,metal("827e76"))
        if m.detail:
            m.column(-2.8,y,z+.88,.53,.13,iron,10)
    for x in (-5.59,5.59):
        for y,d,z in ((4.56,11.88,26.8),(21.87,6.84,26.8),(-18.9,13.54,26.6)):
            m.box(x,y,z,.24,d,.32,stone)
