"""20–26 Greene. Local +X runs uptown, +Y faces Greene."""
from art import brick, glass, metal, room_window

PLACE = dict(name="20 Greene Street", at=[-74.00246647, 40.72099555],
             angle=57.1456, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 7, 15, 19.56, 31, 112])

cream = "eed9a3"
edge = "fff1c7"
ochre = "c5aa72"
iron = metal("383b3f")
sash = "ebd6a6"
slate = metal("616368")


def build(m):
    fine = m.detail
    box = m.box

    def panel(x, y, z, w, h, paint):
        assert min(w, h) > 0
        r = w / 2 if y > 0 else -w / 2
        m.quad((x+r,y,z), (x-r,y,z), (x-r,y,z+h), (x+r,y,z+h), paint)

    def fascia(x, z, w, h, depth, color):
        box(x, 12.92+depth/2, z, w, depth, h, color)

    # Snap the southern face to the generated wall, keep the northern lot line.
    box(.01, 0, 0, 22.8, 25.86, 29.7, brick("997663"), top="ad9c86", bottom=False)
    fascia(0, 0, 22.76, 29.57, .07, cream)
    floors = [(6.95,3.83), (12.3,3.52), (17.34,3.24), (22.06,2.92), (26.37,2.07)]
    for level, (z,h) in enumerate(floors):
        fascia(0,z-.37,22.78,.37,.48,cream)
        if fine:
            fascia(0,z-.46,22.74,.09,.34,ochre)
            fascia(0,z-.12,22.78,.12,.61,edge)
            fascia(0,z+h,22.72,.15,.32,edge)
        for side in (-1,1):
            for j in range(5):
                x = side*(1.83+2.01*j)
                w = 1.56 if level < 4 else 1.43
                color = ("38434a","485660","53636b")[(j+level+side)%3]
                # Blind shaft bay immediately south of the paired piers.
                paint = glass("252a2b") if side < 0 and not j else room_window(color,x,13.2,z)
                panel(x,13.02,z,w,h,paint)
                panel(x,13.09,z+h*.50,w,.075,sash)
                if fine:
                    panel(x,13.07,z,.052,h,sash)
                    for s in (-1,1):
                        panel(x+s*(w/2+.043),13.12,z,.086,h,edge)
                    panel(x,13.14,z+h-.09,w,.09,ochre)
                if j == 4:
                    continue
                p = x+side*1.005
                if level == 4:
                    fascia(p,z,.36,h,.3,cream)
                    if fine:
                        fascia(p,z+.22,.15,h-.43,.35,edge)
                elif fine:
                    m.column(p,13.19,z,.2,h,cream,6,cap=False)
                    fascia(p,z,.48,.16,.52,edge)
                    fascia(p,z+h-.24,.5,.24,.54,edge)
                    panel(p,13.42,z+h*.31,.42,.12,edge)
                else:
                    fascia(p,z,.4,h,.45,cream)
        for x in (-11,-.39,.39,11):
            fascia(x,z-.36,.72,h+.89,.53,cream)
            if fine:
                fascia(x,z-.32,.74,.29,.65,edge)
                for j in range(-2,3):
                    panel(x+j*.124,13.5,z+.13,.055,h-.28,edge)
                fascia(x,z+h-.12,.68,.17,.64,edge)
                panel(x,13.49,z+h+.09,.38,.35,ochre)
                panel(x,13.54,z+h+.15,.21,.22,cream)

    # Twin elevated shop platforms flank a pair of grade-level entrances.
    for side in (-1,1):
        for j in range(5):
            x = side*(1.83+2.01*j)
            door = j in (0,1,4)
            z = .26 if not j else (1.07 if door else 1.45)
            head = 2.91 if not j else 4.42
            paint = room_window("334149",x,13,z)
            panel(x,13.025,z,1.57,head-z,paint)
            panel(x,13.025,head+.2,1.57,6.02-head-.2,glass("414949"))
            fascia(x,head,1.64,.2,.26,edge)
            if door:
                panel(x,13.08,z,.11,head-z,cream)
                fascia(x,z,1.58,.38,.18,cream)
            if not j:
                fascia(x,4.38,1.65,.22,.29,cream)
            if j < 4:
                p = x+side*1.005
                fascia(p,.04,.29,6.02,.39,cream)
                if fine:
                    fascia(p,.81,.45,.61,.49,edge)
                    fascia(p,4.22,.48,.29,.49,edge)
                    for dx in (-.074,.074):
                        fascia(p+dx,1.47,.046,2.68,.44,edge)
        for p in (side*.39,side*11):
            fascia(p,0,.7,6.58,.56,cream)
            fascia(p,0,.75,1.25,.7,edge)
            fascia(p,5.32,.77,.53,.68,edge)
            if fine:
                for j in range(-1,2):
                    fascia(p+.17*j,1.36,.083,3.83,.63,edge)
        x = side*6.83
        for k in range(5):
            box(x,13.72+k*.115,.76-.19*k,8.22,1.14+.23*k,.19,iron)
        for dx in (-4,-2,2,4):
            p = x+dx
            for y,z in ((13.29,.94),(14.26,.94),(15.17,.15)):
                box(p,y,z,.061,.061,.99,iron)
            box(p,13.775,1.89,.075,1.03,.08,iron)
            m.beam((p,14.26,1.93),(p,15.17,1.14),.046,iron,5)

    # A double lip over closely spaced projecting consoles.
    fascia(0,28.52,22.74,.78,.36,cream)
    fascia(0,29.3,22.78,.23,.91,edge)
    fascia(0,29.53,22.78,.22,1.08,cream)
    for i in range(0,25,1 if fine else 2):
        x = (i-12)*.916
        fascia(x,28.68,.23,.62,.81,edge)
        if fine:
            panel(x,13.42,28.45,.19,.23,ochre)
            panel(x,13.76,29.09,.28,.21,cream)
            if i < 24:
                panel(x+.458,13.33,28.76,.3,.3,edge)

    # Courtyard sash and lintels.
    for z,h in [(1.5,3.85)]+floors:
        for j in range(10):
            x = (j-4.5)*2.17
            panel(x,-12.97,z,1.31,h,room_window("46545c",x,-13,z))
            if fine:
                panel(x,-13.05,z-.15,1.58,.15,"c8b59e")
                panel(x,-13.01,z+h*.54,1.31,.09,"96867a")

    # Registered upper roof, with the shaft finger toward Greene and two
    # short rear returns enclosing the service strip.
    ring = [(10.44,-10.99),(10.44,6.37),(.25,6.37),(.25,12.04),
            (-2.87,12.04),(-2.87,6.37),(-10.06,6.37),(-10.06,.82),
            (-8.67,.82),(-8.67,-4.1),(-11.39,-4.1),(-11.39,-12.93),
            (-7.77,-12.93),(-7.77,-10.88),(-9.82,-10.88),(-9.82,-8.53),
            (8.05,-8.53),(8.05,-10.99)]
    m.prism(ring,29.7,32.9,"948b7d",cap="cdbfa6")
    for y,xs in [(6.41,[-8.7,-6.6,-4.5,1.6,3.7,5.8,7.9,9.55]),
                 (-8.57,[-8,-6,-4,-2,0,2,4,6])]:
        for x in xs:
            panel(x,y,30,1.45,2.38,room_window("485960",x,y,30))
            if fine:
                panel(x,y+.03*(1 if y>0 else -1),30,.064,2.38,iron)
    box(-1.31,9.19,32.9,3.16,5.76,.18,slate)
    box(-9.5,-8.04,32.9,3.32,7.46,.12,slate)
    box(-4.5,-.64,32.9,8.02,10.56,.12,"ab9077")
    box(1,-1,32.9,1.68,9,.25,slate)
    box(1,-1,33.15,1.39,8.68,.09,glass("779096"))
    if fine:
        for j in range(7):
            box(1,-4.6+j*1.2,33.24,1.57,.07,.06,iron)
        for j in range(13):
            box(-8.1+.6*j,-.64,33.02,.04,10.52,.024,"806957")
    for x,y in [(-9.67,-6.1),(-9.67,-8.18),(9.26,-9.61)]:
        box(x,y,32.9,1.32,1.52,.81,slate)
        m.column(x,y,33.71,.48,.09,iron,10)
    for x,y,w,d in [(0,12.73,22.76,.2),(0,-12.69,22.74,.19),
                     (11.21,0,.2,25.19),(-11.18,4.3,.2,16.6)]:
        box(x,y,29.7,w,d,.57,"9b9183")
    for x,y,w,d in [(-4.52,4.59,7.75,.46),(-4.52,-5.68,7.75,.46),
                     (-8.22,-.56,.42,9.72),(4.95,11.86,7.9,.61)]:
        z = 29.7 if y>10 else 33.02
        box(x,y,z,w,d,.38,"766858")
        box(x,y,z+.38,w*.99,d*.99,.37,"69764c")
    for y in (6.22,-8.33):
        box(.08,y,32.9,15.76,.13,.78,slate)
