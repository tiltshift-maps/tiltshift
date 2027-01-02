"""132 East 19th. Local north looks out onto the street."""
from art import brick, metal, glass, room_window

PLACE = dict(name="132 East 19th Street", at=[-73.98595525, 40.73658132],
             angle=-28.58713, group="building", frame=350, view=[0, 12.6, 11.7, 20.38, 55, -123],
             replace=[[0, 0, 2, 2]])

RING = [(-4.625,-14.137),(4.624,-14.137),(4.623,-2.563),(3.467,-2.563),
        (3.467,2.165),(4.623,2.165),(4.623,14.093),(-4.626,14.093),
        (-4.626,1.017),(-2.974,1.017),(-2.974,-2.563),(-4.625,-2.563)]
red = brick("995641")
side = brick("996957")
cream = "f5e6c8"
stone = "d5c7b0"
iron = metal("29413e")
edge = metal("466762")
felt = "514e53"
shadow = "30282a"


def build(m):
    # The skylight steps back between the two tall end piers.
    m.prism(RING, 0, 18.42, side, cap=False)
    upper = RING[:7] + [(2.62,14.093),(2.62,11.96),(-2.62,11.96),(-2.62,14.093)] + RING[7:]
    m.prism(upper, 18.42, 22.72, side, cap=felt)
    m.box(0,13.05,18.39,5.25,2.29,.14,stone)
    f = m.wall((0,14.093),(-1,14.093))
    f.panel(0,2.57,9.2,15.85,cream,.025)
    f.panel(0,0,9.23,2.61,red,.04)
    for sign in (-1,1):
        f.panel(sign*4.48,2.56,.28,15.86,red,.055)
        if m.detail:
            for j in range(19):
                f.panel(sign*4.26,2.76+j*.84,.29,.22,red,.06)

    # Five steel casement groups in toothed brick surrounds.
    for row,z in enumerate((3.06,6.17,9.28,12.39,15.5)):
        f.panel(0,z-.11,5.35,2.08,red,.056)
        f.box(0,z+1.79,5.48,.11,.25,red,.074)
        f.box(0,z-.13,5.47,.25,.1,red,.115)
        f.panel(0,z,5,1.79,iron,.095)
        for j in range(5):
            s = j-2
            tint = room_window(("537178","405962","607b81")[(j+row)%3], *f.pt(s,z))
            f.panel(s,z+.07,.91,1.65,tint,.12)
            if m.detail:
                for k in range(1,5):
                    f.panel(s,z+.05+.33*k,.93,.034,iron,.15)
                if row < 4:
                    f.panel(s,z+.06,.036,1.68,iron,.155)
                f.box(s-.48,z,.055,.09,1.79,iron,.132)
        for sign in (-1,1):
            for k in range(3):
                f.panel(sign*2.77,z+.06+.71*k,.25,.21,red,.065)
        if m.detail and row in (2,4):
            s = -1 if row == 2 else 2
            f.box(s,z+.05,.72,.45,.39,"a7a099",.32)
            for k in range(4):
                f.panel(s,z+.11+k*.075,.6,.038,shadow,.56)

    for sign in (-1,1):
        s = sign*3.62
        f.panel(s,18.42,1.99,4.3,red,.048)
        f.panel(s,18.7,1.47,1.1,cream,.073)
        f.panel(s,20.08,1.45,2.14,shadow,.08)
        f.panel(s,20.2,1.23,1.88,glass("30484a"),.11)
        f.box(s,22.38,2.01,1.18,.2,shadow,.3)
        f.box(s,22.58,2.01,1.31,.14,edge,.34)
        if m.detail:
            for j in range(-2,3):
                f.box(s+j*.365,22.21,.12,.79,.18,iron,.34)
                f.panel(s+j*.24,20.19,.042,1.91,iron,.14)

    # North studio with inclined glazing above the balcony doors.
    f.box(0,18.45,5.32,1.8,.19,stone,-.27)
    f.panel(0,18.6,5.24,2.92,iron,-.58)
    for j in range(10):
        s = (j-4.5)*.516
        tint = room_window("709099", *f.pt(0,18.65))
        f.panel(s,18.67,.468,2.78,tint,-.54)
        m.quad(f.pt(s-.259,21.5,-.58),f.pt(s+.259,21.5,-.58),
               f.pt(s+.259,22.72,-2.133),f.pt(s-.259,22.72,-2.133),glass("65818a"))
        if m.detail:
            m.beam(f.pt(s-.258,21.5,-.56),f.pt(s-.258,22.72,-2.12),.036,edge)
    f.box(0,21.45,5.25,.22,.13,edge,-.54)
    f.box(0,19.46,5.18,.08,.07,iron,.47)
    for j in range(31 if m.detail else 11):
        f.box(-2.55+j*5.1/(30 if m.detail else 10),18.64,.038,.05,.83,iron,.47)

    # Low portal on the viewer's right. Recess suggested with deep reveals.
    f.panel(3.05,.02,2.52,2.22,shadow,.09)
    f.panel(3.05,.08,1.58,2.06,"513832",.13)
    for s in (2.7,3.4):
        f.panel(s,.53,.57,1.45,glass("273934"),.17)
        if m.detail:
            f.panel(s,.53,.04,1.45,iron,.2)
            for j in range(4):
                f.panel(s,.75+.31*j,.58,.04,iron,.2)
    for s in (1.55,4.34):
        f.box(s,0,.54,1.68,2.9,red,.86)
    f.box(2.95,2.04,3.32,1.74,.88,red,.87)
    f.box(2.95,2.92,3.32,1.79,.09,stone,.89)
    f.panel(2.95,2.21,2.92,.58,cream,1.76)
    for s in (2.29,3.61):
        for r,c,d in ((.52,red,1.79),(.32,cream,1.82)):
            m.quad(f.pt(s-r,2.5,d),f.pt(s,2.5-r*.78,d),
                   f.pt(s+r,2.5,d),f.pt(s,2.5+r*.78,d),c)
    for j in range(3):
        f.box(3.04,.025,2.33,1.88-.25*j,.065*(j+1),stone,.98-.125*j)
    for s in (-3.36,-1.55,.28):
        f.panel(s,.43,1.36,1.71,room_window("35484a",*f.pt(s,.43)),.08)
        f.box(s,0,1.8,.38,.52,red,1.52)
        f.box(s,.52,1.8,.42,.09,stone,1.52)
        for z in (.78,2.37,2.55):
            f.box(s,z,1.83,.065,.058,iron,1.53)
        if m.detail:
            for j in range(11):
                f.box(s-.74+j*.148,.6,.035,.047,2.07,iron,1.53)
    for s in (-4.3,-2.46,-.64,1.19):
        f.box(s,0,.42,.48,2.84,red,1.51)
        f.box(s,2.84,.55,.59,.12,cream,1.51)
        for z,r,t in ((2.96,.08,.17),(3.08,.17,.16),(3.2,.16,.06)):
            m.column(*f.xy(s,1.51),z,r,.12,cream,8,upper=t)

    # Rear apartments and narrow court lights. Party faces stay blind.
    for i,n in ((0,5),(3,2),(9,2)):
        w = m.wall(RING[i],RING[i+1])
        for k in range(7):
            z = .68+3.12*k
            for j in range(n):
                s = (j+.5)*w.length/n
                w.panel(s,z,1.12,1.83,shadow,.03)
                w.panel(s,z+.08,.96,1.65,room_window("53646a",*w.pt(s,z)),.055)
                if m.detail:
                    w.panel(s,z+.99,1,.07,iron,.085)
                    w.box(s,z-.06,1.25,.19,.11,stone,.06)

    for i in (0,1,2,3,4,5,7,8,9,10,11):
        w = m.wall(RING[i],RING[(i+1)%12])
        w.box(w.length/2,22.72,w.length,.15,.24,red,-.076)
    m.box(-2.13,-.88,22.72,1.61,2.6,.76,"605b58",top="777679")
    for x,y in ((3.73,3.28),(-3.94,-8.88),(3.93,-7.35)):
        m.box(x,y,22.72,.76,1.13,.88,red)
        m.box(x,y,23.6,.9,1.24,.14,stone)
        for dy in (-.28,.28):
            m.column(x,y+dy,23.74,.174,.25,metal("565559"),8)
    for x,y in ((1.5,-6),(-1.8,-10),(.83,7.24)):
        m.box(x,y,22.72,.85,1.17,.39,"84817d")
        m.column(x,y,23.11,.31,.06,iron,10)
