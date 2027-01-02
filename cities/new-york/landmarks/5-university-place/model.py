"""Weinstein Hall. Across the block is +x, uptown is +y."""
from math import cos, pi, sin
from art import brick, ashlar, metal, room_window, glass

PLACE = dict(name="NYU Weinstein Hall", at=[-73.99483502, 40.73095882],
             angle=-32.72, group="building", replace=[[0, 0, 3, 3]],
             view=[-14, -2.5, 15, 18.97, 55, 111], frame=366)

clay = brick("b6674c")
stone = ashlar("d8cbb6")
edge = metal("dfdfd7")
sash = metal("868d8a")
iron = metal("343e43")
tar = "716c68"
front = -22.835
pitch = 40.72 / 12


def rooms(m, a, b, n, first, street=False):
    wall = m.wall(a, b)
    for floor in range(first, 8):
        z = 4.94 + floor * 3.05
        for i in range(n):
            s = (i + .5) * wall.length / n
            tint = ("537185", "8eabb6", "587182", "718893", "aec0c2")[(i*3+floor*floor+floor*i)%5]
            pane = room_window(tint, *wall.pt(s, z))
            wall.panel(s, z, 1.48, 2.35, iron, .03)
            wall.panel(s, z+.42, 1.34, 1.83, pane, .065)
            if m.detail:
                wall.panel(s, z+.035, .078, 2.26, sash, .09)
                wall.panel(s, z+.33, 1.4, .085, sash, .095)
                if street:
                    for t in (.08, .18, .28):
                        wall.panel(s, z+t, 1.38, .04, sash, .083)
                    wall.box(s, z-.05, 1.54, .16, .075, sash, .045)
                    wall.panel(s, z+2.35, 1.62, .11, brick("964a37"), .021)


def canopy(m, wall, s, reach):
    # Barrel shells with exposed narrow fascia and matching soffit.
    count = 10 if m.detail else 4
    def point(i, d, h):
        f = 2*i/count-1
        return wall.pt(s+1.65*f, 3.78+.36*(1-f*f)+h, d)
    for i in range(count):
        j = i+1
        for d, e, h, k, color in [
                (0, reach, .21, .21, "bfc5c1"), (reach, 0, 0, 0, "b1aa99"),
                (reach, reach, .21, 0, edge)]:
            m.quad(point(i,d,h), point(i,e,k), point(j,e,k), point(j,d,h), color)
    for i in (0, count):
        m.quad(point(i,0,0), point(i,reach,0), point(i,reach,.21), point(i,0,.21), sash)


def entrance(m):
    w = m.wall((front,17.79), (front,-22.93))
    for i in range(12):
        s = (i+.5)*pitch
        if i in (5,6):
            w.panel(s,.35,3.02,4.04,metal("756f66"),.047)
            for j in range(17 if m.detail else 7):
                w.panel(s+(j-(8 if m.detail else 3))*(.17 if m.detail else .43),
                        .38,.059,3.52,edge,.09)
        else:
            framing = metal("245450") if i>=7 else edge
            w.panel(s,.31,3.04,4.1,framing,.048)
            pane = room_window("39616a" if i>=7 else "84979a", *w.pt(s,.51))
            for j in (-1,0,1):
                x = s+j*.96
                w.panel(x,.51,.875,2.75,pane,.084)
                w.panel(x,3.36,.875,.92,glass("40565c"),.084)
                if m.detail and i in (4,7):
                    w.panel(x,1.35,.9,.105,framing,.105)
                    w.box(x+.29,1.08,.04,.1,.58,edge,.11)
        if i in (4,5,6):
            canopy(m,w,s,3.16 if i==4 else 1.48)
        if i:
            w.box(i*pitch,0,.55,.39,4.42,stone,.09)
            if m.detail:
                w.box(i*pitch,4.5,.38,.32,.135,iron,.12)
    # Steps, landing and short guard at the light well.
    for j in range(3):
        w.box(7.925*pitch,.135*j,7.87*pitch,2.52-.34*j,.135,"aba99f",1.22-.17*j)
    w.box(2*pitch,0,3.96*pitch,1.66,.36,stone,.81)
    for j in range(9):
        w.box(.14+1.66*j,.36,.072,.072,1,iron,1.54)
    w.box(6.78,1.34,13.47,.09,.075,iron,1.54)
    if m.detail:
        for j in range(66):
            w.panel(.2+.2*j,.36,.034,.99,iron,1.54)
    # Blank fabric on an angled staff.
    s = 5*pitch
    m.beam(w.pt(s,7.68),w.pt(s,10.2,4.8),.051,edge)
    m.quad(w.pt(s,7.03,3),w.pt(s+.29,7.64,4.68),
           w.pt(s+.29,10.12,4.68),w.pt(s,9.25,3),"f4efe1")


