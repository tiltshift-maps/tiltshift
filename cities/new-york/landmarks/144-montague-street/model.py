"""Montague Street double-height shop bow and brownstone flats."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="144 Montague Street", group="building",
             at=[-73.99358163, 40.69437044], angle=-19.94,
             replace=[[0, 0, 1.6, 1.6]], view=[0, 11, 8.4, 20.62, 49, -166])

F = 12.37
B = -3.19
iron = metal("29272b")
rose = "bf826b"
stone = "db9d80"
shadow = "895340"


def build(m):
    def block(x, y, z, w, d, h, paint):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint)

    def trim(x, z, w, h, depth, paint):
        block(x, F + depth/2, z, w, depth, h, paint)

    # Separate roofs share a rear bearing wall.
    masonry = brick("996558")
    m.prism([(-3.9,B),(3.9,B),(3.9,F),(-3.9,F)], 0, 17.41, masonry, "ccc6bb")
    m.prism([(-3.9,-F),(3.9,-F),(3.9,B),(-3.9,B)], 0, 4.3, masonry, "435450")
    trim(0, 0, 7.79, 17.25, .045, rose)

    # Segmental sandstone eyebrows. Each arch follows its own sash.
    def arch(x, z, span, rise, thick, depth, paint):
        n = 8 if m.detail else 4
        def point(i, y, h):
            t = 2*i/n - 1
            return x+t*span/2, F+y, z+rise*(1-t*t)+h
        for i in range(n):
            a,b = point(i,depth,0),point(i+1,depth,0)
            c,d = point(i+1,depth,thick),point(i,depth,thick)
            m.quad(b,a,d,c,paint)
            m.quad(c,d,point(i,.04,thick),point(i+1,.04,thick),paint)
            m.quad(a,b,point(i+1,.04,0),point(i,.04,0),paint)
        for i in (0,n):
            m.quad(point(i,.04,0),point(i,depth,0),
                   point(i,depth,thick),point(i,.04,thick),paint)

    def sash(x, z, h, w):
        assert w > .2 and h > .3
        trim(x, z, w+.16, h+.06, .09, iron)
        trim(x, z+.06, w, h-.09, .117, room_window("4c5962", x, F+.117, z))
        trim(x, z+h*.49, w+.08, .066, .15, iron)
        for s in (-1,1):
            trim(x+s*(w/2+.15), z, .16, h, .16, stone)
            if m.detail:
                trim(x+s*(w/2+.21), z, .058, h, .2, rose)
                trim(x+s*(w/2+.13), z-.29, .18, .2, .205, shadow)
                trim(x+s*(w/2+.13), z-.22, .23, .09, .27, stone)
        trim(x, z-.14, w+.66, .14, .31, stone)
        arch(x, z+h-.09, w+.52, .15, .22, .23, stone)
        if m.detail:
            arch(x, z+h+.13, w+.65, .15, .075, .32, shadow)
            arch(x, z+h+.205, w+.72, .15, .07, .37, stone)

    for x in (-2.43, 0, 2.43):
        for z,h in ((7.35,2.46),(10.81,2.25),(14.05,1.76)):
            sash(x,z,h,1.14)
    sash(2.43, 3.24, 3.08, 1.19)

    # Paired ledges and modillions above the attic.
    trim(0,16.33,7.77,.56,.23,iron)
    trim(0,16.89,7.78,.28,.52,metal("413636"))
    trim(0,17.17,7.79,.24,.65,iron)
    for i in range(10):
        x = (i-4.5)*.81
        trim(x,16.18,.21,.71,.41,iron)
        if m.detail:
            trim(x,16.69,.32,.2,.49,"534643")
            trim(x,16.12,.24,.12,.34,"594845")
    if m.detail:
        for i in range(38):
            trim((i-18.5)*.2,17.07,.11,.1,.58,iron)

    # Bow front with quarter-round returns and a central display pane.
    def bow(z, h, r, paint):
        n = 6 if m.detail else 3
        ring = []
        for side in (1,-1):
            for i in range(n+1):
                a = pi/2 * (i if side == 1 else n-i) / n
                ring.append((-1.18 + side*(1.49+r*cos(a)), F+.025+r*sin(a)))
        m.prism(ring, z, z+h, paint, bottom=True)

    bow(0,.16,.78,iron)
    bow(.16,1.92,.71,glass("586870"))
    bow(2.08,.87,.79,iron)
    bow(2.95,3.25,.71,glass("46505a"))
    bow(6.2,.59,.8,iron)
    for z in (2.07,2.86,6.65):
        bow(z,.105,.88,metal("423d3e"))
    for z,h in ((.16,1.92),(2.95,3.25)):
        for s in (-1,1):
            trim(-1.18+s*1.49,z,.134,h,.795,iron)
            trim(-1.18+s*2.2,z,.1,h,.18,iron)
    block(-1.18,F+.749,5.58,2.82,.045,.56,glass("9caaa9"))
    trim(-1.18,5.49,2.96,.09,.778,iron)
    if m.detail:
        for z in (1.07,4.11,5.43):
            for side in (-1,1):
                arc = [(-1.18+side*(1.49+.713*cos(i*pi/12)),F+.025+.713*sin(i*pi/12),z)
                       for i in range(7)]
                for a,b in zip(arc,arc[1:]):
                    m.beam(a,b,.038,iron,5)
        for i in range(21):
            trim(-1.18+(i-10)*.14,6.49,.068,.115,.848,"4e4745")
        for i in (-1,1):
            trim(-1.18+i*.94,2.95,.035,2.54,.757,iron)

    # Side entry, brownstone console brackets and iron balcony.
    trim(2.43,0,1.94,2.78,.121,iron)
    for s in (-1,1):
        x = 2.43+s*1.08
        trim(x,0,.22,2.82,.32,stone)
        trim(x,2.32,.31,.48,.48,shadow)
        trim(x,2.63,.37,.19,.6,stone)
        trim(2.43+s*.72,.22,.27,2.19,.15,glass("424344"))
        if m.detail:
            for z in (.22,1.28):
                trim(2.43+s*.26,z,.46,.94,.163,"483937")
                trim(2.43+s*.26,z+.06,.35,.82,.18,iron)
            trim(2.43+s*.71,2.44,.17,.12,.185,"e8bd85")
    trim(2.43,2.81,2.81,.23,.84,stone)
    for z in (3.15,3.87):
        block(2.43,F+.79,z,2.53,.065,.06,iron)
        for s in (-1,1):
            trim(2.43+s*1.24,z,.052,.06,.79,iron)
    for i in range(9):
        block(1.19+.31*i,F+.79,3.04,.05,.05,.84,iron)
    if m.detail:
        for i in range(8):
            x = 1.345+.31*i
            for s in (-1,1):
                for z in (3.23,3.81):
                    m.beam((x,F+.79,z),(x+s*.15,F+.79,3.52),.023,iron,4)
        trim(3.68,5.17,.062,.062,.78,iron)
        block(3.68,F+.47,4.54,.08,.54,.64,iron)

    # Rear sash ranks and low shop extension.
    for x in (-2.34,0,2.34):
        for z in (4.85,8.03,11.26,14.43):
            block(x,B-.04,z,1.14,.08,1.86,"513e38")
            block(x,B-.09,z+.09,.98,.055,1.68,room_window("53636b",x,B-.09,z))
            if m.detail:
                block(x,B-.08,z-.1,1.35,.25,.11,"bc9982")
                block(x,B-.11,z+.92,1.01,.06,.06,iron)
        block(x,-F-.05,1.1,1.38,.1,1.85,glass("405157"))

    for x in (-3.8,3.8):
        block(x,4.59,17.41,.2,15.56,.19,"a57b66")
        block(x,-7.78,4.3,.2,9.18,.34,"885b4f")
    block(0,-12.26,4.3,7.4,.22,.34,"885b4f")
    block(0,-3.07,17.41,7.4,.24,.19,"a57b66")
    for x,y,z,w,d in ((-1.28,5.4,17.41,1.25,1.96),(1.38,5.24,17.41,2.22,1.55),
                      (.37,-6.12,4.3,2.79,1.59),(-.72,-9.55,4.3,2.27,1.11)):
        block(x,y,z,w,d,.32,metal("928c81"))
        block(x,y,z+.32,w-.16,d-.16,.09,glass("687577"))
        if m.detail:
            for i in (-1,0,1):
                block(x+i*w*.23,y,z+.41,.05,d-.1,.048,"cdc2ae")
    for x,y in ((3.35,6.7),(-3.02,1.1),(3.36,9.46)):
        block(x,y,17.41,.56,.85,.73,masonry)
        block(x,y,18.14,.68,.96,.115,"d4b29a")
        for dy in (-.2,.2):
            m.column(x,y+dy,18.255,.15,.018,"493e38",8)
