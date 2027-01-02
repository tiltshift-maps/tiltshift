"""357 W 22nd, with the street along local -Y."""
from art import brick, glass, metal, room_window

PLACE = dict(name="357 West 22nd Street", at=[-74.00107504, 40.74573012],
             angle=-28.761992, group="building", replace=[[0, 0, 2, 3]],
             view=[0, -9.6, 8, 21.12, 49, -9], frame=320)

F, R = -9.6012, 9.6008
L, E = -2.72067, 2.71989
clay = brick("c47753")
back = brick("975c48")
iron = metal("302e30")
slate = metal("464448")
rim = metal("686366")
sand = "ceb49c"
sash = "393336"


def build(m):
    box = m.box
    # Leave the street wall open for deep jambs and the segmental door head.
    a, b, c, d = (L, F), (E, F), (2.72152, R), (-2.71905, R)
    for p, q in ((b, c), (c, d), (d, a)):
        m.quad((*p, 0), (*q, 0), (*q, 14.8), (*p, 14.8), back)
    m.cap([a,b,c,d], 14.8, "d8d3c6")

    def panel(x1, x2, low, high, paint, depth=0):
        y = F + depth
        m.quad((x1,y,low), (x2,y,low), (x2,y,high), (x1,y,high), paint)

    bays = (-1.86, -.06, 1.74)
    last = 0
    for i, (z, h) in enumerate(((.14,1.36), (2.46,1.91), (5.51,1.85),
                                (8.59,1.74), (11.53,1.61))):
        bottom = 1.89 if i == 1 else z
        panel(L, E, last, bottom, clay)
        last = z+h
        left = L
        for j, x in enumerate(bays):
            door = i == 1 and j == 2
            if not i and j == 2:
                break
            half = .62 if door else .48
            u, v = x-half, x+half
            panel(left, u, bottom, last, clay)
            left = v
            if bottom < z and not door:
                panel(u, v, bottom, z, clay)
            base = bottom if door else z
            depth = .26 if door else .15
            y = F+depth
            for s in (u,v):
                m.quad((s,F,base),(s,y,base),(s,y,last),(s,F,last),"804733")
            m.quad((u,F,last),(v,F,last),(v,y,last),(u,y,last),"693c30")
            if door:
                panel(u,v,base,last,"281f20",depth)
                for sign in (-1,1):
                    mid = x+sign*.257
                    panel(mid-.20,mid+.20,2.59,3.82,glass("544b46"),.22)
                    panel(mid-.20,mid+.20,2.05,2.49,"51392f",.22)
                    if m.detail:
                        box(x+sign*.075,F+.17,2.71,.033,.11,.28,"bb9358")
                panel(u+.08,v-.08,3.97,4.27,glass("665343"),.22)
                box(x,F+.1,1.87,1.26,.34,.08,sand)
                arch = [(u,4.25),(x-.33,4.34),(x,4.37),(x+.33,4.34),(v,4.25)]
                for (s,k),(t,l) in zip(arch,arch[1:]):
                    m.quad((s,F-.015,k),(t,F-.015,l),(t,F-.015,4.43),(s,F-.015,4.43),clay)
                box(x,F-.055,4.54,.20,.14,.15,iron)
                continue
            if not m.detail:
                panel(u,v,z,last,room_window("536671",x,F,z),depth)
                continue
            panel(u,v,z,last,sash,depth)
            pane = room_window("536671",x,F,z)
            panel(u+.06,v-.06,z+.06,last-.07,pane,.116)
            box(x,F+.093,z+h*.49,.89,.12,.052,"948a80")
            box(x,F+.045,z-.055,1.02,.26,.08,"ac8066")
            if i == 0:
                for k in range(-3,4):
                    box(x+k*.126,F-.042,z,.032,.05,h,iron)
                for level in (.28,1.15):
                    box(x,F-.043,level,1.01,.05,.042,iron)
            if m.detail:
                for s in (u+.03,v-.03):
                    box(s,F+.11,z+.03,.046,.09,h-.06,sash)
        panel(left,E,bottom,last,clay)
    panel(L,E,last,14.8,clay)

    # Recessed frieze panels between the four long consoles.
    for z, projection, h, paint in ((13.66,.16,.11,rim),(13.77,.22,.43,iron),
                                    (14.2,.32,.11,slate),(14.55,.54,.13,iron),
                                    (14.68,.60,.12,rim)):
        box(0,F-projection/2,z,5.43,projection,h,paint)
    for x in (-1.72,0,1.72):
        box(x,F-.24,13.83,1.31,.065,.31,rim)
        box(x,F-.28,13.88,1.18,.04,.21,slate)
        for k in ((-1,0,1) if m.detail else (0,)):
            box(x+.42*k,F-.23,14.31,.15,.46,.24,slate)
    for x in (-2.57,-.86,.86,2.57):
        box(x,F-.18,13.52,.19,.37,.88,slate)
        box(x,F-.265,14.06,.255,.54,.49,iron)
        box(x,F-.405,14.11,.20,.31,.18,rim)
        if m.detail:
            box(x,F-.195,13.63,.245,.40,.13,rim)
            box(x,F-.52,14.32,.17,.09,.12,slate)

    # Broad flight with paired sloping handrails and a gated area below.
    x = 1.74
    box(x,F-.49,0,1.77,.98,1.89,sand)
    for n in range(10):
        box(x,F-1.12-.28*n,0,1.77,.28,1.89-.18*(n+1),sand)
    for side in (-1,1):
        s = x+side*.817
        def point(k):
            return (s,F-.84-.28*k,2.78-.18*k)
        count = 20 if m.detail else 5
        for k in range(count+1):
            p,q,r = point(k*10/count)
            box(p,q,r-1.06,.047,.047,1.06,iron)
        for dz in (0,.65):
            m.beam((s,F,2.78-dz),(s,F-.84,2.78-dz),.035,iron,6)
            m.beam((s,F-.84,2.78-dz),(s,F-3.64,.98-dz),.035,iron,6)
        box(s,F-3.64,0,.086,.086,1.07,iron)
    for z in (.2,.85):
        box(-.925,F-3.6,z,3.58,.05,.05,iron)
    count = 27 if m.detail else 12
    for k in range(count+1):
        box(-2.68+3.52*k/count,F-3.6,0,.033,.033,.98,iron)
    for s in (-2.68,-1.03,.84):
        box(s,F-3.6,0,.07,.07,1.06,iron)

    for i,z in enumerate((.34,2.6,5.59,8.61,11.54)):
        for x in (-1.67,0,1.67):
            h = 1.28 if i == 0 else 1.62
            if not m.detail:
                box(x,R+.03,z,.90,.09,h,room_window("50616a",x,R,z))
                continue
            box(x,R+.03,z,.96,.09,h,sash)
            box(x,R+.08,z+.06,.84,.05,h-.12,room_window("50616a",x,R,z))
            if m.detail:
                box(x,R+.11,z+h*.51,.92,.04,.06,sash)
                box(x,R+.055,z-.08,1.08,.20,.09,sand)

    # Low white roof with edge flashing, curb lights and service stacks.
    for s in (-2.63,2.63):
        box(s,0,14.8,.16,19.18,.18,"bdb5a8")
    box(0,9.50,14.8,5.10,.18,.17,"bdb5a8")
    for x,y,w,d in ((-.62,-1.8,1.4,.88),(-1.34,3.35,.92,.7)):
        box(x,y,14.8,w,d,.21,rim)
        box(x,y,15.01,w-.12,d-.12,.07,glass("879699"))
        if m.detail:
            box(x,y,15.08,.046,d-.1,.04,slate)
    for y in (-5.4,2.5,6.6):
        box(2.29,y,14.8,.54,1.04,.86,back)
        box(2.29,y,15.66,.65,1.15,.12,"b7ac9d")
        for dy in (-.24,.24):
            m.column(2.29,y+dy,15.78,.13,.22,rim,8,cap=iron)
    for y in (-.3,.64):
        box(-2.09,y,14.8,.77,.79,.51,"aba89e")
        m.column(-2.09,y,15.31,.285,.05,iron,10)