def plant(m):
    for x,y,w,d,h in [(-16.08,6.74,7.78,22.1,32.6),(15.75,10.85,7.86,23.68,34.6)]:
        m.box(x,y,29.7,w,d,h-29.7-(.42 if x>0 else .12),brick("865146"),top=tar,bottom=False)
        for side in (-1,1):
            m.box(x+side*(w/2-.12),y,h-(.42 if x>0 else .12),.24,d,(.42 if x>0 else .12),sash,top="a8a399")
            face = m.wall((x+side*w/2,y-side*d/2),(x+side*w/2,y+side*d/2))
            for j in range(3):
                c = 3+j*6
                face.panel(c,30.31,3.96,1.63,iron)
                if m.detail:
                    for k in range(6):
                        face.panel(c,30.45+k*.24,3.88,.055,sash,.06)
    # Bank of fans set into the rear plant roof, with a long service duct.
    m.box(15.18,13.48,34.18,4.91,15.4,.17,sash,top=iron)
    for i in range(4):
        y=8.42+3.44*i
        m.column(15.18,y,34.35,1.58,.14,edge,16)
        m.column(15.18,y,34.49,1.38,.08,iron,16)
        if m.detail:
            for blade in range(8):
                angle = blade*pi/4
                m.box(15.18+.79*cos(angle),y+.79*sin(angle),34.57,1.04,.22,.02,
                      sash,angle=angle+.21,bottom=False)
            m.column(15.18,y,34.57,.32,.03,edge,10)
    m.box(21.83,9.4,29.7,1.05,19,1.26,sash,top=edge)
    for y in (1,9,17):
        m.box(20.75,y,29.94,1.55,.96,.82,"aaa9a2")
    for x,y,z in [(-20.88,13.6,29.7),(-20.76,-3.2,29.7),(-14,-7,29.7),
                  (15,-4,29.7),(20,-11,29.7),(4,12,8.9),(-6,12,8.9)]:
        m.box(x,y,z,1.42,1.7,.71,sash,top="b9bcb2")
        if m.detail:
            m.column(x,y,z+.71,.49,.12,iron,10)


def build(m):
    outline = [(front,-22.93),(-8.95,-22.93),(-1.37,-22.86),(-1.37,-15.83),
               (8.74,-15.83),(23.71,-15.84),(23.72,21.1),(23.39,21.1),
               (23.39,22.69),(9.3,22.69),(9.3,17.79),(front,17.79)]
    m.prism(outline,0,8.9,clay,cap="888078")
    upper = outline[:-2]+[(9.3,-8.56),(-8.94,-8.56),(-8.94,17.79),outline[-1]]
    m.prism(upper,8.9,29.7,clay,cap="9b9488")
    rooms(m,outline[-1],outline[0],12,0,True)
    rooms(m,(-8.94,-8.56),(-8.94,17.79),8,2)
    rooms(m,(9.3,17.79),(9.3,-8.56),8,2)
    rooms(m,(9.3,-8.56),(-8.94,-8.56),5,2)
    rooms(m,outline[5],outline[6],11,0)
    entrance(m)
    for x,y,w,d in [(front+.11,-2.57,.22,40.7),(-9.05,4.6,.22,26.28),
                    (9.41,7,.22,31.16),(.18,-8.68,18.26,.24),(23.59,2.6,.22,36.8)]:
        m.box(x,y,29.7,w,d,.25,edge,bottom=False)
    plant(m)
