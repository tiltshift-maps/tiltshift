"""Park-facing cast iron front, East 23rd Street."""
from math import pi, sin, cos
from art import brick, glass, metal, room_window

W, F = 3.5655, 13.099
PLACE = dict(name="16 East 23rd Street", group="building",
             at=[-73.98830592, 40.74071884], angle=-28.93064,
             replace=[[0, 0, 2, 3]],
             view=[0, 7, 13, 20.05, 62, -139])


def build(m):
    box = m.box
    iron, light, shade = "d6c9b4", "f3e7cf", "998772"
    sash, trim = metal("b1a491"), metal("484544")
    party = brick("927569")

    # Split the upper volume at the two returns of the penthouse.
    box(0, 0, 0, 2*W, 2*F, 23, party, top="90877e", bottom=False)
    back = [(-W,-F),(W,-F),(W,-2.88),(-2,-2.88),(-2,-3.5),(-W,-3.5)]
    loft = [(-W,-3.5),(-2,-3.5),(-2,-2.88),(W,-2.88),(W,7.59),
            (-1.69,7.59),(-1.69,3.16),(-W,3.16)]
    m.prism(back, 23, 23.4, party, cap="b6afa1")
    m.prism(loft, 23, 26.3, brick("ae9581"), cap="dfd7c4")
    for side in (-1,1):
        box(side*(W-.09), -8.32, 23.4, .18, 9.54, .36, shade)
        box(side*(W-.09), 10.34, 23, .18, 5.5, .48, iron)
    box(-W+.09, 5.38, 23, .18, 4.42, .48, iron)
    box(0, -13, 23.4, 7.12, .19, .36, shade)
    for i in range(4):
        x = -.97 + 1.24*i
        box(x, 7.61, 23.22, 1.13, .09, 2.65, room_window("506774",x,7.6,23.22))
    box(.88, 7.69, 25.89, 5.13, .26, .16, trim)
    box(.7, 10.15, 23, 5.3, 4.85, .09, "aa8971")
    box(-2.32, 11, 23, 1.02, 1.92, .33, sash, top=glass("829498"))
    box(-2.89, .6, 26.3, 1, 1.22, 2.28, party)
    box(-2.89, .6, 28.58, 1.12, 1.34, .17, iron)
    box(.74, 4.26, 26.3, 2.35, 1.25, .19, sash, top=glass("8ca1a2"))
    for x in (-.7, 1.03):
        box(x, -6.36, 23.4, 1.35, 1.7, .73, metal("989694"))
        if m.detail:
            m.column(x,-6.36,24.13,.51,.07,trim,10)
            m.column(x,-6.36,24.2,.14,.05,sash,8)
    if m.detail:
        for i in range(3):
            box(-.4+1.12*i,4.26,26.49,.055,1.28,.05,light)
        for i in range(8):
            box(-1.9+i*.74,12.55,23.09,.045,.045,1,trim)
        box(.69,12.55,24.09,5.25,.065,.06,trim)

    # Yard elevation and shorter windows below the roof return.
    for z in (1.05,6,9.5,12.94,16.32,19.7,23.97):
        for x in (-2.16,0,2.16):
            if z>23 and x<0:
                continue
            y = -F if z<23 else -2.88
            h = 2.19 if z<23 else 1.82
            box(x,y-.035,z,1.17,.09,h,room_window("475963",x,y,z))
            if m.detail:
                box(x,y-.11,z-.1,1.39,.22,.12,iron)
                box(x,y-.09,z+h*.56,1.17,.06,.075,trim)

    def face(x,z,w,h,color,out=.1,depth=.08):
        box(x,F+out,z,w,depth,h,color)

    def panel(x,z,w,h,color,out):
        a,b,y=x+w/2,x-w/2,F+out
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),color)

    face(0,0,2*W,23,iron,0,.08)
    # Polished shop piers, narrow residential door at viewer's right.
    face(0,0,7.08,3.92,trim,.068,.05)
    for x,w in ((-2.5,1.05),(-.71,2.19),(1.16,1.32),(2.48,1.08)):
        panel(x,.24,w,2.82,room_window("354e57",x,F,.24),.115)
        if m.detail:
            panel(x,2.45,w,.08,sash,.14)
            panel(x,.16,w,.14,sash,.14)
            if abs(x)>2:
                face(x+.37,1,.05,.63,light,.18)
    for x in (-3.26,3.26):
        face(x,0,.59,3.95,"796c60",.14,.23)
        face(x,3.95,.51,19.38,iron,.14,.24)
        if m.detail:
            face(x,5.65,.29,12.36,light,.28)
            for z in (3.96,5.17,18.18,22.05,22.48,22.94):
                face(x,z,.6,.22,light,.26,.36)
    face(.57,3.01,4.9,.76,metal("38453f"),.32,.67)
    face(-2.5,3.03,1.19,.74,"594b42",.17,.15)
    for x in (-2.49,-1.5,-.51,.51,1.5,2.49):
        panel(x,3.98,.91,.74,glass("53636a"),.08)

    # Four paired-sash loft windows per tier. Lower tiers have deeper spandrels.
    for j,(z,h) in enumerate(((5.73,2.69),(9.36,2.62),(12.95,2.46),(16.29,1.94))):
        for x in (-2.235,-.745,.745,2.235):
            panel(x,z-.06,1.43,h+.12,shade,.074)
            pane=room_window(("526674","637687","495b69","617584")[j],x,F,z)
            panel(x,z,1.315,h,pane,.107)
            panel(x,z+.27*h,1.34,.087,light,.144)
            if m.detail:
                panel(x-.025,z+.27*h,.046,.73*h,sash,.155)
                panel(x,z+h-.15,1.32,.15,"b3aa9c",.14)
        for x in (-1.49,0,1.49):
            face(x,z-.05,.15,h+.1,light,.142,.14)
            if m.detail:
                face(x,z+.12,.065,h-.25,sash,.223,.05)
                for dz in (0,h-.14):
                    face(x,z+dz,.24,.14,iron,.234,.15)
        for dz,col in ((-.19,light),(h+.08,shade)):
            face(0,z+dz,6.03,.125,col,.16,.24)
        if m.detail:
            for k in range(30):
                face(-2.9+k*.2,z-.31,.1,.12,light,.171,.11)
    face(0,5.08,7.08,.23,light,.23,.5)
    face(0,18.55,6.05,.53,"baa88f",.105,.1)
    if m.detail:
        for x in (-2,0,2):
            for i in range(10):
                t=i*pi/10
                u=(i+1)*pi/10
                m.beam((x+.95*cos(t),F+.19,19-.31*sin(t)),
                       (x+.95*cos(u),F+.19,19-.31*sin(u)),.052,light,5)

    # Six round heads and concentric cast voussoirs beneath the modillion course.
    face(0,19.1,6.1,.16,light,.17,.27)
    for i in range(6):
        x=i-2.5
        pane=room_window("425867",x,F,19.28)
        panel(x,19.28,.78,1.43,pane,.103)
        panel(x,19.94,.8,.069,sash,.14)
        def arc(r,t,out):
            return (x+r*cos(t), F+out, 20.71+r*sin(t))
        n=10 if m.detail else 5
        for k in range(n):
            a,b=k*pi/n,(k+1)*pi/n
            m.tri(arc(0,0,.103),arc(.39,b,.103),arc(.39,a,.103),pane)
            for r,R,col,out in ((.39,.495,light,.17),(.5,.552,shade,.135)):
                m.quad(arc(r,a,out),arc(r,b,out),arc(R,b,out),arc(R,a,out),col)
    for i in range(7):
        x=i-3
        face(x,19.27,.12,1.46,light,.16,.16)
        if m.detail:
            face(x,20.59,.21,.14,iron,.23,.22)
            m.column(x,F+.23,19.31,.079,1.29,sash,7)
            face(x,21.18,.21,.18,light,.18,.15)
    for z,h,d,col in ((21.49,.14,.36,light),(21.63,.48,.24,shade),
                      (22.11,.17,.55,iron),(22.28,.42,.41,"aa957e"),
                      (22.7,.18,.69,light),(22.88,.16,.76,iron)):
        face(0,z,7.1,h,col,d/2,d)
    for i in range(9):
        face(-2.8+i*.7,22.31,.27,.39,iron,.49,.42)
    if m.detail:
        for i in range(35):
            face(-2.89+i*.17,21.84,.102,.18,light,.3,.21)
