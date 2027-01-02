"""137 Montague. Local south is the shopfront."""
from art import brick, metal, glass, window, room_window

PLACE = dict(name="137 Montague Street", at=[-73.99379135, 40.69485379],
             angle=-19.63453, group="building", view=[0, -5.6, 8.6, 20.38, 62, 42],
             frame=350, replace=[[0, 0, 2, 2]], detail=55)

ivory = brick("e5d6b9")
common = brick("a6624c")
stone = "c6b698"
iron = metal("323841")
rim = metal("65676a")
tar = "67646a"
F = -8.699
R = 8.699


def build(m):
    b = m.box
    # Follow the slight skew of the survey. Leave a deep reveal at the shop.
    ring = [(-3.0345, F), (3.042, F), (3.0345, R), (-3.042, R)]
    for i, (a, c) in enumerate(zip(ring, ring[1:]+ring[:1])):
        z = 5.62 if i == 0 else 0
        m.quad((*a, z), (*c, z), (*c, 17.55), (*a, 17.55), ivory if not i else common)
    m.cap(ring, 17.55, tar)
    for x, edge in [(-2.54, -3.0345), (2.54, 3.042)]:
        l, r = sorted((x, edge))
        m.quad((l,F,0),(r,F,0),(r,F,5.62),(l,F,5.62),ivory)
        m.quad((x,F,0),(x,F+.82,0),(x,F+.82,5.62),(x,F,5.62),stone)
    b(0,F+.87,0,5.08,.1,5.62,"403934")
    b(0,F+.41,5.56,5.08,.82,.06,iron)

    # Raised shop, recessed passage to its left, separate lower display.
    def pane(x, y, z, w, h, color, side=-1):
        b(x,y,z,w,.10,h,iron)
        b(x,y+side*.056,z+.08,w-.14,.026,h-.16,color)
        if m.detail:
            b(x,y+side*.08,z+.052,w-.08,.036,.032,rim)

    for x, w in [(-1.93,1.22),(-.72,1.2),(.65,1.54),(1.98,1.12)]:
        pane(x,F,4.87,w,.69,glass("54646a"))
        if x > -1:
            pane(x,F,2.15,w,2.72,glass("43565f"))
    b(-1.93,F+.39,4.79,1.22,.8,.08,iron)
    b(-1.36,F+.37,1.56,.08,.84,3.23,iron)
    pane(-1.94,F+.76,1.56,1.11,3.23,glass("252d34"))
    b(.61,F,1.37,3.86,.19,.78,iron)
    if m.detail:
        b(.61,F-.11,1.43,3.73,.042,.65,"22252b")
        for z in (1.42,2.1):
            b(.61,F-.135,z,3.78,.045,.035,rim)
        b(-1.58,F+.66,2.46,.045,.08,.51,stone)
    for x,w in [(-1.98,1.12),(-.77,1.3),(.61,1.46),(1.93,1.18)]:
        pane(x,F+.18,-.5,w,1.87,window("826c50") if x == .61 else glass("544f48"))
    b(0,F+.13,1.31,5.08,.33,.06,iron)

    # Open iron stair and guard around the sunken entrance. Ground hides cellar.
    b(-1.92,F-.43,1.4,1.34,.98,.16,rim)
    for j in range(9):
        y = F-1.05-.26*j
        z = 1.56-j*.173
        b(-1.92,y,z-.18,1.34,.26,.18,"727477")
        if m.detail:
            b(-1.92,y-.14,z-.04,1.36,.04,.04,stone)
    for x in (-2.54,-1.30):
        m.beam((x,F-.81,1.44),(x,F-3.2,.01),.088,iron,4)
        m.rail([(x,F,2.49),(x,F-.95,2.49),(x,F-3.22,1.0)],.045,iron,6)
        for j in range(10 if m.detail else 4):
            t = j/(9 if m.detail else 3)
            y = F-.95-2.27*t
            b(x,y,1.36-1.49*t,.045,.045,1.14,iron)
        for d in (.1,.48):
            b(x,F-d,1.54,.05,.05,.96,iron)
    for a,c in [((.14,F-3.19),(2.53,F-3.19)),((2.53,F-3.19),(2.53,F))]:
        m.beam((*a,.91),(*c,.91),.046,iron)
        count = 13 if m.detail else 4
        for j in range(count+1):
            if j == count and a[0] < 1:
                continue
            t = j/count
            b(a[0]+t*(c[0]-a[0]),a[1]+t*(c[1]-a[1]),0,.045,.045,.93,iron)

    # Broad sash triplet then two tiers of narrow divided lights.
    for floor,(z,w,h) in enumerate([(6.43,1.37,2.49),(10.34,1.03,2.12),(13.84,1.03,2.1)]):
        for j,x in enumerate((-1.82,0,1.82)):
            col = window("837569") if (floor,j) in {(1,0),(2,2)} else glass("455563")
            pane(x,F,z,w,h,col)
            b(x,F-.085,z+h*.52,w-.08,.05,.065,iron)
            if floor:
                b(x,F-.045,z-.09,w+.13,.23,.09,stone)
                if m.detail:
                    b(x,F-.09,z+h*.52,.045,.048,h*.48,iron)
                    b(x,F-.092,z+h*.76,w-.09,.046,.04,iron)
            if m.detail:
                b(x,F-.015,z+h,w+.04,.06,.17,brick("dacaac"))
                for s in (-1,1):
                    b(x+s*(w/2-.035),F-.07,z,.05,.06,h,"292d33")
        if m.detail and floor == 2:
            b(-1.82,F-.22,z,.74,.54,.39,"a69f90")
            for row in range(4):
                b(-1.82,F-.50,z+.06+.075*row,.6,.03,.04,rim)
    for z in (5.56,6.31,9.52,16.52):
        b(0,F-.05,z,5.99 if z>9 else 5.16,.22,.12,stone)
    if m.detail:
        for j in range(42):
            b(-2.46+.12*j,F-.043,6.17,.103,.11,.14,"ddc9a6")
    for x in (-1.82,0,1.82):
        m.rail([(x-.35,F-.05,9.54),(x,F-.05,9.86),(x+.35,F-.05,9.54),
                (x,F-.05,9.22),(x-.35,F-.05,9.54)],.05,stone,4)

    for z in (1.2,4.6,8.2,11.6,14.7):
        for x in (-1.86,0,1.86):
            pane(x,R,z,1,1.83,room_window("4a555c",x,R,z),1)
            if m.detail:
                b(x,R+.08,z+.9,.95,.05,.06,iron)
                b(x,R+.05,z-.1,1.17,.22,.1,stone)

    # Stepped street coping above the flat membrane.
    for w,z,h in [(6.06,17.55,.23),(4.38,17.85,.21),(2.82,18.13,.15)]:
        b(0,F+.14,z,w,.28,h,ivory)
        b(0,F+.14,z+h,w,.37,.07,stone)
    for x in (-2.93,2.93):
        b(x,.14,17.55,.18,17.1,.19,common,top=stone)
    b(0,R-.1,17.55,5.68,.2,.18,common,top=stone)
    b(.53,1.6,17.55,1.57,2.03,.23,rim)
    b(.53,1.6,17.78,1.32,1.78,.08,glass("444952"))
    if m.detail:
        for y in (1.25,1.95):
            b(.53,y,17.86,1.34,.05,.04,rim)
        for j in range(8):
            b(0,-7.6+2*j,17.55,5.68,.035,.018,"787579")
    for x,y in [(-2.55,-5.7),(-2.48,.22),(2.55,6.8)]:
        b(x,y,17.55,.55,.84,.62,brick("926150"))
        b(x,y,18.17,.61,.91,.09,stone)
        if m.detail:
            for d in (-.2,.2):
                m.column(x,y+d,18.26,.13,.08,rim,8,cap="303034")
    for x,y in [(-1.6,5.9),(1.67,-4.7)]:
        m.column(x,y,17.55,.12,.53,rim,8)
        m.column(x,y,18.08,.21,.11,stone,8)
