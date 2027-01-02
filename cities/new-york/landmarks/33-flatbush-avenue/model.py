"""Metropolitan Exchange, from the splayed Flatbush bank to Rockwell Place."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Metropolitan Exchange Building", group="building",
             at=[-73.97964634, 40.68777415], angle=0,
             view=[-11, -4, 14, 19.85, 58, 59], frame=320, detail=62,
             replace=[[0, 0, 3, 2]])

# Counterclockwise, starting at the joint with the Rockwell podium.
PLAN = [(-24.302, -.325), (-16.915, -13.742), (.928, -9.081),
        (-1.032, -1.567), (4.27, -.182), (25.943, 5.48),
        (26.843, -2.311), (28.97, -1.755), (27.357, 13.171)]
cream = ashlar("e4d7be")
buff = brick("d1bfaa")
edge = "f5e6c9"
bronze = metal("423e39")
shadow = "827366"
red = "a4644a"


def bank(m, w):
    mid = w.length / 2
    pitch = (w.length - 1.18) / 6
    w.box(mid, 0, w.length, .14, 9.7, cream)
    # Outside doors and four stone-apron windows, then three big lights.
    for i in range(6):
        s = mid+(i-2.5)*pitch
        door = i in (0, 5)
        z = .08 if door else .86
        w.box(s, z, pitch-.28, .22, 3.86-z, bronze)
        w.panel(s, z+.12, pitch-.48, 2.42-z, glass("354347" if door else "536267"), .15)
        w.panel(s, 2.81, pitch-.48, .89, glass("758280"), .15)
        if not door:
            w.box(s, 0, pitch-.3, .28, .81, shadow)
        if m.detail:
            for dx in ([0] if door else [-.53, .53]):
                w.panel(s+dx, z, .084, 3.76-z, bronze, .19)
            if door:
                for h in (.45, 1.5, 2.1):
                    w.panel(s, h, pitch-.45, .08, bronze, .19)
                w.box(s-.13, 1, .06, .16, .45, "c49356", .15)
    w.box(mid, 3.86, w.length-.42, .38, .68, "caba9e")
    w.box(mid, 4.54, w.length-.35, .51, .12, edge)
    for i in range(3):
        s = mid+(i-1)*2*pitch
        width = 2*pitch-.34
        w.box(s, 4.66, width, .24, 3.48, bronze)
        w.panel(s, 4.77, width-.18, 2.37, room_window("52656a", *w.pt(s, 4.77)), .16)
        w.panel(s, 7.28, width-.18, .74, glass("718388"), .16)
        for dx in (-1, 1):
            w.panel(s+dx*width/4, 4.69, .09, 3.39, bronze, .2)
        if m.detail:
            w.panel(s, 7.25, .09, .84, bronze, .2)
    for i in range(7):
        s = mid+(i-3)*pitch
        for z, h in ([(0, 3.86)] if i%2 else [(0, 3.86), (4.66, 3.48)]):
            w.box(s, z, .32, .33, h, cream)
            if m.detail:
                w.box(s, z+h-.24, .41, .45, .2, edge)
                w.box(s, z, .39, .42, .22, "b7a891")
                w.panel(s, z+.3, .09, h-.66, "caba9e", .2)
    for z, h, d, paint in [(8.14,.15,.52,edge), (8.3,.72,.33,cream),
                            (9.02,.16,.47,shadow), (9.18,.22,.68,edge)]:
        w.box(mid, z, w.length, d, h, paint)
    if m.detail:
        w.panel(mid, 8.35, w.length-.4, .06, red, .2)
        for s in (.54, w.length-.54):
            w.panel(s, 8.4, .55, .55, red, .21)
            w.panel(s, 8.46, .43, .43, cream, .25)
    for i in range(6):
        s = mid+(i-2.5)*pitch
        for j in range(5):
            z = 9.76+3.66*j
            tint = room_window(("43545d","556773","4c5e69")[(i+2*j)%3], *w.pt(s,z))
            if j == 4:
                w.arch(s, z-.1, 1.98, 3.35, cream, .06)
                w.arch(s, z, 1.64, 3.05, shadow, .1)
                w.arch(s, z+.08, 1.48, 2.85, buff, .14)
                w.box(s, z-.08, 1.35, .36, 2.24, bronze)
                w.panel(s, z, 1.16, 2.08, tint, .215)
                if m.detail:
                    w.box(s, z+2.86, .25, .41, .36, edge)
            else:
                w.box(s, z-.08, 1.44, .16, 2.42, bronze)
                w.panel(s, z, 1.28, 2.25, tint, .12)
                if m.detail:
                    w.box(s, z-.17, 1.6, .32, .11, cream)
                    w.panel(s, z+2.4, 1.52, .19, "bdab96", .05)
            if m.detail:
                w.panel(s, z+1.47, 1.29, .065, bronze, .25 if j==4 else .16)
    for z,h,d,c in [(24,.18,.38,cream),(27.65,.16,.48,edge),(27.81,.39,.4,shadow),
                    (28.2,.2,.78,cream),(28.4,.18,1.02,edge),(29.17,.23,.48,cream)]:
        w.box(mid,z,w.length,d,h,c)
    if m.detail:
        for i in range(36):
            w.box((i+.5)*w.length/36,27.86,.22,.7,.34,edge)
        for i in range(7):
            w.box(mid+(i-3)*pitch,24.21,.23,.21,3.4,cream)
            w.box(mid+(i-3)*pitch,26.42,.4,.39,.16, edge)


def service(m, w, count, first):
    for row in range(first, 7):
        z = .98+row*4.06
        for i in range(count):
            s = (i+.5)*w.length/count
            width = min(1.54, .57*w.length/count)
            w.panel(s,z,width,2.32,room_window("52616a",*w.pt(s,z)),.06)
            if m.detail:
                w.panel(s,z-.08,width+.2,2.48,bronze,.025)
                w.panel(s,z+1.35,width,.09,bronze,.1)
                w.box(s,z-.17,width+.26,.29,.13,"ad9b85")


def build(m):
    m.prism(PLAN, 0, 29.4, brick("a58470"), cap="807973")
    front = m.wall(*PLAN[:2])
    front.panel(front.length/2,9.39,front.length,20,buff,.025)
    bank(m,front)
    rear = m.wall(*PLAN[7:9])
    service(m, rear, 5, 1)
    for s in (2, 5, 8, 11, 13.6):
        rear.box(s,0,2.15,.18,3.96,bronze)
        rear.panel(s,.49,1.94,3.23,glass("485458"),.13)
        if m.detail:
            rear.panel(s,2.84,2,.12,bronze,.17)
    for h in (4, 27.98, 29.86):
        rear.box(rear.length/2,h,rear.length,.52,.24,cream)
    service(m,m.wall(PLAN[3],PLAN[5]),10,1)
    service(m,m.wall(PLAN[2],PLAN[3]),3,1)
    service(m,m.wall(PLAN[8],PLAN[0]),18,6)

    # Adjust survey roof faces to the street and party lines.
    a,b,c,d,e,f = (17.78,3.37),(15.97,10.19),(23.66,12.205),(25.47,5.37),(21.78,8.43),(21.47,9.56)
    m.prism([d, *PLAN[5:9], c],29.4,30.2,buff,cap="a1978a")
    m.prism([a,d,(24.47,9.12),e,f,(16.47,8.24)],29.4,36.1,brick("947365"),cap="726f6b")
    m.prism([(16.47,8.24),f,e,(24.47,9.12),c,b],29.4,38.1,brick("b08e77"),cap="c1b7a5")
    for x,y,width,depth,h in [(-15.61,.94,5.23,2.16,32.6),(.63,4.51,3.89,3.19,33.4),
                               (5.19,4.2,2.8,6.17,33.4)]:
        m.box(x,y,29.4,width,depth,h-29.4,metal("77736b"),.255,"8c8b83")
        if m.detail:
            m.box(x,y,h-.24,width+.16,depth+.16,.22,metal("cbc6b7"),.255)
    if m.detail:
        wall = m.wall(a,d)
        for i in range(3):
            s = (i+.5)*wall.length/3
            wall.box(s,31,1.59,.2,2.25,metal("434442"))
            for j in range(6):
                wall.panel(s,31.12+j*.34,1.53,.09,"999589",.14)
        for x,y in [(-8,-1),(-6,-.48),(11,6.6),(13,7.12)]:
            m.box(x,y,29.4,1.38,1.8,.73,"b1ada0",.255)
            m.column(x,y,30.13,.51,.13,"514f4b",10)
