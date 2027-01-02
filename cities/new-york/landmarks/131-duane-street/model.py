"""Hope Building. Local x runs down Duane toward Church Street."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass

PLACE = dict(name="Hope Building (131–135 Duane Street)", group="building",
             at=[-74.00746164, 40.71638571], angle=-30.88,
             replace=[[0, 0, 3, 3]], view=[.28, -9, 13, 19.51, 30, 19])

stone, edge, recess = "e9d9c2", "fff2d9", "af947c"
iron, sash = metal("57646a"), "dfd8c6"
front = -11.48
mid = .28
pitch = 2.52


def build(m):
    ring = [(-11.58, front), (12.164, front), (12.156, 11.525),
            (-11.602, 11.38), (-11.591, -10.486)]
    m.prism(ring, 0, 23.2, brick("a1705c"), "b9aea0")
    f = m.wall((mid, front), (mid+1, front))
    f.panel(0, 0, 23.71, 23.2, stone, .023)
    rear = m.wall(ring[2], ring[3])
    for j in range(9):
        x = (j-4)*pitch
        for k, z in enumerate((.38, 5.8, 10.5, 14.8, 18.65)):
            s = rear.length/2+x
            tint = room_window("53616a", *rear.pt(s, z))
            rear.panel(s, z, 1.47, 2.66, tint, .05)
            if m.detail:
                rear.box(s, z-.12, 1.68, .19, .14, "c6ae90", .07)
                rear.panel(s, z+1.32, 1.47, .08, iron, .09)
        arcade(m, f, x, j)

    for i in range(10):
        x = (i-4.5)*pitch
        for z, spring in [(0, 3.77), (5.48, 12.46), (14.52, 20.58)]:
            width = .41 if z else .34
            f.box(x, z, width, .27, spring-z, edge, .12)
            f.box(x, spring-.17, .65, .41, .18, edge, .18)
            if m.detail:
                f.box(x, z+.04, width+.13, .35, .32, stone, .15)
                f.box(x, spring-.51, .49, .33, .34, "cfbba1", .14)
                f.box(x, spring-.45, .17, .13, .24, edge, .32)
                for dx in (-.13, .13):
                    f.panel(x+dx, z+.5, .043, spring-z-1.1, "dbc8af", .28)
    for z in (5.24, 14.28):
        f.box(0, z, 23.69, .56, .24, edge, .25)
        if m.detail:
            f.box(0, z-.14, 23.66, .4, .14, recess, .18)
    crown(m, f)
    for x in (-3.78, 3.78):
        escape(m, f, x)
    roof(m)


def arcade(m, f, x, j):
    # One transom row, then two paired storeys within tall arcades.
    for k, (z, spring) in enumerate(((.32, 3.77), (10.54, 12.46), (18.76, 20.58))):
        door = not k and j in (0, 4, 8)
        if door:
            z = .04
        r = .87 if k else .99
        tint = room_window(("455560", "586b75", "657885")[(j+k)%3], *f.pt(x, z))
        n = 12 if m.detail else 6
        f.arch(x, z, 2*r, spring+r-z, tint, .085, n)
        f.panel(x, spring-.08, 2*r, .085, sash, .124)
        if m.detail:
            f.panel(x, z, .052, spring+r-z, sash, .137)
            for sign in (-1, 1):
                f.box(x+sign*(r+.06), z, .12, .19, spring-z, recess, .09)
            for i in range(n):
                def point(a, radius, d):
                    return f.pt(x+radius*cos(a*pi/n), spring+radius*sin(a*pi/n), d)
                for a, b, d, paint in ((r, r+.12, .18, recess), (r+.12, r+.24, .22, edge)):
                    m.quad(point(i,a,d), point(i,b,d), point(i+1,b,d), point(i+1,a,d), paint)
                m.quad(point(i,r,.08), point(i,r,.18), point(i+1,r,.18), point(i+1,r,.08), stone)
        if not k:
            f.box(x, 2.78, 2.09, .28, .16, sash, .13)
            if door:
                f.panel(x, .05, .11, 2.73, iron, .17)
                if m.detail:
                    for dx in (-.13, .13):
                        f.box(x+dx, .98, .042, .12, .57, "bd9153", .15)
            elif m.detail:
                f.box(x, .02, 2.1, .32, .33, sash, .14)
            continue
        low = 5.65 if k == 1 else 14.68
        h = z-low-.76
        f.panel(x, low, 1.76, h, room_window("506572", *f.pt(x, low)), .08)
        f.panel(x, low+h*.51, 1.76, .09, sash, .12)
        f.box(x, z-.16, 1.99, .28, .16, edge, .13)
        if m.detail:
            f.panel(x, low, .056, h, sash, .14)
            f.panel(x, z-.67, 1.79, .51, recess, .071)
            for b in range(-3, 4):
                f.box(x+b*.247, z-.65, .113, .155, .49, stone, .146)


def crown(m, f):
    # Segmental attic with a projecting stepped metal cornice.
    xs = [-11.82]+[i*.4 for i in range(-10, 11)]+[11.82]
    def rise(x):
        return max(0, 1.82*(1-(x/4)**2))
    for x, y in zip(xs, xs[1:]):
        for a, b, d, tint in [(0, .92, .19, stone), (.92, 1.13, .39, recess),
                               (1.13, 1.51, .59, edge)]:
            def p(t, h, out):
                return f.pt(t, 22.03+h+rise(t), out)
            za = 22.03+a+rise(x) if a else 21.78
            zb = 22.03+a+rise(y) if a else 21.78
            m.quad(f.pt(x,za,d), f.pt(y,zb,d), p(y,b,d), p(x,b,d), tint)
            m.quad(p(x,b,d), p(y,b,d), p(y,b,-.22), p(x,b,-.22), edge)
            m.quad(p(y,b,-.22), p(x,b,-.22), f.pt(x,za,-.22), f.pt(y,zb,-.22), stone)
            if a:
                m.quad(p(x,a,-.21), p(y,a,-.21), p(y,a,d), p(x,a,d), stone)
    for x in (-11.69, 11.69):
        f.box(x, 21.86, .26, .9, 1.71, edge, .15)
    if m.detail:
        for j in range(-24, 25):
            x = j*.46
            f.box(x, 22.85+rise(x), .18, .52, .35, edge, .24)


def escape(m, f, x):
    for i, z in enumerate((5.57, 10.38, 14.6, 18.6)):
        f.box(x, z-.12, 4.85, 1.21, .12, iron, .59)
        def line(u, d, h, v, e, k, r=.024):
            m.wire(f.pt(x+u,z+h,d), f.pt(x+v,z+k,e), r, iron)
        for j in range(-2, 3):
            line(j*1.2,1.18,0,j*1.2,1.18,.94)
            if m.detail and j<2:
                for a in (0,.9):
                    line(j*1.2,1.18,a,(j+1)*1.2,1.18,.9-a,.016)
        line(-2.4,1.18,.94,2.4,1.18,.94,.04)
        for u in (-2.4, 2.4):
            line(u,.08,.94,u,1.18,.94)
            line(u,.08,0,u,.08,.94)
        if i:
            drop = z-(5.57,10.38,14.6)[i-1]
            for u in (-.27, .27):
                line(u,.46,0,u,1.14,-drop,.035)
            for j in range(1, 13 if m.detail else 6):
                t = j/(13 if m.detail else 6)
                line(-.27,.46+.68*t,-drop*t,.27,.46+.68*t,-drop*t)


def roof(m):
    # Recessed duplex, planted front terrace and rear service strip.
    for z, x, y, w, d, h in [(23.2,.3,2,22.5,15.6,3.18),(26.38,.9,4,20.3,9.7,3.2)]:
        m.box(x,y,z,w,d,h,"9a9083",top="baac98")
        for sign in (-1,1):
            wall = m.wall((x,y+sign*d/2),(x-sign,y+sign*d/2))
            for i in range(-5,6):
                s = i*(w-.6)/11
                wall.panel(s,z+.13,(w-.6)/11-.11,h-.42,room_window("425762",*wall.pt(s,z)),.055)
        m.box(x,y,z+h-.23,w+.21,d+.19,.19,iron)
    for z, y, width in [(23.2, -10.98, 22.6), (26.38, -5.44, 22)]:
        for i in range(15):
            x = mid+width*(i/14-.5)
            m.wire((x,y,z),(x,y,z+1.05),.032,iron)
        for h in (.52, 1.05):
            m.wire((mid-width/2,y,z+h),(mid+width/2,y,z+h),.032,iron)
    for x in (-11.27,11.84):
        m.box(x,0,23.2,.32,22.52,.72,stone)
    for j in range(-4,5):
        x = j*2.24
        m.box(x,-9.74,23.2,2.16,.92,.52,"826955")
        m.ellipsoid(x,-9.74,23.81,1.15,.68,.6+.2*(j%3),"687442" if j%2 else "4b6042",8,4)
        if j in (-4,-3,1,3):
            m.ellipsoid(x+.6,-9.47,24.26,.79,.7,1.07,"566938",8,4)
    m.box(2,-3.42,26.38,4.7,2.25,.22,iron)
    m.box(2,-3.42,26.6,4.42,2,.14,glass("789097"))
    if m.detail:
        for x in range(5):
            m.box(x,-3.42,26.73,.07,2.06,.07,sash)
    for x in (-7,-3,1,5):
        m.box(x,3.42,29.58,3.3,2.06,.63,"dad4c6")
        for u in (-.79,.79):
            m.column(x+u,3.42,30.21,.62,.09,iron,10)
            if m.detail:
                m.column(x+u,3.42,30.3,.38,.055,"788083",10)
    m.box(8.34,7,29.58,3.66,3.44,.52,iron)
    m.column(8.34,7,30.1,1.58,2.7,"997257",16)
    for z in (30.33,31.44,32.58):
        m.column(8.34,7,z,1.605,.085,iron,16)
    m.column(8.34,7,32.8,1.71,.56,"826754",16,upper=.07)
