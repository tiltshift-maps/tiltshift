"""John Jacob Astor's office, north side of West 26th."""
from art import brick, metal, glass, room_window

PLACE = dict(name="21 West 26th Street", group="building",
             at=[-73.98966237, 40.74430601], angle=-29,
             view=[-.5, -11.65, 8.5, 20.42, 33, 33], frame=340,
             replace=[[0, 0, 1, 1]])

F = -12.915
L, R = -4.24, 3.25
red = brick("ac503d")
clay = "c16b50"
shadow = "733e34"
stone = "d9c9b1"
granite = "b09f8d"
iron = metal("302f34")
tin = metal("739190")
seam = metal("455559")
felt = "aea99c"


def build(m):
    # Three widths along the court. The survey changes height at the rear jog.
    def plan(front):
        return [(L, front), (R, front), (R, 9.99), (-1.95, 9.99),
                (-1.95, -1.17), (L, -1.17)]

    m.prism(plan(F), 0, 12.65, red, granite)
    m.box(.27, 12.45, 0, 5.96, 4.92, 9.8, brick("90604a"), top=felt)
    m.prism(plan(-12.35), 12.65, 14.48, shadow, cap=False)
    m.prism(plan(-12.35), 14.48, 16.42, brick("875644"), felt,
            roof=plan(-10.78))
    m.quad((L,F,14.4),(R,F,14.4),(R,-10.73,16.48),(L,-10.73,16.48),tin)
    m.quad((L,-12.32,14.4),(R,-12.32,14.4),(R,F,14.4),(L,F,14.4),seam)
    for x in (L,R):
        m.tri((x,F,14.4),(x,-12.35,14.4),(x,-10.73,16.48),seam)
    m.box(-.495,F,14.34,7.49,.13,.15,seam)
    m.box(-.495,-10.73,16.39,7.49,.18,.15,seam)
    for i in range(0,14,1 if m.detail else 2):
        x = -4.19 + i*.568
        m.beam((x,F,14.44),(x,-10.73,16.51),.039,seam,4)

    def front(x,z,w,h,paint,out=.1,depth=.14):
        assert min(w,h,depth)>0
        m.box(x,F-out,z,w,depth,h,paint)

    def sash(x,y,z,w,h):
        assert w>.18 and h>.2
        m.box(x,y-.055,z,w,.13,h,iron)
        m.box(x,y-.129,z+.08,w-.14,.04,h-.16,room_window("496273",x,y,z))

    for x in (-3,-1.35,0,1.4,2.6):
        sash(x,-12.35,13,1.22,1.35)
    m.box(-2.22,-12.57,12.65,.15,.47,1.75,red)

    # Stone plinth, interrupted string courses and the west entrance.
    front(.55,0,5.34,2.31,granite,.04,.12)
    for x,w in ((-3.98,.43),(-2.04,.48),(2.98,.42)):
        front(x,0,w,2.25,granite,.12,.17)
        for z in (3.68,4.24,5.48):
            front(x,z,w,.33,stone,.06,.16)
    front(-3.02,.74,1.46,4.98,shadow)
    front(-3.02,.79,1.21,3.12,"75432b",.18,.1)
    front(-3.02,1.45,.88,2.16,glass("364651"),.24,.06)
    front(-3.02,4.02,1.06,1.49,glass("435158"),.18,.06)
    for x in (-3.74,-2.30):
        m.column(x,F-.18,.75,.115,4.64,granite,8)
        front(x,5.36,.32,.32,stone,.17,.31)
    for i in range(5):
        front(-3.02,0,1.47,.17*(i+1),granite,1.58-.30*i,.30)
    for x in (-3.87,-2.17):
        front(x,0,.23,.75,granite,.86,1.72)
        m.beam((x,F-1.6,.75),(x,F-1.6,1.17),.047,iron)
        m.beam((x,F-1.6,1.17),(x,F,1.82),.051,iron)

    if m.detail:
        # Bronze door furniture and a subdivided fanlight.
        for u in (-3.42,-2.62):
            front(u,1.36,.065,2.33,"a16339",.29,.06)
        for z in (1.34,3.66,4.71,5.17):
            front(-3.02,z,1.12,.072,"965536",.275,.09)
        for x in (-3.30,-3.02,-2.74):
            front(x,4.02,.038,1.48,iron,.235,.065)
        front(-2.51,1.58,.055,.42,"d2aa62",.303,.19)
        for x in (-3.87,-2.17):
            for j in range(1,4):
                d=.4*j
                front(x,.75,.044,1.07-.40625*d,iron,d,.055)
        for j in range(5):
            front(-3.02,.17*j+.125,1.46,.045,stone,1.73-.3*j,.065)

    # Projecting security baskets over the three terracotta spandrels.
    for x in (-1.01,.51,2.03):
        front(x,.14,1.30,.54,iron,.13,.09)
        front(x,1.01,1.14,.79,shadow,.14,.13)
        front(x,1.09,1,.63,clay,.22,.09)
        front(x,1.98,1.50,.39,stone,.18,.39)
        sash(x,F,2.4,1.48,3.38)
        front(x,4.88,1.44,.09,iron,.16,.11)
        curve = [(.24,2.34),(.54,2.86),(.54,3.35),(.25,4.41),(.2,5.71)]
        if m.detail:
            for side in (-1,1):
                front(x+side*.715,2.34,.077,3.43,iron,.225,.224)
            for j in (-2,-1,0,1,2):
                m.column(x+j*.21,F-.56,3.29,.05,.12,"b89964",6)
        for j in (range(-3,4) if m.detail else (0,)):
            points = [(x+j*.21,F-d,z) for d,z in curve]
            for a,b in zip(points,points[1:]):
                m.beam(a,b,.024 if m.detail else .036,iron,4)
        for d,z in curve[1:4]:
            front(x,z-.03,1.34,.06,iron,d,.065)
        if m.detail:
            for j in range(-1,2):
                u=x+j*.29
                for s in (-1,1):
                    for k in (-1,1):
                        m.beam((u,F-.28,1.41+s*.24),(u+k*.14,F-.28,1.41),.028,shadow,4)
    for x in (-1.72,-.24,1.24,2.72):
        front(x,0,.075,1,iron,.72,.085)
    for z in (.34,.9):
        front(.5,z,4.5,.065,iron,.72,.09)

    # Long second-storey lights with separately framed heads.
    for z,h,d,c in ((5.8,.24,.18,stone),(6.2,.12,.19,shadow),
                    (6.63,.32,.2,stone),(9.52,.23,.15,stone),
                    (11.34,.15,.17,granite),(11.96,.16,.22,stone),
                    (12.32,.18,.35,granite),(12.52,.18,.46,stone)):
        front(-.495,z,7.43,h,c,d/2,d)
    for x in (-3,-.5,2):
        sash(x,F,7.1,1.18,3.76)
        front(x,8.27,1.18,.085,iron,.16,.075)
        front(x,9.5,1.38,.14,granite,.18,.17)
        for side in (-1,1):
            u=x+.71*side
            front(u,9.75,.29,1,stone,.13,.28)
            front(u,9.76,.26,.28,granite,.31,.14)
        front(x,10.75,1.71,.32,stone,.13,.28)
        front(x,10.66,.38,.53,granite,.3,.15)
        front(x,11.5,2.13,.42,shadow,.05,.12)
        if m.detail:
            for j in range(12):
                u=x-.97+j*.175
                dz=.16 if j<6 else -.16
                m.beam((u-.08,F-.13,11.71+dz),(u+.08,F-.13,11.71-dz),.06,clay,4)
            for j in range(3):
                front(x,12.13+j*.061,2.36,.04,clay,.12,.19)
    for x in (-1.75,.75):
        front(x,11.16,.19,1.32,granite,.15,.32)
        front(x,12.16,.32,.34,stone,.31,.29)
    front(-.5,12.63,2.65,.42,stone,.13,.32)
    for x in (-1.69,-.5,.69):
        front(x,13.05,.22,.2,stone,.13,.24)
    for s in (-1,1):
        m.beam((1.22+s*.65,F-.3,12.65),(1.22,F-.3,13.04),.097,stone,4)

    if m.detail:
        # Bracketed pediment with a small pierced panel and stepped corbels.
        for u in (.79,1.65):
            for j in range(4):
                front(u,11.34+.24*j,.26+.035*j,.23,stone,.18+.04*j,.31)
        for j in range(4):
            front(.96+j*.17,11.34,.06,.79,clay,.197,.122)
            front(1.22,11.37+j*.21,.68,.062,clay,.22,.144)
        for x in (-1.75,.75,1.73):
            for w,z in ((.39,12.25),(.32,12.14),(.22,12.04)):
                front(x,z,w,.095,stone,.436,.138)
        for x in (-3,-.5,2):
            for side in (-1,1):
                u=x+.71*side
                for j in (-1,0,1):
                    m.beam((u,F-.41,9.8),(u+.093*j,F-.41,9.98-abs(j)*.052),.039,stone,5)
            front(x,11.065,1.81,.08,granite,.244,.175)
        for x in (-1.72,-.24,1.24,2.72):
            for z in (.29,.84,1):
                m.column(x,F-.72,z,.078,.078,iron,8)
        # Louver interrupting the western standing seams.
        m.box(-3.21,-12.48,14.64,.85,.58,.64,seam)
        for i in range(4):
            front(-3.21,14.72+.132*i,.74,.051,metal("91a8a5"),-.14,.11)

    # Service court and the lower end wing.
    for a,b,n,levels in [((-1.95,9.99),(-1.95,-1.17),4,3),
                         ((R,14.91),(-2.71,14.91),3,2),
                         ((R,9.99),(-1.95,9.99),2,3)]:
        wall=m.wall(a,b)
        for j in range(2 if a==(R,9.99) else 0,levels):
            z=(1.6,6.25,12.27)[j]
            for i in range(n):
                u=wall.length*(i+.5)/n
                wall.box(u,z,1.23,.10,2.18,shadow,.04)
                wall.panel(u,z+.1,1.04,1.95,room_window("566877",*wall.pt(u,z)),.115)
                if m.detail:
                    wall.box(u,z-.09,1.38,.23,.12,granite,.08)
                    wall.box(u,z+1,.99,.19,.07,iron,.05)
    for x,y,w,d,z in ((-1.71,-5.25,3.33,6.2,16.42),
                      (1.58,-6.6,1.74,2.1,16.42),
                      (.26,4.05,2.4,2.55,16.42),(.12,12.37,2.17,2,9.8)):
        m.box(x,y,z,w,d,.23,seam)
        m.box(x,y,z+.23,w-.16,d-.16,.18,glass("7195aa"))
        if m.detail:
            for j in (-1,0,1):
                m.box(x+j*w/4,y,z+.41,.07,d,.06,seam)
            m.box(x,y,z+.41,w,.08,.07,seam)
    for y in (-3.36,-.64,2.17,6.34):
        m.box(2.12,y,16.42,1.48,1.81,.28,seam)
        m.box(2.12,y,16.7,1.31,1.64,.96,"d7d4c7")
        if m.detail:
            m.column(2.12,y,17.66,.45,.04,iron,10)
        else:
            m.box(2.12,y,17.66,.78,.78,.04,iron)
