"""27 Grove Street. X follows the row towards Bleecker."""
from art import brick, metal, glass, room_window

PLACE = dict(name="27 Grove Street", group="building", at=[-74.0050181, 40.73277818],
             angle=23.79, replace=[[0, 0, 1, 1]], view=[-.38, -7.6, 7, 20.65, 49, -39],
             frame=350)

F = -9.526
L = -3.737
R = 2.947
BACK = 11.651
# Follow both planes of 29's registered party wall, then recover the wing.
PLAN = [(L,F),(R,F),(2.946,2.877),(2.92,5.143),(3.193,5.143),
        (3.194,BACK),(-.703,BACK),(-.703,5.738),(-3.735,5.738)]
RED = brick("ae5d46")
HEAD = brick("964937")
IRON = metal("383637")
STONE = "ae9380"
CAP = "c4b6a4"
ROOF = "87827d"


def build(m):
    def block(x,y,z,w,d,h,c):
        assert min(w,d,h) > 0
        m.box(x,y,z,w,d,h,c)

    # Deep square entrance and flush brick apron below the first sill course.
    recess = [PLAN[0],(1.03,F),(1.03,F+.53),(2.51,F+.53),(2.51,F),*PLAN[1:]]
    m.prism(recess,0,2.78,brick("a95a43"),cap=False)
    m.prism(PLAN,2.78,14.23,RED,cap=ROOF,bottom=True)
    block(-.395,F-.045,3.36,6.68,.14,.095,STONE)
    block(1.77,F-.12,0,1.57,1.04,.16,"94857a")
    block(1.77,F+.22,.16,1.49,.59,.15,STONE)
    block(1.77,F+.48,.31,1.47,.12,2.47,IRON)
    block(1.77,F+.40,.35,1.04,.075,2.04,metal("49322b"))
    block(1.77,F+.397,2.46,1.14,.06,.25,glass("546060"))
    block(1.77,F-.095,2.78,1.87,.27,.18,"73554a")
    if m.detail:
        block(1.77,F+.35,.97,.81,.05,1.27,glass("44545a"))
        block(1.77,F+.35,.49,.79,.05,.33,"604234")
        block(2.16,F+.303,1.16,.055,.07,.32,metal("c59c63"))
        for x in (.81,2.73):
            block(x,F-.075,2.26,.16,.19,.33,IRON)
            block(x,F-.18,2.31,.126,.06,.22,"f3deaf")

    def sash(x,y,z,w,h,side,front=False):
        assert w > .23 and h > .32
        tint = room_window("59717e",x,y,z)
        block(x,y+side*.023,z,w,.078,h,IRON)
        block(x,y+side*.069,z+.085,w-.145,.035,h-.17,tint)
        block(x,y+side*.052,z-.09,w+.13,.18,.09,STONE)
        if m.detail:
            block(x,y+side*.1,z+h*.5,w-.09,.047,.065,"a79f92")
            for dx in (-1,1):
                block(x+dx*(w/2-.059),y+side*.091,z+.05,.049,.028,h-.10,"938980")
        if front and z > 3:
            block(x,F-.034,z+h,w+.29,.095,.23,HEAD)
            if m.detail:
                for i in range(-6,7):
                    block(x+i*.104,F-.086,z+h+.012,.091,.027,.21,RED)

    bays = (-2.51,-.39,1.73)
    for floor,z in enumerate((.94,3.46,7.02,10.52)):
        h = (1.29,1.85,1.77,1.68)[floor]
        for i,x in enumerate(bays):
            if not floor and i==2:
                continue
            sash(x,F,z,1.07,h,-1,True)
            if (floor,i) in ((1,0),(1,2),(3,2)):
                block(x,F-.225,z+.06,.79,.42,.41,metal("afa99e"))
                block(x,F-.44,z+.11,.65,.032,.29,"555556")
                if m.detail:
                    for j in range(4):
                        block(x,F-.465,z+.14+j*.064,.62,.03,.022,"99958f")
        for x in (.23,2.17):
            sash(x,BACK,z,.99,h,1)
        sash(-2.27,5.738,z,1,h,1)

    # Low planted areaway wall, pickets and open approach to entry.
    block(-1.36,F-1.19,0,4.4,.24,.42,HEAD)
    block(-1.36,F-1.19,.42,4.46,.29,.075,STONE)
    for z in (.58,1.19):
        block(-1.36,F-1.19,z,4.39,.055,.052,IRON)
    count = 29 if m.detail else 10
    for k in range(count+1):
        block(-3.53+4.34*k/count,F-1.19,.495,.043,.043,.82,IRON)
    if m.detail:
        for x in (-3.53,.81):
            block(x,F-.59,1.19,.055,1.21,.052,IRON)
            for i in range(1,8):
                block(x,F-i*.15,0,.04,.04,1.30,IRON)

    # Shallow corbelling below the thin coping.
    block(-.395,F+.052,14.23,6.67,.225,.39,RED)
    block(-.395,F+.029,14.62,6.68,.31,.102,CAP)
    if m.detail:
        block(-.395,F-.048,14.26,6.65,.105,.09,HEAD)
        for i in range(24):
            block(-3.545+i*.274,F-.04,14.11,.135,.113,.16,HEAD)
    for x,y,d in ((-3.644,-1.81,15.08),(2.815,-2.12,14.46),
                  (-.613,8.655,5.99),(3.101,8.47,6.36)):
        block(x,y,14.23,.17,d,.21,HEAD)
        block(x,y,14.44,.18,d,.065,STONE)
    block(1.245,11.56,14.23,3.52,.18,.22,STONE)
    block(-2.216,5.65,14.23,2.84,.17,.22,STONE)

    # Roof lights in low curbs and a cluster of vents on the weathered roof.
    for x,y,w,d in ((-1.91,-7.6,2.13,1.48),(1.02,-7.12,1.32,2.26),
                    (-1.82,-1.37,1.64,1.84)):
        block(x,y,14.23,w,d,.22,metal("655e58"))
        block(x,y,14.45,w-.13,d-.13,.095,glass("7c9194"))
        if m.detail:
            for i in (-1,0,1):
                block(x+i*w*.224,y,14.545,.044,d-.11,.043,CAP)
    for x,y in ((1.72,-3.6),(-.43,-4.28),(.54,.9),(1.22,7.6)):
        block(x,y,14.23,.54,.59,.13,"68625d")
        m.column(x,y,14.36,.127,.55,IRON,8)
        m.column(x,y,14.91,.19,.088,metal("aca49b"),8)
    block(-2.86,2.23,14.23,1.25,2.02,.64,brick("876559"))
    block(-2.86,2.23,14.87,1.34,2.11,.095,"b7ab99")
