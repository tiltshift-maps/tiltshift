from math import pi, sin, cos
from art import brick, ashlar, room_window, metal, glass

PLACE = dict(name="464–466 Fulton Street", group="building",
             at=[-73.98456823, 40.69011902], angle=-26.60969,
             view=[0, 5, 11, 19.85, 57, -139], frame=350,
             replace=[[0, 0, 2, 2]])

cream = ashlar("eee1ca")
stone = "d8c5aa"
light = "fff0d6"
shadow = "a68e72"
iron = metal("303034")
zinc = metal("838482")
silver = metal("d5d4cc")
slate = "5a5553"
front = 10.841


def build(m):
    # The slight skew is real. Fulton is the north edge in this frame.
    ring = [(-5.886,-10.841),(5.899,-10.841),(5.887,front),(-5.899,front)]
    # Two shop recesses, with the wider entrance on the Elm Place side.
    base = ring[:3] + [(3.32,front),(3.32,9.81),(.74,9.81),(.74,front),
                      (-3.48,front),(-3.48,10.21),(-4.76,10.21),(-4.76,front),ring[3]]
    m.prism(base, 0, 3.63, slate, cap=False)
    m.prism(ring, 3.63, 21.4, brick("ac7761"), cap="d6d2c9", bottom=True)
    b = m.box

    # Front elements specified by their exposed plane and back plane.
    def face(x,z,w,h,t,edge,back=0):
        b(x,front+(edge+back)/2,z,w,edge-back,h,t)

    for x,w,setback in [(2.03,2.58,1.031),(-4.12,1.28,.631)]:
        b(x,front-setback-.003,.03,w-.04,.07,3.55,glass("42535a"))
        b(x,front-setback+.04,2.55,w,.08,.12,silver)
        b(x,front-setback+.1,0,w,.13,.07,zinc)
        if m.detail:
            b(x,front-setback+.04,.09,.07,.08,2.46,silver)
            for side in (-1,1):
                b(x+side*.13,front-setback+.08,.95,.04,.095,.62,silver)
                b(x+side*(w/2-.05),front-setback/2,.03,.09,setback,3.51,iron)
    for x,w in [(4.54,2.32),(-.5,2.32),(-2.68,1.35),(-5.27,.9)]:
        face(x,.16,w,3.45,silver,.09)
        face(x,.48,w-.14,2.07,glass("47626b"),.12,.08)
        face(x,2.63,w-.14,.9,glass("6e8586"),.12,.08)
        if m.detail:
            face(x,.25,w-.18,.47,light,.15,.09)
            face(x,2.52,w,.1,silver,.16,.12)
    face(1.98,3.63,7.78,1.23,metal("474749"),.31)
    face(1.98,4.86,7.78,3.84,"383338",.21)
    face(1.98,5.08,7.34,3.4,"724f59",.24,.2)
    face(-3.905,3.63,3.99,5.07,"ded1bd",.26)
    face(-3.9,4.21,3.45,1.48,"ccbaa4",.31,.25)
    face(0,8.7,11.76,.25,shadow,.36)

    # Three paired lights per storey. Continuous fluted piers span both tiers.
    face(0,8.95,11.76,12.45,cream,.07)
    for x in (-3.65,0,3.65):
        for z in (9.35,13.44):
            face(x,z,2.93,3.18,iron,.14,.06)
            for side in (-1,1):
                s=x+side*.69
                face(s,z+.13,1.29,2.32,room_window("354453",s,front,z),.18,.13)
                face(s,z+2.45,1.29,.55,glass("756e62"),.21,.13)
                if m.detail:
                    face(s,z+2.36,1.34,.09,iron,.24,.13)
            face(x,z-.14,3.04,.14,stone,.33,.06)
        face(x,12.59,2.98,.61,stone,.15,.07)
        if m.detail:
            for dx in (-.86,.86):
                face(x+dx,12.68,1.05,.42,"bca68b",.18,.14)
            # Concentric relief with a continuous return to the spandrel.
            rings = []
            for radius,depth in [(.29,.15),(.29,.21),(.205,.21),(.145,.25)]:
                rings.append([(x+radius*cos(i*pi/6), front+depth,
                               12.89+radius*sin(i*pi/6)) for i in range(12)])
            for i in range(12):
                j=(i+1)%12
                for a,border,color in zip(rings,rings[1:],(stone,light,shadow)):
                    m.quad(a[i],border[i],border[j],a[j],color)
                m.tri(rings[-1][i],(x,front+.25,12.89),rings[-1][j],cream)
        face(x,18.71,3.12,1.91,shadow,.14,.07)
        face(x,18.77,2.91,1.62,"d2c5b3",.17,.13)
        if m.detail:
            face(x,18.78,.065,1.6,stone,.21,.17)
    for x in (-5.445,-1.825,1.825,5.445):
        face(x,9.10,.64,7.11,stone,.36,.05)
        face(x,16.21,.78,.4,cream,.44,.06)
        face(x,16.61,.88,.21,light,.51,.06)
        if m.detail:
            for j in range(-2,3):
                face(x+j*.12,9.10,.065,7.08,cream,.405,.36)
            for j in (-1,0,1):
                face(x+j*.235,16.29,.13,.28,shadow,.49,.44)
    for z,h,d,c in [(16.82,.18,.44,stone),(17,.73,.24,cream),
                    (17.73,.16,.42,stone),(18.27,.23,.74,stone),
                    (18.5,.17,.83,light),(20.62,.18,.34,stone),
                    (21.19,.29,.44,light)]:
        face(0,z,11.76,h,c,d,.05)
    for j in range(-12,13):
        face(j*.46,17.89,.21,.38,cream,.63,.06)
        if m.detail:
            face(j*.46,17.7,.13,.18,light,.5,.42)
            face(j*.46,18.14,.29,.13,light,.68,.63)
    # Shallow iron guard above the display field.
    face(0,8.95,10.74,.15,zinc,.75,.06)
    for j in range(-12,13,1 if m.detail else 3):
        b(j*.44,front+.68,9.1,.055,.06,.84,iron)
    b(0,front+.68,9.94,10.66,.1,.085,iron)
    for x in (-5.28,5.28):
        face(x,9.94,.07,.085,iron,.63,.06)

    # Estimated service elevation.
    for z in (5.4,9.55,13.6,17.65):
        for x in (-4,-1.44,1.44,4):
            b(x,-10.88,z,1.36,.1,2.23,room_window("50575a",x,-10.84,z))
            if m.detail:
                b(x,-10.96,z-.13,1.59,.26,.13,stone)
                b(x,-10.94,z+1.18,1.39,.08,.09,iron)
                b(x,-10.94,z,.065,.07,2.23,iron)

    # Registered CityGML step, membrane curbs and paired rear plant.
    b(3.11,-9.79,21.4,5.54,2.09,2.2,brick("865f50"),top="999b97")
    for x in (-5.77,5.76):
        b(x,1.06,21.4,.21,19.56,.36,stone)
    b(0,10.71,21.4,11.74,.24,.52,cream)
    b(-2.77,-10.7,21.4,6.18,.22,.31,stone)
    for x,y,w,d in [(-2.66,5.91,3.15,2.47),(2.38,5.91,3.5,2.47),(0,-3.5,4.73,2.52)]:
        b(x,y,21.4,w,d,.17,"a59e94",top="e4dfd7")
        if m.detail:
            for dx in (-1,1):
                b(x+dx*(w/2-.06),y,21.57,.11,d,.07,silver)
    for x,y,w,d,h in [(-3.85,-9.25,2.98,1.72,1.41),(-4.7,-7.45,1.44,1.13,.86)]:
        b(x,y,21.4,w,d,h,zinc,top=silver)
        if m.detail:
            for dx in (-.24,.24):
                m.column(x+dx*w,y,21.4+h,d*.27,.09,iron,12)
                m.column(x+dx*w,y,21.49+h,d*.12,.05,zinc,8)
            for j in range(4):
                b(x,y+d/2,21.61+j*.14,w*.8,.07,.065,slate)
    if m.detail:
        for j in range(-5,6):
            b(0,j*1.42,21.4,11.29,.044,.027,"bfbcb4")
