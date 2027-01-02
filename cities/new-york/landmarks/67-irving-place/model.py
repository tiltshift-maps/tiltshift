from art import brick, ashlar, metal, glass, room_window

# Front faces local -Y. X increases up Irving Place.
W, D = 6.964, 12.141
PLACE = dict(name="67 Irving Place", at=[-73.98707364, 40.73675634],
             angle=60.93963, group="building", view=[0, -4, 23, 18.98, 61, -42],
             replace=[[0, 0, 2, 2]])

ivory, trim, shade = "e8ddc7", "f6ebd3", "b5a690"
bronze, patina, edge = metal("584540"), metal("46837b"), metal("86b4a2")
iron = metal("393b41")


def frontage(m):
    f = m.wall((0, -D), (W, -D))
    def ledge(z, d, h, color):
        f.box(0, z, W*2, d, h, color, d/2)

    f.panel(0, 0, 2*W, 9.2, ashlar("d8c39f"), .025)
    f.panel(0, 9.2, 2*W, 36.3, ashlar("dfd6c6"), .025)
    bays = [(-4.69, 2), (0, 5), (4.69, 2)]
    for x, n in bays:
        width = 1.105*n
        f.panel(x, .06, width+.16, 8.02, bronze, .075)
        f.panel(x, .22, width, 3.46, glass("35454e"), .11)
        f.panel(x, 5.32, width, 2.67, glass("4c606c"), .11)
        f.box(x, 4.04, width+.15, .17, 1.04, bronze, .14)
        if m.detail:
            for j in range(1, n):
                f.box(x+(j-n/2)*1.105, .12, .09, .11, 7.92, iron, .17)
            for z in (2.75, 6.53, 7.32):
                f.panel(x, z, width, .078, iron, .24)
            for j in range(n):
                f.panel(x+(j+.5-n/2)*1.105, 4.23, .94, .65, "856a57", .25)
            for j in range(-2, 3):
                t = x+j*width/5
                f.panel(t, 8.1, .035, .55, shade, .08)
    # The lobby occupies the left opening beside the wider display glass.
    f.box(-4.69, 2.93, 2.65, 1.58, .19, iron, .79)
    if m.detail:
        for x in (-4.85, -4.53):
            f.box(x, .93, .045, .12, .63, "d5b985", .29)
        for j in range(17):
            f.panel(0, .38+.485*j, 2*W, .046, "917d64", .056)
        for j in range(31):
            f.box((j-15)*.442, 8.76, .23, .26, .2, trim, .16)
        for x in (-4.5, 0, 4.5):
            m.beam(f.pt(x, 8.43, .24), f.pt(x, 10.6, 2.1), .048, iron)
    ledge(8.62, .23, .14, ivory)
    ledge(8.95, .37, .24, trim)
    ledge(9.19, .43, .075, patina)

    for x in (-6.38, -3.28, 3.28, 6.38):
        f.box(x, 9.26, .81, .16, 36.19, ivory, .12)
        if m.detail:
            for dx in (-.34, .34):
                f.box(x+dx, 9.27, .076, .11, 34, trim, .24)
            for z, w in [(42.54, .87), (42.82, 1.01), (43.04, 1.15)]:
                f.box(x, z, w, .41, .21, trim, .24)
    for row in range(10):
        z = 9.39+3.39*row
        for x, n in bays:
            step = 1.09
            f.panel(x, z-.06, n*step+.12, 2.41, bronze, .085)
            for j in range(n):
                s = x+step*(j+.5-n/2)
                paint = room_window(("536a78", "475c6c", "5d7280")[(row+j)%3], *f.pt(s, z))
                f.panel(s, z+.055, .94, 2.17, paint, .122)
                if m.detail:
                    f.panel(s, z+1.08, .95, .064, bronze, .16)
                    f.box(s-.522, z, .063, .10, 2.27, "967965", .14)
                    if row < 9:
                        f.panel(s, z+2.51, .98, .62, shade, .08)
                        f.panel(s, z+2.54, .91, .56, ivory, .12)
            f.box(x, z-.14, n*step+.22, .24, .135, trim, .15)
            if m.detail:
                f.box(x, z+2.32, n*step+.22, .22, .105, ivory, .13)
    ledge(42.97, .33, .17, trim)
    # Bowed central pediment with stepped copper fascias and block modillions.
    def rise(x):
        return max(0, 1.38*(1-(x/3.35)**2))

    xs = [-W]+[3.35*i/8 for i in range(-8, 9)]+[W]
    for a, b in zip(xs, xs[1:]):
        def p(x, z, d):
            return f.pt(x, z+rise(x), d)
        m.quad(f.pt(a, 43.15, .22), f.pt(b, 43.15, .22),
               p(b, 44.62, .22), p(a, 44.62, .22), ivory)
        for z, h, d, color in [(44.62, .16, 1.02, patina), (44.78, .11, 1.10, edge),
                               (44.89, .49, .95, patina), (45.38, .12, 1.07, edge)]:
            m.quad(p(a,z,d), p(b,z,d), p(b,z+h,d), p(a,z+h,d), color)
            below = {44.62: 0, 44.78: 1.02, 44.89: .95, 45.38: .95}[z]
            if below < d:
                m.quad(p(a,z,below), p(b,z,below), p(b,z,d), p(a,z,d), patina)
            if z in (44.78, 45.38):
                back = .95 if z == 44.78 else 0
                m.quad(p(a,z+h,d), p(b,z+h,d), p(b,z+h,back), p(a,z+h,back), color)
        m.quad(p(b,44.62,0), p(a,44.62,0), p(a,45.5,0), p(b,45.5,0), patina)
    for x in (-W,W):
        f.box(x,44.62,.06,1.05,.88,patina,.53)
    for i in range(-9, 10):
        x = i*.728
        f.box(x,44.22+rise(x),.24,.71,.43,edge,.55)
    if m.detail:
        for i in range(-6, 7):
            x = i*.43
            f.box(x,43.29,.28,.17,.53+rise(x)*.60,trim,.34)


