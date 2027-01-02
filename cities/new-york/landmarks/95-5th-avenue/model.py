from art import brick, ashlar, glass, metal, room_window

PLACE = dict(name="95 Fifth Avenue", at=[-73.99196669, 40.73768874],
             group="building", angle=-28.904706, replace=[[0, 0, 2, 2]],
             frame=400, view=[-3, 1, 17, 19.25, 48, 158])

W, E, N, S = -17.027, 19.019, 3.271, -3.692
buff = brick("d1b89d")
stone = "ead5b7"
shade = "a38770"
rim = "f3e1c5"
iron = metal("61574f")
rail = metal("b3aea1")


def build(m):
    plan = [(W,S), (2.349,S), (2.349,-3.194), (12.661,-3.194),
            (12.661,-1.594), (E,-1.594), (E,N), (W,N)]
    foot = plan[:5] + [(18.76,-1.594), (19.002,2.96)] + plan[6:]
    m.prism(foot, 0, 3.04, ashlar("c7b39f"), cap=False)
    m.cap([plan[5], foot[5], foot[6], plan[6]], 3.04, shade)
    m.prism(plan, 3.04, 13.8, ashlar("d3bea5"), cap=False)
    m.prism(plan, 13.8, 37.3, buff, cap="b8ad9d")
    west = m.wall((W,N), (W,S))
    north = m.wall((E,N), (W,N))
    for wall, count in [(west,1), (north,6)]:
        pitch = wall.length/count
        for j in range(count):
            bay(m, wall, pitch*(j+.5), pitch, j in (0,count-1),
                wall is west, wall is north and j == 0)
        # The two projecting cornices return around the avenue corner.
        for z,h,d,col in [(4.83,.18,.25,shade), (9.03,.42,.33,shade),
                          (9.45,.24,.54,rim), (13.55,.29,.4,stone),
                          (32.52,.32,.37,shade), (32.84,.28,.63,rim),
                          (36.57,.42,.34,stone), (36.99,.31,.48,rim)]:
            length = wall.length + (d if count == 6 else 0)
            wall.box(length/2,z,length,d,h,col,d/2)
        if m.detail:
            for z in [13.38,32.31,36.36]:
                for i in range(14*count):
                    wall.box((i+.5)*pitch/14,z,.18,.25,.16,stone,.12)
    # Balusters and flanking piers over the Fifth Avenue arch
    for i in range(14):
        west.box(.75+i*.42,13.84,.34 if i in (0,13) else .13,.24,.72,stone,.26)
    west.box(3.48,14.56,5.98,.38,.13,rim,.26)
    escape(m,north,2.5*north.length/6)
    rear = m.wall((E,-1.594),(E,N))
    rear.panel(1.86,3.1,3.72,14,"baa999")
    rear.panel(1.86,17.1,3.72,20.18,brick("a97d69"))
    rooftop(m)


