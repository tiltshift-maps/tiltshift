"""Chelsea Flats. Positive Y looks across West 22nd, east is viewer left."""
from art import circle, brick, glass, metal, room_window

PLACE = dict(name="Chelsea Flats", at=[-73.99461357, 40.74256344],
             angle=-29.1155, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 9, 23, 19.05, 26, -123], detail=36, frame=350)

W, F = 17.14944, 13.33925
buff = brick("d3b293")
stone, light, shade = "e5cfb2", "f4e3ca", "af9279"
iron, edge = metal("393635"), metal("706962")
red = metal("803332")
roof = "827c77"


def build(m):
    b = m.box
    fine = m.detail
    # Main loft and higher front terrace slab
    b(0, 0, 0, W, F*2, 46.2, buff, top=roof)
    b(0, (F-5.51)/2, 46.2, W, F+5.51, .2, shade, top="a59787")

    def face(x, z, w, h, paint, depth):
        assert min(w, h, depth) > 0
        b(x, F+depth/2, z, w, depth, h, paint)

    def pane(x, z, w, h, out, key, color="52717b", rear=False):
        assert w > .25 and h > .35
        sign = -1 if rear else 1
        wall = m.wall((sign, sign*F), (-sign, sign*F))
        s = 1-sign*x
        tint = room_window(color, x, sign*F, key)
        wall.panel(s, z, w, h, iron, out)
        wall.panel(s, z+.11, w-.21, h-.22, tint, out+.04)
        if fine:
            wall.panel(s, z+.46*h, w-.12, .094, iron, out+.08)
            wall.panel(s, z+h-.12, w, .07, edge, out+.09)

    # Rusticated base, shop glazing and bracketed east portal
    face(0, 0, 17.12, 9.35, stone, .09)
    for x in (-6.19, 6.19):
        face(x, 0, 2.18, 4.83, iron, .15)
        face(x, .13, 1.86, 4.35, glass("385358"), .19)
        face(x, 3.06, 2.16, .18, edge, .24)
        face(x, .09, .09, 2.94, iron, .26)
        if fine:
            for j in range(1, 16):
                for u, w in ((8, .99), (4.61, .79)):
                    face(u*x/6.19, j*.565, w, .05, shade, .14)
    for x in (5.1, 7.28):
        face(x, 3.85, .34, .78, shade, .44)
        face(x, 4.36, .46, .33, light, .65)
    face(6.19, 4.69, 3.18, .23, light, .83)
    face(0, 0, 8.36, 4.97, red, .17)
    for x in (-3.1, -1.91, -.55, .55, 1.91, 3.1):
        face(x, .43, 1.01, 3.46, glass("709491"), .21)
        if fine:
            face(x, 3, 1.09, .11, red, .26)
            if abs(x) < 1:
                face(x*.26, 1, .06, .57, stone, .29)
    if fine:
        for j in range(5):
            face(0, 4.04+j*.15, 8.15, .06, iron, .23)
    face(0, 4.94, 9.1, .24, edge, .38)
    for x in (-6.19, -3.12, -1.07, 1.07, 3.12, 6.19):
        pane(x, 5.47, 1.76 if abs(x)>5 else 2.02, 3.15, .14, 5.47)
    face(0, 8.95, 17.13, .34, shade, .24)
    face(0, 9.29, 17.14, .32, light, .54)

    # Eight floors of steel sash in a continuous five-light recess.
    face(0, 9.61, 9.89, 28.65, iron, .063)
    for j in range(8):
        z = 9.68+j*3.56
        for i in range(-2, 3):
            x = i*1.94
            pane(x, z+.23, 1.89, 2.58, .104, z, ("526974","627e87","546e7c")[(j+i)%3])
            if fine:
                face(x, z+2.99, 1.72, .38, edge, .13)
                face(x, z+3.045, 1.56, .25, metal("514a45"), .17)
        face(0, z+2.81, 9.86, .13, edge, .23)
        for x in (-6.29, 6.29):
            pane(x, z+.24, 1.52, 2.55, .055, z)
            face(x, z+.098, 1.83, .14, shade, .29)
            if fine:
                face(x, z+2.81, 1.75, .28, stone, .08)
                face(x, z+2.76, .32, .42, shade, .16)
    for x in (-8, 8):
        face(x, 9.61, .75, 28.73, buff, .16)
    face(0, 38.34, 17.08, .4, light, .43)
    for i in range(-3, 4):
        x = i*2.22
        for z in (38.89, 42.38):
            pane(x, z, 1.67, 2.83, .087, z)
        face(x, 41.73, 1.72, .29, shade, .19)
        if fine:
            for dx in (-.55, 0, .55):
                face(x+dx, 41.77, .28, .19, light, .25)
    for i in range(8):
        x = (i-3.5)*2.22
        face(x, 38.74, .47, 6.74, stone, .31)
        face(x, 45.18, .69, .3, light, .39)
        if fine:
            for dx in (-.12, .12):
                face(x+dx, 39, .065, 6, shade, .35)
        if i in (0, 1, 6, 7):
            for j in range(3):
                face(x, 37.26+.36*j, .37+.12*j, .36, stone, .32+.13*j)
    face(0, 45.48, 17.1, .61, stone, .28)
    face(0, 46.09, 17.14, .31, light, .51)
    for j in range(11):
        z = 5.62+3.61*j
        for i in range(8):
            x = (i-3.5)*2.01
            pane(x, z, 1.65, 2.5, .05, z, rear=True)
            if fine:
                b(x, -F-.1, z-.14, 1.8, .2, .14, shade)

    # Surveyed notch and returns of the duplex level
    east, west = W/2, -W/2
    outline = [(west,-5.51),(5.4,-5.51),(5.4,6.72),(4.14,6.72),
               (4.14,4.68),(-5.93,4.68),(-5.93,6.82),(west,6.82)]
    m.prism(outline, 46.4, 50.7, "b59177", cap="ba907d")
    for a, c, n in [((4.14,4.68),(-5.93,4.68),6), ((west,-5.51),(5.4,-5.51),8)]:
        wall = m.wall(a,c)
        step = wall.length/n
        for i in range(n):
            u = (i+.5)*step
            wall.panel(u,46.53,step-.1,3.48,room_window("476d79",*wall.pt(u,46.53)))
            if fine:
                wall.panel(u,49.1,step-.06,.1,iron,.08)
    b((east+5.4)/2, -4.245, 46.4, east-5.4, 2.53, 4.3, buff, top=roof)
    b((east+5.4)/2, 1.87, 46.4, east-5.4, 9.7, 7, "aa876f", top=roof)
    # Water tower on the tall service block
    x, y = 6.98, 4.63
    b(x,y,53.4,2.82,2.82,.51,iron)
    n = 20 if fine else 12
    m.cap(circle(x,y,1.55,n,0)[::-1],53.91,iron)
    m.column(x,y,53.91,1.55,3.9,"99704e",n)
    for z in ([54,54.5,55.1,56,56.95,57.65] if fine else [54,57.65]):
        m.column(x,y,z,1.59,.09,iron,n,cap=False)
    m.column(x,y,57.81,1.66,.59,"bf956c",n,upper=.09)

    # Greenhouse-like rear roof strip and service plant
    b(-.8,-7.17,46.2,13.3,3.23,1.03,edge,top=glass("9fc4ba"))
    for i in range(12):
        b(-7.31+i*1.18,-7.17,47.23,.08,3.2,.08,light)
    for x,y,z,w,d in [(-5.6,-10.9,46.2,4,3.8),(3.9,-10.3,46.2,5,2.7),
                      (-7,1.75,50.7,2,5.6),(1.9,-1.2,50.7,1.5,5.3)]:
        b(x,y,z,w,d,1.05,edge,top="b9b6ad")
        if fine:
            for j in (-1,1):
                m.column(x,y+j*d*.23,z+1.05,min(w,d)*.19,.12,iron,10)
    for x in (-8.36,8.36):
        for y,z,d in ((10.06,46.4,6.4),(-9.4,46.2,7.6)):
            b(x,y,z,.26,d,.76,stone)
    for y,z in ((13.16,46.4),(-13.16,46.2)):
        b(0,y,z,16.64,.23,.74,stone)
