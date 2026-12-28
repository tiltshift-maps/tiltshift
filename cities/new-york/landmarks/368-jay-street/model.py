from art import ashlar, glass, metal, room_window

PLACE = dict(name="NYU 370 Jay Street", at=[-73.9876409, 40.69291105],
             angle=-2.18, group="building", view=[5, -12, 25, 18.16, 41, -28], frame=350,
             replace=[[0, 0, 4, 4]], buildingCut=[[-5.82, -14.28, .25, 29.82]])

stone = ashlar("cec7b9")
nickel = metal("a3a8a6")
slate = metal("525c65")
roof = "d8d7cf"
S, N, E = -63.84, 44.38, 19.42


def build(m):
    def block(left, right, front, back, z, top, paint=stone, lid=roof):
        m.box((left+right)/2, (front+back)/2, z, right-left, back-front,
              top-z, paint, top=lid, bottom=False)

    # The arcade wraps the two ends. Leave the subway corner open.
    base = [(-5.95,S), (1,S), (1,-55), (11,-55), (11,-32),
            (15,-32), (15,18), (13,18), (13,39), (-37.18,39),
            (-37.18,23.93), (-25.59,23.93), (-25.59,8.7), (-5.95,8.7)]
    m.prism(base, 0, 5.48, stone, cap=False)
    for i in range(18):
        y = S+.74+i*(N-S-1.48)/17
        m.box(E-.64, y, 0, 1.1, 1.02, 5.7, ashlar("b8b1a4"), top=False)
        if m.detail:
            m.box(E-.64, y, 0, 1.16, 1.08, .64, slate)
    for x in (12.5, 6.3, .1, -6.1, -12.3, -18.5, -24.7, -30.9, -36.5):
        m.box(x, N-.74, 0, 1, 1, 5.7, stone)
        if x > 0:
            m.box(x, S+.74, 0, 1, 1, 5.7, stone)

    def lobby(a, b, count):
        w = m.wall(a,b)
        pitch = w.length/count
        for i in range(count):
            s = pitch*(i+.5)
            w.panel(s,.24,pitch-.12,5.32,room_window("537681",*w.pt(s,.24)),.06)
            if m.detail:
                w.panel(s,3.7,pitch,.13,slate,.12)
                w.panel(s,.24,.07,5.32,nickel,.12)

    for i,n in [(0,3),(2,4),(3,10),(5,22),(7,9),(8,21),(9,6)]:
        lobby(base[i],base[i+1],n)
    # Recessed entrance, metal portal and glass lift within the colonnade.
    for y in (-9,-2):
        m.box(16.35,y,0,2.7,.26,4.1,slate)
    m.box(16.4,-5.5,4.05,3,7.4,.3,nickel)
    for y in (-7.2,-3.8):
        m.box(15.4,y,0,.68,3.1,3.4,glass("314957"))
        if m.detail:
            m.box(15.78,y,0,.1,.09,3.4,nickel)
    m.box(9,-59,0,2.9,3,4.32,glass("3c5360"))
    m.box(9,-59,4.32,3.2,3.3,.23,nickel)
    if m.detail:
        for y in (-60.5,-57.5):
            for x in (7.55,10.45):
                m.box(x,y,0,.14,.14,4.32,slate)

    slab = [(-5.95,S),(E,S),(E,N),(-37.18,N),(-37.18,23.93),
            (-25.59,23.93),(-25.59,8.7),(-5.95,8.7)]
    m.prism(slab,5.48,5.7,slate,cap="aaa69e")
    m.cap(slab[::-1],5.48,"c5c2b8")
    for a,b in zip(slab[:3],slab[1:4]):
        w=m.wall(a,b)
        w.box(w.length/2,5.65,w.length,.58,.22,nickel)

    # Long bar, stepped service stair and two unequal returns.
    main = [(-1.77,S),(E,S),(E,N),(-2.19,N),(-2.19,25.67),
            (-.48,25.67),(-.48,8.7),(-1.54,8.7),(-1.54,-28.38),
            (-5.95,-28.38),(-5.95,-38.07),(-1.77,-38.07)]
    m.prism(main,5.7,47.6,stone,cap=roof)
    for a,b,h in [(S,-50.34,7.3),(-50.34,-44.17,13.8),(-44.17,-38.07,23.8)]:
        block(-5.95,-1.77,a,b,5.7,h)
    m.prism([(-37.18,23.93),(-25.59,23.93),(-25.59,25.67),
             (-2.19,25.67),(-2.19,N),(-37.18,N)],5.7,23.4,stone,cap=roof)
    block(-25.59,-.48,8.7,25.67,5.7,59.9)
    for a,b in zip(main[:3],main[1:4]):
        w=m.wall(a,b)
        w.box(w.length/2,47.41,w.length+.54,.66,.24,nickel)
    m.box(-19.68,N,23.19,35.4,.6,.24,nickel)

    def windows(a,b,count,rows=12,shade=False,start=0):
        w=m.wall(a,b)
        step=(w.length-.66)/count
        width=step*.76
        for j in range(start,rows):
            z=6.65+j*3.41
            for i in range(count):
                s=.33+step*(i+.5)
                pane=room_window("466174",*w.pt(s,z))
                w.panel(s,z,width,2.15,pane,.064)
                if m.detail:
                    w.panel(s,z+1.53,width,.105,slate,.123)
                    if shade:
                        # Seat the full bay width in the wall behind the transom.
                        root = -.04
                        reach=.32 if j<3 else .59
                        w.model.quad(w.pt(s-width/2,z+1.55,root),w.pt(s-width/2,z+1.62,reach),
                                     w.pt(s+width/2,z+1.62,reach),w.pt(s+width/2,z+1.55,root),nickel)
                        w.panel(s,z+1.51,width,.12,nickel,reach)
                    else:
                        w.panel(s,z+2.02,width,.14,slate,.13)

    windows(main[1],main[2],34,shade=True)
    windows(main[0],main[1],7,shade=True)
    windows(main[2],main[3],7)
    windows(main[3],(-37.18,N),11,5)
    windows((-37.18,N),(-37.18,23.93),6,5)
    windows((-25.59,8.7),(-.48,8.7),8,12,True)
    windows((-25.59,25.67),(-25.59,8.7),5,12,start=5)
    windows((-.48,25.67),(-25.59,25.67),8,12,start=5)
    windows(main[7],main[8],11)
    for y1,y2,start in [(-38.07,-44.17,6),(-44.17,-50.34,3),(-50.34,S,1)]:
        windows((-1.77,y1),(-1.77,y2),round((y1-y2)/3),start=start)

    # Upper mechanical floors on the return.
    for a,b in [((-25.59,25.67),(-25.59,8.7)),((-25.59,8.7),(-.48,8.7)),
                ((-2.19,25.67),(-25.59,25.67))]:
        w=m.wall(a,b)
        for i in range(3):
            s=(i+.5)*w.length/3
            width=w.length/3-1.35
            w.panel(s,53.5,width,3.8,slate,.08)
            if m.detail:
                for k in range(7):
                    w.panel(s,53.8+k*.53,width,.13,nickel,.16)
        w.box(w.length/2,59.6,w.length+.32,.42,.3,nickel)

    # Pale air handlers in series beside a dark pair of supply trunks.
    for x in (2.1,4.85):
        block(x-1.18,x+1.18,-54,33,47.6,50.4,slate,metal("6d7479"))
        if m.detail:
            for y in range(-52,34,5):
                m.box(x,y,50.4,2.44,.18,.1,nickel)
    for i in range(5):
        y=-53+i*17
        h=51.9 if i<4 else 51.3
        block(7,13.3,y-7.6,y+7.6,47.6,h,nickel,"efefe8")
        block(5.9,7,y-2,y+2,48,50,slate,slate)
        if m.detail:
            for dy in (-5,0,5):
                m.wall((13.3,y-7.6),(13.3,y+7.6)).panel(7.6+dy,48.3,3.95,2.4,slate,.08)
    block(6,14,26,34,47.6,50.8,slate,nickel)
    block(-8,-2,10,23,59.9,62.55,nickel,"ebeae3")
    block(-32,-6.9,27,39,23.4,27.1,slate,slate)
    for x,h in [(-22,31.2),(-10.4,31.3)]:
        block(x-3.16,x+3.16,28.1,39.3,27.1,h,slate,nickel)
        for y in (30.9,36.4):
            m.column(x,y,h,2.39,.2,slate,12)
            if m.detail:
                m.column(x,y,h+.2,1.91,.12,metal("81898a"),12)
                m.column(x,y,h+.32,.52,.15,slate,8)
