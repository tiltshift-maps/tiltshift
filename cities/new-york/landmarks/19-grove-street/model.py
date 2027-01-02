from art import brick, glass, metal, room_window

PLACE = dict(name="19–21 Grove Street", group="building",
             at=[-74.00530435, 40.73265435], angle=23.796,
             replace=[[0, 0, 2, 2]], frame=320, view=[-.25, -7.6, 9.1, 20.4, 34, 5])

PLAN = [(-7.22,-8.8), (6.75,-8.8), (6.75,9.62), (.77,9.62),
        (.77,8.15), (-7.22,8.15), (-7.22,2.72), (-6.58,2.72),
        (-6.58,-2.37), (-7.22,-2.37)]
IRON = metal("323134")
STONE = "aa9181"
BROWN = "805745"
C = -.235


def build(m):
    box = m.box
    m.prism(PLAN, 0, 5, "988479", cap=False)
    m.prism(PLAN, 5, 19.2, brick("a55742"), cap="514f51")

    def front(x, z, w, h, depth, paint):
        assert min(w,h,depth) > 0
        box(x, -8.79-depth/2, z, w, depth+.02, h, paint)

    def pane(x, y, z, w, h, sign=-1):
        assert w > .16 and h > .2
        box(x,y+sign*.05,z,w+.13,.12,h+.1,"41393a")
        tint = room_window("597380",x,y,z)
        v = y+sign*.125
        a,b = x+sign*w/2,x-sign*w/2
        m.quad((a,v,z+.05),(b,v,z+.05),(b,v,z+h+.05),(a,v,z+h+.05),tint)
        if m.detail:
            box(x,v,z+h*.52,w+.04,.055,.062,"372f30")
            box(x,y+sign*.088,z-.08,w+.26,.23,.12,BROWN)

    # Rusticated entrance story and paired apartment lights
    for z,w,d,col in [(0,.24,.16,"746059"),(1.23,.16,.22,STONE),
                      (4.68,.32,.22,STONE),(4.96,.13,.33,BROWN)]:
        front(C,z,13.94,w,d,col)
    for side in (-1,1):
        for dx in (2.42,5.53):
            x = C+side*dx
            for t in (-.515,.515):
                pane(x+t,-8.8,1.58,.81,2.21)
                if m.detail:
                    front(x+t,.33,.79,.72,.064,glass("354047"))
            front(x,3.95,2.34,.43,.19,STONE)
            if m.detail:
                for j in range(-2,3):
                    front(x+j*.434,3.90,.36,.56 if j==0 else .49,.24,"b49d88")
                for j in (-1,1):
                    front(x+j*1.08,1.45,.14,2.46,.145,"b59c8b")
        if m.detail:
            for dx in (3.97,6.76):
                for i in range(6):
                    front(C+side*dx,1.42+i*.53,.4,.49,.09,STONE)
        front(C+side*1.02,.1,.33,4.29,.31,"8b7468")
        front(C+side*1.02,4.05,.46,.32,.39,STONE)
        front(C+side*.413,.24,.79,3.74,.12,IRON)
        front(C+side*.413,1,.62,2.06,.15,glass("455760"))
        if m.detail:
            front(C+side*.12,1.28,.045,.56,.22,metal("c59858"))
    front(C,3.28,1.51,.58,.17,glass("52606a"))
    front(C,4.38,2.65,.28,.62,"67554d")
    for i in range(2):
        front(C,i*.12,2.02,.12,.77-i*.32,"af9f91")

    # The double heads at each escape interrupt the single hood rhythm.
    for floor in range(4):
        z = 5.25+3.35*floor
        front(C,z-.19,13.9,.11,.13,BROWN)
        for side in (-1,1):
            for dx in (.74,2.16,3.28,4.76,6.16):
                x = C+side*dx
                pane(x,-8.8,z,.83,2.09)
                if dx == 3.28:
                    continue
                w = 2.31 if dx==2.16 else 1.19
                mid = C+side*2.72 if dx==2.16 else x
                front(mid,z+2.22,w,.34,.18,BROWN)
                if m.detail:
                    front(mid,z+2.53,w+.09,.085,.235,"633e33")
                    if floor==0:
                        for off in (0,-.42,.42):
                            front(mid+off,z+2.16,.21,.35,.23,"be8668")
            escape(m,C+side*2.72,z-.17,floor)

    # Deep pressed-metal crown with paired brackets
    for z,h,d,col in [(17.99,.15,.24,IRON),(18.14,.81,.19,"383134"),
                       (18.95,.24,.59,IRON),(19.19,.12,.68,"534849")]:
        front(C,z,13.94,h,d,col)
    for j in range(11):
        x = C+(j-5)*1.33
        front(x,18.31,.21,.63,.44,IRON)
        if m.detail:
            front(x,18.76,.32,.18,.56,"504548")
            front(x,18.23,.25,.12,.48,"4b4142")
    # Exposed portion above the low corner house and court
    box(-7.207,-5.58,10.01,.03,6.39,4.84,brick("82716a"))
    box(-7.208,-5.58,14.85,.032,6.39,4.35,"c1ad92")
    for i in range(5):
        z = 1.65 if not i else 5.25+(i-1)*3.35
        for x in (-6.28,-4.88,-2.83,-1.53,-.09,1.83,3.1,4.95,6.08):
            pane(x,8.15 if x<.77 else 9.62,z,.81,1.94,1)
        for y in (-1.25,1.53):
            box(-6.6,y,z,.09,.94,1.93,room_window("465860",-6.58,y,z))
    for x,y,w,d in [(-3.23,8.06,7.96,.17),(3.76,9.53,5.96,.17),
                    (.86,8.8,.17,1.29),(6.65,.32,.16,18.2),
                    (-7.12,5.43,.16,5.25),(-7.12,-5.58,.16,6.38),
                    (-6.48,.17,.16,5.1)]:
        box(x,y,19.2,w,d,.29,"846358")
    box(2.12,.93,19.2,2.72,3.55,3.46,brick("82584e"))
    box(2.12,.93,22.66,2.9,3.71,.14,"696467")
    box(2.35,-.86,19.2,.97,.11,2.23,IRON)
    for x,y in [(-3.8,-3.6),(-2.83,2.89),(4.86,-4.1),(5.47,6.67)]:
        box(x,y,19.2,.72,.72,.24,"878082")
        m.column(x,y,19.44,.26,.47,metal("aba69f"),8)
        if m.detail:
            m.column(x,y,19.91,.33,.1,metal("ccc3ac"),8)


