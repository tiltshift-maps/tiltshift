"""Limestone corner of Fifth and East 20th. Local x runs along 20th."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window

X, Y = 15.28, 4.029
PLACE = dict(name="133 Fifth Avenue", at=[-73.99070556, 40.73944606],
             angle=-28.82298, group="building", replace=[[0, 0, 2, 2]],
             frame=385, view=[-2, 1, 20.5, 19.55, 50, 168])

stone = "e4cfae"
lip = "f5e3c6"
shade = "a88c70"
iron = metal("403e3b")
trim = "594d44"


def lights(w, s, z, width, height, rise, detail):
    # Square, segmental and semicircular heads share the same sash.
    pane = room_window("55717b", *w.pt(s, z))
    for edge, material, out in ((.14, shade, .024), (.08, trim, .05), (0, pane, .08)):
        if not detail and edge == .14:
            continue
        r = width / 2 + edge
        spring = z + height - rise
        w.panel(s, z-edge, 2*r, spring-z+edge+(0 if rise else edge), material, out)
        if rise:
            n = 8 if detail else 4
            def head(j):
                return w.pt(s+r*cos(pi*j/n), spring+(rise+edge)*sin(pi*j/n), out)
            for j in range(n):
                w.model.tri(w.pt(s, spring, out), head(j), head(j+1), material)
    if detail:
        w.panel(s, z+height*.46, width+.04, .085, iron, .109)
        w.box(s, z-.18, width+.34, .23, .11, stone, .09)


def railing(w, s, z, width, depth, detail):
    w.box(s, z-.2, width, depth, .2, shade, depth/2)
    w.box(s, z-.09, width+.1, depth+.08, .12, lip, depth/2)
    for i in range(round(width/2)+1):
        t = s+width*(i/round(width/2)-.5)
        w.box(t, z, .24, .26, .84, stone, depth-.12)
        if detail:
            w.box(t, z+.79, .32, .33, .1, lip, depth-.12)
            w.box(t, z-.45, .23, depth*.75, .25, shade, depth*.375)
    w.box(s, z+.74, width, .08, .08, iron, depth-.1)
    count = round(width/(.17 if detail else .46))
    for j in range(1, count):
        w.panel(s+width*(j/count-.5), z, .05, .75, iron, depth-.1)


def shop(w, s, width, avenue, entrance, detail):
    # Projecting central display, angled returns, separate sidelights on Fifth.
    w.panel(s, .06, width, 5.18, trim, .035)
    span = 2.55 if avenue else width-.22
    pane = room_window("778885", *w.pt(s, .5))
    if entrance:
        w.panel(s, .1, width-.32, 4.8, iron, .08)
        for d in (-1, 1):
            w.panel(s+d*.59, .18, 1.04, 2.95, pane, .12)
            w.panel(s+d*.11, .97, .05, .68, lip, .16)
        w.panel(s, 3.32, 2.25, 1.28, glass("62777a"), .115)
    else:
        if avenue:
            for d in (-1, 1):
                t = s+d*2.07
                w.panel(t, .15, 1.24, 3.53, glass("455862"), .08)
                w.panel(t, 3.84, 1.24, .8, glass("526570"), .08)
                w.box(t, 3.66, 1.42, .24, .16, stone, .12)
        corners = [w.xy(s+span*k, v) for k,v in
                   ((.5,.07),(.34,.48),(-.34,.48),(-.5,.07))]
        corners.reverse()
        m = w.model
        m.prism(corners, .06, .51, shade)
        m.prism(corners, .51, 3.85, pane)
        m.prism(corners, 3.85, 4.55, iron)
        m.prism(corners, 4.55, 4.92, stone)
        if detail:
            for x,y in corners:
                m.box(x, y, .44, .12, .12, 4.3, lip)
            for z in (.5,3.8,4.49,4.91):
                m.prism([(x+w.sn*.055,y-w.cs*.055) for x,y in corners], z, z+.09, lip)
    w.panel(s, 5.35, width, 4.12, trim, .04)
    for i in (-1,0,1):
        t = s+i*width/3
        w.panel(t, 5.49, width/3-.19, 3.85, room_window("475f69", *w.pt(t,5.49)), .08)
        if detail:
            w.panel(t, 8.32, width/3-.13, .12, stone, .12)
    for i in (-1,1):
        w.box(s+i*width/6, 5.32, .125, .19, 4.13, stone, .11)


def facade(w, avenue, detail):
    length = w.length
    n = 1 if avenue else 5
    stride = (length-.92)/n
    for i in range(n+1):
        t = .46+i*stride
        w.box(t, 0, .91, .24, 9.62, ashlar("d9c4a6"), .07)
        w.box(t, 0, .94, .32, 1.36, "a09585", .08)
        if detail:
            for j in range(12):
                w.box(t, 1.45+j*.65, .93, .16, .56, stone, .2)
            for z in (1.32,9.14,9.42):
                w.box(t, z, 1.02, .43, .14, lip, .1)
    for i in range(n):
        s = .46+(i+.5)*stride
        shop(w, s, stride-.92, avenue, not avenue and i==0, detail)
        centers = [s-2.04,s,s+2.04] if avenue else [s-1.05,s+1.05]
        for floor in range(7):
            z = 10.65+floor*3.78
            for t in centers:
                lights(w, t, z, 1.23, 2.54 if floor<6 else 2.36,
                       .615 if floor==6 else .26 if floor==5 else 0, detail)
            if floor in (2,4,5):
                w.box(s, z-.25, centers[-1]-centers[0]+1.71, .26, .14, lip, .1)
        if i==n-1:
            railing(w, s, 21.76, 6.05 if avenue else 4.05, .68, detail)
    # Returning courses, deep crown and projecting modillions.
    for z,d,h,c in ((9.52,.25,.46,stone),(9.98,.48,.21,shade),(10.19,.54,.12,lip),
                    (13.73,.31,.21,lip),(32.63,.32,.18,shade),(32.81,.4,.14,lip),
                    (36.23,.26,.24,lip),(36.47,.39,.68,shade),
                    (37.15,.9,.28,lip),(37.43,.78,.39,stone),(37.82,.96,.22,lip)):
        extension = 0 if avenue else d
        w.box(length/2+extension/2, z, length+extension, d, h, c, d/2)
    if detail:
        for i in range(round(length/.71)):
            t = .34+i*.71
            w.box(t, 36.59, .27, .6, .56, stone, .44)
            w.box(t, 36.99, .34, .64, .15, lip, .5)
        for z in (9.76,32.48):
            for i in range(round(length/.34)):
                w.panel(.17+i*.34, z, .18, .15, lip, .29)


def escape(w, detail):
    m = w.model
    for i in range(8):
        z = 5.19+i*3.78 if i==0 else 10.37+(i-1)*3.78
        w.box(3.42, z, 4.22, 1.09, .13, iron, .61)
        w.box(3.42, z+1, 4.22, .08, .07, iron, 1.14)
        for t in (1.34,5.5):
            w.box(t, z, .07, 1.12, .065, iron, .6)
            w.box(t, z+.99, .07, 1.12, .07, iron, .6)
        for j in range(17 if detail else 5):
            w.panel(1.34+j*(.26 if detail else 1.04), z, .05, 1, iron, 1.15)
        if i<7:
            dz = 5.18 if i==0 else 3.78
            a,b = (1.78,5.06) if i%2 else (5.06,1.78)
            for h in (0,.92):
                m.beam(w.pt(a,z+h,.95), w.pt(b,z+dz+h,.95), .066 if not h else .039, iron,4)
            if detail:
                for j in range(1,15):
                    w.box(a+(b-a)*j/15, z+dz*j/15, .23, .66, .06, iron, .64)
    for t in (3.1,3.7):
        w.box(t, 33, .07, .08, 5.65, iron, .99)
    if detail:
        for j in range(15):
            w.box(3.4, 33+j*.38, .6, .07, .055, iron, .99)


def roof(m):
    m.box(0, Y-.12, 38.3, 2*X, .24, .3, stone)
    m.box(-X+.12, -.12, 38.3, .24, 2*Y-.24, .3, stone)
    # Registered GML terraces, step at east end and stair housing.
    pent = [(-12.72,-Y),(7.56,-Y),(7.56,-1.62),(6.09,-1.62),(6.09,.53),(-12.72,.53)]
    m.prism(pent,38.3,41.39,metal("776e65"))
    m.prism(pent,41.39,41.5,"d0c6b2")
    front = m.wall(pent[4],pent[5])
    for j in range(12):
        s = .88+1.55*j
        front.panel(s,38.48,1.42,2.52,room_window("506372",*front.pt(s,38.48)))
    m.box(-3.33,-1.61,41.5,16.9,.27,.05,"87837a")
    m.box(-5,-1.64,41.55,1.13,.94,.13,glass("64818b"))
    m.prism([(10.81,-.87),(14.14,-.87),(14.14,.1),(13.44,.1),
             (13.44,2.15),(10.81,2.15)],38.3,40.5,metal("817970"),cap="c3b9a5")
    for y in (-2.86,1.64):
        m.box(9,y,38.31,1.41,1.31,.92,metal("959590"))
        m.column(9,y,39.23,.49,.07,iron,8)
        if m.detail:
            m.column(9,y,39.3,.15,.06,"bdb8a8",8)


def build(m):
    ring = [(-X,-Y),(X,-Y),(X,Y),(-X,Y)]
    m.cap(ring,38.3,"89857d")
    for i in range(4):
        w = m.wall(ring[i],ring[(i+1)%4])
        w.panel(w.length/2,0,w.length,38.3,"dfc9a9" if i>=2 else brick("a38068"),0)
        if i<2:
            continue
        facade(w,i==3,m.detail)
        if i==2:
            escape(w,m.detail)
    roof(m)
