"""524 Broadway, with Spring running right to left along the upper edge."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="524 Broadway", at=[-73.99846929, 40.72269484],
             group="building", angle=-31.91, view=[-7, 3, 23, 19.03, 50, 154],
             replace=[[0, 0, 2, 2]], buildingCut=[[-3.247, -9.7, .61, 2.625]])

SW, NW = (-32.544, -7.716), (-32.22, 8.024)
NE, SE = (28.212, 11.083), (28.053, -11.017)
step, toe = (-3.555, -7.718), (-3.554, -11.015)
court = [(-3.54, -6.57), (10.4, -5.91), (10.4, -11.016)]
stone = ashlar("d3c3af")
cream, shade, trim = "efdfc7", "aa917b", "dfcbb2"
iron = metal("393537")


def frontage(m, a, b, count, street):
    wall = m.wall(a, b)
    length = wall.length
    span = (length-.64)/count
    mid = length/2
    # Three distinct orders above the shop, separated by projecting table courses.
    for z, h, depth, paint in [
            (9.18, .48, .43, trim), (13.01, .28, .52, cream),
            (34.35, .33, .47, trim), (41.32, .56, .91, cream),
            (43.69, .42, .54, trim)]:
        wall.box(mid, z, length, depth, h, paint, .08)
        if m.detail:
            wall.box(mid, z-.16, length, depth*.79, .16, shade, .06)
            wall.box(mid, z+h, length, depth+.12, .1, cream, .09)
    for i in range(count):
        x = .32+span*(i+.5)
        width = span*.79
        entry = (street == "B" and i in (1, 2)) or (street == "S" and i == 2)
        for level, z, h in [(0, .18, 4.85), (1, 5.92, 3.16)]:
            wall.panel(x, z-.06, width+.22, h+.12, iron, .04)
            wall.panel(x, z, width, h, room_window("485461", *wall.pt(x, z)), .085)
            if m.detail:
                wall.panel(x, z+h-.86, width, .14, iron, .15)
                for k in (-1, 1):
                    wall.panel(x+k*width*.25, z, .1, h, iron, .14)
        wall.box(x, 5.1, width+.23, .28, .73, trim, .08)
        if entry:
            wall.box(x, 2.89, width+.14, .98, .13, iron, .45)
            wall.panel(x, .18, .12, 2.71, iron, .17)
            wall.panel(x, 2.71, width, .17, iron, .17)
        if street == "S" and i < 4:
            # Canvas canopies at the Crosby end of Spring.
            l, r = x-width*.55, x+width*.55
            m.quad(wall.pt(l, 3.19, 1.14), wall.pt(r, 3.19, 1.14),
                   wall.pt(r, 4.05), wall.pt(l, 4.05), "952333")
            wall.panel(x, 2.94, r-l, .25, "791a29", 1.14)
        if m.detail:
            wall.panel(x, 5.22, width-.22, .5, shade, .24)
            wall.panel(x, 5.29, width-.36, .36, cream, .27)
            wall.box(x, 5.18, .58, .3, .56, trim, .18)
            wall.panel(x, 41.97, span-.35, 1.58, shade, .05)
            wall.panel(x, 42.08, span-.58, 1.36, trim, .1)
        win = span*.244
        for j in range(9):
            z = 9.94 if j == 0 else 13.45+(j-1)*3.51
            h = 2.53 if j < 7 else 2.37
            paint = room_window("536374" if (i+j)%3 else "667885", *wall.pt(x,z))
            if m.detail:
                wall.panel(x, z-.09, span*.71, h+.21, shade, .04)
                wall.panel(x, z-.06, span*.67, h+.1, trim, .075)
                wall.box(x, z-.17, span*.74, .27, .15, cream, .08)
            for side in (-1, 1):
                u = x+side*span*.174
                if m.detail:
                    wall.panel(u, z-.04, win+.12, h+.12, iron, .11)
                    wall.panel(u, z+h*.54, win, .09, iron, .18)
                wall.panel(u, z, win, h, paint, .145)
        if m.detail:
            for k in (-1,1):
                wall.box(x+k*span*.17, 12.45, .44, .34, .38, cream, .09)
            wall.box(x, 33.78, .45, .36, .51, cream, .1)
    for i in range(count+1):
        x = .32+span*i
        wall.box(x, 34.68, .56, .45, 6.63, trim, .09)
        if m.detail:
            wall.box(x, .01, .63, .39, 9.14, stone, .035)
            wall.box(x, 13.35, .62, .32, 20.96, stone, .025)
            for z in (8.6, 33.61, 40.55):
                wall.box(x, z, .74, .54, .48, trim, .12)
                wall.box(x, z+.48, .94, .68, .21, cream, .15)
            for k in (-1,1):
                wall.box(x+k*.33, 40.86, .2, .63, .43, cream, .2)


def build(m):
    outline = [SW, step, toe, (1.232,-11.015), SE, NE, NW]
    tower = [SW, step, *court, SE, NE, NW]
    m.prism(outline, 0, 6.9, stone, cap=False)
    m.cap([step, toe, court[2], court[1], court[0]], 6.9, "827b73")
    m.prism(tower, 6.9, 43.9, stone, cap="aea89b")
    frontage(m, NW, SW, 3, "B")
    frontage(m, NE, NW, 12, "S")
    frontage(m, SE, NE, 4, "C")
    # Secondary brick elevations above the low court and adjoining loft.
    for a,b,n,first in [(court[0],court[1],6,0),(court[1],court[2],2,0),
                        (court[2],SE,7,6)]:
        w = m.wall(a,b)
        w.panel(w.length/2, 6.91, w.length, 36.97, brick("a98069"))
        for i in range(n):
            x = (i+.5)*w.length/n
            for j in range(first,9):
                z = 9.96+j*3.51
                w.panel(x,z,1.21,2.26,room_window("485563",*w.pt(x,z)),.09)
                if m.detail:
                    w.panel(x,z+1.13,1.21,.1,iron,.14)
                    w.panel(x,z-.15,1.45,.14,trim,.14)
    roof = 43.9
    for a,b in zip(tower[:5], tower[1:6]):
        w = m.wall(a,b)
        w.box(w.length/2, roof, w.length, .24, .51, "988373", -.13)
    for x,y,w,d,h,angle in [(-20.02,-4.89,4.89,5.62,4.9,0),
                            (9.32,1.91,10.2,5.2,3.4,.05),
                            (24.81,-8.49,6.42,4.99,3.5,0)]:
        m.box(x,y,roof,w,d,h,brick("a28b79"),angle,top="c6c2b7")
        if m.detail:
            m.box(x,y,roof+h-.18,w+.22,d+.21,.16,"e0dac9",angle)
            for dx in (-1, 1):
                m.box(x+dx*(w*.5-.07),y+dx*w*.5*angle,roof+.72,.23,d*.54,1.81,metal("666361"),angle)
            m.box(x,y,roof+h,w-.28,d-.28,.05,"b9b2a5",angle)
    # Timber tank with dark iron hoops and a low conical lid.
    x,y = -12.3,-1.3
    for dx in (-1.1, 1.1):
        for dy in (-1.1, 1.1):
            m.box(x+dx, y+dy, roof, .31, .31, 1.22, iron)
    m.box(x,y,45.09,3.53,3.53,.16,iron)
    m.column(x,y,45.25,1.97,4.05,"946e51",16)
    m.column(x,y,49.3,2.09,.91,metal("81756a"),16,upper=.09)
    if m.detail:
        for z in (45.44,46.02,46.86,47.95,49.08):
            m.column(x,y,z,2.01,.09,iron,16,cap=False)
    if m.detail:
        for i in range(23):
            u = -30+i*2.5
            m.box(u, 5.6+.05*u, roof, .045, 6.3, .035, "9b968b")
    m.box(-5,1,roof,3.3,3.3,.35,trim)
    m.column(-5,1,44.25,2.21,1.44,glass("69818a"),4,upper=.12,phase=.7854)
    for x,y,n in [(-29,-5,3),(-16,-6,4),(1,-4,2),(21,6,3),(17.9,-9,2)]:
        for i in range(n):
            u = x+i*2.19
            m.box(u,y,roof,1.98,2.25,1.48,metal("918e87"),top="dedbd0")
            if m.detail:
                m.column(u,y,45.38,.74,.14,iron,8)
                m.column(u,y,45.52,.46,.06,metal("767c7a"),8)
