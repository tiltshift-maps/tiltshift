"""Henry and Remsen. Coordinates along Remsen, then across the nave."""
from math import cos, sin, pi
from art import ashlar, metal, rectangle, room_window, scale

PLACE = dict(name="Our Lady of Lebanon Maronite Cathedral",
             at=[-73.99411128, 40.69421915], angle=-19.52,
             group="building", replace=[[0, 0, 1.4, 1.4]],
             frame=400, view=[-8, -5, 12, 19.25, 58, 75])

STONE = ashlar("c6b9a3")
PALE = ashlar("dacbb3")
TRIM = "ebddc5"
SHADE = "978771"
SLATE = "515563"
LEAD = metal("49494b")
BRONZE = metal("55483d")

# Survey corners, centimetre rounding along straight runs.
BELL = [(-28.54,-12.37),(-27.67,-13.48),(-23.69,-13.48),(-22.24,-12.63),
        (-22.24,-8.5),(-23.5,-7.35),(-27.53,-7.35),(-28.54,-8.56)]
NAVE = BELL[:4] + [(-22.24,-10.71),(2.12,-10.71),(2.12,-12.32),
                    (9.1,-12.32),(9.1,-7.92),(12.61,-7.92),(12.61,10.25),(-23.16,10.25),
                    (-23.16,11.11),(-27.18,11.11),(-27.18,7.44),
                    (-26.42,7.44),(-26.42,-7.35)] + BELL[-2:]