def bay(m,w,c,p,end,avenue,service):
    # End bays carry rustication through the upper lofts.
    span = 5.04 if avenue else 4.57
    if end:
        w.box(c,9.72,p-.04,.12,22.56,ashlar("d6bfa6"),.055)
    face = .12 if end else 0
    # Tall display lights, transom and dark entrance leaves
    w.box(c,.09,span+.19,.21,4.66,iron,.10)
    for i in range(3):
        x = c+(i-1)*span/3
        door = avenue and i != 1
        w.panel(x,.22,span/3-.10,3.29,glass("38464a" if door or service else "627780"),.23)
        w.panel(x,3.62,span/3-.10,.96,glass("46585a"),.23)
        if m.detail and door:
            w.box(x+.45,1.02,.06,.12,.75,rim,.26)
        if m.detail and service:
            for k in range(-3,4):
                w.panel(x+.2*k,.23,.06,3.26,iron,.27)
    if m.detail:
        w.box(c,4.55,span+.33,.32,.16,iron,.19)
    # Second floor engaged columns
    w.panel(c,5.24,span,3.52,iron,.045)
    for i in range(3):
        x = c+(i-1)*span/3
        pane = room_window("52636a",*w.pt(x,5.43))
        w.panel(x,5.43,span/3-.2,3.17,pane,.085)
        if m.detail:
            w.panel(x,7.12,span/3-.2,.085,iron,.12)
    for sign in (-1,1):
        x = c+sign*span/6
        w.box(x,5.15,.15,.23,3.69,iron,.105)
        if m.detail:
            w.box(x,8.69,.34,.3,.22,stone,.14)
            w.box(c+sign*(p/2-.32),.03,.56,.19,.74,stone,.085)
            w.box(c+sign*(p/2-.32),8.58,.58,.26,.3,rim,.12)
    # Shallow segmental head with separate masonry voussoirs
    a = face+.05
    w.panel(c,10.04,span,2.31,iron,a)
    def arc(t, rise):
        return w.pt(c+t*span/2,12.4+.57*(1-t*t)+rise,a)
    for i in range(9):
        l,r = i/4.5-1,(i+1)/4.5-1
        m.quad(w.pt(c+l*span/2,12.35,a),w.pt(c+r*span/2,12.35,a),
               arc(r,0),arc(l,0),iron)
        m.quad(arc(l,0),arc(r,0),arc(r,.36),arc(l,.36),stone if i%2 else "ddc6a7")
    for i in range(3):
        x = c+(i-1)*span/3
        w.panel(x,10.15,span/3-.15,2.21 if i!=1 else 2.63,
                room_window("4e616a",*w.pt(x,10.15)),a+.035)
        if m.detail:
            w.panel(x,11.78,span/3-.15,.08,iron,a+.07)
    w.box(c,12.83,.39,.23,.51,stone,a+.04)
    # Triplets of sash windows with continuous sills
    for f in range(6):
        z = 14.67+3.75*f if f<5 else 33.61
        h = 2.52 if f<5 else 2.23
        w.box(c,z-.15,span+.26,.29,.14,stone,face+.13)
        for i in (-1,0,1):
            x = c+i*span/3
            b = span/3-.42
            w.panel(x,z,b+.31,h+.17,stone,face+.035)
            w.panel(x,z+.04,b+.12,h,"806e60",face+.065)
            w.panel(x,z+.13,b,h-.14,room_window("526778",*w.pt(x,z)),face+.10)
            if m.detail:
                w.panel(x,z+h*.55,b,.085,iron,face+.14)
                for side in (-1,1):
                    w.box(x+side*(b/2+.10),z,.12,.18,h+.15,stone,face+.075)
                w.box(x,z+h+.07,b+.36,.23,.14,rim,face+.1)
        if end and m.detail:
            for k in range(4):
                for side in (-1,1):
                    w.panel(c+side*(p+span)/4,z+.25+k*.74,(p-span)/2-.06,.055,shade,.15)
                for side in (-1,1):
                    w.box(c+side*span/6,z+.24+k*.74,.38,.215,.12,rim,.203)


def escape(m,w,c):
    levels = [5.1,9.87]+[14.37+3.75*i for i in range(5)]+[33.37,37.36]
    for i,z in enumerate(levels):
        w.box(c,z,4.05,1.54,.13,rail,.76)
        def line(x,y,u,v):
            m.wire(w.pt(c+x,y,1.49),w.pt(c+u,v,1.49),.037,rail)
        line(-2,z+1.12,2,z+1.12)
        n = 20 if m.detail else 4
        for j in range(n+1):
            x = j*4/n-2
            line(x,z,x,z+1.12)
        if i:
            low = levels[i-1]+.13
            for out in (.59,1.32):
                m.beam(w.pt(c-1.4,low,out),w.pt(c+1.4,z,out),.072,rail,4)
            line(-1.4,low+.95,1.4,z+.95)
            for j in range(1,14 if m.detail else 7):
                t = j/(14 if m.detail else 7)
                w.box(c-1.4+2.8*t,low+(z-low)*t,.21,.77,.064,iron,.95)


def rooftop(m):
    house = [(-13.36,S),(2.349,S),(2.349,-3.194),(12.661,-3.194),
             (12.661,-.86),(10.58,-.86),(10.58,1.46),(-6.79,1.46),
             (-6.79,-1.06),(-13.36,-1.06)]
    m.prism(house,37.3,39.8,metal("787872"),cap="626366")
    for i in range(9):
        m.wall((10.58,1.46),(-6.79,1.46)).panel(1.05+1.9*i,37.54,1.72,1.95,glass("42525a"))
    m.box(1,3.15,37.3,36,.21,.42,stone)
    m.box(W+.12,-.22,37.3,.24,6.88,.42,stone)
    m.box(E-.12,.7,37.3,.24,4.58,.42,stone)
    for x in (14.25,16.93):
        for y in (-.37,1.67):
            m.box(x,y,37.3,2.21,1.69,1.44,metal("a19c91"))
            if m.detail:
                m.column(x,y,38.74,.61,.09,metal("484b49"),10)
                m.column(x,y,38.83,.18,.06,metal("c3bbb0"),8)
    for x in (-15.65,-14.26,-12.87):
        m.box(x,2.24,37.3,.96,.84,.67,"938577")
