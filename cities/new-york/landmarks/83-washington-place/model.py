"""83 Washington Place. Local +Y runs from the stoop toward the rear yard."""
from math import cos, pi, sin

from art import brick, glass, metal, room_window

PLACE = dict(name="83 Washington Place", at=[-73.99988028, 40.73224655],
             angle=-32.86, group="building", view=[.1, -11.9, 7.6, 20.75, 36, 46],
             frame=320, detail=54, replace=[[0, 0, 1.6, 1.6]])

# NYC footprint in street axes. Keep the little projecting shaft on the east.
F = -12.68
PLAN = [(-3.398,F), (3.613,F), (3.611,-6.019), (1.679,-6.02),
        (1.678,-1.385), (3.229,-1.385), (3.228,2), (1.676,1.999),
        (1.675,6.194), (3.094,6.194), (3.092,13.132), (-3.407,13.131),
        (-3.404,6.192), (-2.058,6.193), (-2.054,-5.434), (-3.397,-5.435)]
IRON = metal("302f36")
ZINC = metal("535258")
BONE = "eee4d1"
SHADE = "b7a99c"
RED = brick("ad4739")
SILLS = [1.53, 5.09, 8.28, 11.47, 14.63]


def sash(m, wall, s, z, w, h, front=False):
    assert .4 < w < wall.length and h > .5
    paint = room_window("577080" if front else "536573", *wall.pt(s, z))
    wall.box(s, z-.06, w+.14, .1, h+.12, IRON, .03)
    wall.panel(s, z, w, h, paint, .095)
    if front or m.detail:
        wall.box(s, z-.13, w+.28, .21, .1, ZINC if front else SHADE, .08)
    if m.detail:
        wall.box(s, z+h*.48, w+.02, .064, .065, IRON, .12)
        wall.box(s, z+h+.06, w+.24, .16, .12, "794439" if front else SHADE, .06)
        if front:
            wall.box(s, z, .037, .05, h, IRON, .109)
            wall.panel(s, z+h*.76, w, .038, IRON, .121)


def ironwork(m):
    def rod(a, b, r=.03):
        m.beam(a, b, r, IRON, 5)

    def guard(x, y, end, back, z, count):
        rod((x,y,z+.94), (end,back,z+.94), .043)
        if m.detail:
            rod((x,y,z+.17), (end,back,z+.17))
        for i in range(count+1):
            u = i/count
            a, b = x+(end-x)*u, y+(back-y)*u
            rod((a,b,z-.03), (a,b,z+.94), .023 if m.detail else .032)

    # Suspended landings with diagonal stairs and a drop ladder at the right.
    for i, sill in enumerate(SILLS[1:]):
        z = sill-.21
        m.box(.33,F-.51,z-.115,5.34,1.08,.115,IRON)
        guard(-2.30,F-1.01,2.96,F-1.01,z,32 if m.detail else 6)
        for x in (-2.30,2.96):
            guard(x,F-1.01,x,F,z,6 if m.detail else 1)
            rod((x,F,z-.79),(x,F-.97,z-.06),.047)
        if i < 3:
            rise = SILLS[i+2]-sill
            for y in (F-.87,F-.27):
                rod((-1.26,y,z),(1.45,y,z+rise),.068)
            if m.detail:
                for j in range(1,15):
                    m.box(-1.26+2.71*j/15,F-.57,z+rise*j/15-.04,.22,.66,.054,IRON)
    for x in (2.19,2.82):
        rod((x,F-1.06,2.35),(x,F-1.06,5.81),.038)
    for j in range(11):
        z = 2.47+j*.32
        rod((2.19,F-1.06,z),(2.82,F-1.06,z))
    for x in (.88,3.13):
        rod((x,F-1.27,1.86),(x,F-2.48,.85),.049)
        for j in range(6):
            y = F-1.27-j*.242
            rod((x,y,.98-j*.18),(x,y,1.86-j*.202))
    guard(-3.26,F-2.48,.88,F-2.48,.04,24 if m.detail else 6)
    guard(-3.26,F-2.48,-3.26,F,.04,14 if m.detail else 3)


