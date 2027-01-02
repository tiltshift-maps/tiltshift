"""The narrow Italianate house with stacked restaurants on East 17th."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="9 East 17th Street", group="building",
             at=[-73.991283, 40.73773274], angle=-28.9,
             view=[0, -9.5, 7.25, 21.04, 37, 25], frame=320, detail=52,
             replace=[[0, 0, 3, 4]])

iron = metal("343237")
sash = "473932"
stone = "d8bfa1"
cream = "eed9b8"
clay = brick("a45540")
edge = metal("615049")
front = -10.692


def build(m):
    b = m.box
    b(0, 0, 0, 7.818, 21.384, 16.35, clay, top="807977")

    # Front relief measured out from the brick face.
    def trim(x, z, w, h, projection, paint):
        b(x, front-projection/2+.01, z, w, projection+.02, h, paint)

    def pane(x, z, w, h, paint, out=.11, side=-1):
        y = side*(10.692+out)
        a, c = x+side*w/2, x-side*w/2
        m.quad((a,y,z), (c,y,z), (c,y,z+h), (a,y,z+h), paint)

    for row, (z, h) in enumerate(((6.75, 2.71), (10.3, 2.51), (13.65, 1.93))):
        for x in (-2.32, 0, 2.32):
            tint = room_window("51616b", x, -10.69, z)
            trim(x, z-.04, 1.44, h+.08, .08, sash)
            pane(x, z+.055, 1.23, h-.11, tint)
            trim(x, z-.16, 1.68, .15, .25, stone)
            trim(x, z+h+.04, 1.64, .19, .13 if row == 2 else .24, stone)
            if row < 2:
                trim(x, z+h+.23, 1.81, .09, .32, cream)
            else:
                for s in (-1, 1):
                    trim(x+s*.63, z+h-.13, .21, .17, .15, stone)
            if m.detail:
                trim(x, z+h*(.74 if row == 1 else .5), 1.29, .065, .15, sash)
                if row:
                    trim(x, z, .065, h, .16, sash)
                for s in (-1, 1):
                    trim(x+s*.689, z, .065, h, .14, edge)
                trim(x, z-.22, 1.49, .06, .18, "ab8367")
        if row < 2:
            for x,w in ((-3.47,.86),(-1.16,.86),(1.16,.86),(3.47,.86)):
                trim(x,z+1.48,w,.09,.08,stone)

    # Rear garden elevation, plain sash openings.
    for z in (2.94, 6.75, 10.3, 13.65):
        for x in (-2.32, 0, 2.32):
            b(x,10.72,z,1.31,.12,2.13,sash)
            pane(x,z+.09,1.12,1.94,room_window("54626a",x,10.69,z),side=1)
            if m.detail:
                b(x,10.78,z-.12,1.48,.26,.12,stone)
                b(x,10.76,z+1,.16+1,.19,.07,sash)

    # Two shopfronts, a shallow stone arch over the separate stair door.
    trim(-1,0,4.92,5.48,.09,iron)
    for x,w in ((-3.63,.55),(1.76,.55),(3.66,.47)):
        trim(x,0,w,1.9,.14,stone)
        for z in (2.21,3.05,3.89,4.73):
            trim(x,z,w,.115,.065,stone)
    trim(-1,5.48,5.02,.31,.19,cream)
    trim(2.71,2,1.36,3.13,.085,"6c4331")
    pane(2.71,2.16,1.09,2.08,glass("624f42"))
    trim(2.71,4.29,1.36,.12,.14,sash)
    for i in range(9):
        trim(2.71+(i-4)*.19,5.12+.17*(1-((i-4)/4)**2),.19,.27,.18,stone)
    for x in (1.83,3.59):
        trim(x,4.86,.28,.36,.21,"924334")
        trim(x,5.22,.34,.44,.27,clay)
    for x in (-2.54,-1,.54):
        pane(x,.02,1.46,1.82,window("795b42") if x == -2.54 else glass("524d49"),.12)
    for x in (-1.87,-1,-.13):
        pane(x,2.89,.81,2.19,window("795437"),.12)
    trim(-1,2.78,2.8,.1,.24,edge)
    trim(-1,4.64,2.65,.075,.16,iron)
    if m.detail:
        for x in (-3.32,-1.77,-.23,1.32):
            trim(x,0,.055,1.91,.17,iron)
        for x in (-2.95,.95):
            for i in range(-5,6):
                trim(x+i*.096,2.76,.045,2.15,.13,edge)
        trim(2.71,2.1,.06,2.16,.15,sash)
        trim(2.71,4.53,.2,.28,.32,"ffdc94")

    for z, depth, color in ((2.24,.78,"503835"),(4.99,1.08,"392f36")):
        b(-1,front-depth/2,z,5.04,depth,.33,color)
        if m.detail:
            b(-1,front-depth,z+.29,5.06,.07,.045,stone)

    # Raised iron stoop and guard at the basement areaway.
    for i in range(10):
        b(2.71,front-2.47+i*.26,0,1.46,.26,.2*(i+1),iron)
        if m.detail:
            b(2.71,front-2.6+i*.26,.2*(i+1)-.04,1.48,.065,.04,edge)
    for x in (2.02,3.4):
        for i in range(10):
            b(x,front-2.47+i*.26,.2*(i+1)-.04,.05,.05,.98,iron)
        m.beam((x,front-2.47,1.12),(x,front-.13,2.92),.05,iron)
    for i in range(13):
        b(-1.68+i*.26,front-1.02,0,.05,.05,1,iron)
    b(-.12,front-1.02,.97,3.24,.08,.07,iron)

    # Corbeled brick frieze, belt and projecting iron crown.
    for i in range(16):
        x = (i-7.5)*.48
        trim(x,5.82,.26,.41,.105,"994837")
        if m.detail:
            trim(x,6.01,.34,.23,.17,clay)
    trim(0,6.24,7.8,.19,.23,edge)
    trim(0,6.43,7.8,.12,.32,stone)
    trim(0,15.88,7.8,.16,.22,edge)
    trim(0,16.04,7.8,.42,.18,"76594b")
    for i in range(10):
        x = (i-4.5)*.81
        trim(x,16.045,.19,.41,.43,edge)
        if m.detail:
            trim(x,16.28,.25,.18,.56,iron)
    trim(0,16.46,7.81,.14,.62,iron)
    trim(0,16.6,7.81,.1,.68,edge)
    if m.detail:
        for i in range(36):
            trim((i-17.5)*.21,15.8,.105,.08,.17,stone)

    for x in (-3.814,3.814):
        b(x,0,16.35,.19,21.384,.35,"946052")
    for y in (-10.59,10.59):
        b(0,y,16.35,7.438,.204,.35,"976956")
    for x,y in ((2.65,6),(-2.6,8)):
        b(x,y,16.35,1.1,1.55,.47,metal("aaa59c"))
        if m.detail:
            m.column(x,y,16.82,.39,.07,iron,12)
            for i in range(-2,3):
                b(x+i*.13,y,16.89,.04,.56,.04,edge)
        else:
            b(x,y,16.82,.72,.72,.11,iron)
