"""Gramercy Park Lofts, Park Avenue South at East 21st Street."""
from art import ashlar, brick, glass, metal, room_window

X, Y = 11.129, 14.842
PLACE = dict(name="Gramercy Park Lofts", at=[-73.98743849, 40.73921763],
             group="building", angle=-29.439, view=[2, -2, 21, 18.93, 43, 3], frame=360,
             replace=[[0, 0, 3, 3]])

stone = ashlar("daccb5")
buff = brick("ab907a")
pier = brick("bda58d")
shadow = "786457"
sash = metal("3b3735")
lip = "eddec3"


def frontage(m, w, avenue):
    # Fourteen lights on Park, ten on 21st. Broad piers separate pairs.
    count = 7 if avenue else 5
    length = w.length
    pitch = (length-1.04)/count
    for z, depth, height, tint in (
        (.05, .19, .58, shadow), (9.46, .24, .18, shadow),
        (9.64, .48, .24, lip), (38.35, .3, .28, shadow),
        (38.63, .72, .24, stone), (38.87, .91, .13, shadow),
        (45.92, .31, .26, lip)):
        w.box(length/2, z, length, depth, height, tint)
    for j in range(count+1):
        s = .52+j*pitch
        w.box(s, 9.88, .78, .22, 28.47, pier)
        w.box(s, 39, .72, .33, 7.3, stone)
        if m.detail:
            for dx in (-.23, 0, .23):
                w.panel(s+dx, 45.42, .09, .74, shadow, .19)
        if j == count:
            continue
        c = s+pitch/2
        if m.detail:
            for k in range(6):
                w.box(c+(k-2.5)*.54, 38.17, .22, .36, .36, stone)
        for i in range(11):
            z = 10.24+i*3.15 if i < 9 else 39.35+(i-9)*3.15
            width = (pitch-.99)/2
            if avenue and i == 10:
                w.panel(c, z-.08, pitch-.79, 2.79, sash, .046)
            for side in (-1, 1):
                x = c+side*(pitch-.76)/4
                tone = ("566470", "405263", "687681")[(i+2*j+side)%3]
                pane = room_window(tone, *w.pt(x, z))
                if m.detail and not (avenue and i == 10):
                    w.panel(x, z-.08, width+.12, 2.49, sash, .042)
                w.panel(x, z, width, 2.56 if i == 10 else 2.31, pane, .079)
                if m.detail:
                    w.panel(x, z+1.22, width, .092, sash, .113)
                    if i < 10:
                        w.panel(x, z+.62, width, .048, sash, .11)
                        w.box(x, z-.14, width+.14, .25, .105, shadow, .035)
                    if 0 < i < 9:
                        # Recessed spandrel panels with small vertical ribs.
                        w.panel(x, z-.77, width, .56, "92735e", .03)
                        for dx in (-.47, 0, .47):
                            w.panel(x+dx, z-.7, .095, .43, "c4a586", .069)
                if side == (1 if avenue else -1) and i < 10:
                    if m.detail:
                        w.box(x+.2, z, .77, .51, .49, "ccc7b7", .21)
                        w.panel(x+.2, z+.065, .64, .35, "626365", .48)
                    else:
                        w.panel(x+.2, z, .77, .49, "c4beaf", .122)

    # A glass lobby on the corner bay of Park, service arch toward 49 E 21st.
    divisions = [0, .28, .55, .79, 1] if avenue else [0, .22, .59, 1]
    for j, (left, right) in enumerate(zip(divisions, divisions[1:])):
        s = length*(left+right)/2
        width = length*(right-left)-1.13
        service = not avenue and j == 0
        lobby = avenue and j == 0
        for z, h in ((.17, 4.23), (5.72, 2.96)):
            if service and z < 1:
                w.arch(s, .1, 2.48, 4.37, sash, .14)
                w.panel(s, .13, 1.97, 3.05, glass("303942"), .17)
                continue
            n = 3 if width < 6 else 4
            bay = width/n
            assert bay > .18 and h > .22
            w.panel(s, z, width, h, sash, .114)
            for k in range(n):
                x = s+bay*(k+.5-n/2)
                w.panel(x, z+.09, bay-.12, h-.18, glass("485863" if z<1 else "788688"), .151)
            if m.detail:
                w.box(s, z+h, width+.18, .27, .12, shadow, .085)
                if z < 1:
                    w.panel(s, 2.92, width, .1, lip, .187)
        if lobby:
            w.box(s, 2.74, width+.05, 1.34, .27, metal("aa9378"), .63)
            w.panel(s, .14, 2.54, 2.55, glass("263742"), .2)
            for dx in (-1.27, 0, 1.27):
                w.panel(s+dx, .14, .09, 2.55, "bbab90", .24)
        elif m.detail:
            for k in range(5):
                w.panel(s, 4.66+.15*k, width, .064, shadow, .13)
        w.box(s, 5.51, width+.27, .42, .16, lip, .061)


