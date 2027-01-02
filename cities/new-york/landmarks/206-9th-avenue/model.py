"""206 Ninth Avenue. Local +Y runs from the shop to the rear court."""
from math import pi, sin, cos
from art import brick, glass, metal, room_window

PLACE = dict(name="206 Ninth Avenue", at=[-74.00126386, 40.74604529],
             angle=-118.7665123, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -9, 9.4, 20.44, 62, 131], detail=55)

F = -12.747
plan = [(-3.792,F), (3.787,F), (3.786,8.601), (2.473,8.601),
        (2.473,10.319), (3.013,10.319), (3.012,13.881), (-2.796,13.881),
        (-2.796,10.235), (-2.349,10.235), (-2.349,9.096), (-3.794,9.096)]
tan, clay, umber = "c4a385", "ab8268", "705449"
iron, edge = metal("393333"), metal("65554c")
dark = "2e292b"


def sash(w, s, z, width, h, detail, out=.05):
    pane = room_window("526270", *w.pt(s, z))
    w.panel(s, z, width, h, dark, out)
    w.panel(s, z+.09, width-.16, h-.18, pane, out+.035)
    if detail:
        w.panel(s, z+h*.51, width-.08, .072, iron, out+.075)
        w.box(s, z-.055, width+.08, .135, .08, edge, out+.02)


