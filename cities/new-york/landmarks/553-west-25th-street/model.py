from math import cos, pi, sin
from art import brick, metal, glass, room_window

PLACE = dict(name="555 West 25th Street", group="building",
             at=[-74.00534929, 40.75010819], angle=-28.90,
             replace=[[0, 0, 2, 2]], frame=360, view=[0, -8, 13, 19.55, 52, 14])

clay = brick("ac5843")
pier = brick("bb674d")
iron = metal("34383b")
stone = "c7ad91"
deck = "4a4850"


def build(m):
    # Keep the east return just inside the quantized face of command 29.
    plan = [(-11.498, -13.582), (11.491, -13.585),
            (11.473, 13.583), (-11.492, 13.585)]
    m.prism(plan, 0, 25.4, clay, cap=deck)
    front, east, back, west = [m.wall(plan[i-1], plan[i]) for i in (1, 2, 3, 0)]
    fine = m.detail

    def arch(w, s, z, radius, rise, paint, trim, depth, count):
        # Fanlight, dark reveal, then an independent course of radial brick.
        def point(i, extra, out):
            a = i*pi/count
            return w.pt(s+(radius+extra)*cos(a), z+(rise+extra)*sin(a), out)
        for i in range(count):
            m.tri(w.pt(s, z, .06), point(i, 0, .06), point(i+1, 0, .06), paint)
            if fine:
                for a, b, color, d in [(0, .072, iron, .09), (.072, trim, "964530", depth)]:
                    m.quad(point(i,a,d), point(i,b,d), point(i+1,b,d), point(i+1,a,d), color)
                if rise > .4:
                    m.quad(point(i,trim,depth), point(i,trim+.09,depth+.025),
                           point(i+1,trim+.09,depth+.025), point(i+1,trim,depth), "ce7655")

    def sash(w, s, z, width, h, rise=.18):
        paint = room_window("55717d", *w.pt(s, z))
        assert width > .2 and h > .3
        w.panel(s, z, width, h, iron, .032)
        w.panel(s, z+.08, width-.16, h-.09, paint, .06)
        if fine or w is front:
            arch(w, s, z+h, width/2, rise, iron, .21, .082,
                 (10 if rise > .4 else 5) if fine else (6 if rise > .4 else 2))
        if fine:
            w.panel(s, z+.05, .068, h-.05, iron, .091)
            w.panel(s, z+h*.52, width-.12, .078, iron, .095)
            w.box(s, z-.105, width+.25, .25, .105, stone, .075)
            if w is front and rise < .4:
                w.panel(s, z+h+rise+.04, .16, .26, "bc6245", .108)
        elif w is front:
            w.panel(s, z-.12, width+.2, .12, stone, .08)

    # Three industrial door sets with broad semicircular transoms.
    for i, s in enumerate([4, 11.49, 18.98]):
        front.panel(s, 0, 3.96, 3.22, iron, .04)
        arch(front, s, 3.22, 1.98, 1.94, glass("8299a0" if i==2 else "465760"),
             .36, .14, 16 if fine else 8)
        front.box(s, 2.95, 4.05, .24, .27, metal("4b5052"), .09)
        for k in range(4):
            x = s+(k-1.5)*.94
            front.panel(x, .46, .54 if i!=2 else .68, 2.18, glass("26363e"), .079)
            if fine:
                front.panel(x-.443, .03, .045, 2.89, "656365", .101)
                if i == 1:
                    for j in range(10):
                        front.panel(x, .66+j*.18, .54, .037, "686661", .11)
        for sign in (-1, 1):
            if fine:
                front.panel(s+sign*1.14, 3.22, .092, 1.51, iron, .1)
            front.box(s+sign*2.17, 3.10, .36, .28, .15, pier, .10)
    for s in (1.04, 21.94):
        front.panel(s, 0, 1.19, 3.04, iron, .053)
        front.panel(s, .84, .79, 1.69, glass("647580"), .084)
        front.box(s, 3.04, 1.37, .2, .17, "884333", .07)
    for s, width in [(7.745,3.53),(15.235,3.53),(.14,.28),(22.84,.27)]:
        front.box(s, 0, width, .16, 1.24, "847469", .05)
        front.box(s, 1.24, width, .21, .1, stone, .07)
    for j in range(4):
        front.box(21.83, .16*j, 1.78, 1.83-j*.29, .16, "99928b", .9-j*.145)
    for x in (21.02,22.64):
        for d, h in ((.3,.64),(.91,.64),(1.74,.16)):
            front.box(x,h,.06,.06,.93,iron,d)
        for h in ([.38,.62,.92] if fine else [.92]):
            m.beam(front.pt(x,.64+h,.3),front.pt(x,.64+h,.91),.034,iron,4)
            m.beam(front.pt(x,.64+h,.91),front.pt(x,.16+h,1.74),.034,iron,4)

    for z in (6.03, 21.35):
        front.box(11.49,z-.28,22.96,.29,.28,"86402f",.12)
        front.box(11.49,z,23,.46,.15,stone,.19)
        if fine:
            front.box(11.49,z-.41,22.94,.22,.13,pier,.08)
            for j in range(66):
                front.box(.25+j*.346,z-.24,.156,.16,.21,"cc7957",.23)
    for s in (.55,7.74,15.24,22.43):
        for z, top in [(6.18,20.94),(21.5,26.06 if 1<s<22 else 25.59)]:
            front.box(s,z,.88,.26,top-z,pier,.099)
        if fine:
            for z in (10,13.88,17.54,20.53,23.8):
                front.box(s,z,.23,.1,.28,iron,.26)
                front.panel(s,z+.08,.11,.12,stone,.33)
    for s in (4,11.49,18.98):
        for j,z in enumerate([6.32,10.68,14.38,18.06]):
            for k in (-1,0,1):
                sash(front,s+k*2.03,z,1.47,3.03 if j==0 else 2.26)
        for k in range(4):
            sash(front,s+(k-1.5)*1.51,21.69,1.13,1.55,.56)
    for width,z,h in [(22.95,24.43,.26),(19.35,24.69,.32),(15.85,25.01,.39),(12.6,25.4,.28)]:
        front.box(11.49,z,width,.42,h-.07,pier,-.07)
        front.box(11.49,z+h-.07,width+.04,.49,.07,"815042",-.04)

    for i,z in enumerate((6.65,10.68,14.38,18.06,21.78)):
        for s in (4,11.49,18.98):
            for k in (-1,0,1):
                sash(back,s+k*2.02,z,1.38,2.22)
        if i:
            for k in range(4):
                sash(west,2.1+2.85*k,z,1.42,2.22)
            for k in (0,1,3,4):
                sash(east,13.4+2.74*k,z,1.36,2.22)
        back.box(11.49,z-.44,5.94,1.02,.14,iron,.49)
        for k in range(13 if fine else 5):
            back.box(8.59+k*5.8/(12 if fine else 4),z-.30,.065,.07,.93,iron,.94)
        back.box(11.49,z+.63,5.94,.09,.08,iron,.94)
        if i:
            low = (6.65,10.68,14.38,18.06)[i-1]
            for d in (.22,.72):
                m.beam(back.pt(9,low-.35,d),back.pt(13.9,z-.35,d),.085,iron,4)
            if fine:
                for j in range(1,13):
                    back.box(9+4.9*j/13,low-.34+(z-low)*j/13,.38,.55,.06,iron,.47)
    for s in (.5,7.74,15.24,22.47):
        back.box(s,0,.69,.2,25.26,pier,.06)
    for w in (west,east,back):
        w.box(w.length/2,25.4,w.length-.7,.29,.23,"817571",-.16)

    # Dark membrane, central well and the L-shaped west and street roof runs.
    m.box(-.13,-6.43,25.4,6.85,4.49,.13,"383637")
    m.box(-.13,-6.43,25.53,6.31,3.93,.1,"584944")
    m.box(9.45,.14,25.4,3.94,3.31,2,brick("894a3a"),top="716862")
    for x,y,w,d in [(-7.03,-3.87,4,18.1),(.07,-11.14,10.08,3.54)]:
        m.box(x,y,25.4,w,d,.73,"4e4b49")
        m.box(x,y,26.13,w+.12,d+.12,.16,"99938b")
        if fine:
            for j in range(7):
                m.box(x,y+(j-3)*d/7,26.29,w,.046,.04,"b5aea0")
    for x,y,w,d in [(6.4,6.6,4.1,4.4),(8.68,-6,2.3,5.4),(6.9,-11,2.4,2.6)]:
        m.box(x,y,25.4,w,d,.93,metal("75797a"))
        for k in (-1,1):
            m.column(x,y+k*d*.22,26.33,.63,.16,iron,10 if fine else 6)
    for x,y,w,d in [(5.1,-4,.66,11),(6.5,-8.96,2.2,.65),(5.96,2.91,.69,3)]:
        m.box(x,y,25.4,w,d,1.12 if w<1 else .99,metal("b1bec2"))
    m.beam((5.1,1.48,26.14),(5.96,2,26.14),.39,metal("b1bec2"),6)
