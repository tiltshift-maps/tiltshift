from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="20 West 26th Street", group="building",
             at=[-73.99000048, 40.74400582], angle=-28.65,
             replace=[[0, 0, 1, 1]], view=[.21, 9.4, 9.55, 20.71, 53, -139], frame=390)

W, E, F, R = -3.81, 4.235, 9.79, -7.88
stone, shadow, edge = "895541", "543a32", "ac765a"
iron = metal("302d2e")


def build(m):
    # Fit the cathedral's low wall and projecting pitched eave.
    def plan(back, mid, split):
        return [(W,R),(back,R),(back,split),(mid,split),(mid,6.19),
                (E,6.19),(E,F),(W,F)]

    body = brick("aa7863")
    m.prism(plan(4.30,4.25,.08), -.55, 4.32, body)
    m.prism(plan(4.15,4.25,.71), 4.32, 4.61, body, bottom=True)
    m.prism([(W,R),(E,R),(E,F),(W,F)], 4.61, 18.8, body,
            cap="b29f90", bottom=True)
    m.prism([(W,-12.15),(-.63,-12.15),(-.63,R),(W,R)], -.55, 8.5,
            body, cap="85776d")
    # Pale roof flashing, parapets, service run, hatch and vents.
    m.box(3.42, .88, 18.79, 1.24, 17.46, .055, "ded6c2")
    for x in (W+.1,E-.1):
        m.box(x,.955,18.8,.2,17.67,.57,body,top="e0c9ac")
    m.box(.21,R+.1,18.8,7.645,.2,.42,body)
    m.box(.21,F-.14,18.8,7.645,.28,.9,stone,top="cba081")
    m.box(-1.94,.6,18.79,.19,13.7,.16,metal("766961"))
    m.box(-2.08,6.42,18.8,1.36,2,.55,"8a7868")
    m.box(-2.08,6.42,19.35,1.5,2.12,.13,metal("615b57"))
    for x,y in [(3.44,5.5),(3.37,1.5),(3.25,.46),(3.42,-4.72),(-1.25,4.1)]:
        m.box(x,y,18.8,.55,.65,.28,"76685b")
        m.column(x,y,19.08,.16,.46,metal("615756"),8 if m.detail else 5)
        if m.detail:
            m.column(x,y,19.54,.22,.07,"afaaa1",8)
    if m.detail:
        for y in (-5,-2,1,4):
            m.box(-1.94,y,18.8,.38,.18,.22,"b5a699")
        for y in (5.65,6.42,7.19):
            m.box(-2.08,y,19.48,1.25,.08,.04,"c2b6a9")

    # Court windows above and beside the shallow two-level extension.
    for wall,levels in [(m.wall((W,R),(E,R)),5),
                        (m.wall((W,-12.15),(-.63,-12.15)),2)]:
        for j in range(levels):
            for s in ([1.55] if levels==2 else [1.32,3.84,6.52]):
                if levels==5 and j<2 and s<3.2:
                    continue
                z = [.86,4.28,8.98,12.85,16.25][j]
                wall.panel(s,z,1.08,1.92,shadow)
                wall.panel(s,z+.1,.88,1.72,room_window("485459",*wall.pt(s,z)),.065)
                if m.detail:
                    wall.box(s,z-.12,1.33,.22,.13,"be9d82",.06)
                    wall.box(s,z+.92,.98,.12,.08,iron,.045)

    front = m.wall((E,F),(W,F))
    def trim(s,z,w,h,d,col):
        assert min(w,h,d)>0
        front.box(s,z,w,d+.035,h,col,(d-.035)/2)

    mid = (E-W)/2
    front.panel(mid,0,E-W,3.46,ashlar("e9d4b0"),.025)
    front.panel(mid,3.46,E-W,15.45,ashlar("d9a58c"),.025)
    trim(mid,3.32,8.04,.18,.26,shadow)
    trim(mid,3.5,8.04,.45,.105,stone)
    trim(mid,3.95,8.04,.11,.24,edge)

    # Segmental heads with concentric raised archivolts.
    def arch(s,z,w,h,rise,col,out,band=0):
        count = 10 if m.detail else 4
        def point(i,extra):
            t = 2*i/count-1
            return front.pt(s+t*(w/2+extra),z+h+rise*(1-t*t)+extra,out)
        if not band:
            front.panel(s,z,w,h,col,out)
        for i in range(count):
            a,b = point(i,0),point(i+1,0)
            if band:
                m.quad(a,b,point(i+1,band),point(i,band),col)
                if m.detail:
                    u,v = point(i,band),point(i+1,band)
                    m.quad(u,v,(v[0],F,v[2]),(u[0],F,u[2]),col)
            else:
                m.tri(front.pt(s,z+h,out),b,a,col)

    for bay,s in enumerate((1.43,mid,6.615)):
        door = bay==2
        base = .06 if door else .59
        arch(s,base,1.63,2.41-base,.32,"806957",.06)
        arch(s,base,1.4,2.31-base,.3,iron,.085)
        arch(s,base+.1,1.16,2.1-base,.28,glass("394344"),.105)
        trim(s,2.1,1.38,.1,.14,iron)
        if door:
            for k in (-1,1):
                trim(s+k*.98,0,.29,3.12,.21,"dbc39e")
                trim(s+k*.98,2.91,.42,.24,.29,"f0dab3")
            trim(s,3.15,2.48,.17,.38,"f6e3bd")
            trim(s,.15,1.37,.46,.15,iron)
            if m.detail:
                trim(s-.45,1,.055,.38,.19,"cca060")
        else:
            arch(s,base,1.64,2.41-base,.32,"c4a581",.12,.12)
            trim(s,2.65,.24,.34,.17,"f5dfbb")
            if m.detail:
                trim(s,1.3,1.35,.09,.14,iron)

        for level,(z,h,w) in enumerate([(4.12,3.04,1.46),(9.06,2.21,1.4),
                                         (13.02,1.85,1.34),(16.38,1.36,1.32)]):
            special = door and level==0
            paint = room_window(("46535a","384750","596368")[bay],*front.pt(s,z+.6))
            arch(s,z,w+.29,h+.12,.2,shadow,.065)
            arch(s,z+.08,w,h-.06,.19,iron,.095)
            arch(s,z+.16,w-.2,h-.24,.17,paint,.12)
            trim(s,z+h*.54,w-.06,.095,.15,iron)
            for side in (-1,1):
                x=s+side*(w/2+.115)
                trim(x,z,.19,h+.13,.19,stone)
                if m.detail:
                    trim(x+side*.075,z,.05,h+.11,.24,edge)
                    trim(x,z-.32,.23,.22,.19,stone)
            trim(s,z-.16,w+.58,.16,.32,stone)
            arch(s,z,w+.42,h+.13,.22,stone,.205,.19)
            if m.detail:
                arch(s,z,w+.76,h+.29,.22,edge,.23,.065)
                arch(s,z,w+.52,h+.16,.22,shadow,.225,.045)
                trim(s,z-.055,w+.66,.065,.36,edge)
                if (level,bay) in [(0,2),(2,1),(3,1)]:
                    trim(s,z+.13,.69,.4,.41,"988f83")
                    front.panel(s,z+.18,.57,.28,iron,.43)
            if special:
                for side in (-1,1):
                    x=s+side*1.04
                    trim(x,3.67,.27,3.8,.29,shadow)
                    trim(x,3.6,.39,.51,.34,stone)
                    trim(x,6.87,.37,.56,.38,stone)
                    if m.detail:
                        for dz in (4.13,6.86,7.17,7.38):
                            trim(x,dz,.42,.085,.44,edge)
                        trim(x,4.25,.115,2.54,.35,stone)
                trim(s,7.57,2.49,.21,.44,shadow)
                arch(s,7.78,2.52,.045,.35,stone,.32)
                arch(s,7.78,2.52,.045,.35,edge,.45,.11)
                if m.detail:
                    for k in range(-4,5):
                        trim(s+k*.24,7.5,.1,.115,.47,stone)

    # Double console pairs separate the three fields of dentils.
    for z,h,d,col in [(18.62,.15,.21,edge),(18.77,.53,.17,shadow),
                      (19.30,.21,.51,stone),(19.51,.19,.68,shadow)]:
        trim(mid,z,8.04,h,d,col)
    for x in (.32,2.52,2.94,5.1,5.52,7.72):
        trim(x,18.28,.28,1.02,.38,stone)
        trim(x,18.96,.34,.34,.55,edge)
        if m.detail:
            trim(x,18.48,.19,.42,.43,shadow)
            trim(x,18.32,.22,.14,.47,edge)
    if m.detail:
        for center in (1.43,mid,6.615):
            for k in range(-3,4):
                trim(center+.235*k,19.01,.14,.29,.37,"b58666")
        for x in (1.43,mid):
            for k in (-1,0,1):
                front.panel(x+k*.58,3.59,.45,.23,"c49876",.135)
    # Wrought iron areaway fence and short entry return.
    for wall,n in [(m.wall(front.xy(0,1.07),front.xy(5.46,1.07)),30),
                   (m.wall(front.xy(5.46,1.07),front.xy(5.46)),6)]:
        wall.box(wall.length/2,-.35,wall.length,.18,.55,"69584c")
        wall.box(wall.length/2,1.14,wall.length,.08,.08,iron)
        for i in range(n+1):
            if m.detail or i%6==0:
                wall.box(i*wall.length/n,.2,.044,.045,.94,iron)
