"""West 22nd. Local +Y faces the street, distances along the elevation run west."""
from art import brick, glass, metal, room_window

PLACE = dict(name="548 West 22nd Street", group="building",
             at=[-74.00700258, 40.74777369], angle=-29,
             frame=571, replace=[[0, 0, 2, 2]], view=[0, 9, 12, 19.48, 36, -126])

clay = brick("b86e4e")
rust = brick("995238")
stone = "d6c8ae"
zinc = metal("90918b")
iron = metal("414247")
bronze = metal("684c39")
deck = "aaa699"
F = 14.795
L, R = -15.116, 15.123
outline = [(L,-16.25),(-10.268,-16.25),(-10.268,-14.075),
           (10.43,-14.073),(10.43,-16.247),(R,-16.247),(R,F),(L,F)]


def sash(m, wall, s, z, w, front=True, blind=False):
    h = 2.76 if front else 2.54
    pane = glass("91a1a8") if blind else room_window("435460", *wall.pt(s,z))
    assert w > .25
    wall.panel(s,z,w,h,pane,.052)
    wall.box(s,z-.13,w+.19,.21,.13,stone,.085)
    if not m.detail:
        wall.panel(s,z+1.36,w,.08,zinc,.09)
        return
    wall.panel(s,z-.02,w+.13,h+.08,iron,.025)
    for t in (-1,1):
        wall.panel(s+t*(w/2-.028),z,.056,h,zinc,.081)
    wall.panel(s,z+1.34,w,.083,zinc,.12)
    wall.panel(s,z,w,.055,zinc,.08)
    wall.panel(s,z+h-.05,w,.05,zinc,.08)
    if blind:
        wall.panel(s,z+.74,w,.135,stone,.108)
    else:
        wall.panel(s,z,.034,h,zinc,.093)
        for dz in (.69,2.06):
            wall.panel(s,z+dz,w,.033,zinc,.105)
    if front:
        # Shallow segmental heads and individual soldier bricks.
        def point(i, rise, out):
            t = i/4-1
            return wall.pt(s+t*(w/2+.084), z+h+.095*(1-t*t)+rise, out)
        for i in range(8):
            m.quad(point(i,0,.11),point(i+1,0,.11),point(i+1,.18,.11),
                   point(i,.18,.11),rust if i%2 else "aa5d3c")
            m.quad(point(i,0,.03),point(i+1,0,.03),point(i+1,0,.11),point(i,0,.11),iron)


def entrance(m, wall, s, w, h, service=False):
    assert w > .6 and h > 2.6
    wall.panel(s,.03,w,h,iron,.04)
    wall.panel(s,.11,w-.22,h-.19,room_window("52616a",*wall.pt(s,.11)),.066)
    for t in (-1,0,1):
        wall.box(s+t*(w/2-.065),.03,.13,.15,h,bronze,.07)
    wall.box(s,2.31,w,.19,.16,bronze,.1)
    wall.box(s,.03,w,.17,.14,bronze,.09)
    if service:
        wall.box(s,2.58,w,.22,.53,stone,.12)
    if m.detail:
        for t in (-1,1):
            wall.box(s+.18*t,.94,.048,.13,.5,stone,.155)
            for z in (.94,1.39):
                wall.box(s+.12*t,z,.16,.1,.05,bronze,.16)
        for t in (-1,1):
            wall.panel(s+t*(w/2+.13),h-.02,.22,.1,stone,.048)


def street(m):
    wall = m.wall((0,F),(-1,F))
    groups = [(-12.48,2),(-7.56,3),(-2.54,2),(2.54,2),(7.56,3),(12.48,2)]
    for z in (6.47,11.29,16.11):
        for s,n in groups:
            for i in range(n):
                x = s+(i-(n-1)/2)*1.69
                sash(m,wall,x,z,1.03,blind=s==-2.54)
                if s==-7.56 and i==0:
                    wall.panel(x,z-.9,1.1,.75,stone)
    wall.box(0,19.78,30.21,.29,.15,stone,.12)
    wall.box(0,19.56,30.21,.22,.19,rust,.08)
    for i in range(16):
        s = (i-7.5)*1.93
        wall.box(s,19.32,.38,.21,.24,rust,.076)
        if m.detail:
            wall.box(s,19.48,.54,.26,.09,clay,.09)
    # Dado, sill band and plinth between the full-height openings.
    for a,b in [(-15.1,-12.12),(-11.14,-9.34),(-5.78,-4.24),(-.84,.76),
                (4.32,5.78),(9.34,10.95),(13.45,15.1)]:
        for z,h,c in [(0,.16,stone),(.16,1.19,rust),(1.35,.18,stone)]:
            wall.panel((a+b)/2,z,b-a,h,c,.026)
    for s in (-7.56,2.54,7.56):
        entrance(m,wall,s,3.56,4.48)
    entrance(m,wall,12.2,2.5,4.19,True)
    for s in (10.87,13.53):
        wall.box(s,0,.16,.23,4.25,stone,.105)
    wall.box(12.2,4.25,2.97,.3,.16,stone,.13)
    wall.panel(-11.63,0,.98,3.64,iron,.069)
    wall.panel(-11.63,2.2,.92,1.39,glass("71818a"),.094)
    for s,z,w,h in [(-13.16,.94,.91,2.7),(14.25,1.71,.62,1.63)]:
        wall.panel(s,z,w,h,glass("52616c"),.074)
        wall.box(s,z-.1,w+.19,.2,.1,stone,.084)
        if m.detail:
            for i in range(-2,3):
                wall.panel(s+i*w/6,z,.038,h,iron,.11)
    wall.panel(-2.54,0,3.4,4.49,iron,.048)
    wall.panel(-2.54,.055,3.22,3.79,metal("bdbcb7"),.078)
    wall.box(-2.54,3.84,3.6,.51,.57,zinc,.23)
    if m.detail:
        for i in range(23):
            wall.panel(-2.54,.14+.16*i,3.21,.028,zinc,.112)
    for s,w in [(-12.48,2.49),(-2.54,3.92),(5.05,8.61),(12.2,2.73)]:
        wall.box(s,4.89,w,.15,.76,rust,.06)
        wall.panel(s,4.97,w-.17,.59,stone,.157)


