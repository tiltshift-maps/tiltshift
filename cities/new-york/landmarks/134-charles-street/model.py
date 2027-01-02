"""American Railway Supply Co. Former factory at 134–36 Charles."""
from art import brick, metal, glass, room_window, leaf, pavers, brass

PLACE = dict(name="American Railway Supply Company Building",
             at=[-74.00779532, 40.73401873], angle=11.20498,
             group="building", frame=410, view=[0, 9, 7.4, 20.73, 44, -140],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[7.47, 9.85, .11, 6.63]])

W, E, F = -7.354, 7.525, 13.167
lime = brick("f3ebdc")
bronze = metal("524236")
stone = "c5b9a8"
zinc = metal("918c80")


def build(m):
    box = m.box

    # Three contiguous plan regions. The top storey returns over the central stair.
    m.prism([(W,-13.482),(4.901,-13.482),(E,-9.587),(E,-6.75),(W,-6.75)],
            0, 6.3, brick("bc9980"), pavers("978375"))
    m.prism([(W,-6.75),(E,-6.75),(E,5.65),(1.52,5.65),(1.61,-.86),
             (-1.84,-.86),(-2,5.65),(W,5.65)], 0, 9.4, lime, "989589")
    m.prism([(W,5.65),(-2,5.65),(-1.84,-.86),(1.61,-.86),(1.52,5.65),
             (E,5.65),(E,F-.32),(W,F-.32)], 0, 15.04, lime, "e5e2d6")

    def slab(a,b,z,t,paint=lime):
        if b>a:
            box((a+b)/2,F-.16,z,b-a,.32,t-z,paint)

    # Real reveals and bronze sashes. Seen from Charles, east is on the left.
    def panel(x,y,z,w,h,color):
        box(x,y-.018,z,w,.036,h,color,bottom=False)

    def opening(x,z,w,h,n,bar):
        y = F-.16
        box(x,y-.08,z,w,.16,h,bronze)
        if not n:
            panel(x,y+.018,2.8,w-.16,.89,glass("918e79"))
            for s in [-1,1]:
                a = x+s*.394
                box(a,y+.025,.09,.765,.05,2.64,metal("604937"))
                for bottom,height in [(.38,.28),(.91,.29),(1.36,1.15)]:
                    panel(a,y+.065,bottom,.49,height,glass("374142"))
                if m.detail:
                    box(x+s*.1,y+.1,.83,.045,.12,.32,brass("cba975"))
            box(x,F-.06,0,w,.36,.09,stone)
            return
        tint = room_window("60808a" if z<10 else "829da6",x,y,z)
        panel(x,y+.022,z+.08,w-.16,h-.16,tint)
        for i in range(1,n):
            box(x-w/2+i*w/n,y+.04,z,.082,.084,h,bronze)
        box(x,y+.071,z+bar,w,.068,.072,bronze)
        box(x,F-.047,z-.078,w+.08,.31,.078,zinc)
        if m.detail:
            for s in (-1,1):
                box(x+s*(w/2-.04),y+.04,z,.08,.08,h,bronze)
            box(x,y+.038,z+h-.06,w,.08,.06,bronze)
            box(x,F-.04,z+h+.03,w+.15,.18,.055,"e5dac7")
            if z<10:
                for i in range(n):
                    box(x-w/2+(i+.5)*w/n,y+.099,z+bar-.04,.18,.07,.035,zinc)

    outer = [(-4.83,3.16,2),(5.02,2.88,2)]
    # Leave the actual doorway clear of the base course.
    slab(W,.98,0,1.67)
    slab(2.62,E,0,1.67)
    last = 1.67
    for z,h,bar in [(1.67,2.12,.67),(4.83,2.98,1.73),(9.74,2.81,.7)]:
        ground = z==1.67
        if z>last:
            slab(W,E,last,z)
        cursor = W
        middle = [(-.99,3.41,3),(1.8,1.64,0)] if ground else [(-.04,5.31,4)]
        for x,w,n in sorted(outer+middle):
            slab(cursor,x-w/2,z,z+h)
            opening(x,z if n else 0,w,h if n else z+h,n,bar)
            cursor = x+w/2
        slab(cursor,E,z,z+h)
        last = z+h
    slab(W,E,last,15.04)
    for x in (-5.49,-3.84,-1.83,-.31,4.94):
        box(x,F+.009,.14,1.35,.05,.42,"373734")
        if m.detail:
            for i in range(-5,6):
                box(x+i*.115,F+.05,.14,.04,.05,.42,zinc)
    for a,b in [(W,-6.41),(-3.25,-2.695),(2.615,3.58),(6.46,E)]:
        box((a+b)/2,F+.04,10.64,b-a,.12,.093,stone)
    box(.0855,F-.1,15.04,E-W,.31,.24,stone)
    for x in [W+.075,E-.075]:
        box(x,9.28,15.04,.15,7.26,.16,stone)
    box(.0855,5.74,15.04,E-W,.18,.13,zinc)

    # Secondary elevations, with a broad west studio light and narrow east pairs.
    def light(a,b,z,w,h,n):
        wall = m.wall(a,b)
        x,y,_ = wall.pt(0,z)
        wall.box(0,z,w,.09,h,bronze)
        wall.box(0,z+.08,w-.16,.055,h-.16,room_window("66838a",x,y,z),out=.055)
        if m.detail:
            wall.box(0,z+h*.61,w,.055,.07,bronze,out=.09)
            for i in range(1,n):
                wall.box(w*(i/n-.5),z,.075,.07,h,bronze,out=.085)
    light((W,9.4),(W,8.4),10.62,3.85,2.06,3)
    for y in (7.65,9.56):
        light((E,y),(E,y+1),10.02,1.02,2.43,1)
    for y in (-5.1,-3.4,1.44,3.04):
        light((E,y),(E,y+1),5.39,1,2.47,1)
    for x in (-4.69,4.64):
        light((x,5.65),(x+1,5.65),10.1,3.93,2.55,3)
        light((x,-6.75),(x+1,-6.75),6.54,3.86,2.36,3)
    light((-.16,-.86),(.84,-.86),10.32,1.92,2.18,2)
    for x in (-5,-1.26,2.44):
        light((x,-13.482),(x+1,-13.482),2.23,2.63,2.72,2)

    # Garden terraces, low parapets, mechanical well and service pipes.
    for x in [W+.1,E-.1]:
        box(x,-.55,9.4,.2,12.4,.44,lime)
    box(.0855,-6.65,9.4,E-W-.4,.2,.44,lime)
    box(-1.23,-13.36,6.3,12.2,.23,.57,stone)
    box(W+.11,-10,6.3,.22,6.5,.57,stone)
    m.beam((4.85,-13.35,6.58),(7.4,-9.53,6.58),.14,zinc)
    box(E-.12,-8.17,6.3,.24,2.84,.56,stone)
    for x,y in [(0,-2.4),(-1.16,-4.01),(.57,-4.01)]:
        box(x,y,9.4,1.4,1.26,.19,bronze)
        box(x,y,9.59,1.29,1.18,.91,"bcbeb4")
        m.column(x,y,10.5,.47,.07,"515859",12)
        if m.detail:
            m.column(x,y,10.57,.13,.05,zinc,8)
            for j in range(4):
                box(x,y-.6,9.75+j*.15,1.11,.04,.05,zinc)
    for x in (-.74,.18):
        m.column(x,6.67,15.04,.11,.21,zinc,8)
    for x,y,w,d,z in [(4.8,.35,4.1,9,9.4),(-4.7,-.3,2.9,6.2,9.4),
                      (-4.4,-9.97,3.9,4.3,6.3),(2.8,-9.38,3.7,3.5,6.3)]:
        box(x,y,z,w,d,.28,"786554")
        box(x,y,z+.28,w-.17,d-.17,.14,leaf("586543"))
        for j in range(4):
            u,v=x+(-1)**j*.74,y+(j-1.5)*d*.185
            m.column(u,v,z+.42,.71,.46+j*.12,leaf(["708044","526946"][j%2]),7,.48)
            if m.detail:
                m.column(u+.2,v,z+.82+j*.12,.43,.3,leaf("819054"),6,.2)
    if m.detail:
        for j in range(1,7):
            box(.08,5.87+j,15.04,14.48,.036,.035,"cdcabe")
        for x in (-3.1,2.1):
            box(x,1.53,9.4,.57,7.39,.08,pavers("b7a897"))
