"""98 Greene. Local x increases toward 96, y runs into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="98 Greene Street", group="building",
             at=[-73.9997412, 40.72418497], angle=-122.68953,
             view=[-.28, -12.6, 15, 20.82, 37, 112], frame=320,
             replace=[[0, 0, 2, 2]])

F = -14.242
W = 3.8976
BAYS = (-2.32, 0, 2.32)
FLOORS = (5.57, 10.04, 14.32, 18.44, 22.47)
IVORY = "eadcc3"
LIGHT = "fff1d7"
SHADE = "b4a590"
FRAME = "857e70"
RAIL = metal("b6ae9c")
DARK = metal("655e52")


def escape(m, i, z):
    # Stop at the line of the shared pilaster. Only the bottom walk extends
    # over the third bay. The stair descends toward the central window.
    left, right = -3.88, (3.44 if not i else 1.01)
    span = right-left
    y = F-1.36
    m.box((left+right)/2, F-.73, z-.115, span, 1.28, .115, DARK)
    m.box((left+right)/2, y, z-.09, span, .075, .12, RAIL)
    m.wire((left,y,z+.97), (right,y,z+.97), .04, RAIL)
    n = round(span/(.156 if m.detail else .39))
    for k in range(n+1):
        x = left+span*k/n
        m.wire((x,y,z), (x,y,z+.97), .021, RAIL)
    m.wire((right,y,z+.97), (right,F-.15,z+.97), .036, RAIL)
    for k in range(1,6):
        a = y+.24*k
        m.wire((right,a,z), (right,a,z+.97), .02, RAIL)
    for x in (-3.6, .83):
        m.wire((x,F,z-.88), (x,y,z-.055), .042, DARK)
    if i:
        rise = z-FLOORS[i-1]
        for a in (F-.52, F-1.18):
            m.wire((left,a,z), (-.95,a,z-rise), .064, DARK)
            m.wire((left,a,z+.83), (-.95,a,z-rise+.83), .032, RAIL)
            for k in range(5):
                x, h = left+2.93*k/4, z-rise*k/4
                m.wire((x,a,h), (x,a,h+.83), .021, RAIL)
        for k in range(1,15):
            x, h = left+2.93*k/15, z-rise*k/15
            if m.detail:
                m.box(x,F-.85,h-.036,.22,.69,.058,RAIL)
            else:
                m.wire((x,F-.52,h), (x,F-1.18,h), .045, RAIL)
    else:
        for x in (-1.55,-1.04):
            m.wire((x,y,z+.96), (x,y,z-2.65), .034, DARK)
        for k in range(12):
            h = z+.8-.3*k
            m.wire((-1.55,y,h), (-1.04,y,h), .023, RAIL)


def build(m):
    back = 11.64
    wall = brick("987260")
    m.box(0,(F+back)/2,0,2*W,back-F,23.55,wall,top="c2bfb3",bottom=False)
    m.box(0,12.941,0,2*W,2.602,6.5,wall,top="89867e",bottom=False)

    # Folded parapet coping and low service runs on the otherwise pale roof.
    for s in (-1,1):
        m.box(s*(W-.09),(F+back)/2,23.55,.18,back-F,.45,"ab9681")
        if m.detail:
            for j in range(12):
                m.box(s*1.84,-12.6+2*j,23.55,3.66,.032,.022,"aba99f")
    m.box(0,back-.1,23.55,7.42,.2,.4,SHADE)
    for j in range(3):
        y = 3.4+j*1.82
        m.box(2.86,y,23.55,1.25,1.57,.13,"777874")
        m.box(2.86,y,23.68,1.04,1.3,.32,"a6a399")
        if m.detail:
            m.column(2.86,y,24,.38,.04,DARK,10)
    m.box(-2.94,-9.7,23.55,.73,.94,.43,"908779")
    for x in (-2.2,0,2.2):
        for z in (7.1,10.78,15.03,19.13):
            m.box(x,back+.032,z,1.31,.064,2.69,room_window("40535a",x,back,z))
            if m.detail:
                m.box(x,back+.09,z-.12,1.55,.2,.12,SHADE)
                m.box(x,back+.082,z+1.32,1.37,.05,.08,FRAME)

    def band(x,z,w,h,out,tint):
        m.box(x,F-out/2,z,w,out,h,tint)

    def face(x,z,w,h,d,tint):
        a,b = x-w/2,x+w/2
        y = F-d
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),tint)

    band(0,0,7.79,23.53,.055,IVORY)
    # Display plinths flank a tall pair of glazed doors under a transom.
    band(0,0,7.72,.18,.52,DARK)
    for x in BAYS:
        sill = .18 if not x else .72
        if x:
            band(x,.18,2.01,.54,.17,SHADE)
            if m.detail:
                face(x,.27,1.79,.35,.18,IVORY)
        face(x,sill,1.98,4.97-sill,.071,glass("43565b"))
        band(x,3.56,2.03,.15,.146,LIGHT)
        if not x:
            for a in (-.91,0,.91):
                band(a,.18,.12,3.38,.167,IVORY)
            band(0,.18,1.82,.34,.153,IVORY)
            if m.detail:
                for a in (-.16,.16):
                    band(a,1.13,.042,.69,.212,DARK)
        if m.detail:
            for a in (-.47,0,.47):
                band(x+a,3.71,.046,1.26,.12,FRAME)
    band(0,4.97,7.75,.38,.27,IVORY)
    band(0,5.35,7.78,.18,.44,LIGHT)
    for i,z in enumerate(FLOORS[:-1]):
        end = FLOORS[i+1]
        sill = z+.29
        lintel = end-.86
        band(0,z-.04,7.77,.19,.34,SHADE)
        band(0,z+.15,7.78,.14,.39,LIGHT)
        for j,x in enumerate(BAYS):
            pane = room_window(("516269","41535c","596a6e")[(i+j)%3],x,F,sill)
            face(x,sill,2.03,lintel-sill,.075,FRAME)
            face(x,sill+.06,1.87,lintel-sill-.17,.097,pane)
            face(x,(sill+lintel)/2,1.96,.082,.118,IVORY)
            face(x,sill+.055,.055,lintel-sill-.15,.129,SHADE)
            # Rounded neo-Grec shoulders around the lower three tiers.
            if i < 3:
                for sign in (-1,1):
                    a = x+sign*1.02
                    pts = [(a,lintel-.35),(a-sign*.05,lintel-.17),
                           (a-sign*.18,lintel-.05),(a-sign*.36,lintel)]
                    for p,q in zip(pts,pts[1:]):
                        triangle = [(a,F-.15,lintel),(p[0],F-.15,p[1]),(q[0],F-.15,q[1])]
                        m.tri(*(triangle if sign==1 else triangle[::-1]),IVORY)
                        if m.detail:
                            m.wire((p[0],F-.16,p[1]),(q[0],F-.16,q[1]),.04,LIGHT)
            if m.detail:
                band(x,lintel,1.96,.102,.202,LIGHT)
                band(x,lintel+.13,1.83,.061,.135,SHADE)
        escape(m,i,z+.27)

    for z,end in zip((.18,)+FLOORS[:-1],FLOORS):
        h = end-z-.66
        for s in (-1,1):
            x = s*3.675
            band(x,z,.423,end-z,.29,IVORY)
            if m.detail:
                face(x,z+.48,.275,h-.72,.31,SHADE)
                face(x,z+.56,.184,h-.89,.326,LIGHT)
                band(x,z+h,.44,.19,.357,LIGHT)
            x = s*1.16
            m.column(x,F-.17,z,.181,h,IVORY,10 if m.detail else 6,upper=.148)
            band(x,z+h,.45,.16,.397,LIGHT)
            if m.detail:
                for dz,r in ((.12,.22),(.29,.194),(h-.31,.177),(h-.15,.212)):
                    m.column(x,F-.17,z+dz,r,.092,SHADE,10)
                for a in (-.116,.116):
                    band(x+a,z+h-.14,.145,.14,.38,LIGHT)
    # Projecting modillion cornice with deeper end consoles.
    band(0,22.47,7.79,.17,.38,LIGHT)
    band(0,22.64,7.78,.66,.22,SHADE)
    for k in range(13):
        x = (k-6)*.602
        band(x,22.75,.32 if k in (0,12) else .2,.55,.57,IVORY)
        if m.detail:
            band(x,23.14,.327,.16,.695,LIGHT)
            band(x,22.81,.13,.22,.61,SHADE)
    band(0,23.30,7.79,.18,.72,IVORY)
    band(0,23.48,7.79,.14,.81,LIGHT)
    band(0,23.62,7.79,.38,.405,IVORY)
    m.box(0,F+.12,23.55,7.42,.24,.45,IVORY)
    for s in (-1,1):
        band(s*3.61,23.62,.51,.56,.53,LIGHT)