def build(m):
    fine = m.detail

    def opening(w, s, z, b, h, kind="glass"):
        r = b/2
        rise = h-r
        assert b > .45 and rise > .4
        door = kind == "door"
        grille = kind == "vent"
        tint = BRONZE if door else "262634" if grille else room_window(
            "425467" if b > 2 else "506271", *w.pt(s,z))
        n = 10 if fine else 5
        w.arch(s,z,b,h,tint,.08,n)
        w.box(s,z-.16,b+.42,.38,.18,TRIM,.09)
        if not fine:
            return
        # Concentric archivolts around a shaded reveal.
        for u,v,d,c in [(-.07,.045,.12,"50493f"),(.045,.24 if door else .17,.145,PALE)]:
            def p(i,k):
                a = pi*i/n
                return w.pt(s+(r+k)*cos(a), z+rise+(r+k)*sin(a), d)
            for i in range(n):
                m.quad(p(i,u),p(i,v),p(i+1,v),p(i+1,u),c)
            for sign in (-1,1):
                w.panel(s+sign*(r+(u+v)/2),z,v-u,rise,c,d)
        if b > 1.25:
            w.panel(s,z,.09,h-.08,LEAD,.16)
            w.panel(s,z+rise-.07,b-.16,.11,LEAD,.19)
            for side in (-1,1):
                w.box(s+side*(r+.11),z+rise-.11,.31,.33,.17,TRIM,.11)
        if grille:
            for j in range(7):
                w.panel(s,z+.22+j*(rise-.3)/7,b-.17,.09,"77777a",.21)
        elif door:
            for side in (-1,1):
                w.panel(s+side*b*.23,z+.17,b*.36,rise-.34,"463e38",.105)
                w.box(s+side*.14,z+1,.055,.22,.42,"c7a56b",.17)
        elif b > 1.4:
            for j in (1,2):
                w.panel(s,z+rise*j/3,b-.18,.085,LEAD,.18)
            if b > 2.3:
                for side in (-1,1):
                    w.panel(s+side*b*.25,z,.06,rise,LEAD,.15)

    def course(w,z,teeth=False):
        w.box(w.length/2,z,w.length,.39,.22,TRIM,.08)
        if fine and teeth:
            count = int(w.length/.67)
            for j in range(count):
                w.box((j+.5)*w.length/count,z-.36,.23,.32,.36,PALE,.04)

    def steps(w,s,b):
        for j in range(5):
            w.box(s,j*.2,b,3.5-j*.56,.2,SHADE,.08)

    def gable(x1,x2,y1,y2,z,peak,cover=SLATE):
        mid = (y1+y2)/2
        for x in (x1,x2):
            m.tri((x,y1,z),(x,y2,z),(x,mid,peak),STONE)
        for y in (y1,y2):
            m.quad((x1,y,z),(x2,y,z),(x2,mid,peak),(x1,mid,peak),cover)
        m.box((x1+x2)/2,mid,peak-.08,x2-x1,.23,.15,LEAD)

    m.prism(NAVE,0,13.65,STONE,cap="756e63")
    gable(-26.42,12.61,-10.71,10.25,13.65,20.53)
    # Henry Street portal and short north turret
    front = m.wall((-26.42,7.44),(-26.42,-7.35))
    opening(front,7.65,1,3.1,4.8,"door")
    steps(front,7.65,4.35)
    opening(front,7.65,6.7,3.35,7.4)
    for s in (2.6,12.5):
        front.box(s,0,.78,.48,13.5,PALE,.12)
        opening(front,s+(.98 if s<7 else -.98),6.8,.75,3.1)
    for y in (-10.71,10.25):
        m.beam((-26.46,y,13.65),(-26.46,-.23,20.53),.2,TRIM,5)
    m.box(-25.17,9.275,13.65,4.02,3.67,3.1,PALE)
    m.box(-25.17,9.275,16.75,4.39,4.04,.34,TRIM,top="94897c")
    m.box(-25.17,9.275,17.09,2.55,2.28,.46,SHADE,top=TRIM)
    m.box(-25.17,9.275,17.55,.98,1.12,.37,"a0988a")
    turret = m.wall((-27.18,11.11),(-27.18,7.44))
    for z in (2.2,7.1,12.4):
        opening(turret,1.84,z,.78,2.7)
    # Slender belfry with clipped corners and paired lower lights
    m.prism(BELL,13.65,30.12,STONE,cap=False)
    m.prism(scale(BELL,1.07,-25.4,-10.4),30.12,30.50,TRIM,cap="a6957e",bottom=True)
    m.box(-25.4,-10.4,30.49,3.3,3.3,.11,SHADE)
    for i in (1,3,5,7):
        w = m.wall(BELL[i],BELL[(i+1)%8])
        s = w.length/2
        opening(w,s,23.2,2.38,5.25,"vent")
        opening(w,s,16.8,.86,3.1)
        if i in (1,7):
            for j in (-1,1):
                opening(w,s+j*.92,7.6,.62,2.42)
        if i == 1:
            opening(w,s,1,2.35,4.85,"door")
            steps(w,s,3.45)

    for w in (m.wall((-22.24,-10.71),(2.12,-10.71)),
              m.wall((12.61,10.25),(-23.16,10.25))):
        count = 5 if w.length < 30 else 7
        course(w,13.35,True)
        course(w,1.36)
        for j in range(count):
            opening(w,(j+.5)*w.length/count,2.5,3.04,9.18)
    # Projecting southern return and the steep, lantern-topped second tower
    end = m.wall((2.12,-12.32),(9.1,-12.32))
    for s in (2.14,3.69):
        opening(end,s,1.6,1.13,3.8)
    opening(end,3,8,1.84,4.2)
    course(end,13.21,True)
    m.prism(rectangle(5.61,-11.45,6.98,1.74),13.65,15.6,SLATE,
            roof=rectangle(5.61,-9.85,6.98,.23))
    tower = rectangle(11.4,-10.12,4.6,4.4)
    m.prism(tower,0,20.82,PALE,cap=False)
    m.box(11.4,-10.12,20.82,5.23,5.03,.42,TRIM)
    lantern = rectangle(11.4,-10.12,2.26,2.16)
    m.prism(tower,21.24,26.39,"746e68",roof=lantern,cap=False)
    m.prism(lantern,26.39,29.98,PALE,cap=False)
    for z in (26.34,29.98):
        m.box(11.4,-10.12,z,2.62,2.52,.32,TRIM,top="938570")
    for i,w in enumerate(m.walls(tower)):
        s = w.length/2
        if i == 0:
            opening(w,s,1,1.97,4.8,"door")
            steps(w,s,2.8)
            opening(w,s,8,1.73,4.2)
            opening(w,s,14.16,.75,1.86)
        for j in (-1,0,1):
            opening(w,s+j*1.14,17.13,.79,2.73,"vent")
        opening(m.walls(lantern)[i],s*.49,27,.95,2.42,"vent")
        w.box(s,21.78,1.6,1.16,1.91,PALE,-.53)
        apex = w.pt(s,24.71,.05)
        m.tri(w.pt(s-.8,23.69,.05),w.pt(s+.8,23.69,.05),apex,TRIM)
        for u in (-.8,.8):
            m.quad(apex,w.pt(s+u,23.69,.05),w.pt(s+u,23.69,-1),
                   w.pt(s,24.71,-1),SHADE)
        opening(w,s,22.01,.88,1.76)
    # Mansard range terminates flush against the separate Remsen brownstone.
    m.box(19.145,-9.16,0,10.89,6.32,12.52,STONE,top=False)
    m.prism(rectangle(19.145,-9.16,10.89,6.32),12.52,17.42,SLATE,
            roof=rectangle(19.145,-8.41,10.89,4.82),cap="aba89f")
    range_wall = m.wall((13.7,-12.32),(24.59,-12.32))
    for z in (1.34,7.13,12.26):
        course(range_wall,z,z>12)
    for j in range(4):
        s = 1.56+2.58*j
        for z in (1.63,7.41):
            opening(range_wall,s,z,1.74,4.27)
        range_wall.box(s,12.52,1.52,1.47,2.82,PALE,-.69)
        opening(range_wall,s,12.82,.98,2.29)
        def peak(u,v,t):
            return range_wall.pt(s+u,15.34+t,v)
        m.tri(peak(-.86,.07,0),peak(.86,.07,0),peak(0,.07,1.07),PALE)
        for k in (-.86,.86):
            m.quad(peak(k,.07,0),peak(k,-1.45,0),peak(0,-1.45,1.07),peak(0,.07,1.07),"68636a")
            if fine:
                m.beam(peak(k,.1,0),peak(0,.1,1.07),.088,TRIM,4)
    m.prism([(12.61,-7.92),(13.7,-7.92),(13.7,-6),(24.59,-6),
             (24.59,15.79),(12.61,15.79)],0,12.8,STONE,cap="b3b0aa")
    gable(12.61,24.59,-3,10.4,12.8,15.13,"b1afa7")
    rear = m.wall((24.59,15.79),(12.61,15.79))
    for w in (rear,m.wall((12.61,15.79),(12.61,10.25))):
        n = 4 if w is rear else 2
        for j in range(n):
            for z in (1.36,5.24,9.22):
                opening(w,w.length*(j+.5)/n,z,1.26,2.63)
    for x in (15.1,17.2,20.7):
        m.box(x,-4.45,12.8,1.18,1.36,.76,"918d84",top="dedad1")
