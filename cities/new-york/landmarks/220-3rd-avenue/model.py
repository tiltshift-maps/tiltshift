"""Gramercy 19. Local east follows East 19th toward Third."""
from art import glass, metal, room_window

PLACE = dict(name="Gramercy 19", at=[-73.98527517, 40.7363703], angle=-28.57,
             group="building", replace=[[0, 0, 1.6, 1.6]],
             view=[1, 1, 15.4, 19.63, 41, -114])

shell = "dbd7c9"
pearl = metal("c6d3d1")
rose = "b09485"
dark = "475258"
silver = metal("deded6")
iron = metal("71564a")
deck = "908b82"


def bay(m, wall, x, z, width, height, modern=False):
    assert width > .35 and height > .4
    color = ("95b5b5", "abc2bd", "82a5a7")[int(x*3+z) % 3] if modern else "415968"
    pane = room_window(color, *wall.pt(x, z))
    if m.detail:
        wall.panel(x, z-.06, width+.13, height+.12, dark, .035)
    wall.panel(x, z, width, height, pane, .074)
    if width > 1.45:
        wall.panel(x, z, .075, height, silver, .107)
    if m.detail:
        wall.box(x, z-.09, width+.18, .2, .075, silver, .07)
        if modern:
            wall.panel(x, z+.59, width, .054, silver, .116)
        elif width > 1.4:
            wall.panel(x, z-.54, width*.67, .38, "878f8c", .045)
            for i in range(3):
                wall.panel(x, z-.47+i*.11, width*.62, .035, dark, .084)


def escape(m, wall, center, floors, width):
    # Rust-brown landings with open sides and a straight repeating stair.
    def bar(x, y, z, u, v, h, r=.032):
        m.wire(wall.pt(center+x, z, y), wall.pt(center+u, h, v), r, iron)
    side = width/2
    for i, z in enumerate(floors):
        wall.box(center, z-.14, width, 1.14, .14, iron, .55)
        for s in (-side, side):
            bar(s, 0, z+.94, s, 1.1, z+.94)
            bar(s, 1.1, z, s, 1.1, z+.94)
            bar(s, .04, z-.68, s, 1, z-.12, .055)
        bar(-side, 1.1, z+.94, side, 1.1, z+.94, .048)
        count = int(width/.24) if m.detail else 5
        for k in range(1, count):
            x = width*k/count-side
            bar(x, 1.1, z, x, 1.1, z+.94, .019)
        if not i:
            continue
        low = floors[i-1]
        run = min(2.25, width-.6)
        for y in (.24, .89):
            bar(-run/2,y,low,run/2,y,z, .069)
            if m.detail:
                bar(-run/2,y,low+.78,run/2,y,z+.78)
                for x,h in [(-run/2,low),(run/2,z)]:
                    bar(x,y,h,x,y,h+.78)
        for step in range(1, 14):
            t = step/14
            x = run*(t-.5)
            h = low+(z-low)*t
            if m.detail:
                wall.box(center+x, h-.045, .21, .7, .06, iron, .565)
            else:
                bar(x,.24,h,x,.89,h,.04)


def frontage(m, w, avenue):
    length = w.length
    mid = length/2
    # The narrower bathroom lights interrupt the paired sash on 19th.
    bays = ([(1.93,2.08),(5.64,2.86),(9.43,2.08)] if avenue else
            [(1.94,2.04),(5.1,1.86),(7.17,.69),(9.79,2.63),
             (12.3,.73),(13.98,1.54),(16.5,1.72)])
    piers = [3.54,7.81] if avenue else [3.57,7.97,12.94,15.21]
    w.panel(mid, 0, length, 4.45, rose, .024)
    shops = ([(2.8,4.92),(8.48,5.02)] if avenue else
             [(2.94,5.21),(8.33,4.68),(12.27,2.11),(15.61,3.69)])
    for j,(x,size) in enumerate(shops):
        door = not avenue and j == 2
        w.panel(x,.09,size,3.29,dark,.065)
        n = 2 if door else (4 if size>4 else 3)
        for k in range(n):
            s = x+size*((k+.5)/n-.5)
            sill = .16 if k == 0 or door else .49
            w.panel(s,sill,size/n-.109,3.27-sill,glass("345260"),.103)
            if m.detail and (k==0 or door):
                w.box(s+.23,1,.047,.12,.69,silver,.14)
        if m.detail:
            w.panel(x,2.67,size,.093,dark,.138)
        w.box(x,3.46,size+.1,.91 if door else .23,.47 if door else .54,
              dark if door else "805c50",.43 if door else .094)
    for x in piers:
        w.box(x,4.45,.34,.16,7.81,rose,.039)
        w.panel(x,12.26,.27,14.39,"ac9e94",.029)
    for z in (4.45,7.66,10.88,12.23):
        w.box(mid,z,length,.23,.11,silver,.055)
    for x,width in bays:
        for z in (5.26,8.47):
            bay(m,w,x,z,width,1.74)
        w.panel(x,11.34,width,.57,glass("394c53"),.063)
        if m.detail:
            w.panel(x,11.59,width,.053,silver,.101)
    modern = ([(1.9,2.81),(5.67,3.56),(9.44,2.86)] if avenue else
              [(1.94,2.79),(4.78,1.79),(6.79,1.81),(10.42,4.36),
               (14.07,1.77),(16.58,2.06)])
    for i in range(4):
        z = 12.62+3.55*i
        for x,width in modern:
            bay(m,w,x,z,width,2.81,True)
        if m.detail:
            w.panel(mid,z-.22,length,.042,"7e8989",.058)
            for x,width in modern:
                w.panel(x-width/2,z+2.89,.038,.53,dark,.058)
    w.box(mid,26.49,length,.23,.16,silver,.049)
    if avenue:
        escape(m,w,5.67,[4.82,8.02,12.46,16.01,19.56,23.11],5.25)
    else:
        escape(m,w,11.04,[12.46,16.01,19.56,23.11],4.26)