def returns(m):
    for sign in (-1, 1):
        wall = m.wall((sign*W, 0), (sign*W, sign))
        # Dark masonry outlines the two upper floors and the end panels.
        for z in (36.2, 43.12, 44.97):
            wall.panel(0, z, D*2, .39, "746256")
        for y in (-11.85, -8.1, -3.83, 1.02, 4.18, 8.65, 11.81):
            z = 16.6 if abs(y)>8 else 36.3
            wall.panel(sign*y, z, .36, 45.38-z, "746256", .055)
        for row in range(2, 10):
            z = 9.44+3.39*row
            for y in (-9.35, -2.4, 2.33, 5.26, 7.71):
                if y < -8 and row != 9:
                    continue
                s = sign*y
                wall.panel(s,z,1.08,2.03,iron,.035)
                wall.panel(s,z+.08,.91,1.86,room_window("415564",*wall.pt(s,z)),.069)
                if m.detail:
                    wall.panel(s,z+.99,.94,.08,iron,.10)
                    wall.box(s,z-.12,1.22,.19,.12,shade,.1)
    rear = m.wall((0,D), (-W,D))
    for i in range(11):
        z = 5.98+3.39*i
        for x in (-5.16,-3.56,-1.75,1.75,3.56,5.16):
            rear.panel(x,z,1.18,2.02,room_window("485966",*rear.pt(x,z)))
            if m.detail:
                rear.panel(x,z+.92,1.19,.09,iron,.075)
                rear.box(x,z-.12,1.36,.22,.12,shade,.1)


def roof(m):
    def box(x,y,z,w,d,h,c):
        m.box(x,y,z,w,d,h,c,bottom=False)
    for x in (-W+.13,W-.13):
        box(x,0,45.5,.26,2*D,.43,shade)
    box(0,D-.13,45.5,W*2-.52,.26,.43,shade)
    box(5.065,5.59,45.5,3.79,6.28,3.42,brick("afa28e"))
    box(5.04,5.59,48.92,3.84,6.36,.18,"e1dbca")
    # Multi-light roof lantern, curb lights, and plant along south edge.
    box(2.21,-.7,45.5,7.98,6.25,.43,iron)
    box(2.21,-.7,45.93,7.8,6.05,.14,glass("78979f"))
    for i in range(9):
        box(2.21+.96*(i-4),-.7,46.07,.07,6.1,.085,"b9c6c3")
    for i in range(5):
        box(2.21,-.7+1.48*(i-2),46.07,7.8,.075,.09,"b9c6c3")
    for x,y in [(5,-5.65),(-5,-6.5),(-3,-2.3)]:
        box(x,y,45.5,2.18,2.12,.42,ivory)
        box(x,y,45.92,1.74,1.68,.09,glass("526473"))
    for i in range(4):
        x,y = -5.13, .36+i*1.51
        box(x,y,45.5,2.05,1.36,1.07,metal("bab6a9"))
        m.column(x,y,46.57,.51,.1,iron,10)
        if m.detail:
            m.column(x,y,46.67,.17,.07,shade,8)
            box(-3.81,y,45.6,.47,1.52,.61,metal("89877d"))
    tx,ty = 4.12,10.25
    for dx in (-.94,.94):
        for dy in (-.94,.94):
            box(tx+dx,ty+dy,45.5,.2,.2,1.63,iron)
    m.column(tx,ty,47.1,1.39,2.94,"8e7360",16)
    for z in (47.2,48.12,49.08,49.92):
        m.column(tx,ty,z,1.42,.077,iron,16,cap=False)
    m.column(tx,ty,50.04,1.49,.74,metal("534c48"),16,upper=.09)


def build(m):
    m.box(0,0,0,2*W,2*D,45.5,brick("bcad99"),top="aba295",bottom=False)
    frontage(m)
    returns(m)
    roof(m)