def escape(m,x,z,floor):
    def rod(a,b,r=.023):
        m.wire(a,b,r,"302d2d")

    for y in (-8.91,-10.02):
        m.box(x,y,z,2.96,.25,.115,IRON)
    for end in (-1.42,1.42):
        a = x+end
        m.box(a,-9.46,z,.1,1.32,.11,IRON)
        rod((a,-8.8,z+1.1),(a,-10.04,z+1.1))
        rod((a,-8.79,z-.81),(a,-10.04,z),.041)
        rod((a,-8.85,z),(a,-8.85,z+1.1))
    rod((x-1.42,-10.04,z+1.1),(x+1.42,-10.04,z+1.1),.032)
    n = 18 if m.detail else 4
    for j in range(n+1):
        a = x-1.42+2.84*j/n
        rod((a,-10.04,z),(a,-10.04,z+1.1),.017)
        if m.detail and (floor==0 or a<x-.47):
            rod((a,-8.82,z+.06),(a,-10.05,z+.06),.034)
    if floor:
        for y in (-9.13,-9.81):
            rod((x-1.03,y,z-3.29),(x+1.08,y,z+.07),.056)
        for j in range(12):
            t = (j+.5)/12
            a = x-1.03+2.11*t
            h = z-3.29+3.36*t
            if m.detail:
                m.box(a,-9.47,h-.03,.215,.72,.06,IRON)
            else:
                rod((a,-9.13,h),(a,-9.81,h),.049)
    else:
        for dx in (.77,1.32):
            rod((x+dx,-10.04,z-1.77),(x+dx,-10.04,z+1.1),.036)
        for j in range(9):
            rod((x+.77,-10.04,z-1.7+j*.31),(x+1.32,-10.04,z-1.7+j*.31))