def build(m):
    m.prism(plan, 0, 18.32, brick("977365"), "c6c3b9")
    wall = m.wall(plan[0],plan[1])
    def band(z, h, depth, paint):
        m.box(0,F-depth/2,z,7.57,depth,h,paint)

    # Main cornice, intermediate courses and dark modillions.
    for z in (4.42,7.88,14.55):
        band(z,.14,.28,edge)
        if m.detail:
            band(z+.14,.065,.32,"a18c76")
            band(z-.07,.07,.16,umber)
    band(17.81,.13,.23,edge)
    band(18.10,.18,.49,iron)
    band(18.28,.13,.55,"938371")
    for i in range(13):
        m.box((i-6)*.59,F-.22,17.77,.19,.43,.36,edge)
    for i,x in enumerate((-2.71,-.92,.92,2.71)):
        sash(wall,x+3.792,15.01,.99,2.13,m.detail)
        m.quad((x-.52,F-.05,17.16),(x+.52,F-.05,17.16),
               (x+.68,F-.05,17.46),(x-.68,F-.05,17.46),tan)
        if i in (1,3) and m.detail:
            m.box(x,F-.16,15.02,.63,.32,.36,"b2aca2")
            wall.panel(x+3.792,15.1,.5,.18,iron,.35)

    for x in (-1.84,1.84):
        # Folded metal spandrels below three glazing planes.
        bay = [(x-1.19,F),(x-.53,F-.42),(x+.53,F-.42),(x+1.19,F)]
        m.prism(bay,5.01,7.76,edge)
        for a,b in zip(bay,bay[1:]):
            face = m.wall(a,b)
            sash(face,face.length/2,5.16,face.length-.09,2.39,m.detail)
        for z in (4.93,7.73):
            m.prism([(a,b-.045) for a,b in bay],z,z+.12,iron,bottom=True)
        for dx in (-1.27,1.27):
            m.box(x+dx,F-.065,4.64,.16,.13,9.15,clay)
            if m.detail:
                for j in range(19):
                    wall.panel(x+dx+3.792,4.9+j*.48,.15,.033,umber,.16)
        wall.panel(x+3.792,8.38,2.4,5.32,tan)
        for dx in (-.61,.61):
            s = x+dx+3.792
            for z in (8.51,11.58):
                sash(wall,s,z,1.1,2.01,m.detail,.09)
            wall.panel(s,10.57,1.16,.93,clay,.075)
            for size,col,d in ((.54,umber,.11),(.43,tan,.15),(.33,"d5aa85",.19)):
                m.quad(wall.pt(s-size,11.03,d),wall.pt(s,11.03-size*.77,d),
                       wall.pt(s+size,11.03,d),wall.pt(s,11.03+size*.77,d),col)
        for z in (8.31,10.48,11.49,13.62):
            m.box(x,F-.1,z,2.48,.2,.09,tan)

    # Repeated rolled surrounds of the residential arch.
    for j,col in enumerate((umber,tan,"896853","cea98a",dark)):
        r = .99-.085*j
        wall.arch(1.12,.04,2*r,2.72+r,col,.05+.035*j,16)
    wall.panel(1.12,.08,1.22,2.38,iron,.23)
    wall.panel(1.12,1.15,.99,1.16,glass("536069"),.27)
    wall.box(1.12,2.89,.27,.18,.19,iron,.27)
    if m.detail:
        wall.box(1.57,.91,.05,.1,.43,"cfb78f",.3)
        for j in range(1,16):
            a = pi*j/16
            m.beam(wall.pt(1.12+.68*cos(a),2.76+.68*sin(a),.2),
                   wall.pt(1.12+.98*cos(a),2.76+.98*sin(a),.2),.014,umber,4)
    wall.box(4.87,.02,5.38,.26,4.37,iron,.13)
    for s,w in ((2.65,.64),(3.35,.64),(4.47,1.45),(5.88,1.16),(7.04,1)):
        wall.panel(s,.54,w-.07,2.42,glass("3f5056"),.30)
        wall.panel(s,3.04,w-.07,.36,glass("566064"),.30)
        if m.detail:
            wall.panel(s,1.08,w-.07,.06,edge,.34)
    wall.box(4.44,.05,1.52,.36,2.84,dark,.31)
    if m.detail:
        for i in range(9):
            wall.panel(3.8+.16*i,.08,.053,2.74,iron,.52)
    # Ochre canopy and blank fascia.
    m.quad((-1.61,F-1,3.81),(3.73,F-1,3.81),(3.73,F-.22,4.36),
           (-1.61,F-.22,4.36),"d3af59")
    wall.box(4.85,3.38,5.34,.105,.44,iron,.98)
    if m.detail:
        for i in range(32):
            x=-1.54+i*.167
            m.beam((x,F-.99,3.84),(x,F-.22,4.39),.016,"a68043",4)

    # Blank party walls and modest service windows facing the rear yard.
    rear = m.wall(plan[6],plan[7])
    for z in (1,5.14,8.56,11.87,15.15):
        for s in (1,2.91,4.81):
            sash(rear,s,z,.98,1.78,m.detail)
            rear.box(s,z+1.78,1.14,.12,.14,clay)
    for i in (5,7):
        side = m.wall(plan[i],plan[i+1])
        for z in (5.14,8.56,11.87,15.15):
            sash(side,1.8,z,.81,1.78,m.detail)

    # Light membrane, inset coping, low curbs and exhaust stacks.
    for a,b in zip(plan,plan[1:]+plan[:1]):
        w=m.wall(a,b)
        w.box(w.length/2,18.32,w.length,.17,.29,"a69281",-.09,top="ded4c4")
    if m.detail:
        for j in range(1,8):
            m.box(0,F+j*1.36,18.325,7.18,.04,.028,"aba9a1")
    for x,y,w,d,h in ((-1.55,-3.9,1.34,2.6,.64),(.2,6.98,1.24,1.01,.32)):
        m.box(x,y,18.32,w,d,h,"b1aa9f",top="e0dbcd")
        m.box(x,y,18.32+h,w-.22,d-.22,.09,metal("848586"))
        if m.detail:
            for j in range(4):
                m.box(x,y+(j-1.5)*(d-.25)/4,18.41+h,w-.19,.047,.05,"c9c6ba")
    for x,y in ((-3.34,-1.86),(3.36,-4.1),(3.36,2.31),(2.54,12.1)):
        m.box(x,y,18.32,.52,.95,.96,brick("927464"))
        m.box(x,y,19.28,.63,1.04,.12,"cebca6")
        for dy in (-.22,.22):
            m.column(x,y+dy,19.4,.15,.28,edge,8)
