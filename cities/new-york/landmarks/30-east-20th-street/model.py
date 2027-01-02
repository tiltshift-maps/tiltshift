"""Gabay Building. Local +Y faces East 20th, +X towards Park Avenue South."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Gabay Building", group="building",
             at=[-73.9888885, 40.73860086], angle=-28.89,
             replace=[[0, 0, 3, 4]],
             view=[0, 9.5, 17, 20.22, 35, -166], frame=320)

F = 12.587
W = 6.10
tan = brick("c9ae88")
side = brick("96705e")
stone = ashlar("e1cdb0")
light = "eee0c8"
shadow = "9d8167"
iron = metal("354146")
patina = metal("57807a")
slate = "53595c"
roof = "d4cfc1"


def build(m):
    box = m.box
    # Full base and two different court floors. The shaft rises out of
    # the notch in the west court. Each exposed pitch has its own skin.
    box(0, 0, 0, 2*W, 2*F, 10.3, side, top=slate, bottom=False)
    box(-4.9, -1.345, 10.3, 2.4, 7.11, 9.2, side, top="99968d")
    box(-2.42, .38, 10.3, 2.56, 3.66, 18.15, side, top=False)
    box(-2.42, .38, 28.45, 2.68, 3.78, .15, metal("717776"))
    # Profile seen on the side walls, with two shallow ridges.
    def pitch(a, b, l, r, za, zb):
        p, q, s, t = (l,a,za), (r,a,za), (r,b,zb), (l,b,zb)
        m.quad(p,q,s,t,roof)
        for u,v in ((p,q),(q,s),(s,t),(t,p)):
            m.quad((*u[:2],10.3), (*v[:2],10.3), v, u, side)

    pitch(-F,-8.7,-W,W,25.4,27.4)
    pitch(-8.7,-4.9,-W,W,27.4,25.75)
    pitch(-4.9,-1.45,-3.7,.72,25.75,25.4)
    pitch(-1.45,.12,-1.14,.72,25.4,25.4)
    pitch(.12,2.21,-1.14,W,25.4,25.4)
    pitch(2.21,6.6,-W,W,25.4,27.4)
    pitch(6.6,F,-W,W,27.4,25.4)
    for y,z,w,x in ((6.6,27.4,12,0),(-8.7,27.4,6.8,-2.5)):
        box(x,y,z-.14,w,.32,.23,patina)
        for sign in (-1,1):
            # Sloped bands of roof glazing, separated by standing ribs.
            k = (.334 if sign==1 else .456) if y>0 else (.434 if sign==1 else .515)
            def panel(left,right,d1,d2,offset,color):
                def point(u,d):
                    return (u,y+sign*d,z+offset-k*d)
                if sign<0:
                    left,right=right,left
                m.quad(point(left,d1),point(right,d1),point(right,d2),point(left,d2),color)
            panel(x-w/2,x+w/2,.1,1.42,.06,glass("78908e"))
            panel(x-w/2,x+w/2,1.4,1.52,.08,iron)
            for edge in (x-w/2,x+w/2):
                m.beam((edge,y+sign*.1,z-.02),
                       (edge,y+sign*1.5,z-k*1.5),.095,iron,5)
            box(x,y+sign*1.48,z-k*1.48-.09,w,.12,.19,iron)
            if m.detail:
                n=round(w/.57)
                for i in range(n+1):
                    u=x-w/2+i*w/n
                    panel(u-.025,u+.025,.11,1.48,.1,iron)
    box(3.63,-9.69,25.5,4.54,5.34,1.99,slate,top="696764")
    for x in (1.44,5.82):
        box(x,-9.69,27.49,.15,5.34,.21,light)
    for y in (-12.28,-7.1):
        box(3.63,y,27.49,4.22,.15,.21,light)
    # Mechanical runs in the central valley.
    for x,y,z in ((2.35,1.36,25.4),(4.15,1.36,25.4),(-2.25,-2.75,25.6)):
        box(x,y,z-.26,1.38,1.52,1.15,metal("999c98"))
        m.column(x,y,z+.89,.51,.14,iron,12 if m.detail else 6)
        if m.detail:
            m.column(x,y,z+1.03,.17,.07,"b7bab5")
            for j in range(-2,3):
                box(x+j*.16,y,z+1.035,.038,.78,.04,"818888")
    if m.detail:
        for a,b in [((4,1,26),(4,2.65,26)),((4,2.65,26),(-2,2.65,26)),
                    ((-2,2.65,26),(-2,1.8,26))]:
            m.beam(a,b,.14,"dad6cb",8)

    def face(x,y,z,w,h,c):
        m.quad((x+w/2,y,z),(x-w/2,y,z),(x-w/2,y,z+h),(x+w/2,y,z+h),c)

    def trim(x,z,w,h,out,c):
        box(x,F+out/2-.015,z,w,out+.03,h,c)

    # Narrow rear court. Sash divisions here are interpretive.
    for j,z in enumerate([.85,5,8.8,12.5,16.2,19.9,23.3]):
        for i in range(-2,3):
            x = i*2.26
            h = 1.14 if j==6 else 2.18
            face(x,-F-.04,z,1.27,h,room_window("48565d",x,-F,z))
            if m.detail:
                box(x,-F-.07,z-.11,1.52,.21,.11,stone)
                face(x,-F-.08,z+h*.52,1.27,.075,iron)

    # Street elevation. A pale brick skin over the darker common walls.
    face(0,F+.018,0,12.18,25.38,tan)
    for x in (-5.87,5.87):
        trim(x,0,.43,8.21,.18,stone)
        trim(x,.01,.45,1.02,.24,shadow)
    trim(0,0,11.3,7.87,.11,iron)
    for sign in (-1,1):
        # Outboard shop doors, projecting display cases and ventilation grilles.
        x=sign*3
        face(sign*5.02,F+.15,.45,.86,2.62,glass("485757"))
        face(sign*5.02,F+.15,3.29,.86,.58,glass("546064"))
        trim(x,.4,2.98,2.94,.4,iron)
        face(x,F+.43,.55,2.75,2.62,room_window("658083",x,F,.55))
        trim(x,3.34,2.98,.65,.32,slate)
        if m.detail:
            for i in range(6):
                trim(x,3.39+i*.098,2.86,.048,.37,iron)
            trim(x,.36,3.1,.1,.45,metal("687476"))
            trim(sign*4.72,1,.04,.46,.21,light)
        # Column bases, tapered shafts, neck and abacus.
        u=sign*1.18
        trim(u,0,.58,.55,.69,stone)
        for z,r,h,top in [(.55,.27,.14,.25),(.69,.22,2.83,.195),
                          (3.52,.22,.1,.23),(3.62,.22,.22,.29)]:
            m.column(u,F+.39,z,r,h,light,12 if m.detail else 7,upper=top)
        trim(u,3.84,.61,.13,.72,stone)
        face(sign*.43,F+.17,.54,.62,2.35,glass("263840"))
        if m.detail:
            trim(sign*.115,1.04,.05,.48,.24,metal("c7b493"))
        trim(sign*3.59,4.04,4.12,.38,.29,iron)
        trim(sign*3.59,4.42,4.12,.1,.39,metal("526064"))
    face(0,F+.16,3.13,1.76,.61,glass("917f62"))
    trim(0,3.97,3.06,.52,.75,stone)
    trim(0,4.49,3.19,.12,.83,light)
    for sign in (-1,1):
        for i,(u,z) in enumerate([(0,5.12),(.32,5.04),(.69,4.78),(1.31,4.61)]):
            if i:
                m.quad((sign*old,F+.68,4.59),(sign*u,F+.68,4.59),
                       (sign*u,F+.68,z),(sign*old,F+.68,last),stone)
                m.beam((sign*old,F+.7,last),(sign*u,F+.7,z),.075,light,6)
            old,last=u,z
    # Loft glazing: a single center panel with a triplet on either side.
    for x,w in [(0,1.66)]+[(s*u,b) for s in (-1,1) for u,b in
                           ((1.94,1.08),(3.37,1.56),(4.85,1.14))]:
        pane=room_window("526668",x,F,4.7)
        face(x,F+.15,4.7,w,2.12,pane)
        face(x,F+.15,6.96,w,.66,pane)
    for s in (-1,1):
        trim(s*1.13,4.53,.44,3.35,.32,iron)
        if m.detail:
            trim(s*1.13,5.1,.24,2.15,.36,metal("536061"))
            trim(s*1.13,7.39,.25,.25,.37,slate)
    trim(0,7.88,12.08,.38,.27,stone)
    trim(0,8.26,12.18,.14,.33,light)
    # Simplified oval key and scrolls, kept free of lettering.
    m.ellipsoid(0,F+.29,8.15,.64,.24,.56,stone,12,5)
    if m.detail:
        m.ellipsoid(0,F+.48,8.15,.4,.1,.38,light)
        for s in (-1,1):
            m.beam((s*.36,F+.28,7.85),(s*.96,F+.28,8.32),.115,stone)
            m.ellipsoid(s*.89,F+.3,8.31,.18,.15,.17,light)
        for i in range(37):
            x=(i-18)*.31
            if abs(x)>1:
                trim(x,7.95,.22,.21,.32,light)
        for i in range(19):
            for s in (-1,1):
                trim(s*5.77,1.18+i*.35,.16,.26,.24,light)

    # Channelled brick piers, five sash axes and a low attic.
    for row,(z,h) in enumerate([(8.86,2.63),(12.61,2.63),(16.36,2.63),
                                (20.16,2.55),(23.52,1.02)]):
        for i in range(-2,3):
            x=i*2.32
            trim(x,z,1.48,h,.085,iron)
            face(x,F+.112,z+.09,1.30,h-.18,room_window("546475",x,F,z+h*.45))
            trim(x,z-.12,1.68,.12,.23,light)
            trim(x,z+h,1.64,.23,.14,stone)
            if row<4:
                trim(x,z+h*.51,1.39,.09,.155,iron)
            if row==4:
                for s in (-1,1):
                    trim(x+s*.57,z-.33,.24,.21,.17,stone)
            if m.detail:
                for s in (-1,1):
                    trim(x+s*.765,z,.05,h,.135,shadow)
                if (row,i) in [(0,-1),(1,0),(2,-2)]:
                    trim(x+.32,z+.05,.59,.4,.37,"aaa9a0")
                    face(x+.32,F+.4,z+.1,.47,.26,slate)
        if row<3 and m.detail:
            for j in range(7):
                for s in (-1,1):
                    for u,w in ((1.16,.7),(3.48,.7),(5.78,.6)):
                        trim(s*u,z+.06+j*.37,w,.29,.082,tan)
    for i in range(6):
        x=(i-2.5)*2.32
        trim(x,19.79,.51,5.12,.17,tan)
        trim(x,19.79,.57,.24,.24,stone)
        trim(x,24.74,.59,.17,.25,stone)
    for z,h,d,c in [(19.41,.19,.23,stone),(19.6,.19,.38,light),
                    (24.91,.25,.33,iron),(25.16,.22,.68,patina),
                    (25.38,.16,.81,metal("71948b"))]:
        trim(0,z,12.19,h,d,c)
    if m.detail:
        for i in range(36):
            trim((i-17.5)*.332,19.27,.18,.14,.21,light)
        for i in range(26):
            trim((i-12.5)*.46,24.94,.21,.21,.56,metal("48605a"))
