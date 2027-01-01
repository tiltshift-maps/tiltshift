"""Greene Street loft. Local X runs down the block, Y into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="66 Greene Street", at=[-74.00073276, 40.72302634],
             angle=-122.736, group="building", view=[0, -13.6, 16, 20.48, 48, 79],
             frame=320, detail=52, replace=[[0, 0, 3, 4]])

iron = "eeddbd"
edge = "fff0d1"
shade = "b79e80"
rail = metal("d7c7a8")
sash = metal("574f49")
deck = "766f65"


def build(m):
    b = m.box
    # Keep the intermediate survey points on the long walls.
    plan = [(-3.258,-13.291), (3.257,-13.289), (3.257,-6.215),
            (3.257,13.291), (-3.258,13.289), (-3.258,-7.523)]
    m.prism(plan, 0, 23.07, brick("997363"), cap="c0b7a6")
    b(0,-13.30,0,6.5,.08,23.25,iron)
    for x in (-3.17,3.17):
        b(x,0,23.07,.17,26.56,.35,"a79989")
    b(0,13.19,23.07,6.14,.17,.35,"a79989")

    def face(x,y,z,w,h,c):
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),c)

    def course(z,d,h,c):
        b(0,-13.31-d/2,z,6.49,d,h,c)

    # Raised shop and independent right-hand loft entrance.
    for i in range(3):
        b(0,-13.49-i*.23,.16*(2-i),6.36,.48,.16,"92887c")
    for x in (-2.04,0,2.04):
        face(x,-13.365,.5,1.88,4.05,sash)
        face(x,-13.39,.72,1.68,2.84,glass("34444a"))
        face(x,-13.39,3.75,1.68,.65,glass("536065"))
        b(x,-13.43,3.57,1.85,.11,.15,iron)
        if x != -2.04:
            b(x,-13.43,.52,.11,.12,3.04,iron)
            b(x,-13.43,.52,1.78,.12,.44,iron)
            if m.detail:
                for s in (-1,1):
                    b(x+s*.14,-13.53,1.43,.04,.06,.51,metal("c49755"))
    for x in (-3.06,-1.02,1.02,3.06):
        m.column(x,-13.47,.68,.159,3.7,iron,10,upper=.135)
        for z,r,h in ((.46,.19,.35),(4.26,.185,.23)):
            b(x,-13.47,z,r*2,r*2,h,edge)
    course(4.48,.22,.67,iron)
    course(4.53,.29,.09,edge)
    course(5.07,.44,.17,edge)

    levels = (5.24,10.16,14.63,18.82,22.62)
    for j,(lo,hi) in enumerate(zip(levels,levels[1:])):
        h = hi-lo
        course(hi-.43,.24,.13,shade)
        course(hi-.31,.34,.14,edge)
        course(hi-.17,.21,.17,iron)
        for x in (-3.06,-1.02,1.02,3.06):
            b(x,-13.43,lo,.35,.26,h-.43,iron)
            b(x,-13.47,hi-.97,.39,.3,.2,edge)
            if m.detail:
                b(x,-13.56,lo+.11,.215,.055,h-1.14,"e4ceae")
                b(x,-13.48,hi-1.03,.38,.29,.07,shade)
                b(x,-13.49,hi-.81,.41,.32,.075,shade)
        for k,x in enumerate((-2.04,0,2.04)):
            z = lo+.16
            ph = h-.97
            face(x,-13.36,z-.07,1.7,ph+.16,sash)
            face(x,-13.385,z,1.52,ph,room_window("455460",x,-13.38,z))
            b(x,-13.42,z+ph*.51,1.59,.085,.09,"bfae94")
            if m.detail:
                for dx in (-.255,.255):
                    face(x+dx,-13.44,z,.044,ph,"998b77")
                b(x,-13.48,z-.15,1.73,.31,.1,edge)
                # Cast spandrels with rounded shoulders above each sash.
                for s in (-1,1):
                    a=x+s*.85
                    for y in (-13.41,-13.59):
                        m.quad((a,y,hi-.99),(a-s*.09,y,hi-.8),
                               (a-s*.29,y,hi-.73),(a,y,hi-.73),iron)
                    m.quad((a,-13.41,hi-.99),(a,-13.59,hi-.99),
                           (a-s*.09,-13.59,hi-.8),(a-s*.09,-13.41,hi-.8),shade)
                    m.quad((a-s*.09,-13.41,hi-.8),(a-s*.09,-13.59,hi-.8),
                           (a-s*.29,-13.59,hi-.73),(a-s*.29,-13.41,hi-.73),shade)
            # Rear loft lights and stone lintels.
            b(x,13.315,z+.11,1.29,.08,ph-.21,room_window("495762",x,13.32,z))
            if m.detail:
                b(x,13.38,z+ph-.1,1.5,.19,.15,"c4b09b")
                b(x,13.38,z+.04,1.46,.19,.11,"cfbda5")
                b(x,13.37,z+ph*.5,1.33,.06,.09,sash)
        course(hi-.74,.28,.31,iron)

    for z,d,h,c in ((22.62,.26,.55,iron),(23.17,.51,.11,shade),
                    (23.28,.65,.17,edge),(23.45,.55,.11,iron)):
        course(z,d,h,c)
    for i in range(12):
        x=(i-5.5)*.545
        b(x,-13.68,22.79,.17,.47,.4,iron)
        if m.detail:
            b(x,-13.72,23.06,.23,.49,.11,edge)
            b(x,-13.595,4.87,.15,.26,.2,edge)
            b(x,-13.65,22.63,.12,.24,.17,shade)
    # Offset landings, diagonal flights on the outer edge, return above cornice.
    for j,z in enumerate(levels[:-1]):
        b(.95,-14,z+.04,3.83,1.03,.095,deck)
        b(.95,-14.52,z+.05,3.85,.08,.11,rail)
        b(.95,-14.52,z+1.06,3.85,.06,.065,rail)
        for x in (-.95,2.85):
            b(x,-14,z+1.06,.06,1.08,.065,rail)
            b(x,-14.52,z+.13,.055,.055,.95,rail)
        if m.detail:
            for i in range(1,21):
                b(-.95+i*.181,-14.52,z+.15,.032,.04,.91,rail)
            for x in (-.95,2.85):
                for i in range(1,6):
                    b(x,-14.52+i*.17,z+.14,.035,.035,.93,rail)
        dz=(levels[j+1] if j<3 else 23.96)-z
        for y in (-14.57,-15.14):
            m.beam((2.43,y,z+.13),(.13,y,z+dz+.13),.053,rail,4)
        if m.detail:
            m.beam((2.43,-15.14,z+.92),(.13,-15.14,z+dz+.92),.033,rail,4)
            for i in range(16):
                t=i/16
                b(2.43-2.3*t,-14.85,z+.12+dz*t,.18,.62,.049,rail)
                if i%3==0:
                    b(2.43-2.3*t,-15.14,z+.14+dz*t,.034,.034,.79,rail)
    b(.13,-14.19,24,.73,1.95,.09,rail)
    # Keep the roof return supported at both scales.
    for x in (-.2,.46):
        b(x,-14.19,24.77,.05,1.94,.05,rail)
        for y in ((-15.1,-14.18,-13.3) if m.detail else (-15.1,-13.3)):
            b(x,y,24.08,.05,.05,.69,rail)
    # Folded drop ladder, and two old window units.
    b(-.39,-14.85,5.24,5.71,.57,.1,rail)
    if m.detail:
        for x,z in ((0,8.51),(-2.04,10.36)):
            b(x,-13.63,z,.64,.51,.4,"93887c")
            b(x,-13.9,z+.07,.53,.045,.26,deck)

    # Membrane seams, low rooflights and a rear service curb.
    b(-.54,-2.55,23.07,1.65,2.05,.25,deck)
    b(-.54,-2.55,23.32,1.42,1.82,.07,glass("657278"))
    b(1.7,8.95,23.07,2.25,3.67,.88,"978574")
    b(1.7,8.95,23.95,2.39,3.8,.13,deck)
    for y in (5,6.45):
        b(2.16,y,23.07,1.18,1.14,.62,"aaa69c")
        m.column(2.16,y,23.69,.38,.075,deck,8)
    if m.detail:
        for i in range(16):
            b(0,-12+i*1.58,23.074,6.11,.048,.023,"a79e90")
        for x in (-.83,-.25):
            b(x,-2.55,23.39,.055,1.87,.055,rail)
        for y in (-9,-8,2,10):
            m.column(-2.77,y,23.07,.12,.48,deck,8)