def roof(m):
    # Surveyed 49.5 m tier wraps the back and returns as a long narrow spine.
    upper = [(-X,-9), (-2,-9), (-2,9.34), (1.45,9.34),
             (1.45,-9), (6.25,-9), (6.25,9.34), (5,9.34), (5,Y), (-X,Y)]
    m.prism(upper, 46.3, 49.5, brick("987a68"), cap="dad0bc")
    for x0, x1, y0, y1, top, tint in (
        (-X,-5.06,-9,-4.46,53.6,"756b64"), (-X,-4.46,-3,2.74,52.3,"817874"),
        (-X,-8.69,4.89,10.47,51.9,"ad8067"), (-X,-5.6,10.47,12.79,54,"877d70")):
        m.box((x0+x1)/2, (y0+y1)/2, 49.5, x1-x0, y1-y0, top-49.5,
              brick("a78571"), top=tint, bottom=False)
    for y in (-6.9, -1.8, 3.3, 8.4):
        m.box(8.18, y, 46.3, 3.86, .27, 1.39, buff)
    for x,y in ((8.6,1), (-8,-12), (-7,13.65), (-.63,4.2)):
        z = 49.5 if y > 12 else 46.3
        m.box(x,y,z,1.72,1.36,.95,metal("9d9a90"))
        if m.detail:
            m.column(x,y,z+.95,.5,.12,"504f49",8)
    # Silver conical lid and hoops over a fully seated drum.
    x, y = 2.18, 12.06
    n = 16 if m.detail else 10
    m.box(x,y,49.5,4.44,4.44,.48,"6e6259")
    m.column(x,y,49.98,2.11,3.22,"8d735c",n,cap=False)
    for z in (50,51.51,53.06):
        m.column(x,y,z,2.15,.105,metal("504943"),n)
    m.column(x,y,53.2,2.19,.8,metal("c5cbc8"),n,upper=.12)
    for a,b in (((-X,-Y),(X,-Y)), ((X,-Y),(X,Y))):
        w = m.wall(a,b)
        w.box(w.length/2,46.3,w.length,.19,.24,stone,-.13)
        steps = round(w.length/1.65)
        for i in range(steps+1):
            w.box(.09+(w.length-.18)*i/steps,46.54,.09,.09,.81,sash,-.13)
        w.box(w.length/2,47.35,w.length,.12,.09,sash,-.13)


def build(m):
    outline = [(-X,-Y),(X,-Y),(X,Y),(-X,Y)]
    m.prism(outline, 0, 9.88, stone, cap=False)
    m.prism(outline, 9.88, 39, buff, cap=False)
    m.prism(outline, 39, 46.3, brick("c6ac8c"), cap="cbb99e")
    frontage(m, m.wall(outline[0],outline[1]), False)
    frontage(m, m.wall(outline[1],outline[2]), True)
    roof(m)
