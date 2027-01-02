"""Wooster elevation faces local -Y. Local +X runs toward Prince."""
from art import ashlar, brick, glass, metal, room_window

plan = [(-7.5469,-13.0554), (-3.0457,-13.0567), (7.5335,-13.0596),
        (7.5391,-1.6103), (7.5461,13.0547), (-7.5343,13.0589)]

PLACE = dict(name="101–103 Wooster Street", at=[-74.00099213,40.72467943],
             angle=56.9108, group="building", view=[0,-5,15,19.77,39,-33], frame=380,
             replace=[[0,0,2,2]])


def build(m):
    ivory = brick("e8d6b5")
    stone = ashlar("dac39e")
    cream = "f8e7c5"
    shade = "aa9279"
    bronze = metal("50473c")
    brass = metal("998465")
    iron = metal("424449")
    tin = metal("78847f")
    m.prism(plan,0,28.5,brick("a5755d"),cap="d6cbb9")

    def front(x,z,w,h,out,paint,start=0):
        m.box(x,-13.04-(start+out)/2,z,w,out-start,h,paint)

    def pane(x,z,w,h,out,paint,rear=False):
        y = (13.06+out) if rear else (-13.04-out)
        d = w/2 if not rear else -w/2
        m.quad((x-d,y,z),(x+d,y,z),(x+d,y,z+h),(x-d,y,z+h),paint)

    # Twin recessed fields framed by buff brick and deep continuous jambs.
    front(0,0,15.04,28.5,.11,ivory)
    for x,w in [(-6.9,1.22),(0,1.06),(6.9,1.22)]:
        front(x,0,w,8.34,.36,stone,.11)
        front(x,8.85,w,15.48,.33,ivory,.11)
        if m.detail:
            for z in (.34,2.04,3.74,5.44,7.14):
                front(x,z,w+.03,.17,.45,cream,.36)
    for z,h,o,color in [(8.34,.32,.44,stone),(8.66,.19,.56,cream),
                         (24.33,.24,.45,stone),(24.57,.14,.52,cream),
                         (27.4,.22,.43,cream),(27.62,.53,.48,shade),
                         (28.15,.24,.86,cream),(28.39,.21,.94,tin)]:
        front(0,z,15.05,h,o,color,.11)
    for side in (-1,1):
        center = side*3.41
        for edge in (-1,1):
            x = center+edge*2.81
            front(x,8.85,.14,15.48,.4,stone,.11)
            if m.detail:
                for i in range(68):
                    front(x,8.9+i*.226,.16,.12,.435,cream,.4)

        # Display glass, paired entry leaves, transom and recessed signboard.
        front(center,0,5.76,4.26,.18,"a69c83",.11)
        for sign in (-1,1):
            for offset,width,z in [(.43,.71,.23),(1.84,1.77,.5)]:
                x = center+sign*offset
                pane(x,z,width,3.32-z,.20,glass("394e54"))
                if m.detail:
                    pane(x,3.44,width,.52,.21,glass("516467"))
                    if offset < 1:
                        front(center+sign*.16,1.08,.05,.57,.32,brass,.18)
            front(center+sign*.89,0,.15,4.26,.32,cream,.18)
        front(center,4.26,5.76,.72,.29,bronze,.11)
        front(center,4.98,5.76,.15,.44,brass,.11)
        if m.detail:
            front(center,4.37,5.48,.48,.31,"82745e",.29)
            front(center,3.32,5.76,.12,.36,cream,.18)

        for level,(z,h) in enumerate([(5.13,3.21),(8.85,3.87),(12.72,3.87),
                                      (16.59,3.87),(20.46,3.87),(24.71,2.69)]):
            attic = level==5
            pitch = 1.92 if level==0 else 1.81
            width = 1.29 if attic else pitch-.23
            sill = z+(.32 if attic else .21)
            high = 2.08 if attic else (2.66 if level==0 else 2.65)
            front(center,sill-.17,5.47,.17,.43,brass if not attic else cream,.11)
            for j in (-1,0,1):
                x = center+j*pitch
                paint = room_window(("435760","536269","334950")[j+1],x,-13,sill)
                front(x,sill,width+.14,high+.12,.19,bronze,.11)
                pane(x,sill+.06,width,high,.21,paint)
                if m.detail:
                    front(x,sill+high*.55,width+.06,.082,.28,bronze,.19)
                    front(x,sill+high+.06,width+.1,.055,.26,brass,.19)
            if not attic:
                for j in (-.5,.5):
                    x = center+j*pitch
                    front(x,sill,.18,high+.15,.36,bronze,.19)
                    if m.detail:
                        front(x,sill+.09,.075,high-.14,.405,brass,.36)
                        front(x,sill+high-.12,.25,.18,.43,stone,.36)
            if level in (1,2,3):
                front(center,z+3.03,5.46,.76,.24,stone,.11)
                front(center,z+3.63,5.52,.16,.37,cream,.24)
                if m.detail:
                    for i in range(22):
                        x = center+(i-10.5)*.24
                        pane(x,z+3.46,.145,.135,.25,shade)
                        front(x,z+3.51,.115,.12,.32,cream,.24)
    for x in (-7,0,7):
        front(x,24.91,.91,2.26,.31,stone,.11)
        pane(x,25.09,.66,1.89,.33,cream)
    for i in range(19):
        x = (i-9)*.79
        front(x,27.66,.25,.49,.77,stone,.48)
        if m.detail:
            front(x,27.99,.36,.16,.82,cream,.77)
            front(x,27.71,.14,.26,.81,cream,.77)

    # Courtyard elevation, simpler punched sash.
    for z in (1,5.56,9.49,13.36,17.23,21.1,25.05):
        for x in (-6,-3.7,-1.4,1.4,3.7,6):
            pane(x,z,1.46,2.27,.03,iron,True)
            pane(x,z+.1,1.26,2.05,.055,room_window("45535a",x,13,z),True)
            if m.detail:
                m.box(x,13.14,z-.12,1.64,.22,.12,stone)
                pane(x,z+1.13,1.29,.085,.08,iron,True)

    # Survey tiers registered to the lot. Dark service terrace between them.
    for x in (-7.39,7.39):
        m.box(x,0,28.5,.22,26,.39,"b09d88")
    m.box(0,12.9,28.5,14.56,.23,.4,"bea993")
    m.box(0,-12.9,28.5,14.56,.25,.36,tin)
    m.box(0,4.96,28.5,14.48,5.88,.08,"867971")
    m.prism([(-7.5,-9.06),(-4.51,-9.06),(-4.51,-6.5),(-3.41,-6.5),
             (-3.41,-3.93),(-7.5,-3.93)],28.5,32.1,brick("957763"),cap="c1b9ac")
    m.box(-.36,9.78,28.5,10.1,3.35,4.3,"c9bcaa",top="efe5d1")
    m.box(5.27,4.95,28.58,3.84,5.04,2.55,tin,top="aaa8a4")
    for x,y in [(-2.5,-5.1),(-2.5,-2.98),(5.25,-1.88),(-5.98,.38)]:
        m.box(x,y,28.5,1.4,1.45,.73,tin,top="9a9893")
        if m.detail:
            m.column(x,y,29.23,.54,.08,iron,12)
            m.column(x,y,29.31,.15,.05,tin,8)
    if m.detail:
        for i in range(9):
            m.box(i-4.36,8.075,29.14,.78,.08,2.46,glass("52646a"))
        for y in (-8.82,-4.14):
            m.box(-6,y,32.1,2.91,.23,.19,stone)
    for x in (-5.13,4.4):
        m.box(x,9.78,32.8,.24,3.3,.13,cream)
