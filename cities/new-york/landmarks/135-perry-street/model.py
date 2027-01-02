"""135 Perry. Local x follows the sill line, y runs back from Perry."""
from art import brick, ashlar, metal, glass, room_window
from math import sin, cos, pi

PLAN = [(-3.646,-12.735),(3.554,-12.735),(3.583,-7.054),
        (3.105,-6.415),(3.119,-3.675),(3.603,-3.165),(3.624,.931),
        (2.262,.938),(2.284,5.370),(3.652,6.592),(3.685,12.978),
        (-3.515,13.014),(-3.550,6.287),(-2.562,6.282),(-2.587,1.365),
        (-3.574,1.370),(-3.592,-1.996),(-3.073,-2.774),(-3.099,-6.209),
        (-3.618,-7.150)]


PLACE = dict(name="135 Perry Street", at=[-74.00774365,40.73509059],
             angle=11.10589, group="building", replace=[[0,0,2,2]],
             frame=320, view=[0,-11,9,20.83,45,-10])

IRON = metal("383334")
COPPER = metal("59413a")
SAND = "d5ab86"
SHADE = "926451"
TRIM = "edc9a0"


def build(m):
    # Exposed party wall is lime coloured. The front has a darker stone base.
    walls = list(m.walls(PLAN))
    f = walls[0]
    for i,w in enumerate(walls):
        w.panel(w.length/2,0,w.length,18.48,
                brick("ac7056") if i == 10 else ashlar("ded3b9") if i else
                ashlar("c99774"),0)
    m.cap(PLAN,18.48,"d7d3c5")
    f.box(3.6,0,7.18,.09,4.32,ashlar("aa735c"),.03)
    for z,h,d,c in [(0,.46,.16,SHADE),(1.03,.13,.22,SAND),
                    (4.17,.19,.26,SHADE),(4.36,.13,.35,SAND),
                    (4.49,.08,.42,COPPER),(7.66,.085,.14,SHADE),
                    (10.92,.085,.14,SHADE),(14.18,.085,.14,SHADE)]:
        f.box(3.6,z,7.19,d,h,c,d/2-.02)

    # Outer segmental heads with expressed keystone.
    for s in (1.24,5.96):
        f.box(s,1.16,1.62,.15,2.24,SHADE,.105)
        f.panel(s,1.22,1.36,2.05,room_window("435054",*f.pt(s,1.22)),.20)
        f.box(s,2.56,1.44,.08,.09,IRON,.21)
        for k in range(9):
            def arc(j,r):
                t = (j-4.5)*.245
                return f.pt(s+r*sin(t),3.02+r*.58*cos(t),.22)
            m.quad(arc(k,.78),arc(k+1,.78),arc(k+1,1.04),arc(k,1.04),SAND)
        f.box(s,3.45,.21,.23,.33,TRIM,.14)
        if m.detail:
            for j in range(-5,6):
                f.box(s+j*.115,1.22,.026,.04,1.36,IRON,.24)
            for a in (-1,1):
                f.box(s+a*.78,1.16,.15,.18,2.12,SAND,.115)

    f.box(3.6,.52,1.98,.22,3.35,"513a31",.105)
    for s in (3.21,3.99):
        f.box(s,.64,.75,.12,2.54,"274542",.235)
        f.panel(s,1.4,.55,1.56,glass("344849"),.315)
        if m.detail:
            f.box(s,.79,.52,.05,.42,"43635a",.30)
            f.box(s,1.42,.06,.08,.29,"cfaa64",.35)
    f.panel(3.6,3.26,1.53,.36,glass("38464b"),.25)
    for s in (2.53,4.67):
        x,y = f.xy(s,.33)
        m.column(x,y,.60,.215,2.98,SAND,10,.16)
        for z,r,h in [(.57,.29,.44),(1.01,.245,.12),(3.45,.215,.16),(3.61,.28,.19)]:
            m.column(x,y,z,r,h,TRIM,10)
    f.box(3.6,3.8,2.81,.83,.22,SHADE,.38)
    f.box(3.6,4.02,2.98,.94,.12,TRIM,.42)
    for j in range(4):
        d = 1.75-.31*j
        f.box(3.6,.15*j,2.74,d,.15,"998678",d/2)

    for level in range(5):
        z = 1.33+level*3.26
        for i,centers in [(10,[1,2.76,4.44,6.2]),(13,[1.16,3.62]),
                          (17,[1.72]),(7,[1.12,3.27]),(3,[1.37])]:
            if i in (13,17) and level<2:
                continue
            w = walls[i]
            for s in centers:
                if m.detail:
                    w.panel(s,z-.08,1.02,1.96,"776252",.028)
                    w.box(s,z-.15,1.18,.16,.12,"c6ac8e",.055)
                    w.panel(s,z+.83,.91,.07,IRON,.085)
                w.panel(s,z,.86,1.80,room_window("50616a",*w.pt(s,z+.9)),.056)
        if not level:
            continue
        z += .43
        for k,s in enumerate((1.12,2.83,4.37,6.08)):
            h = 2.07 if level<4 else 1.92
            f.panel(s,z-.08,1.12,h+.16,"594036",.043)
            f.panel(s,z,.91,h,room_window("455660",*f.pt(s,z+.8)),.077)
            f.box(s,z-.17,1.23,.22,.14,TRIM,.073)
            f.box(s,z+h+.07,1.32,.19,.16,SHADE,.068)
            if m.detail:
                f.box(s,z+h+.23,1.43,.26,.075,SAND,.097)
                f.box(s,z+h*.48,.98,.068,.067,IRON,.094)
                for a in (-1,1):
                    f.box(s+a*.55,z,.095,.145,h,SAND,.057)
                if k in (0,3) and level<4:
                    f.panel(s,z+h+.38,.96,.38,SHADE,.032)
                    for j in range(-3,4):
                        f.box(s+j*.132,z+h+.395,.073,.12,.34,TRIM,.055)
        gallery(m,f,z-.20,level)

    # Bracketed cornice with raised central tablet and a radiating fan.
    for z,h,d,w,c in [(17.26,.13,.29,7.19,SHADE),(17.39,.79,.36,7.16,COPPER),
                      (18.18,.17,.63,7.20,IRON),(17.48,.96,.54,3.42,COPPER),
                      (18.44,.18,.81,3.7,IRON)]:
        f.box(3.6,z,w,d,h,c,d/2-.04)
    for s in (.18,1.81,5.39,7.02):
        f.box(s,17.34,.27,.71,.9,IRON,.31)
        if m.detail:
            for z in (17.41,17.94):
                f.box(s,z,.33,.77,.105,"88624c",.34)
    if m.detail:
        for j in range(13):
            a = j*pi/12
            m.wire(f.pt(3.6,17.6,.52),f.pt(3.6+1.32*cos(a),17.6+.62*sin(a),.52),.033,"ad8462")
        for s in (.97,6.23):
            f.panel(s,17.58,1.08,.40,"372d2b",.34)
            f.panel(s,17.64,.94,.28,"694a3f",.36)
    roof(m)


