"""Charles H. Caldwell's eastern six bays on West 27th."""
from math import pi, sin, cos
from art import brick, metal, glass, room_window

PLACE = dict(name="John Williams Factory — 536–542 West 27th Street",
             at=[-74.00414429, 40.75073182], angle=-28.68, group="building",
             replace=[[0, 0, 2, 2]], view=[0, 9, 14, 19.55, 48, -142])

red = brick("a25a45")
rust = brick("914b39")
dark = metal("302e30")
stone = "dbbea0"
tin = metal("999b96")
deck = "67534a"
F = 15.075
W = 14.53


def build(m):
    # The rear and the west light court have only a low connecting floor.
    m.prism([(-W,-15.07),(W,-15.06),(W,F),(-W,F)], 0, 4.6, red, cap="756c67")
    m.prism([(-9,-11.46),(W,-11.46),(W,F),(-W,F),(-W,4),(-9,4)],
            4.6, 22.7, red, cap=deck)
    box = m.box

    def panel(x, y, z, w, h, paint, rear=False):
        assert w > 0 and h > 0
        a, b = x-w/2, x+w/2
        if not rear:
            a,b = b,a
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),paint)

    def arch(x, z, w, rise, band, pane, stones):
        # Shallow two-colour segment heads and the attic's round brick archivolts.
        n = (13 if m.detail else 7) if stones else (10 if m.detail else 6)
        def edge(i, r, y):
            t = pi*i/n
            return (x+(w/2+r*.55)*cos(t), F+y, z+(rise+r)*sin(t))
        for i in range(n):
            m.tri((x,F+.09,z),edge(i+1,0,.09),edge(i,0,.09),pane)
            tint = stone if stones and i%2 == 0 else "803f30"
            m.quad(edge(i,0,.12),edge(i+1,0,.12),edge(i+1,band,.12),
                   edge(i,band,.12),tint)
            if m.detail:
                m.quad(edge(i,0,.12),edge(i,0,.07),edge(i+1,0,.07),
                       edge(i+1,0,.12),dark)

    # From the narrow strip-window neighbour toward the former foundry annex.
    edges = [W,9.78,3.67,-.88,-5.43,-9.98,-W]
    for i,(a,b) in enumerate(zip(edges,edges[1:])):
        x = (a+b)/2
        w = a-b-1.57
        count = 3 if i == 1 else 2
        box(x,F+.03,.03,w+.38,.06,8.86,rust)
        box(x,F+.03,9.39,w+.38,.06,10.54,rust)
        for j,(z,h) in enumerate([(5.05,2.84),(9.52,2.64),(13.34,2.64),(17.17,2.58)]):
            vent = i == j == 0
            pane = dark if vent else room_window("40505a",x,F,z)
            panel(x,F+.09,z,w,h,pane)
            if j in (0,3):
                arch(x,z+h,w,.39,.69 if not j else .52,pane,True)
            box(x,F+.13,z-.12,w+.22,.26,.12,stone if j == 1 else tin)
            if m.detail:
                for k in range(count+1):
                    box(x+w*(k/count-.5),F+.11,z,.105,.14,h,dark)
                for k in range(1,12 if vent else 2):
                    box(x,F+.14,z+h*k/(12 if vent else 2),w,.12,.072,dark)
                if j in (0,3):
                    box(x,F+.13,z+h-.045,w,.13,.085,dark)
        # Round attic lights and narrow blind arches on intermediate piers.
        for k in range(count):
            cx = x+1.57*(k-(count-1)/2)
            pane = room_window("36434b",cx,F,21)
            panel(cx,F+.09,20.98,1.05,1.04,pane)
            arch(cx,22.02,1.05,.525,.14,pane,False)
            if m.detail:
                box(cx,F+.12,21.7,1.07,.11,.065,dark)
        if i:
            panel(a,F+.09,20.98,.69,1.2,rust)
            arch(a,22.18,.69,.345,.14,rust,False)
            box(a,F+.065,.04,.86,.13,8.82,red)
            box(a,F+.065,9.38,.86,.13,11.29,red)

        # Dark loading doors, bricked down second opening and three marquees.
        width = 1.96 if not i else w
        high = 2.42 if i == 1 else 3.76
        panel(x,F+.1,.02,width,high,"272529")
        if i in (0,4,5):
            box(x,F+.74,3.71,a-b-.07,1.51,.48,dark)
            if m.detail:
                box(x,F+1.47,3.7,a-b-.04,.13,.09,"56403d")
                for s in (-1,1):
                    m.beam((x+s*1.32,F,4.86),(x+s*1.32,F+1.38,4.16),.034,dark)
        if m.detail:
            for s in (-1,1):
                box(x+s*width/2,F+.12,.02,.12,.18,high,dark)
                if i != 1:
                    panel(x+s*width*.24,F+.16,2.76,width*.45,.65,glass("394248"))
                    box(x+s*.13,F+.155,1,.05,.12,.54,tin)
            box(x,F+.125,.04,.08,.12,high,dark)
    for z,h,d in [(8.9,.45,.28),(20.7,.19,.23),(22.73,.14,.23)]:
        box(0,F+d/2-.04,z,29.04,d,h,stone if z<22 else "774437")
    box(0,F-.14,22.7,29.06,.28,.36,red,top="897269")
    if m.detail:
        box(0,F+.15,9.28,29.04,.27,.09,"f1d6b1")

    # Rear loft sash and eastern escape above the single-storey roof.
    for i in range(5):
        z = 5.21+i*3.63
        for j in range(6):
            x,y = (-11.73,4) if not j else (-6.65+4.68*(j-1),-11.46)
            for off in ((-.85,.85) if not j else (-1.32,0,1.32)):
                u = x+off
                panel(u,y-.05,z,.94,2.25,room_window("495459",u,y,z),True)
                if m.detail:
                    box(u,y-.07,z+1.1,.96,.15,.076,dark)
                    box(u,y-.08,z-.11,1.12,.22,.11,"83665a")
        box(12,-12.12,z-.36,3.96,1.42,.16,dark)
        box(12,-12.76,z+.78,3.96,.09,.08,dark)
        for k in range(13 if m.detail else 4):
            box(10.1+3.8*k/(12 if m.detail else 3),-12.76,z-.2,.06,.06,1,dark)
        if i:
            for y in (-12.45,-11.81):
                m.beam((10.45,y,z-3.96),(13.54,y,z-.26),.086,dark,4)
            if m.detail:
                for k in range(1,12):
                    box(10.45+3.09*k/12,-12.13,z-3.96+3.7*k/12,.29,.72,.07,dark)

    # Two elevated service wings. The eastern one turns along the party line.
    box(-11.47,9.64,22.7,6.12,10.87,3.6,"99867c",top="dddacf")
    m.prism([(9.9,-1.85),(W,-1.85),(W,12.65),(12.86,12.65),
             (12.86,4.56),(9.9,4.56)],22.7,26.2,"796d65",cap="b8b5ab")
    for x,y in [(-12,6),(-11,9),(-11,12.4),(12,1.2)]:
        box(x,y,26.3 if x<0 else 26.2,1.94,2.2,.49,tin,top="c7c4ba")
        base = 26.79 if x < 0 else 26.69
        m.column(x,y,base,.68,.13,dark,12 if m.detail else 6)
        m.column(x,y,base+.13,.2,.05,tin,8 if m.detail else 5)
    # Gray front cover and five pale fabric runs on a dark terrace frame.
    for x in (-7.75,1,9.75):
        for y in (2.6,14.24,-10.45,-.6):
            box(x,y,22.7,.18,.18,2.76,dark)
    box(1,8.42,25.46,17.98,12.13,.27,"999592")
    for i in range(5):
        x = -6.2+i*3.6
        box(x,-5.51,25.46,3.54,10.3,.22,"e7d9b9")
        for s in (-1,1):
            m.quad((x,-10.66,26.03),(x+s*1.77,-10.66,25.68),
                   (x+s*1.77,-.36,25.68),(x,-.36,26.03),"f4e7c9" if s>0 else "d8caac")
        for y in (-10.66,-.36):
            m.tri((x-1.77,y,25.68),(x+1.77,y,25.68),(x,y,26.03),"dbccab")
        if m.detail:
            box(x,8.42,25.73,.065,12.1,.055,tin)
    for y in (-10.45,-.6):
        box(1,y,25.3,17.98,.18,.16,dark)
    for x in (10.36,12.49):
        for y in (5,9.5,14):
            box(x,y,22.7,.12,.12,3.39,dark)
        box(x,9.5,26.09,.14,9.13,.11,dark)
    for y in (5,9.5,14):
        box(11.42,y,25.96,2.25,.12,.13,dark)