def build(m):
    sw,se,ne,nw = (-9.07,-5.68),(9.05,-5.685),(9.05,5.68),(-9.034,5.684)
    ring = [sw,se,ne,nw]
    m.prism(ring,0,12.26,shell,cap=False)
    m.prism(ring,12.26,26.65,pearl,cap=deck)
    frontage(m,m.wall(se,ne),True)
    frontage(m,m.wall(ne,nw),False)
    # Exposed party walls have narrow panel joints.
    if m.detail:
        for a,b in [(nw,sw),(sw,se)]:
            w = m.wall(a,b)
            for z in (13,16.55,20.1,23.65):
                m.wire(w.pt(0,z,.018),w.pt(w.length,z,.018),.022,"859494")
            for i in range(1,int(w.length/2)):
                m.wire(w.pt(i*2,13,.018),w.pt(i*2,26.64,.018),.022,"859494")

    west = [sw,(-1.12,-5.68),(-1.12,-2.42),(-4.61,-2.42),
            (-4.61,1.08),(-5.67,1.08),(-5.67,5.683),nw]
    east = [(1.11,.21),(3.68,.21),(3.68,1.46),(9.05,1.46),ne,(1.08,5.68)]
    for outline,h in [(west,31.6),(east,31.7)]:
        m.prism(outline,26.65,h,pearl,cap="a49f97")
        for a,b in zip(outline,outline[1:]+outline[:1]):
            w = m.wall(a,b)
            length = w.length
            if max(a[0],b[0]) < -9 or max(a[1],b[1]) < -5.6:
                continue
            w.panel(length/2,h-.25,length,.076,silver)
            if length > 2:
                n = max(1,round(length/2.25))
                for i in range(n):
                    bay(m,w,(i+.5)*length/n,27.55,length/n-.47,2.87,True)
        if m.detail:
            for a,b in zip(outline,outline[1:]+outline[:1]):
                w = m.wall(a,b)
                w.panel(w.length/2,30.88,w.length,.047,"899797",.065)
    # Low parapet and glazed terrace guards in the gaps between the two wings.
    for a,b in [((-5.67,5.58),(1.08,5.58)),((8.95,1.46),(8.95,-5.58)),
                ((8.95,-5.58),(-1.12,-5.58))]:
        w = m.wall(a,b)
        w.box(w.length/2,26.65,w.length,.18,.47,pearl)
        w.panel(w.length/2,27.12,w.length,.48,glass("8ea8ac"),0)
        m.wire(w.pt(0,27.6),w.pt(w.length,27.6),.045,silver)
        for i in range(6):
            x = i*w.length/5
            m.wire(w.pt(x,27.1),w.pt(x,27.6),.031,dark)
    for x,y,z in [(-7.15,-2.1,31.6),(5.97,3.75,31.7),(-2.58,-.94,26.65)]:
        m.box(x,y,z,1.52,1.05,.31,"737879")
        if m.detail:
            m.box(x,y,z+.31,1.6,1.13,.09,silver)
            for k in (-.36,.36):
                m.column(x+k,y,z+.4,.29,.055,dark,10)
        else:
            m.box(x,y,z+.31,1.6,1.13,.145,silver)

    for x in (1.2,3.6,6):
        m.box(x,-4.64,26.65,2.25,.72,.4,"987560")
        m.box(x,-4.64,27.05,2.09,.64,.31,"688153")
