"""69 Greene. Local x runs up Greene, y into the block."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="69 Greene Street", at=[-74.00102876, 40.72336635],
             angle=57.252915, group="building", replace=[[0, 0, 3, 3]],
             view=[0, -10, 14.2, 20.25, 38, -45], frame=335)

outline = [(-5.7097, -12.6671), (5.7046, -12.6671), (5.7082, 4.5701),
           (5.7099, 12.6674), (-5.7044, 12.6673), (-5.707, .4019)]
cream, bone, reveal = "f6efdb", "dfd6c1", "a49a88"
iron, slate = metal("34343a"), "4d4844"


def build(m):
    box = m.box
    fine = m.detail
    m.prism(outline, -.35, 24.87, brick("ac8570"), "e5e2d7")
    box(0, -12.69, 0, 11.39, .08, 25.3, bone, bottom=False)

    def band(z, depth, height, color):
        box(0, -12.69-depth/2, z, 11.4, depth, height, color)

    def pane(x, y, z, w, h, color):
        a, b = x-w/2, x+w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), color)

    # Double return of the shallow, rounded iron hoods.
    def hood(x, z):
        box(x, -12.89, z+.32, 1.29, .22, .13, cream)
        for side in (-1, 1):
            def pt(i, r):
                a = i*pi/8
                return x+side*(.64+r*cos(a)), -13, z+r*sin(a)
            for i in range(4):
                a,b,c,d = pt(i,.32),pt(i,.45),pt(i+1,.45),pt(i+1,.32)
                m.quad(a,b,c,d,cream)
                m.quad(a,d,(d[0],-12.75,d[2]),(a[0],-12.75,a[2]),reveal)

    bays = [-4.24,-2.12,0,2.12,4.24]
    for side in (-1, 1):
        x = side*5.49
        box(x,-12.8,0,.4,.24,24.84, reveal)
        if fine:
            for j in range(51):
                box(x,-12.94,.42+j*.48,.4,.16,.423,cream)
        box(x,-12.89,0,.42,.34,.52,slate)

    # Raised shop, service panel on left and separate paired doors at right.
    band(0,.28,.48,slate)
    for i,x in enumerate(bays):
        if not i:
            box(x,-12.87,.03,1.97,.3,5.54,"c4bba9")
            continue
        door = i in (2,4)
        sill = .49 if door else 1.35
        pane(x,-12.77,sill,1.75,3.88-sill,glass("30404a"))
        pane(x,-12.77,4.04,1.75,1.48,glass("263644"))
        if door:
            box(x,-12.86,.48,.12,.14,3.42,cream)
            for j in range(3):
                box(x,-13.39+j*.22,j*.16,2 if i==4 else 5.8,.32,.16,slate)
            if fine:
                for s in (-1,1):
                    box(x+s*.15,-12.98,1.45,.047,.09,.64,metal("b49a62"))
        else:
            box(x,-12.84,.56,1.67,.12,.66,reveal)
            box(x,-12.91,.63,1.49,.08,.52,bone)
    for i in range(5):
        x = -3.18+i*2.12
        m.column(x,-12.95,.45,.19,5.2,cream,10)
        m.column(x,-12.95,.45,.235,1.68,bone,10)
        box(x,-12.95,5.47,.5,.52,.22,cream)
    band(5.68,.36,.65,reveal)
    band(6.33,.65,.21,cream)
    if fine:
        for j in range(26):
            box(-5.375+j*.43,-13.13,6.15,.18,.23,.18,bone)

    floors = [(6.54,11.52),(11.52,16.12),(16.12,20.51),(20.51,24.43)]
    for f,(base,end) in enumerate(floors):
        sill, lintel = base+.39, end-.9
        h = lintel-sill
        band(base,.36,.17,cream)
        band(end-.34,.43,.19,reveal)
        band(end-.15,.55,.15,cream)
        for i,x in enumerate(bays):
            blind = not i or (f==0 and i==3)
            pane(x,-12.755,sill-.08,1.86,h+.21,reveal)
            tint = ("455868","556775","394d5a")[(i+2*f)%3]
            pane(x,-12.79,sill,1.69,h,bone if blind else room_window(tint,x,-12.79,sill))
            if fine:
                hood(x,lintel-.14)
                box(x,-12.93,sill-.12,1.94,.33,.12,cream)
                if not blind:
                    for k in (-1,0,1):
                        box(x+k*.42,-12.83,sill,.04,.05,h,bone)
                    for j in range(1,6):
                        box(x,-12.84,sill+h*j/6,1.7,.05,.065 if j==3 else .035,bone)
        for j in range(4):
            x = (j-1.5)*2.12
            m.column(x,-12.93,base+.2,.14,h+.08,cream,8 if fine else 5)
            box(x,-12.93,lintel-.33,.36,.35,.18,cream)
            if fine:
                m.column(x,-12.93,base+.17,.18,.23,bone,8)
                m.column(x,-12.93,lintel-.52,.14,.19,bone,8,upper=.21)

        # Offset balconies and parallel stair runs over middle three bays.
        z = base+.19
        box(.88,-13.61,z,5.42,1.28,.1,iron)
        box(.88,-14.23,z+1.11,5.44,.06,.065,iron)
        for j in range(33 if fine else 9):
            box(-1.81+j*5.38/(32 if fine else 8),-14.22,z+.1,.036,.05,1.02,iron)
        for x in (-1.81,3.57):
            box(x,-13.59,z+1.1,.06,1.26,.06,iron)
            if fine:
                for j in range(1,8):
                    box(x,-14.22+.16*j,z+.1,.04,.04,1,iron)
                m.beam((x,-13,z-.85),(x,-14.17,z),.05,iron)
        if f == 3:
            continue
        rise = end-base
        for y in (-13.42,-14.11):
            for dz,r in ((.1,.092),(1.03,.035)):
                m.beam((-.98,y,z+dz),(2.63,y,z+rise+dz),r,iron)
        if fine:
            for j in range(19):
                x,t = -.98+j*.19,z+.1+rise*j/19
                box(x,-13.76,t,.2,.7,.055,iron)
                box(x,-14.11,t,.037,.04,.95,iron)
    band(24.43,.38,.58,bone)
    band(25.01,.6,.18,cream)
    band(25.19,.8,.21,cream)
    for x in (-5.605,5.605):
        box(x,0,24.87,.19,25.33,.53,"b6ada0")
    box(0,12.55,24.87,11.01,.21,.53,bone)
    box(-3.51,-10.3,24.87,4.34,2.66,3.79,"aaa699")
    box(-3.51,-10.3,28.66,4.38,2.74,.14,"cbc8bc")
    box(-2.46,-8.94,24.87,1.03,.1,2.21,slate)
    for j in range(5):
        x = -.81+j*1.13
        box(x,-11.56,24.87,.86,.93,.67,"a6a49b")
        if fine:
            m.column(x,-11.56,25.54,.29,.04,iron,10)
    if fine:
        for j in range(12):
            box(0,-8+j*1.71,24.87,10.94,.035,.027,"ccc9c2")
    # Secondary elevation facing the mid-block court.
    for base,end in floors:
        for x in bays:
            z = base+.65
            pane(x,12.71,z,-1.32,end-z-.85,room_window("425461",x,12.71,z))
            box(x,12.78,z-.13,1.57,.26,.13,bone)
            if fine:
                box(x,12.76,z,.07,.06,end-z-.85,slate)
                box(x,12.77,(base+end)/2,1.32,.07,.08,slate)
