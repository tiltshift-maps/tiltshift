"""Four broad loft bays on the north side of 27th."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="31 West 27th Street", group="building",
             at=[-73.98949513, 40.74504337], angle=-28.98359,
             replace=[[0, 0, 4, 4]], view=[0, -4, 37, 19.04, 48, 56], frame=388)

stone = ashlar("d6c5ae")
buff = brick("c8b698")
wall = brick("987162")
cream = "ebdcc1"
bronze = metal("4b514c")
iron = metal("323339")
zinc = metal("939b96")
bays = (-10.98, -3.66, 3.66, 10.98)
piers = (-14.88, -7.32, 0, 7.32, 14.88)
floors = (7.55, 12.55, 17.43, 21.62, 25.81, 30, 34.19, 38.38, 42.57, 46.95, 50.96)


def build(m):
    # Set the sash behind the street plane. The masonry returns to -13.52.
    m.box(0, .16, 0, 30.28, 26.72, 55.7, wall, top="bbb8ac", bottom=False)

    def front(x, z, w, h, paint, depth=.32):
        # Omit buried backs and reduce shallow relief to single faces at distance.
        y = -13.20-depth
        panel(x, z, w, h, y, paint)
        if not m.detail and depth < .56 and w < 29:
            return
        a,b = x-w/2, x+w/2
        back = -13.20
        m.quad((a,back,z),(a,y,z),(a,y,z+h),(a,back,z+h),paint)
        m.quad((b,y,z),(b,back,z),(b,back,z+h),(b,y,z+h),paint)
        m.quad((a,y,z+h),(b,y,z+h),(b,back,z+h),(a,back,z+h),paint)
        if depth > .32:
            m.quad((a,back,z),(b,back,z),(b,y,z),(a,y,z),paint)

    def panel(x, z, w, h, y, paint):
        a, b = x-w/2, x+w/2
        if y > 0:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # Rusticated base, outer door surrounds and central shopfronts.
    for x in piers:
        w = .52 if abs(x)>14 else 1.23
        front(x, 0, w, 1, "736960", .39)
        front(x, 1, w, 5, stone, .36)
        if m.detail:
            for i in range(1, 6):
                panel(x, 1+i*.82, w, .052, -13.59, "897b6b")
    for c in bays:
        outer = abs(c)>10
        width = 6.15 if outer else 6.09
        front(c, 0, width, 5.99, iron, .08)
        for j in range(3):
            x = c+2*(j-1)
            panel(x, .24, 1.82, 3.79, -13.32, glass("34515b"))
            panel(x, 4.2, 1.82, .98, -13.32, glass("526874"))
            if m.detail:
                front(x, .02, 1.9, .21, bronze, .21)
                if j == 1:
                    front(x, .23, .09, 3.85, iron, .19)
                    front(x+.19, 1.15, .05, 1.15, "bf9b65", .24)
        if outer:
            x = 12.56 if c>0 else -12.56
            for side in (-1,1):
                front(x+side*1.76, 0, .35, 6.5, stone, .57)
                front(x+side*1.76, 5.8, .48, .56, cream, .78)
            front(x, 6.36, 4.16, .38, stone, .96)
            front(x, 6.74, 4.3, .14, cream, 1.08)
            front(x, 6.88, .78, .46, cream, .71)

    for row,z in enumerate(floors):
        base = row<2
        finish = stone if base or row>=8 else buff
        h = 3.39 if base else 2.77 if row<9 else 2.57
        low = floors[row-1] + (3.39 if row<=2 else 2.77 if row<=9 else 2.57) if row else 6
        front(0, low, 30.28, z-low, finish)
        front(0, z-.15, 30.28, .15, bronze if base else "94826d", .47)
        if m.detail:
            front(0, z-.23, 30.28, .08, cream, .42)
            front(0, z+h, 30.28, .105, cream, .4)
        for x in piers:
            front(x if abs(x)<14 else x*14.45/14.88, z, 1.38 if abs(x)>14 else 1.2, h, finish)
        for c in bays:
            for j in range(4):
                x = c+(j-1.5)*1.60
                w = 1.29 if base else 1.18
                if m.detail:
                    panel(x, z, w+.12, h, -13.23, iron)
                elif j == 0:
                    panel(c, z, 6.12, h, -13.23, iron if base else buff)
                panel(x, z+.11, w, h-.22, -13.28, room_window("496578", x, -13.28, z))
                if m.detail:
                    panel(x, z+h*.5, w+.06, .096, -13.34, iron)
                    if row==0:
                        panel(x, 6.27, 1.42, .8, -13.57, "b5a48e")
                        panel(x, 6.36, 1.25, .61, -13.605, stone)
                if j<3 and m.detail:
                    front(x+.8, z, 1.6-w-.08, h, iron if base else finish, .26 if base else .32)

    # Cartouches at the change from showroom to brick, then the attic order.
    for z in (16.39,46.03):
        front(0,z,30.28,.4,stone,.59)
        front(0,z+.4,30.28,.17,cream,.76)
        if m.detail:
            for i in range(41):
                front((i-20)*.72,z+.06,.29,.29,cream,.72)
        for x in (-14.52,-7.32,0,7.32,14.52):
            front(x,z-1.66,.81,1.69,cream,.52)
            front(x,z-.45,1.17,1.13,stone,.82)
            if m.detail:
                front(x,z-.27,.81,.77,"aca08c",.86)
                front(x,z-.16,.55,.55,cream,.93)
                front(x,z-1.25,.37,.54,stone,.68)
    front(0,53.53,30.28,2.17,stone)
    for z,h,d,p in [(53.76,.18,.56,bronze),(53.94,.94,.45,"716d58"),
                    (54.88,.45,1.24,bronze),(55.33,.22,1.53,metal("788779")),
                    (55.55,.15,1.42,"adb19e")]:
        front(0,z,30.28,h,p,d)
    for x in (-14.55,-7.32,0,7.32,14.55):
        front(x,52.92,.73,1.96,"82826c",.89)
        front(x,53.91,.93,.97,bronze,1.34)
        if m.detail:
            front(x,53.24,.45,1.45,"a29d82",1.43)
    if m.detail:
        for c in bays:
            for j in range(-4,5):
                front(c+j*.69,54.39,.27,.49,"aaa68f",1.06)
                front(c+j*.69,54.01,.36,.27,bronze,.59)

    # Utilitarian yard elevation and sparse lot-line lights above adjoining roofs.
    for j,z in enumerate(floors):
        for c in bays:
            for offset in (-1.86,0,1.86):
                x = c+offset
                panel(x,z,1.25,2.54,13.56,room_window("49606b",x,13.56,z))
                if m.detail:
                    m.box(x,13.58,z-.13,1.5,.22,.13,"bcab98")
                    panel(x,z+1.29,1.25,.1,13.61,iron)
        for side in (-1,1):
            if z < (33 if side<0 else 22):
                continue
            for y in (-6.9,5.55,9.43):
                x = side*15.18
                a,b = y-side*.72,y+side*.72
                m.quad((x,a,z),(x,b,z),(x,b,z+2.64),(x,a,z+2.64),
                       room_window("445866",x,y,z))
                if m.detail:
                    m.box(side*15.2,y,z-.14,.24,1.66,.14,"b2967d")
                    m.box(side*15.21,y,z+1.29,.2,1.44,.1,iron)
    roof(m)


def roof(m):
    for side in (-1,1):
        m.box(15*side,0,55.7,.28,27.04,.42,"988779")
    m.box(0,13.37,55.7,29.72,.30,.42,"988779")
    for x in (-3.65,3.65):
        for y in (-4.55,2.18):
            m.box(x,y,55.7,4.16,4.3,.38,"e5e2cf")
            m.box(x,y,56.08,3.8,3.98,.08,glass("485961"))
            for dx in (-.64,.64):
                m.box(x+dx,y,56.16,.105,4,.09,"ede8db")
            if m.detail:
                m.box(x,y,56.16,3.8,.08,.07,"b5b6aa")

    # Registered survey steps, simplified into paired service runs.
    m.box(12.56,9.79,55.7,5.08,7.16,5.86,wall)
    m.box(12.56,9.79,61.56,5.16,7.25,.24,"d1cab8")
    m.box(12.46,9.67,61.8,1.73,2,.21,zinc)
    m.box(-4.14,10.05,55.7,10.42,3.58,3.1,"aca89b",top="d4d1c5")
    for x,y,w,d,h in [(-13.65,-2.89,2.86,4.78,1.4),(-14.04,1.59,2.1,4.18,1.4),
                      (13.61,-2.72,2.84,4.56,1.5),(5.35,10.24,6,4.74,1.35),
                      (-11.68,9.37,3.01,5,2.08)]:
        m.box(x,y,55.7,w,d,h,zinc,top="777e7e")
        if m.detail:
            for dy in (-1,1):
                m.column(x,y+dy,55.7+h,.72,.14,bronze,10)
                m.column(x,y+dy,55.84+h,.21,.09,zinc,8)
    # Tank bears on the continuous rear machinery house.
    x,y = -3.36,10.06
    m.box(x,y,58.8,3.17,3.14,.64,bronze)
    n = 16 if m.detail else 10
    m.column(x,y,59.44,1.52,3.39,"946649",n,cap=False)
    m.column(x,y,62.83,1.61,.91,"755849",n,upper=.06)
    if m.detail:
        for i in range(5):
            m.column(x,y,59.58+i*.74,1.55,.07,bronze,n,cap=False)
