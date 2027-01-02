"""1201 Broadway, southwest corner of West 29th Street."""
from art import brick, metal, glass, room_window

PLACE = dict(name="1201 Broadway", at=[-73.98894392, 40.74593546],
             group="building", angle=0, replace=[[0, 0, 4, 4]],
             view=[4, 1, 18, 19.19, 49, -101])

SW, SE, NE, NW = (-21.85, -3.94), (13.018, -23.223), (17.34, 8.34), (-7.44, 22.07)
buff = brick("b79e81")
rib = brick("cfb797")
stone = "e2cfac"
steel = metal("484048")
roof = "b7b4aa"


def street(m, w, count, avenue):
    # Two narrow end pairs flank the longer central run.
    span = w.length
    step = (span - 1.54) / count

    def edge(i):
        return .77 + step*i + (-.29 if i <= 2 else .29 if i >= count-2 else 0)

    # Three-storey base with tall paired lights and dark metal aprons.
    w.box(span/2, 11.96, span-.14, .39, .77, "c3c1b7", .16)
    w.box(span/2, 12.73, span-.12, .5, .13, stone, .19)
    for i in range(0, count+1, 2):
        s = edge(i)
        width = 1.23 if i in (2, count-2) else .84
        w.box(s, 0, width, .26, 11.96, rib, .1)
        if m.detail:
            for k in range(-2, 3):
                w.panel(s+k*width*.15, 4.91, .067, 6.25, stone, .25)
            w.box(s, 11.16, width-.05, .14, .73, stone, .22)
        if i == count:
            break
        end = edge(i+2)
        mid = (s+end)/2
        size = end-s-.62
        entry = avenue and i == 0
        w.panel(mid, .05, size, 4.84, steel, .048)
        w.panel(mid, .23, 2.25 if entry else size-.24, 3.42,
                glass("263441") if entry else room_window("405862", *w.pt(mid, .23)), .085)
        w.box(mid, 3.73, size-.09, .66 if entry else .35, .87,
              "373339" if entry else "575358", .29 if entry else .14)
        if m.detail:
            for k in (-1, 0, 1):
                w.panel(mid+k*(1.14 if entry else size*.24), .23, .095, 3.42, "ad9070", .13)
            w.panel(mid, 3, size-.19, .093, steel, .16)
        w.panel(mid, 4.9, size, 7.05, steel, .046)
        for z in (5.12, 8.89):
            w.panel(mid, z, size-.18, 2.82, room_window("526573", *w.pt(mid,z)), .081)
            if m.detail:
                w.panel(mid, z+1.94, size-.18, .09, steel, .13)
        if m.detail:
            for k in (-1, 0, 1):
                w.panel(mid+k*size/4, 4.95, .12, 6.98, "41393b", .16)
            for k in range(4):
                x = mid+(k-1.5)*size/4
                m.tri(w.pt(x-.39,8.15,.12), w.pt(x+.39,8.15,.12),
                      w.pt(x,8.68,.12), "73605c")

    for i in range(count+1):
        x = edge(i)
        broad = i in (2, count-2)
        d = 1.24 if broad else .79
        w.box(x, 12.86, d, .31, 24.48, rib, .113)
        w.box(x, 36.37, d+.03, .23, 1.09, stone, .207)
        if m.detail:
            # Abstract the relief as a shallow stepped crest.
            for k in (-1, 0, 1):
                w.panel(x+k*.19, 36.5, .119, .78-abs(k)*.24, "ae9171", .35)
        if i == count:
            break
        s = (edge(i+1)+x)/2
        width = step-1.01
        for f in range(7):
            z = 13.36+f*3.36
            tone = ("435268", "56687b", "39485b")[(i*5+f+i*f)%3]
            w.panel(s,z,width,2.14,room_window(tone,*w.pt(s,z)),.064)
            if m.detail:
                w.panel(s,z+.91,width,.087,steel,.102)
                for sign in (-1,1):
                    w.panel(s+sign*width/6,z,.066,2.14,steel,.137)
                    w.panel(s+sign*(width/2-.15),z-.78,.30,.59,"cfb99a",.053)
                    w.panel(s+sign*(width/2-.4),z-.53,.2,.34,"c4a988",.053)
                w.box(s,z-.13,width+.06,.24,.13,"917d67",.089)
                w.panel(s,z+2.14,width,.105,"57483e",.057)
                if (i*7+f*13+i*f*3)%17 < 3:
                    u = s+.37*(-1)**i
                    w.box(u,z+.02,.73,.56,.48,"adaaa2",.285)
                    w.panel(u,z+.125,.59,.28,"505660",.59)


def build(m):
    base = m.wall(SW, SE)
    def xy(x,y):
        return base.xy(x,-y)

    # Low west court, with the original chamfer-free lot corners retained.
    a,b,c = xy(3.17,0),xy(3.17,13.36),m.wall(SW,NW).xy(13.36)
    m.prism([SW, SE, NE, NW], 0, 5.1, buff, roof)
    upper = [a, SE, NE, NW, c, b]
    m.prism(upper,5.1,36.3,brick("b69c80"),roof)
    for p,q in zip(upper, upper[1:]+upper[:1]):
        wall = m.wall(p,q)
        wall.box(wall.length/2,36.3,wall.length,.24,.75,"cfbea5",-.12)
    street(m,m.wall(SE,NE),12,True)
    street(m,m.wall(NE,NW),10,False)

    for p,q,n in [(a,SE,4),(NW,c,5),(b,a,5)]:
        w=m.wall(p,q)
        w.panel(w.length/2,5.12,w.length,31.17,brick("bdb4a5"),.033)
        for i in range(n):
            s = w.length-9.4+i*1.86 if p==a else (i+.5)*w.length/n
            for f in range(7):
                if p==a and f<3 and i!=1:
                    continue
                z = 13.36+f*3.36
                w.panel(s,z,1.12,1.96,room_window("53616a",*w.pt(s,z)),.068)
                if m.detail:
                    w.panel(s,z+.91,1.12,.08,steel,.108)

    # Heights above grade from the seven registered roof planes.
    def house(x,y,u,v,h):
        m.prism([xy(x,y),xy(u,y),xy(u,v),xy(x,v)],36.3,h,
                "9e9182","999994")
    house(21.72,.26,26.81,5.36,41.1)
    house(16.85,.26,21.72,2.76,38.6)
    house(20.27,2.76,21.72,4.66,38.6)
    house(9.3,4.66,20.84,10.72,40.1)
    house(.28,13.4,2.4,19.1,38.8)
    house(.28,19.1,4.6,24.6,40.7)
    for x,y in [(7,16),(9,16),(11,16),(24,9),(6,21)]:
        m.box(*xy(x,y),36.3,1.48,1.1,.76,metal("aaa69c"),base.angle)
        if m.detail:
            m.column(*xy(x,y),37.06,.4,.09,"535657",10)
    # Pale patch near Broadway and a round vent over the service core.
    m.prism([xy(31,8),xy(36,8),xy(33.45,14.5),xy(29,14.5)],
            36.3,36.45,"dad6c7")
    m.column(*xy(12,7.6),40.1,1.16,.85,"786451",14)
    m.column(*xy(12,7.6),40.95,1.16,.14,"a48e74",14)