def gallery(m,f,z,level):
    left,right = 2.17,5.92
    f.box(4.045,z,3.75,1.1,.115,IRON,.53)
    def rod(x,y,h,u,v,b,r=.024):
        m.wire(f.pt(x,h,y),f.pt(u,b,v),r,"302c2b")
    for s in (left,right):
        rod(s,0,z+1.08,s,1.05,z+1.08,.04)
        rod(s,.08,z-.61,s,1.02,z,.045)
        for j in range(4):
            rod(s,.35*j,z+.1,s,.35*j,z+1.08)
    for j in range(21 if m.detail else 7):
        s = left+3.75*j/(20 if m.detail else 6)
        rod(s,1.05,z+.1,s,1.05,z+1.08)
    for h in (.32,1.08):
        rod(left,1.05,z+h,right,1.05,z+h,.037)
    if level>1:
        a,b = (left+.06,right-.06) if level%2 else (right-.06,left+.06)
        for d in (.30,.94):
            rod(a,d,z,b,d,z-3.16,.063)
            rod(a,d,z+.8,b,d,z-2.36,.032)
        for j in range(1,15):
            t = j/15
            x,h = a+(b-a)*t,z-3.16*t
            rod(x,.30,h,x,.94,h,.05)
            if j%3==0:
                rod(x,.94,h,x,.94,h+.8)
    else:
        for s in (5.26,5.86):
            rod(s,1.16,z+1.15,s,1.16,2.69,.04)
            rod(s,1.16,z,s,1,z)
        for j in range(10):
            rod(5.26,1.16,2.84+.31*j,5.86,1.16,2.84+.31*j)


def roof(m):
    for w in list(m.walls(PLAN))[1:]:
        w.box(w.length/2,18.48,w.length,.14,.24,"c3afa0",-.075)
    m.box(.25,3.15,18.48,1.8,2.56,1.48,brick("ac8167"))
    m.box(.25,3.15,19.96,2,2.74,.14,"88817b")
    m.box(-1.18,2.46,18.48,.88,1.73,.4,"9a9185")
    m.box(-1.18,2.46,18.88,.76,1.6,.12,glass("6d797c"))
    m.box(.61,9.43,18.48,.94,1.14,.18,"eee4d2")
    m.box(.61,9.43,18.66,.71,.89,.1,glass("768187"))
    for x,y in [(-1.8,.25),(-.67,.24),(1.34,5.24)]:
        m.box(x,y,18.48,.65,.68,.59,"9f9687")
        m.column(x,y,19.07,.23,.24,IRON,8)
        if m.detail:
            m.column(x,y,19.31,.3,.09,"bfb5a6",8)
    if m.detail:
        for y in (1.95,2.45,2.95):
            m.box(-1.18,y,19,.81,.05,.045,"d3c9bb")