def crown(m):
    w = m.wall((0,F),(-1,F))
    # Freestanding upper portion of the lift front spans the lower roof too.
    m.box(-2.78,F-.19,23.4,5.04,.38,4.51,clay)
    m.box(-.14,F-.19,27.91,7.44,.38,.39,clay,top=zinc)
    w.panel(.18,20.9,8.92,6.42,stone,.055)
    for t in (-1,1):
        for k in (-1,1):
            s,z=.18+t*3.98,24.11+k*2.72
            w.box(s,z-.49,.96,.16,.98,rust,.07)
            w.panel(s,z-.23,.46,.46,stone,.181)
        w.box(.18+t*3.91,22.37,.13,.18,3.48,rust,.079)
        w.box(.18,24.11+t*2.65-.065,5.96,.18,.13,rust,.079)
        for k in (-1,1):
            w.box(.18+t*3.45,24.11+k*1.74-.065,1.05,.18,.13,rust,.079)
            w.box(.18+t*2.98,24.11+k*2.2-.46,.13,.18,.92,rust,.079)
    for s in (-12.7,12.7):
        w.panel(s,21.05,2.4,1.35,rust,.04)
        w.panel(s,21.16,2.16,1.13,stone,.08)
        for t in (-1,1):
            for j in range(3):
                w.panel(s+t*1.62,21.14+j*.41,.36,.32,stone,.06)
        m.box(-s,F-.29,23.2 if s>0 else 23.1,2.68,.58,.19,clay,top=zinc)


def roof(m):
    # Heights above grade from the registered roof faces.
    for a,b,y,z in [(L,-10.64,10.32,23.2),(-5.3,-.26,4.43,23.4),
                    (-.26,5.02,4.43,27.91),(10.29,R,10.56,23.1)]:
        m.box((a+b)/2,(F+y)/2,20.3,b-a,F-y,z-20.3,clay,top="756e67")
    m.box(2.38,9.4225,27.91,5.28,9.985,.39,rust,top="756e67")
    m.box(-12.88,9.24,20.3,4.44,2.16,6.7,rust,top=zinc)
    m.box(12.7765,-14.327,20.3,4.693,3.84,2.3,clay,top=deck)
    m.box(11.4,-11.607,20.3,1.94,1.6,2.3,clay,top=deck)
    if m.detail:
        for x,y,w,d,z in [(-12.88,9.24,4.44,2.16,27),
                          (12.7765,-14.327,4.69,3.84,22.6),
                          (-2.78,9.42,5.04,9.98,23.4)]:
            for t in (-1,1):
                m.box(x+t*(w-.14)/2,y,z,.14,d,.12,zinc)
                m.box(x,y+t*(d-.14)/2,z,w-.28,.14,.12,zinc)
        for x in (-2.12,-2.68,-3.24):
            m.box(x,9.62,24.09,.48,1.88,.055,metal("74818a"))
    for a,b in [(-10.64,-5.3),(5.02,10.29)]:
        m.box((a+b)/2,F-.13,20.3,b-a,.26,.44,clay,top=stone)
    for x in (-14.98,14.98):
        m.box(x,-2.9,20.3,.23,21.9,.61,rust,top=zinc)
    m.box(.08,-13.94,20.3,20.68,.22,.52,rust,top=zinc)
    for x in (-7.91,7.65):
        for z in (20.96,21.39):
            m.box(x,14.46,z,5.32,.06,.062,zinc)
        for j in range(5):
            m.box(x+(j-2)*1.28,14.46,20.3,.066,.068,1.11,zinc)
    for x in (-8,8):
        for y in (-10.67,-5.12,.43):
            m.box(x,y,20.3,1.83,1.83,.18,stone)
            m.box(x,y,20.48,1.53,1.53,.09,glass("81939b"))
    for y in (7.02,11.98):
        m.box(2.38,y,28.3,4.49,4.46,.11,zinc)
        # Low pyramidal glazing, keep the crown near the survey maximum.
        ring=[(2.38+a,y+b,28.41) for a,b in [(-2,-2),(2,-2),(2,2),(-2,2)]]
        for i,p in enumerate(ring):
            m.tri(p,ring[(i+1)%4],(2.38,y,28.84),glass("a7b9be"))
            if m.detail:
                m.beam(p,(2.38,y,28.84),.052,stone,4)
    m.box(-2.67,9.62,23.4,2.62,2.16,.69,zinc,top=stone)
    for y in (-4.86,-2.26):
        m.box(-12.77,y,20.3,3.32,.25,1.11,iron)
    m.box(-12.77,-3.56,21.41,3.42,3.42,.23,iron)
    n = 16 if m.detail else 10
    m.column(-12.77,-3.56,21.64,1.65,3.64,"876652",n)
    for z in (21.64,22.67,23.9,25.14):
        m.column(-12.77,-3.56,z,1.69,.084,iron,n)
    m.column(-12.77,-3.56,25.28,1.79,.92,zinc,n,upper=0)


def build(m):
    m.prism(outline,0,20.3,clay,cap=deck)
    street(m)
    crown(m)
    roof(m)
    rear = m.wall(outline[2],outline[3])
    for z in (1.37,6.47,11.29,16.11):
        for i in range(10):
            sash(m,rear,1.19+i*1.96+(i//5)*.67,z,1.12,False)
