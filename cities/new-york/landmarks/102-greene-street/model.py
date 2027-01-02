"""Greene Street, facing into the lot. Local +x runs toward Spring."""
from art import brick, glass, metal, room_window, window

F = -14.24186
BACK = -3.77573
PLACE = dict(name="102 Greene Street", group="building",
             at=[-73.99964283, 40.72430162], angle=-122.678094,
             view=[0, -13.9, 10.35, 21.86, 28, 128], frame=320,
             replace=[[0, 0, 2, 2]])

ivory, pearl, shade = "f2ebe0", "fff8eb", "c1b6aa"
bronze, iron = metal("77503c"), metal("413934")


def build(m):
    box = m.box
    fine = m.detail
    wall = brick("987464")
    # Retain the two survey split points near the service yard.
    ring = [(-3.78034, F), (3.77424, F), (3.77938, 11.68564),
            (3.77993, 14.24187), (-3.77464, 14.24187), (BACK, 8.85397)]
    m.prism(ring, 0, 6.3, wall, "918981")
    m.prism([*ring[:2], (3.77928, 11.3), (-3.77524, 11.3), ring[-1]],
            6.3, 15.06, wall, "bbaa98")
    # Outward distances start at the original street plane.
    def front(x, z, w, h, out, paint, start=0):
        box(x, F-(out+start)/2, z, w, out-start, h, paint)

    front(0, 0, 7.52, 15.06, .08, ivory)
    for x in (-2.13, 2.13):
        front(x, .56, 1.65, 3.92, .15, bronze, .08)
        front(x, .66, 1.48, 3.71, .18, window("876248"), .15)
        front(x, 3.01, 1.57, .11, .22, ivory, .18)
        front(x, .48, 1.86, .14, .29, pearl, .08)
        front(x, 0, 1.85, .15, .68, iron, .08)
        front(x, .15, 1.85, .14, .44, iron, .08)
        # Sloping fabric and a short hem above each display.
        a, b = x-.86, x+.86
        m.quad((a,F-1,3.49),(b,F-1,3.49),(b,F-.13,4.43),(a,F-.13,4.43),pearl)
        front(x, 3.33, 1.72, .17, 1.02, ivory, .95)
        if fine:
            for p in (a,b):
                m.beam((p,F-.08,3.1),(p,F-.99,3.48),.025,bronze)
    front(0, 0, 1.82, 4.51, .12, iron, .08)
    front(0, .06, 1.58, 3.84, .15, glass("503833"), .12)
    front(0, 0, .085, 3, .23, bronze, .15)
    front(0, 2.94, 1.64, .12, .24, bronze, .15)
    if fine:
        for x in (-.15,.15):
            front(x, .83, .04, 1, .27, metal("c79250"), .15)

    for z,h in ((0,4.52),(5.58,4.26),(10.46,3.7)):
        for sign in (-1,1):
            x = sign*3.42
            front(x,z,.67,h,.30,ivory,.08)
            front(x,z,.69,.27,.39,shade,.30)
            front(x,z+h-.25,.71,.25,.41,pearl,.30)
            if fine:
                front(x,z+1.47,.41,h-2,.33,shade,.30)
                front(x,z+1.53,.32,h-2.13,.36,ivory,.33)
                for j in range(-3,4):
                    front(x+.072*j,z+.32,.036,.97,.35,pearl,.30)
                m.beam((x,F-.08,z+h+.23),(x,F-.24,z+h+.23),.13,shade,10)
            x = sign*1.07
            m.column(x,F-.21,z,.217,h,ivory,12 if fine else 6,upper=.175)
            for dz,r,t in ((0,.27,.23),(h-.24,.28,.24)):
                front(x,z+dz,2*r,t,.49,pearl,.08)
            if fine:
                for dz in (.26,1.29,h-.34):
                    m.column(x,F-.21,z+dz,.239,.08,shade,12)

    for z,h in ((6.0,3.48),(10.73,3.07)):
        for i,x in enumerate((-2.14,0,2.14)):
            front(x,z-.1,1.68,h+.20,.146,shade,.08)
            tint = room_window(("5f6c73","475763","687272")[i],x,F-.17,z)
            front(x,z,1.49,h,.17,tint,.146)
            front(x,z+h*.48,1.52,.085,.225,ivory,.17)
            front(x,z-.18,1.75,.13,.288,pearl,.08)
            if fine:
                front(x,z,.042,h,.205,ivory,.17)
                for dx in (-.795,.795):
                    front(x+dx,z,.067,h,.21,ivory,.146)

    # Two belt courses, then six recessed panels between paired end consoles.
    for z in (5.22,10.09):
        front(0,z,7.5,.14,.36,shade,.08)
        front(0,z+.14,7.54,.21,.52,ivory,.08)
        if fine:
            front(0,z+.35,7.54,.065,.57,pearl,.08)
    for j in range(17):
        front((j-8)*.417,5.015,.184,.205,.311,pearl,.08)
    front(0,14.61,7.53,.17,.39,shade,.08)
    front(0,14.78,7.54,.81,.33,ivory,.08)
    for j in range(6):
        x = (j-2.5)*1.09
        front(x,14.9,.79,.4,.36,shade,.33)
        if fine:
            front(x,14.97,.65,.26,.41,ivory,.36)
    for j in range(-3,4):
        x = j*1.09
        front(x,14.74,.32 if abs(j)==3 else .20,.85,.58,ivory,.33)
        if fine:
            front(x,15.24,.26,.31,.73,pearl,.58)
    if fine:
        for j in range(-19,20):
            front(j*.19,15.43,.097,.16,.479,pearl,.33)
    front(0,15.59,7.54,.22,.81,ivory,-.24)
    front(0,15.81,7.54,.1,.89,pearl,-.28)

    # Garden facing Greene, with a set-back room and service roof behind.
    for s in (-1,1):
        box(s*3.63,-1.47,15.06,.25,25.54,1.24,wall,top="b7aea1")
        box(s*3,-8.64,15.06,.82,9.9,.61,"dfcfb6")
        for j in range(9):
            y = -12.8+j*1.07
            m.column(s*3,y,15.67,.49,1.48 if j%4==0 else .67,
                     ("425840","627449","596847")[j%3],7 if fine else 5,upper=.24)
    box(0,-13.88,15.06,7,.65,.94,ivory)
    box(0,-13.85,16,6.82,.54,.37,"506342")
    if fine:
        for y in (-11,-8):
            m.column(.6,y,15.06,.16,.64,bronze)
            m.column(.6,y,15.7,.55,.08,pearl)
            for x in (-.35,1.55):
                box(x,y,15.06,.7,.77,.43,"cba480")
                box(x,y+.33,15.49,.7,.12,.46,"ede0c9")
    box(0,3.8,15.06,6.98,14.8,3.61,iron,top="928e86")
    for x in (-2.38,-.8,.8,2.38):
        box(x,-3.64,15.18,1.46,.08,3.09,room_window("56676c",x,-3.6,15.18))
    box(0,-3.77,18.37,6.98,.52,.22,bronze)
    for x in (-1.65,1.65):
        box(x,3.9,18.67,1.45,6.2,.31,iron)
        for j in range(4):
            y = 1.68+j*1.48
            box(x,y,18.98,1.31,1.34,.81,"b8b6ab")
            if fine:
                m.column(x,y,19.79,.49,.06,iron,10)
                m.column(x,y,19.85,.14,.06,"a3a39b",8)
    box(0,9.32,18.67,5.75,2.79,1.31,"736c64",top="ada9a0")
    for z in (7.34,11.63):
        for x in (-2.2,0,2.2):
            box(x,11.355,z,1.43,.11,2.5,room_window("52616a",x,11.3,z))
            if fine:
                box(x,11.42,z+1.21,1.48,.09,.09,iron)
                box(x,11.43,z-.15,1.67,.27,.15,shade)
    box(0,12.77,6.3,4.9,2.21,.35,iron,top=glass("789197"))
    if fine:
        for j in range(-3,4):
            box(j*.68,12.77,6.65,.07,2.21,.06,bronze)
