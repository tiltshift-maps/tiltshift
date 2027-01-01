"""The Haughwout store, looking up at the corner of its two iron arcades."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="E. V. Haughwout Building", at=[-73.99947797, 40.72181339],
             group="building", replace=[[0, 0, 3, 3]], view=[-3, 0, 12, 19.52, 57, 66])

NW, SW, SE = (-6.70, 16.16), (-17.74, -.78), (9.95, -15.61)
plan = [NW, SW, SE, (16.36, -5.76), (11.14, -2.35), (14.29, 2.48)]
iron, edge, shade = "cec5b6", "eee5d6", "968c80"
frame, rail = "493f3b", metal("999995")


def arcade(m, w, count):
    step = (w.length - .4) / count
    mid = w.length / 2
    front = count == 9

    def band(z, h, d, paint):
        w.box(mid, z, w.length, d+.04, h, paint, d/2-.02)

    band(4.61, .51, .32, shade)
    band(5.12, .16, .46, edge)
    for j in range(count):
        u = .2 + step*(j+.5)
        door = 3 <= j <= 5 if front else j == 12
        low = .12 if door else (.59 if front or j < 8 else 2.22)
        w.panel(u, low, step-.33, 4.58-low, room_window("41525a", *w.pt(u,low)), .06)
        if m.detail:
            w.panel(u, 3.46, step-.29, .12, frame, .11)
            w.panel(u, low, .08, 4.5-low, frame, .11)
            w.box(u, low-.11, step-.31, .24, .11, shade, .11)
            if door:
                for x in (u-.44, u+.44):
                    w.panel(x, .13, .82, .48, frame, .13)
                    w.panel(x, 1, .055, .68, "c09c62", .14)
    for i in range(count+1):
        u = .2 + step*i
        w.box(u, 0, .45, .41, .75, shade, .13)
        m.column(*w.xy(u,.12), .75, .18, 3.56, iron, 8 if m.detail else 4)
        w.box(u, 4.31, .53, .48, .3, edge, .12)

    for k, z in enumerate((5.28, 9.8, 14.07, 18.13)):
        stop = (9.8, 14.07, 18.13, 22.12)[k]
        spring = stop-1.44
        band(stop-.46, .34, .29, shade)
        band(stop-.12, .12, .42, edge)
        if m.detail:
            band(stop-.51, .09, .35, iron)
            band(z+.35, .09, .28, edge)
        for i in range(count+1):
            u = .2+i*step
            if m.detail:
                w.box(u, z, .46, .37, .43, iron, .1)
                w.panel(u, z+.08, .24, .25, shade, .31)
                m.column(*w.xy(u,.16), z+.43, .154, stop-z-1.21, edge, 7, upper=.127, cap=False)
                w.box(u, stop-.78, .41, .39, .27, iron, .16)
            else:
                w.panel(u,z,.35,stop-z-.46,edge,.15)
        for i in range(count):
            u = .2+(i+.5)*step
            pane = room_window(("405462","53646a","384a54")[(i+k)%3], *w.pt(u,z+.44))
            w.panel(u,z+.44,1.36,spring-z-.44,pane,.064)
            n = 8 if m.detail else 4
            def arc(j, r, out):
                return w.pt(u+r*cos(pi*j/n),spring+r*sin(pi*j/n),out)
            for j in range(n):
                m.tri(w.pt(u,spring,.064),arc(j,.68,.064),arc(j+1,.68,.064),pane)
                if m.detail:
                    m.quad(arc(j,.68,.13),arc(j,.91,.21),arc(j+1,.91,.21),arc(j+1,.68,.13),edge)
            if not m.detail:
                continue
            for sign in (-1,1):
                x = u+sign*.778
                w.panel(x,z+.43,.18,spring-z-.43,edge,.148)
                w.panel(x,spring-.22,.29,.22,shade,.18)
                w.panel(x,spring-.06,.32,.08,edge,.21)
            w.panel(u,spring+.61,.15,.33,iron,.245)
            w.panel(u,z+.44,.062,spring-z+.21,frame,.109)
            for y in (spring-.085, z+1.32):
                w.panel(u,y,1.36,.09,frame,.106)
            w.panel(u,z+.04,1.61,.29,"645954",.075)
            for j in range(-3,4):
                w.panel(u+j*.217,z+.04,.105,.29,iron,.155)
    band(22.12,.47,.36,iron)
    band(22.59,.17,.62,shade)
    band(22.76,.14,.77,edge)
    if m.detail:
        for j in range(count*3):
            w.box(.2+(j+.5)*step/3,22.29,.21,.36,.3,edge,.47)

    if front:
        # A projecting circular dial with a dark bezel and two hands.
        for r, d, tint in ((.87,.41,frame),(.8,.46,"d0b077"),(.74,.50,"faf5df")):
            def rim(i):
                return w.pt(mid+r*cos(i*pi/12),8.14+r*sin(i*pi/12),d)
            for i in range(24):
                m.tri(w.pt(mid,8.14,d),rim(i),rim(i+1),tint)
        for x,y in ((.55,.16),(-.23,-.37)):
            m.beam(w.pt(mid,8.14,.56),w.pt(mid+x,8.14+y,.56),.048,frame,4)
        return

    left, right = step*1.38, step*4.45
    for i,z in enumerate((5.32,9.84,14.11,18.17)):
        w.box((left+right)/2,z,right-left,1.24,.11,rail,.84)
        for x in (left,right):
            m.beam(w.pt(x,z+.99,.27),w.pt(x,z+.99,1.44),.04,rail,4)
        m.beam(w.pt(left,z+.99,1.44),w.pt(right,z+.99,1.44),.044,rail,4)
        for j in range(9):
            x = left+(right-left)*j/8
            m.wire(w.pt(x,z,1.44),w.pt(x,z+1,1.44),.034,rail)
            if m.detail and j:
                for a in (0,1):
                    m.wire(w.pt(x,z+.97*a,1.44),w.pt(x-(right-left)/8,z+.97*(1-a),1.44),.018,rail)
        a,b = ((right-.48,2.22) if not i else (left+.54,(5.43,9.95,14.22)[i-1]))
        for d in (.65,1.26):
            m.beam(w.pt(a,b,d),w.pt(right-.46,z+.1,d),.047,rail,4)
        if m.detail:
            for j in range(1,14):
                x = a+(right-.46-a)*j/14
                w.box(x,b+(z-b)*j/14,.33,.65,.052,rail,.96)


def build(m):
    m.prism(plan,0,22.9,brick("94786a"),"514e51")
    for i, n in enumerate((9,14)):
        w = m.wall(plan[i],plan[i+1])
        w.panel(w.length/2,0,w.length,22.88,iron,.024)
        arcade(m,w,n)
    # Distances along and inward from the party wall with 494 Broadway.
    roof = m.wall(NW,plan[-1])
    def block(u,v,z,a,b,h,c):
        roof.box(u,z,a,b,h,c,v)
    for a,b in zip(plan,plan[1:]+plan[:1]):
        w = m.wall(a,b)
        w.box(w.length/2,22.90,w.length,.18,.28,"847c74",-.1)
    block(2.4,2.5,22.9,3.9,3.9,1.68,"706966")
    block(2.4,2.5,24.58,4.1,4.1,.13,"938c83")
    block(22.85,3.05,22.9,3.1,3.65,2.1,"93877a")
    block(22.85,3.05,25,3.28,3.84,.12,"c6bcaa")
    for v in (3.66,5.04):
        block(17.64,v,22.9,7.85,1.19,.54,"817c78")
        block(17.64,v,23.44,7.66,1.07,.1,glass("96adb1"))
        if m.detail:
            for j in range(7):
                block(14.4+j*1.08,v,23.54,.064,1.12,.06,rail)
    for u,v in ((23,10),(24,13),(26,10)):
        block(u,v,22.9,2.12,1.82,1.25,"a4a09b")
        m.column(*roof.xy(u,v),24.15,.62,.12,shade,10)
    if m.detail:
        for v in (1.2,14.1):
            for j in range(12):
                block(3+1.9*j,v,22.9,.09,.09,.95,rail)
            block(13.45,v,23.85,21,.075,.075,rail)
    # Estimated sprinkler tank in the rear Broome corner.
    x,y = roof.xy(28.48,14.36)
    for i in (-1,1):
        for j in (-1,1):
            block(28.48+i*1.28,14.36+j*1.28,22.9,.19,.19,2.78,frame)
    block(28.48,14.36,25.68,4.04,4.04,.24,frame)
    m.column(x,y,25.92,1.89,3.23,"a78262",16)
    m.column(x,y,29.15,2,.76,"82766a",16,upper=.08)
    if m.detail:
        for i in range(5):
            m.column(x,y,26.13+i*.69,1.93,.074,frame,16,cap=False)
