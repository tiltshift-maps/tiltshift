"""Twin loft bays on West 29th, with the short edge facing local north."""
from art import brick, metal, glass, room_window, ashlar

PLACE = dict(name="158 West 29th Street", group="building",
             at=[-73.99248582, 40.74745171], angle=-28.980659,
             replace=[[0, 0, 3, 3]], view=[0, 2, 27, 19.06, 43, -149])

# Projected ring after collapsing collinear points (millimetre rounding).
W, D = 7.573, 13.25
stone = ashlar("d6c4ab")
trim = "ead8bd"
iron = metal("454348")
sash = metal("37363b")
loft = brick("ac8168")
side = brick("926855")
tar = "615e61"


def lights(wall, s, z, width, height, count, detail):
    # Each operable section can belong to a different office.
    pitch = width / count
    wall.panel(s, z, width, height, sash, .061)
    for j in range(count):
        u = s + pitch * (j + .5 - count / 2)
        color = ("536876", "425563", "607682", "50636b")[(j + int(z) + int(s)) % 4]
        wall.panel(u, z+.10, pitch-.105, height-.20,
                   room_window(color, *wall.pt(u, z)), .11)
    if detail:
        wall.panel(s, z+height*.49, width, .083, iron, .16)
        wall.box(s, z-.12, width+.15, .27, .13, "b79c84", .09)


def frontage(m):
    f = m.wall((W,D), (-W,D))
    def belt(z, h, depth, paint):
        f.box(W, z, 15.1, depth, h, paint, depth/2)

    # A three-storey metal shopfront between two tall stone jambs.
    f.panel(W, .01, 14.9, 12.25, iron)
    for s in (.48, 2.66, 7.57, 12.48, 14.66):
        outer = s in (.48, 14.66)
        f.box(s, 0, .89 if outer else .27, .4, 12.13 if outer else 4.5,
              stone if outer else iron, .19)
        if outer:
            f.box(s, 0, .94, .53, 1.05, "a99785", .24)
            for i in range(4):
                f.box(s, 10.38+i*.4, .21+i*.15, .27, .36, trim, .49)
    for s in (1.73, 13.41):
        f.panel(s, .13, 1.37, 3.32, glass("29313b"), .12)
        f.panel(s, 3.57, 1.37, .65, glass("70685b"), .12)
        if m.detail:
            f.box(s, .1, .07, .11, 3.34, "987953", .18)
            f.box(s+.13, .95, .055, .09, .56, trim, .21)
    for s in (5.12, 10.02):
        lights(f, s, .19, 4.56, 3.26, 3, m.detail)
        f.box(s, 3.53, 4.62, .21, .73, "685956", .17)
    for z in (4.67, 8.52):
        for s in (4.28, 10.86):
            lights(f, s, z, 6.18, 2.85, 6, m.detail)
            if m.detail:
                for j in (-2,-1,0,1,2):
                    f.box(s+j*1.19, z+3.03, 1.1, .13, .47, metal("675951"), .15)
        f.box(W,z,.37,.42,3.76,iron,.21)
    belt(4.28,.34,.42,stone)
    belt(11.99,.43,.52,stone)
    belt(12.42,.16,.69,trim)

    # Seven plain loft floors, then two framed together under the crown.
    for i in range(9):
        z = 12.64 + i*3.64
        for x in (4.03, 11.11):
            lights(f, x, z, 5.96, 2.65, 4, m.detail)
            if i >= 7:
                f.box(x,z+2.66,6.13,.28,.21,stone,.13)
                if m.detail:
                    for j in range(5):
                        f.box(x+(j-2)*1.16,z+2.94,1.01,.18,.40,"c29979",.09)
    for x in (.52,W,14.62):
        f.box(x,12.58,.91,.25,25.13,loft,.12)
        f.box(x,37.71,.94,.46,8.59,stone,.22)
        for z,w,h in ((36.52,.28,.4),(36.92,.48,.37),(37.29,.78,.42),
                      (37.71,1.02,.32),(45.12,1.04,.38),(45.5,1.22,.34)):
            f.box(x,z,w,.42,h,trim,.33)
        if m.detail:
            for dx in (-.31,.31):
                f.box(x+dx,38.05,.105,.18,7.06,trim,.48)
    for z,h,d,c in ((37.71,.22,.36,stone),(45.8,.32,.52,stone),
                    (46.12,.14,.64,iron),(46.26,.23,.77,trim)):
        belt(z,h,d,c)
    if m.detail:
        for i in range(25):
            f.box(.62+.58*i,45.58,.24,.38,.22,trim,.21)


def roof(m):
    # CityGML subfaces registered to the footprint's east edge.
    hut = [(-2.95,-2.57),(-2.95,-7.35),(0,-7.35),(0,-7.94),
           (W,-7.94),(W,-2.57)]
    m.prism(hut,46.07,49.7,side,cap="777271")
    m.box(6.04,3.15,46.07,3.06,8.87,2.83,side,top="d2c5b0",bottom=False)
    m.box(5.83,.34,48.9,1.08,1.25,.37,iron,top="807e79")
    m.box(-5.77,6.24,46.07,2.85,2.43,.51,iron,top="d8d4c6")
    m.box(-7.27,0,46.07,.24,26.48,.54,loft,top=stone)
    for a,b in ((-13,-7.94),(-2.57,-1.285),(7.585,12.96)):
        m.box(7.43,(a+b)/2,46.07,.24,b-a,.54,loft,top=stone)
    m.box(0,-13.12,46.07,15.12,.25,.54,loft,top=stone)
    m.box(0,13.1,46.07,15.12,.29,.56,loft,top=stone)
    for x,r,h in ((1.54,1.94,3.88),(5.28,1.53,3.18)):
        n = 14 if m.detail else 9
        for dx in (-1,1):
            for dy in (-1,1):
                m.box(x+dx*r*.58,-5.17+dy*r*.58,49.7,.22,.22,1.08,iron)
        m.column(x,-5.17,50.78,r,h,"87654c",n,cap=False)
        m.column(x,-5.17,50.78+h,r+.14,.85,metal("96948c"),n,upper=.09)
        if m.detail:
            for fraction in (.07,.21,.43,.68,.91):
                m.column(x,-5.17,50.78+h*fraction,r+.04,.075,iron,n,cap=False)
    if m.detail:
        for i in range(4):
            m.box(-5.25,2.8-i*1.65,46.07,1.73,1.26,.39,"938983",top="727578")
        for i in range(6):
            m.box(4.48,2.35,47.07+i*.18,.13,3.64,.09,iron)


def build(m):
    m.prism([(7.571,-13.249),(7.574,D),(-7.571,D),(-7.574,-13.249)],
            0,46.07,side,cap=tar)
    frontage(m)
    rear = m.wall((-W,-D),(W,-D))
    east = m.wall((W,-D),(W,D))
    for i in range(11):
        z = 4.67 + i*3.64
        for s in (2.12,5.74,9.4,13.02):
            lights(rear,s,z,2.68,2.38,2,m.detail)
        if i >= 3:
            for s in (2.25,5.23,14.1):
                lights(east,s,z,1.33,2.21,1,m.detail)
    for z in (37.7,45.03,45.83):
        east.panel(20.77,z,11.38,.23,stone,.08)
    roof(m)
