"""West 23rd Street. Local +y faces the sidewalk, +x is viewer's left."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="24 West 23rd Street", at=[-73.99076998, 40.74174548],
             angle=-29, group="building", frame=330, view=[0, 9, 10, 20.38, 32, -144],
             replace=[[0, 0, 2, 3]])

F = 14.393
stone = ashlar("926854")
hood = "674638"
edge = "ad8065"
bronze = metal("533b33")
cream = "ebd6ac"
gold = metal("c7a56d")
frame = metal("393333")
deck = "87817b"


def build(m):
    # Registered west party wall ends short of the little rear return.
    plan = [(-4.346,-14.392), (4.344,-14.392), (4.345,F),
            (-4.335,F), (-4.364,-13.562), (-4.346,-13.562)]
    m.prism(plan, 0, 18.8, brick("927465"), cap=deck)

    def front(x, z, w, h, paint, out, start=0):
        assert w > 0 and h > 0 and out > start
        m.box(x, F+(out+start)/2, z, w, out-start, h, paint)

    front(0, 10.05, 8.66, 8.75, stone, .055)
    front(0, 0, 8.66, 10.05, "b59b78", .055)
    # Hooded one-over-one sash, keyed on three and bracketed on four.
    for row, z in enumerate((10.72, 14.31)):
        for j, x in enumerate((-2.81, 0, 2.81)):
            panel = room_window(("608196","465969","7a919b")[j], x, F, z)
            front(x,z,1.49,2.36,frame,.111,.055)
            front(x,z+.09,1.29,2.17,panel,.14,.111)
            front(x,z+1.15,1.34,.077,frame,.18,.14)
            for sign in (-1,1):
                front(x+sign*.835,z,.18,2.36,hood,.205,.055)
                if m.detail:
                    front(x+sign*.867,z,.052,2.36,edge,.237,.205)
                if row:
                    front(x+sign*.77,z-.32,.19,.19,hood,.27,.055)
            front(x,z-.13,2.01,.13,hood,.32,.055)
            front(x,z+2.36,1.86,.20,hood,.225,.055)
            front(x,z+2.56,2.11,.135,hood,.355,.055)
            if m.detail:
                front(x,z-.055,2.05,.055,edge,.36,.32)
                front(x,z+2.51,1.98,.05,edge,.28,.225)
            if not row:
                front(x,z+2.365,.52,.195,"815845",.32,.225)
                front(x,z+2.56,.84,.135,"805541",.41,.355)

    # Large end consoles and seven intermediate corbels.
    front(0,17.39,8.65,1.10,hood,.19,.055)
    front(0,17.36,8.65,.115,bronze,.31,.19)
    front(0,18.49,8.66,.31,bronze,.67,.055)
    front(0,18.8,8.66,.10,"82604e",.74,-.22)
    for i in range(-4,5):
        x=i*1.025
        end=abs(i)==4
        front(x,17.5,.31 if end else .21,.99,bronze,.48,.19)
        if end:
            front(x,17.02,.31,.48,bronze,.47,.31)
        if m.detail:
            front(x,18.26,.35,.23,hood,.59,.48)
            m.ellipsoid(x,F+.48,17.73,.10,.105,.15,edge,8,4)
    if m.detail:
        for i in range(-31,32):
            front(i*.127,17.31,.068,.12,edge,.37,.31)

    # Pale iron shopfront with tall five-light display and transoms.
    for i in range(-2,3):
        x=i*1.53
        front(x,5.73,1.53,3.73,room_window("52666a",x,F,5.73),.114,.055)
    for i in range(6):
        x=(i-2.5)*1.53
        front(x,5.73,.112,3.73,cream,.205,.114)
        if m.detail:
            for z in (5.73,8.38,9.28):
                front(x,z,.192,.15,gold,.256,.205)
    front(0,8.45,7.63,.135,cream,.28,.205)
    front(0,5.18,8.64,.55,cream,.26,.055)
    front(0,9.46,8.65,.77,cream,.287,.055)
    front(0,9.63,8.43,.36,"b89866",.32,.287)
    front(0,10.23,8.66,.225,cream,.51,.055)
    for sign in (-1,1):
        x=sign*4.056
        front(x,5.73,.455,3.73,cream,.212,.055)
        m.column(x,F+.249,5.73,.135,3.33,gold,10,upper=.105)
        m.column(x,F+.249,9.06,.107,.40,cream,10,upper=.22)
        if m.detail:
            for z in (5.73,5.94,6.67,8.96,9.25):
                m.column(x,F+.249,z,.175,.072,cream,10)
            m.beam((sign*.31,F+.43,10.63),(sign*1.14,F+.43,10.42),.069,gold)
    # Abstract central shield and finial, no lettering.
    m.ellipsoid(0,F+.45,10.14,.41,.22,.57,cream,10,6)
    m.ellipsoid(0,F+.45,10.71,.17,.13,.16,gold,8,4)
    if m.detail:
        for i in range(-12,13):
            if abs(i)>1:
                m.ellipsoid(i*.32,F+.32,9.81,.108,.057,.12,cream,6,4)
        for i in range(-2,3):
            front(i*1.53,5.25,1.36,.35,"d4b987",.292,.26)

    # Separate upper-floor door, broad retail glass and double entrance.
    front(0,3.58,8.64,1.6,cream,.205,.055)
    front(0,3.7,6.32,.88,"d3bc95",.25,.205)
    front(0,4.77,8.65,.18,gold,.39,.205)
    front(0,4.95,8.66,.23,cream,.59,.205)
    for x,w in ((-4.08,.48),(-1.79,.24),(2.25,.32),(4.08,.48)):
        front(x,0,w,3.58,cream,.25,.055)
    for x,w,count in ((-2.875,1.93,2),(.21,3.76,3),(3.125,1.43,1)):
        front(x,0,w,3.58,frame,.10,.055)
        pw=w/count-.09
        assert pw > .14
        for j in range(count):
            a=x+(j-(count-1)/2)*w/count
            front(a,.22,pw,3.24,room_window("405865",a,F,.22),.135,.10)
            if m.detail and count!=3:
                front(a+.27*(1-2*j),.89,.055,.64,gold,.22,.135)
        front(x,2.59,w,.097,frame,.195,.135)
    if m.detail:
        for i in range(-13,14):
            front(i*.305,4.59,.15,.18,cream,.33,.205)

    # Rear fenestration and restrained perimeter upstands.
    for z in (5.95,10.86,14.47):
        for x in (-2.65,0,2.65):
            m.box(x,-14.432,z,1.31,.08,2.15,room_window("475964",x,-14.392,z))
            if m.detail:
                m.box(x,-14.50,z+1,1.31,.056,.09,frame)
                m.box(x,-14.49,z-.13,1.57,.196,.13,"b4a28e")
    for x in (-4.23,4.24):
        m.box(x,0,18.8,.18,28.34,.26,"af9480")
    m.box(0,-14.27,18.8,8.62,.20,.26,"af9480")
    # CityGML L-shaped bulkhead, registered to the east party line.
    head=[(1.76,5.04),(4.14,5.04),(4.14,12.17),(1.17,12.17),
          (1.17,7.04),(1.76,7.04)]
    m.prism(head,18.8,21.1,brick("947665"),cap="bbb5ac")
    m.box(-.23,-8.7,18.8,5.95,4.03,.16,"adaaa2")
    m.box(-3.18,11.95,18.8,.85,.82,.34,bronze)
    m.column(-3.18,11.95,19.14,.205,1.40,metal("acb2b1"),10)
    m.column(-3.18,11.95,20.54,.29,.14,metal("73787b"),10)
    for y in (-4.2, -.7):
        m.box(-2.5,y,18.8,1.61,2.25,.24,bronze)
        m.box(-2.5,y,19.04,1.46,2.08,.62,"a5a49b")
        if m.detail:
            for d in (-.49,.49):
                m.column(-2.5,y+d,19.66,.38,.055,frame,10)
                m.column(-2.5,y+d,19.715,.13,.05,"aba79f",8)
