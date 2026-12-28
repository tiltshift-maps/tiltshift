"""464 Broome, looking into the block from the shop entrance."""
from math import pi, sin, cos
from art import ashlar, brick, glass, metal, room_window

F, R = -14.4626, 11.5311
PLACE = dict(name="464 Broome Street", at=[-74.00099702, 40.72262112],
             angle=-32.73619, group="building", view=[0, -13.8, 13, 20.62, 48, -14],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-3.8055, F), (-3.15, F), (-3.15, 10.82), (-3.811, 10.82)]])

stone = ashlar("c8b49d")
cream, rim, joint = "e6d6be", "f4e6d2", "998573"
iron, snow, sash = metal("edeae0"), "fff9ed", metal("514942")
brickwork, flashing = brick("946e5c"), metal("786f67")


def build(m):
    box = m.box
    # Survey lines are very slightly oblique to the facade normal.
    def span(y):
        x = -3.8056 - .000218*(y-F)
        return x, x+7.6164

    def shell(a, b, z, h, color, cap):
        l, r = span(a)
        u, v = span(b)
        m.prism([(l,a),(r,a),(v,b),(u,b)], z, h, color, cap=cap)

    shell(F, R, 0, 23.1, brickwork, "ddd6c4")
    shell(R, 14.4628, 0, 5.4, brickwork, "aaa498")

    def face(x, z, w, h, depth, tint, start=0):
        if depth <= .17 or (not m.detail and depth < .32 and w < 3):
            a,b,y = x-w/2,x+w/2,F-start-depth
            m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),tint)
        else:
            box(x, F-start-depth/2, z, w, depth, h, tint)

    face(0, 5.62, 7.61, 17.74, .065, stone)
    # Storefront, three separately framed transoms above display and two door pairs.
    face(0, 0, 7.61, 5.62, .05, iron)
    face(.98, 0, 5.16, .19, .67, cream)
    face(.98, .19, 5.16, .19, .46, snow)
    for i,x in enumerate((-2.4,0,2.4)):
        paint = room_window("494747" if i == 0 else "695d51", x, F, .5)
        face(x, .52, 2.05, 2.72, .05, paint, .055)
        face(x, 3.48, 2.05, 1.77, .05, paint, .055)
        if i:
            face(x, .4, 2.08, .56, .14, iron)
            face(x, .96, .14, 2.3, .14, snow)
            if m.detail:
                for s in (-1,1):
                    face(x+s*.94,.96,.16,2.29,.14,iron)
                    face(x+s*.14,1.42,.045,.46,.07,metal("c49b60"),.14)
                    face(x+s*.5,.52,.71,.32,.035,"d4cebf",.14)
        if m.detail:
            face(x,4.35,2.06,.09,.15,iron)
            for k in range(-2,3):
                face(x+k*.34,3.48,.04,1.77,.13,iron)
    for x in (-3.55,-1.2,1.2,3.55):
        face(x,.24,.5,.4,.44,iron)
        face(x,5.15,.51,.23,.46,snow)
        if m.detail:
            m.lathe(x,F-.19,[(.24,.64),(.24,.73),(.185,.81),(.157,4.8),
                              (.19,4.85),(.17,4.93),(.25,5.15)],iron,8)
            for k in range(-1,2):
                t=k*.86
                m.column(x+.17*sin(t),F-.19-.17*cos(t),4.88,.04,.23,snow,5,upper=.087)
                m.column(x+.17*sin(t),F-.19-.17*cos(t),.81,.017,3.97,snow,4)
        else:
            m.column(x,F-.19,.64,.19,4.51,iron,8)
    face(0,5.36,7.61,.57,.29,iron)
    face(0,5.93,7.61,.15,.54,snow)
    if m.detail:
        for k in range(-9,10):
            face(.38*k,5.74,.12,.19,.42,iron)

    # Square / round / square / round. The deeper arch rolls return to the wall.
    def arch(x, z, pane):
        steps = 9 if m.detail else 5
        def point(j, radius, d):
            t = pi*j/steps
            return x+radius*cos(t), F-d, z+radius*sin(t)
        for j in range(steps):
            m.tri((x,F-.119,z),point(j,.765,.119),point(j+1,.765,.119),pane)
            for a,b,d,c in [(.765,.835,.16,sash),(.835,1.075,.245,cream)] + (
                    [(.85,.92,.3,rim),(1.045,1.11,.285,joint)] if m.detail else []):
                m.quad(point(j,a,d),point(j,b,d),point(j+1,b,d),point(j+1,a,d),c)
                for r,k,l in ([(a,j+1,j)] if a == .765 else [(b,j,j+1)] if b == 1.075 else []):
                    m.quad(point(k,r,.08),point(l,r,.08),point(l,r,d),point(k,r,d),c)
        face(x,z+.87,.29,.4,.365,cream)
        if m.detail:
            face(x,z+1.21,.37,.09,.41,rim)
            for s in (-1,1):
                face(x+s*.08,z+.95,.04,.25,.39,joint)

    for row,(z,h) in enumerate(((6.86,2.97),(11.37,2.02),(15.52,2.6),(19.4,1.73))):
        curved = row%2
        face(0,z-.19,7.61,.16,.28,cream)
        for i,x in enumerate((-2.4,0,2.4)):
            pane = room_window(("495762","59646a","46525a")[(i+row)%3],x,F,z)
            face(x,z,1.53,h,.053,pane,.066)
            face(x,z-.09,1.86,.105,.335,joint)
            face(x,z+h*(.41 if curved else .54),1.57,.085,.17,sash)
            for s in (-1,1):
                face(x+s*.8,z,.075,h,.165,sash)
                if m.detail:
                    face(x+s*.9,z,.12,h,.225,cream)
                    face(x+s*.97,z,.05,h,.265,rim)
            if curved:
                arch(x,z+h,pane)
            else:
                face(x,z+h,1.84,.12,.21,joint)
                face(x,z+h+.12,1.97,.21,.28,cream)
            if m.detail:
                face(x,z-.62,1.58,.35,.11,joint)
                face(x,z-.59,1.49,.28,.15,stone)
                if i == 2 and row == 0:
                    face(x+.28,z,.73,.41,.48,"b7b4a8")
                    face(x+.28,z+.07,.6,.28,.04,flashing,.48)
        for x in (-3.52,-1.2,1.2,3.52):
            face(x,z-.16,.43,h+.14,.21,cream)
            face(x,z+h-.16,.55,.16,.315,rim)
            if m.detail:
                for j in range(1,5):
                    face(x,z+j*h/5,.43,.038,.23,joint)
                face(x,z-.22,.53,.18,.28,rim)
    for z,d,h,c in [(14.78,.38,.19,joint),(14.97,.48,.13,rim),
                    (22.55,.33,.19,cream),(22.74,.53,.12,joint),
                    (22.86,.68,.29,cream),(23.15,.79,.13,rim),(23.28,.5,.3,stone),
                    (23.58,.57,.13,cream)]:
        face(0,z,7.61,h,d,c)
    if m.detail:
        for k in range(-8,9):
            face(.43*k,22.61,.135,.18,.48,rim)
        for x in (-3.53,3.53):
            face(x,22.48,.45,1.3,.62,cream)
            face(x,23.78,.52,.07,.71,rim)

    # Courtyard loft windows and shallow glazed retail roof.
    for z,h in ((6.86,2.97),(11.37,2.76),(15.52,2.6),(19.4,2.46)):
        for x in (-2.4,0,2.4):
            box(x,R,z,1.37,.16,h,room_window("48565c",x,R,z))
            box(x,R,z-.14,1.64,.41,.14,cream)
            box(x,R,z+h,1.62,.25,.19,stone)
            if m.detail:
                box(x,R,z+h*.5,1.4,.22,.085,sash)
                box(x,R,z,.06,.21,h,sash)
    for x in (-3.68,3.68):
        box(x,-1.47,23.1,.24,25.98,.56,brickwork,top=cream)
    box(0,11.4,23.1,7.1,.24,.42,brickwork,top=cream)
    box(2.54,4.33,23.1,2.29,4.23,2.29,brickwork)
    box(2.54,4.33,25.39,2.4,4.36,.11,flashing,top="d9d6c9")
    box(1.36,3.32,23.1,.12,1.12,2.05,flashing)
    for x,y,z,w,d in [(-.68,-11.65,23.1,3.82,2.24),(-2.22,8.16,23.1,1.46,2.33),
                      (0,13,5.4,5.42,1.56)]:
        box(x,y,z,w,d,.29,flashing)
        box(x,y,z+.29,w-.18,d-.18,.07,glass("82989a"))
        for s in (-1,1):
            m.beam((x-w*.46,y+s*d*.43,z+.37),(x+w*.46,y-s*d*.43,z+.37),.052,cream,4)
    for x,y in [(-2.85,-5.1),(-2.85,-3.5),(.45,-1.8),(-.85,9.5)]:
        box(x,y,23.1,1.08,1.29,.69,"bcb8a8")
        m.column(x,y,23.79,.42,.09,flashing,8)
    if m.detail:
        for x,y in [(3,-9),(3,-7.8),(-3,2),(-3,3.2),(.4,10)]:
            m.column(x,y,23.1,.16,1.04,flashing,8)
            m.column(x,y,24.14,.25,.12,cream,8)
