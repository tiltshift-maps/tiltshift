"""Oelbermann store. Local x follows Greene toward Broome."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="57–63 Greene Street", at=[-74.00129602, 40.72310883],
             angle=57.25341, group="building", view=[-.13,-13,14,20,43,-48],
             detail=55, replace=[[0,0,4,4]])

F = -16.185
C = -.134
B = 11.45
clay = brick("b7624c")
common = brick("995847")
buff = "ddc7a6"
edge = "f3e2c7"
shade = "96765c"
sash = "e2dac7"
iron = metal("4a4843")


def build(m):
    box = m.box
    near = m.detail
    # Frontage and both rear shoulders, retaining the skew on the lot lines.
    m.prism([(-15.227,F),(14.958,F),(14.964,B),(-15.221,B)],
            0,25.9,common,cap="d1c7b5")
    m.prism([(-15.221,B),(14.964,B),(14.965,12.551),(9.721,12.551),
             (9.723,18.458),(-7.486,18.458),(-7.488,12.551),(-15.221,12.551)],
            0,5.7,common,cap="857e72")

    def ledge(x,z,w,h,out,color):
        box(x,F-out/2,z,w,out,h,color)

    def panel(x,z,w,h,out,color):
        l,r,y = x-w/2,x+w/2,F-out
        m.quad((l,y,z),(r,y,z),(r,y,z+h),(l,y,z+h),color)

    def disk(x,z,r,d):
        def pt(i):
            return x+r*cos(i*pi/4),F-d,z+r*sin(i*pi/4)
        for i in range(8):
            m.tri((x,F-d,z),pt(i),pt(i+1),edge)

    # The center and terminal bays project past paired intermediate bays.
    bays = [C+i*3.24 for i in range(-4,5)]
    piers = [C+i*3.24 for i in (-4.5,-3.5,-2.5,-1.5,-.5,.5,1.5,2.5,3.5,4.5)]
    floors = [(5.95,3.28),(10.42,2.9),(14.59,2.81),(18.55,2.67),(22.74,2.23)]
    for i,x in enumerate(piers):
        w = 1.14 if i in (0,1,3,6,8,9) else .88
        ledge(x,5.2,w,20.15,.32,clay)
        if i not in (2,7):
            ledge(x,0,w,5.2,.42,clay)
            ledge(x,0,w+.08,.86,.48,sash)
            for z in (1.52,2.46,3.57,4.68):
                panel(x,z,w+.1,.24 if z==2.46 else .16,.49,buff)
        if near:
            for j,(s,h) in enumerate(floors):
                panel(x,s+h*.46,w+.09,.16,.39,buff)
                ledge(x,s-.18,w+.12,.26,.44,edge)
                ledge(x,s+h+.03,w+.1,.39,.42,buff)
                ledge(x,s+h+.42,w+.18,.1,.51,edge)
                if j in (1,3):
                    for dx in (-.21,.21):
                        disk(x+dx,s+h+.22,.135,.45)
                else:
                    disk(x,s+h+.22,.17,.45)

    for z,h,d,color in [(5.05,.45,.52,buff),(5.5,.14,.66,edge),
                        (9.53,.36,.36,buff),(9.89,.17,.54,edge),
                        (13.83,.44,.32,buff),(14.27,.15,.48,edge),
                        (17.7,.43,.39,buff),(18.13,.14,.53,edge),
                        (21.56,.43,.53,shade),(21.99,.27,.78,buff),
                        (22.26,.13,.84,edge),(25.32,.78,.37,buff),
                        (26.1,.13,.5,edge)]:
        ledge(C,z,30.13,h,d,color)

    for i,x in enumerate(bays):
        split = i in (1,2,6,7)
        if i in (1,6):
            # Three shop lights fit beneath each pair of loft windows.
            for dx in (.53,2.71):
                ledge(x+dx,0,.49,5.05,.41,sash)
                ledge(x+dx,0,.62,.84,.47,buff)
                ledge(x+dx,4.62,.63,.42,.49,buff)
        if i not in (2,7):
            for dx in ([-.56,1.62,3.8] if split else [0]):
                u = x+dx
                door = dx==1.62 or i in (3,5,8)
                w = 1.64 if split else 2.14
                ledge(u,0,w+.2,5.04,.09,sash)
                panel(u,.37 if door else 1,w,3.39 if door else 2.76,.13,
                      room_window("3e5055",u,F,1))
                panel(u,3.96,w,.95,.13,glass("34444b"))
                if door:
                    ledge(u,.28,.11,3.55,.17,sash)
                    ledge(u,0,w+.08,.19,.57,iron)
                    if near:
                        for a in (-.13,.13):
                            ledge(u+a,1.21,.038,.47,.2,shade)
        for j,(s,h) in enumerate(floors):
            arch = j in (1,3)
            pane = room_window(("4c626b","607682","455861")[(i+2*j)%3],x,F,s)
            panel(x,s-.11,2.42,h+.25,.07,buff)
            panel(x,s,2.12,h,.11,pane)
            if arch:
                for k in range(-3,3):
                    a,b = k/3,(k+1)/3
                    l,r = x+a*1.06,x+b*1.06
                    t,v = s+h+.22*(1-a*a),s+h+.22*(1-b*b)
                    m.quad((l,F-.11,s+h),(r,F-.11,s+h),(r,F-.11,v),(l,F-.11,t),pane)
                    m.quad((l,F-.15,t),(r,F-.15,v),(r,F-.15,s+h+.39),
                           (l,F-.15,s+h+.39),buff)
            panel(x,s-.13,2.36,.13,.24,edge)
            panel(x,s+h*.48,2.13,.073,.16,sash)
            if near:
                panel(x,s,.053,h+(.22 if arch else 0),.17,sash)
                for a in (-1.09,1.09):
                    panel(x+a,s,.075,h,.15,sash)
                panel(x,s+h+.4,2.24,.1,.39,edge)
                if i in (3,5):
                    side = 1 if i==3 else -1
                    m.beam((x-side*1.3,F-.54,s+1),(x-side*.25,F-.58,s+.57),.035,sash)
            # Rear courtyard lights are inferred.
            y = B+.045
            m.quad((x+.8,y,s),(x-.8,y,s),(x-.8,y,s+h-.32),(x+.8,y,s+h-.32),
                   room_window("44585e",x,B,s))
            if near:
                box(x,B+.07,s-.09,1.86,.15,.11,buff)
                box(x,B+.075,s+h*.47,1.62,.07,.075,shade)

    if near:
        for i in range(56):
            ledge(C+(i-27.5)*.53,21.53,.2,.42,.68,buff)
    # Segmental hoods and three raised parapet crests.
    for x in (bays[0],bays[8]):
        for i in range(-6,6):
            a,b = i/6,(i+1)/6
            l,r = x+a*1.65,x+b*1.65
            t,v = 22.34+.57*(1-a*a),22.34+.57*(1-b*b)
            m.quad((l,F-.81,22.31),(r,F-.81,22.31),(r,F-.81,v),(l,F-.81,t),buff)
            if near:
                m.quad((l,F-.82,t),(r,F-.82,v),(r,F-.82,v+.09),(l,F-.82,t+.09),edge)
    for x,w,rise in ((C,10.8,.93),(bays[0],4.14,.44),(bays[8],4.14,.44)):
        for sign in (-1,1):
            p = x+sign*w/2
            m.tri((p,F-.37,26.23),(x,F-.37,26.23),(x,F-.37,26.23+rise),buff)
            m.beam((p,F-.4,26.23),(x,F-.4,26.23+rise),.095,edge)
        disk(x,26.19+rise,.29,.48)
    for sign in (-1,1):
        box(C+sign*14.95,-2.38,25.9,.24,27.59,.41,"978574")
    box(C,B-.15,25.9,29.6,.3,.38,"978574")

    # Roof access at the Broome end and the shared terrace.
    m.prism([(11.19,-12.07),(14.96,-12.07),(14.96,-4.29),
             (12.43,-4.29),(12.43,-9.69),(11.19,-9.69)],
            25.9,29.4,"9a8a78",cap="d5cfbc")
    box(12.39,-6.5,26,.1,1.4,2.2,iron)
    # Dark low dividers leave an open cross-walk through the planters.
    for x,y,side in [(-6,6,-1),(2,6,-1),(8,6,1),(-7,-6,1),(5,-6,-1)]:
        box(x,y,25.9,.24,7,.65,iron)
        box(x+side*2.12,y-3.38,25.9,4,.24,.65,iron)
    for x,y in [(-10,5),(-3,-6),(5,5),(10,-6)]:
        box(x,y,25.9,3.6,5,.44,"837966")
        box(x,y,26.34,3.33,4.78,.16,metal("b2b0a2"))
        if near:
            for j in range(5):
                box(x,y+(j-2)*.89,26.5,3.42,.065,.07,sash)
    for x in (-8,-1,6):
        box(x,0,25.9,3.4,2,.48,iron)
        box(x,0,26.38,3.23,1.86,.28,"576449")
        if near:
            for dx in (-.76,.76):
                m.column(x+dx,0,26.66,.57,.23,"758258",7)
    for x in (-12,-9,-6,3,6):
        box(x,-13.5,25.9,2.48,1.45,.91,metal("96968e"))
        if near:
            for dx in (-.61,.61):
                m.column(x+dx,-13.5,26.81,.46,.09,iron,10)
    for x in (-13,1,10):
        box(x,8.8,25.9,2,1.08,.5,"aa8b68")
        box(x,9.25,26.4,2,.18,.45,"c7ad8c")
