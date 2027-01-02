"""The southwest half of George Provot's paired Mercer Street lofts."""
from math import pi, sin, cos
from art import brick, metal, glass, room_window, window

PLACE = dict(name="117 Mercer Street", at=[-73.99936342, 40.7240832],
             group="building", angle=57.31, view=[0, -13.7, 14.6, 20.95, 34, -63], frame=320,
             replace=[[0, 0, 2, 2]])

F = -14.02
W = 3.94
red = brick("af5849")
stone = "deceb5"
sill = "a58c76"
iron = metal("848477")
trim = metal("b1ac91")
rail = metal("465154")
dark = metal("302e2b")


def build(m):
    box = m.box
    fine = m.detail

    def front(x, z, width, height, paint, out, back=-.04):
        box(x, F-(out+back)/2, z, width, out-back, height, paint)

    def bar(a, b, radius=.033, paint=rail):
        m.beam(a, b, radius, paint, 4)

    box(0, 0, 0, 2*W, -2*F, 21.64, brick("916357"), top="d6d1c5")
    front(0, 0, 7.86, 5.2, stone, .09)
    front(0, 5.2, 7.86, 15.48, red, .09)

    # Paired store entrances and central display between thin iron shafts.
    for x, width in [(-2.63, 1.55), (-.57, 2.27), (1.45, 1.48), (3.55, .72)]:
        front(x, .08, width, 4.25, dark, .14)
        front(x, .61, width-.19, 2.53, glass("30434a"), .17, .11)
        front(x, 3.34, width-.14, .86, glass("596468"), .17, .11)
        if fine:
            front(x, .16, width-.16, .32, metal("49423d"), .18, .12)
            if width < 2:
                front(x, .54, .075, 2.69, dark, .2, .13)
                front(x+.12, 1.11, .055, .55, trim, .24, .14)
    for x in (-1.78, .65):
        front(x, 0, .29, .52, stone, .31)
        m.column(x, F-.19, .52, .116, 3.61, stone, 8, upper=.087)
        front(x, 4.13, .31, .21, stone, .34)
    for x, w in [(-3.67,.52), (2.69,.92)]:
        front(x, 0, w, 4.36, "b8a994", .21)
        if fine:
            for j in range(8):
                front(x, j*.54, w+.02, .505, stone, .29, .17)
        front(x, 4.16, w+.08, .23, stone, .36)
    for z,h,out,c in [(4.34,.18,.39,sill),(4.52,.49,.3,stone),(5.01,.19,.47,stone),
                      (16.31,.38,.34,sill),(16.69,.19,.5,"c29e84"),
                      (20.68,.37,.32,sill),(21.05,.46,.44,red),
                      (21.51,.23,.69,stone),(21.74,.13,.76,iron)]:
        front(0,z,7.88,h,c,out)

    bays = [-2.49, -.6, 1.29, 3.56]
    # A narrow slice of the single recessed bay on the party line.
    for j,z in enumerate([5.2, 9.03, 12.77, 16.88]):
        crown = j == 3
        for k,x in enumerate(bays):
            w = .73 if k == 3 else (1.55 if crown else 1.84)
            pane = window if (j,k) in {(0,1), (2,0), (3,2)} else glass
            tint = pane(["526471","647378","4f6064","627077"][k])
            h = [2.98,2.89,3.4,1.92][j]
            front(x,z,w,h,dark,.14)
            front(x,z+.06,w-.115,h-(.06 if crown else .12),tint,.168,.12)
            front(x,z+h*.48,w,.093,iron,.215,.135)
            if crown:
                def arch(i,r,d):
                    a = pi*i/8
                    return (x+r*cos(a), F-d, z+h+r*sin(a))
                for i in range(8):
                    m.tri((x,F-.168,z+h),arch(i,w/2-.055,.168),
                          arch(i+1,w/2-.055,.168),tint)
                    if fine:
                        m.quad(arch(i,w/2,.2),arch(i,w/2,.08),
                               arch(i+1,w/2,.08),arch(i+1,w/2,.2),iron)
                        m.quad(arch(i,w/2-.064,.2),arch(i,w/2,.2),
                               arch(i+1,w/2,.2),arch(i+1,w/2-.064,.2),iron)
            if j < 2:
                front(x,z+h,w,.85,iron,.18)
                if fine:
                    front(x,z+h+.09,w-.13,.64,trim,.214,.16)
                    if k < 3:
                        # Abstract festoon relief.
                        for i in range(6):
                            def swag(t):
                                return (x+.21*t,F-.22,z+h+.28+.035*t*t)
                            bar(swag(i-3),swag(i-2),.063,iron)
                        front(x,z+h+.39,.18,.21,stone,.265,.19)
            if fine:
                front(x,z+.01,w,.085,trim,.25,.14)
        for x in (-1.545,.345):
            if crown:
                m.column(x,F-.11,z,.156,1.98,red,8)
            else:
                front(x,z,.16,h+(.85 if j<2 else .14),trim,.25)
            if fine:
                front(x,z+h-.15,.28,.14,stone,.306)
                front(x,z+.1,.075,h-.26,iron,.28,.19)
    for x in (-3.69,2.71):
        front(x,5.2,.49 if x<0 else .86,11.11,red,.235)
        for z in (8.21,8.92,11.95,12.66,15.99):
            front(x,z,.5 if x<0 else .87,.118,sill,.285)
        front(x,16.02,.5 if x<0 else .91,.29,sill,.38)
    for i in range(10):
        x = -3.55+.78*i
        front(x,20.85,.21,.66,stone,.59)
        if fine:
            front(x,21.33,.32,.18,trim,.66)
            for dx in (-.22, .14):
                front(x+dx,20.51,.16,.17,sill,.24)

    # Keep the escape within this frontage, with compact return flights.
    for j,z in enumerate((5.23,9.06,12.8,16.91)):
        if fine and j:
            # Narrow walks around the stairwell, with a landing at each end.
            box(1.48,F-.305,z,3.42,.55,.105,rail)
            box(1.48,F-1.51,z,3.42,.36,.105,rail)
            for x in (-.05,2.99):
                box(x,F-.955,z,.36,.75,.105,rail)
        else:
            box(1.48,F-.86,z,3.42,1.66,.105,rail)
        box(1.48,F-1.65,z+1,3.42,.064,.065,rail)
        for x in (-.18,3.14):
            box(x,F-.88,z+1,.064,1.55,.065,rail)
            for d in (.16,.87,1.65):
                box(x,F-d,z+.1,.055,.055,.91,rail)
            bar((x,F-.05,z-.84),(x,F-1.49,z+.02),.05)
        n = 19 if fine else 5
        for i in range(1,n):
            box(-.18+3.32*i/n,F-1.65,z+.1,.042,.042,.91,rail)
        if j:
            low = (5.33,9.16,12.9)[j-1]
            for d in (.65,1.26):
                for rise in ((0,.73) if fine else (0,)):
                    bar((.13,F-d,z+rise),(2.99,F-d,low+rise),.052)
                for t in ((0,.3,.6,.92) if fine else ()):
                    box(.13+2.86*t,F-d,z+(low-z)*t,.048,.048,.75,rail)
            for i in range(14 if fine else 9):
                t=(i+.5)/(14 if fine else 9)
                box(.13+2.86*t,F-.955,z+(low-z)*t-.04,.224,.68,.08,rail)

    for z in (2,5.65,9.48,13.22,17.33):
        for x in (-2.35,0,2.35):
            box(x,14.03,z,1.42,.11,2.26,room_window("536269",x,14,z))
            if fine:
                box(x,14.08,z-.14,1.63,.24,.14,sill)
                box(x,14.09,z+1.18,1.43,.067,.085,dark)

    # Roof curbs, front bulkhead, low equipment and tank on an iron table.
    for x in (-3.84,3.84):
        box(x,0,21.64,.2,28.04,.29,sill)
    box(0,13.91,21.64,7.48,.22,.29,sill)
    box(-1.99,-11.78,21.64,3.27,4.02,2.5,"968675")
    box(-1.99,-11.78,24.14,3.47,4.22,.18,"ccc7b9")
    box(-1.62,-9.75,21.68,1,.12,2,iron)
    for x,y in [(-1.7,6),(.25,4.4),(2.45,8.1),(-2.3,-5.5)]:
        box(x,y,21.64,1.26,1.58,.63,"a7a6a0")
        if fine:
            m.column(x,y,22.27,.44,.085,rail,10)
            m.column(x,y,22.355,.24,.04,iron,8)
    for x in (.52,2.94):
        for y in (-4.6,-2.18):
            box(x,y,21.64,.18,.18,2.42,rail)
            if fine:
                bar((x,y,21.75),(3.46-x,y,24),.055)
                bar((x,y,21.75),(x,-6.78-y,24),.055)
    box(1.73,-3.39,24.06,3.53,3.53,.25,rail)
    n = 18 if fine else 10
    m.column(1.73,-3.39,24.31,1.63,3.28,"a57855",n)
    for z in ([24.31,24.83,25.51,26.37,27.37] if fine else [24.31,27.37]):
        m.column(1.73,-3.39,z,1.68,.101,rail,n)
    m.column(1.73,-3.39,27.59,1.76,.71,metal("987358"),n,upper=.09)
