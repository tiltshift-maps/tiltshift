"""Chelsea Grande. Street axes with +y toward West 20th Street."""
from art import brick, glass, lit, metal, room_window

PLACE = dict(name="Chelsea Grande", at=[-74.00536872, 40.74548278],
             angle=-28.98658, group="building", detail=52,
             replace=[[0, 0, 3, 3]], view=[-1, 1, 15, 19.43, 61, 164])

red = brick("a34e3b")
pier = brick("ae5944")
steel = metal("455647")
trim = metal("b6aa83")
stone = "ecdabb"
slate = "696a62"
W, E, S, N = -14.869, 15.146, -15.493, 15.861
J, F = 7.534, 14.355


def frontage(m, wall, count, rows, street=False, narrow=False):
    L = wall.length
    step = (L-.42)/count
    head = 4.2 + rows*3.18
    roof = 18.2 if narrow else 24.2
    wall.box(L/2, 3.66, L, .36, .54, steel, .08)
    wall.box(L/2, roof-.17, L, .55, .17, steel, .1)
    for i in range(count+1):
        s = .21 + step*i
        width = .34 if narrow else (.42 if i in (0,count) else .78)
        for pair in range(0, rows, 2):
            z = 4.2+pair*3.18
            h = min(2, rows-pair)*3.18
            w = width - .052*pair
            wall.box(s, z, w, .22, h-.19, pier, .04)
            wall.box(s, z+h-.19, w+.045, .28, .19, stone, .055)
            if m.detail and not narrow:
                for dx in (-.19, .19):
                    wall.panel(s+w*dx, z, .051, h-.19, "89524a", .164)
        if m.detail:
            wall.box(s, head, width*.61, .23, roof-head-.17, pier, .03)
            wall.box(s, 3.6, .09, .53, .7, steel, .12)
            wall.panel(s, 4.24, .14, .11, lit("ffb764"), .21)
            wall.box(s, roof-.36, .085, .5, .21, steel, .12)
    for i in range(count):
        s = .21+(i+.5)*step
        lobby = street and i == 2
        opening = step-(.36 if narrow else .5)
        wall.panel(s, .08, opening, 3.58,
                   room_window("496069", *wall.pt(s, .08)) if not lobby else glass("715f47"))
        for dx in (-.5, .5):
            wall.box(s+dx*opening, 0, .11, .23, 3.66, steel, .05)
        wall.panel(s, 2.64, opening, .1, trim, .09)
        if m.detail:
            for dx in (-.25, 0, .25):
                wall.panel(s+dx*opening, .08, .06, 3.57, trim, .075)
            wall.panel(s, .05, opening, .14, steel, .1)
            wall.panel(s, 3.22, opening, .05, trim, .09)
            if lobby:
                for dx in (-.105, .105):
                    wall.box(s+dx, .83, .035, .08, .78, stone, .13)
                wall.box(s, 2.76, opening+.14, .51, .1, trim, .2)
        for j in range(rows):
            z = 4.55+j*3.18
            w = step-(.67 if narrow else .92)+.055*(j//2)
            tone = ("506574", "637785", "485c6a", "778789")[(3*i+j+j//2)%4]
            wall.panel(s, z, w+.14, 2.49, trim)
            wall.panel(s, z+.085, w, 2.31, room_window(tone, *wall.pt(s,z)), .061)
            wall.panel(s, z+.09, w*.45, .32, "353f3e", .088)
            if m.detail:
                for dx in ((0,) if narrow else (-.217,.217)):
                    wall.panel(s+w*dx, z+.08, .061, 2.34, trim, .099)
                wall.panel(s, z+.41, w, .071, trim, .1)
                wall.box(s, z+2.49, w+.26, .31, .125, steel, .09)
                wall.box(s, z-.045, w+.2, .26, .082, "c4ad90", .068)


def back(m, a, b, n, rows, start=0):
    wall = m.wall(a,b)
    for i in range(n):
        s = wall.length*(i+.5)/n
        for j in range(start,rows):
            z = 24.46 if j == 6 else max(4.66+3.18*j, {4:18.43, 5:21.45}.get(start,0))
            w = min(1.85,wall.length/n*.64)
            wall.panel(s,z,w,2.08,room_window("526673",*wall.pt(s,z)))
            if m.detail:
                wall.panel(s,z,w+.1,.1,stone,.067)
                wall.panel(s,z,.055,2.08,trim,.064)


def railing(m, a, b, z):
    wall = m.wall(a,b)
    L = wall.length
    wall.box(L/2,z,L,.18,.26,slate)
    wall.box(L/2,z+.95,L,.075,.075,steel)
    if m.detail:
        wall.panel(L/2,z+.59,L,.045,steel)
    spacing = 2 if m.detail else 4
    n = int(L/spacing)+1
    for i in range(n+1):
        # Inset overview end posts so both caps are hidden by the rails.
        s = i*L/n if m.detail else .03+i*(L-.06)/n
        m.box(*wall.xy(s),z+.26,.05,.05,.69,steel,wall.angle,
              top=None if m.detail else False,bottom=m.detail)


def build(m):
    # Stack the successive unions of surveyed roof outlines.
    front = [(E,F),(J,F),(J,N),(W,N)]
    rear = [(W,S),(1.77,S),(1.77,-1.82),(E,-1.82)]
    m.prism([(W,S),(E,S)]+front,0,6.5,red,cap="555451")
    m.prism(rear+front,6.5,18.2,red,cap=slate)
    m.prism(rear+[(E,9.49),(J,9.49),(J,N),(W,N)],18.2,21.2,red,cap=slate)
    m.prism(rear[:3]+[(12.4,-1.82),(12.4,7.74),(J,7.74),(J,N),(W,N)],
            21.2,24.2,red,cap="888377")
    m.prism([(-11,-11.39),(1.77,-11.39),(1.77,-1.82),(4.26,-1.82),
             (4.26,5.51),(3.15,5.51),(3.15,11.79),(-11,11.79)],
            24.2,27.3,"859294",cap="b3aa97")
    m.prism([(-6.09,-5.2),(1.77,-5.2),(1.77,-1.82),(4.26,-1.82),
             (4.26,5.51),(-6.09,5.51)],27.3,30.6,"bd9686",cap="dfd8c6")

    frontage(m,m.wall((W,N),(W,S)),9,6)
    frontage(m,m.wall((J,N),(W,N)),6,6,street=True)
    frontage(m,m.wall((E,F),(J,F)),4,4,narrow=True)
    back(m,(1.77,-15.1),(1.77,-2),4,6,1)
    back(m,(1.9,-1.82),(14.99,-1.82),5,5,1)
    back(m,(J,9.56),(J,N),2,6,5)
    back(m,(E,9.49),(J,9.49),4,5,4)
    back(m,(12.4,7.74),(J,7.74),2,6,5)
    back(m,(3.15,11.79),(-11,11.79),5,7,6)
    back(m,(-11,11.79),(-11,-11.39),7,7,6)
    back(m,(3.15,5.51),(3.15,11.79),2,7,6)
    back(m,(1.77,-11.39),(1.77,-5.2),2,7,6)

    for a,b,z in [((W+.18,N-.18),(W+.18,S+.18),24.2),
                  ((J-.15,N-.18),(W+.18,N-.18),24.2),
                  ((W+.18,S+.18),(1.6,S+.18),24.2),
                  ((J+.1,F-.2),(E-.16,F-.2),18.2),
                  ((-10.8,-11.2),(-10.8,11.58),27.3),
                  ((-10.8,11.58),(2.97,11.58),27.3),
                  ((-10.8,-11.2),(1.58,-11.2),27.3)]:
        railing(m,a,b,z)

    railing(m,(7.68,9.3),(14.97,9.3),21.2)
    railing(m,(12.2,7.54),(12.2,-1.64),24.2)
    if m.detail:
        for x,y,w,d in [(8.43,-1.63,12.99,.2),(2,-8.62,.21,13.28),
                        (14.95,-8.62,.22,13.28),(8.43,-15.3,12.99,.2)]:
            m.box(x,y,6.5,w,d,.36,slate)
        for x in (5,8,11):
            m.box(x,-12.2,6.5,1.58,2.15,.19,slate)
            m.box(x,-12.2,6.69,1.37,1.94,.09,glass("56656b"))
        for z in (28.36,29.45,30.51):
            m.box(-6.1,.155,z,.048,10.71,.042,"916f62")
            m.box(-.915,5.52,z,10.35,.048,.042,"916f62")
    # Terrace planters, pavers and small equipment clustered off the street.
    for x,y,w,d,z in [(-13.95,1,1.16,25,24.2),(-2,14.84,19,1.25,24.2),
                      (8.31,2.8,6.6,8,24.2),(10.95,12.1,5,1.8,18.2),
                      (-9.45,1,1.75,19,27.3)]:
        m.box(x,y,z,w,d,.16,"546646")
    m.box(-7.33,0,27.3,1.82,20,.06,"d6ccbc")
    for x,y,z in [(6,1,24.36),(8,1,24.36),(10,1,24.36),
                  (6,3,24.36),(8,3,24.36),(-8,-8,27.3),(-8,8,27.3)]:
        m.box(x,y,z,1.26,1.33,.72,"b6b4a6")
        if m.detail:
            m.column(x,y,z+.72,.44,.07,steel,8)
    if m.detail:
        for i in range(6):
            m.box(-10+2.55*i,14.72,24.36,1.81,.75,.61,"43573f")
        for i in range(4):
            m.box(-13.8,-9+i*6,24.36,.82,2.2,.53,"394f3d")
        for y in (-3,3):
            m.box(-6.14,y,27.3,.12,1.22,2.29,"dfd9cc")
        m.box(-3.9,2,30.6,1.3,2.2,.55,"bcb9aa")
    # Stave tank on a steel stool above the inner corner.
    x,y = 1.48,.49
    for dx in (-1.13,1.13):
        for dy in (-1.13,1.13):
            m.box(x+dx,y+dy,30.6,.22,.22,1.3,steel)
    m.box(x,y,31.8,3.45,3.45,.2,steel)
    n = 16 if m.detail else 10
    m.column(x,y,32,1.71,4.35,"83634c",n,cap=False)
    m.column(x,y,36.35,1.84,.84,metal("595e5e"),n,upper=0)
    if m.detail:
        for i in range(6):
            m.column(x,y,32.22+i*.76,1.75,.065,steel,n,cap=False)
        m.box(x-1.76,y,31.9,.1,.18,4.55,trim)