def entrance(m, w):
    # Wide parlor opening and a deep Ionic porch framing a round fanlight.
    for x in (-2.85,.34):
        w.box(x,1.36,.22,.22,2.75,BONE,.07)
    for z in (1.25,3.94):
        w.box(-1.255,z,3.44,.31,.17,BONE,.12)
    for x in (-1.97,-.54):
        sash(m,w,x,1.55,1.27,2.22,True)
    w.arch(2.01,1.08,1.86,2.95,BONE,.07)
    w.arch(2.01,1.08,1.55,2.77,glass("39434a"),.1)
    w.box(2.01,1.08,1.58,.12,2.08,"78412b",.15)
    if m.detail:
        for x in (1.64,2.38):
            for z,h in ((1.22,.44),(1.78,1.22)):
                w.box(x,z,.58,.06,h,"985739",.23)
        for j in range(1,6):
            a = j*pi/6
            m.beam((2.01,F-.14,3.14),(2.01+.71*cos(a),F-.14,3.14+.71*sin(a)),.026,SHADE)
        for i in range(11):
            w.box(-3.16,1.05+.29*i,.46 if i%2 else .32,.19,.25,BONE,.085)
    m.box(2.01,F-.64,0,2.71,1.32,1.08,"927f73")
    for j in range(5):
        m.box(2.01,F-1.42-j*.24,0,2.38,.24,.9-.18*j,"baa99b")
    for x in (.86,3.16):
        m.box(x,F-.95,1.08,.52,.55,.23,SHADE)
        m.column(x,F-.95,1.31,.218,2.52,BONE,16 if m.detail else 8,upper=.182)
        m.box(x,F-.95,3.83,.51,.54,.22,BONE)
        if m.detail:
            for z,r in ((1.31,.25),(1.42,.23),(3.74,.22),(3.8,.25)):
                m.column(x,F-.95,z,r,.055,BONE)
            for dx in (-.17,.17):
                m.beam((x+dx,F-1.12,3.91),(x+dx,F-1.27,3.91),.105,SHADE,10)
    for z,b,d,h,c in [(4.05,2.88,1.31,.11,SHADE),(4.16,2.78,1.25,.36,BONE),
                      (4.52,3.02,1.41,.13,BONE)]:
        m.box(2.01,F-d/2+.015,z,b,d,h,c)
    if m.detail:
        swag(m,2.01,F-1.25,4.45,.87,.22,"95877a")


def swag(m,x,y,z,r,drop,color):
    pts = [(x+r*i/5,y,z-drop*(1-(i/5)**2)) for i in range(-5,6)]
    for a,b in zip(pts,pts[1:]):
        m.beam(a,b,.043,color,5)


def build(m):
    walls = list(m.walls(PLAN))
    front = m.wall((0,F),(3.613,F))
    m.prism(PLAN,0,17.38,brick("926454"),cap="68666a")
    walls[0].panel(3.505,0,7.01,17.35,RED,.018)
    walls[-1].panel(3.62,13.64,7.23,3.74,"d3c8ba",.018)
    entrance(m,front)
    for i,z in enumerate(SILLS[1:]):
        attic = i == 3
        for x in ((-2.12,.1,2.32) if attic else (-1.94,.54,1.86)):
            sash(m,front,x,z,1.07,1.54 if attic else 2.08,True)
        if attic:
            for x in (-3.04,-1.01,1.21,3.22):
                front.box(x,z-.04,.57,.14,1.63,"d48268",.07)
                front.panel(x,z+.04,.44,1.47,"94392e",.16)
                if m.detail:
                    for j in range(9):
                        front.box(x,z+.1+j*.16,.38,.07,.04,"be5745",.17)
    # Frieze with swags, supporting modillions and a deep rolled edge.
    for z,d,h,c in [(14.34,.24,.12,ZINC),(16.3,.23,.14,IRON),
                    (16.44,.17,.76,"413b3b"),(17.2,.53,.25,IRON),(17.45,.66,.225,ZINC)]:
        m.box(.1,F-d/2+.035,z,6.99,d,h,c)
    if m.detail:
        for j in range(5):
            swag(m,-2.64+j*1.37,F-.15,17.05,.62,.39,"807062")
        for j in range(18):
            front.box(-3.18+j*.385,17.058,.15,.43,.142,ZINC,.19)
    ironwork(m)
    for idx,n in ((10,3),(13,4),(3,1),(7,1),(5,1),(9,2),(11,2)):
        wall = walls[idx]
        for z in SILLS:
            for i in range(n):
                sash(m,wall,(i+.5)*wall.length/n,z,1.04,1.72)
    # Low perimeter coping, small gabled roof light and rear vent.
    for wall in walls[1:]:
        wall.box(wall.length/2,17.38,wall.length,.15,.295,"aea393",-.076)
    m.box(-.76,-8.15,17.38,2.1,2.84,.32,ZINC)
    for sign in (-1,1):
        x = -.76+sign*1.04
        m.quad((x,-8.15+sign*1.4,17.7),(-.76,-8.15+sign*1.4,18.38),
               (-.76,-8.15-sign*1.4,18.38),(x,-8.15-sign*1.4,17.7),glass("667881"))
        m.tri((-.76-sign*1.04,-8.15-sign*1.4,17.7),(-.76+sign*1.04,-8.15-sign*1.4,17.7),
              (-.76,-8.15-sign*1.4,18.38),ZINC)
        if m.detail:
            for j in range(5):
                y = -9.55+j*.7
                m.beam((x,y,17.7),(-.76,y,18.38),.041,IRON)
    m.box(-.76,-8.15,18.32,.13,2.85,.11,IRON)
    m.box(-.57,8.51,17.38,.98,1.46,.42,ZINC,top="93908b")
