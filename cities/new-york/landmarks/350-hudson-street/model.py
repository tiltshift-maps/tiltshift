"""350 Hudson, from Charlton around Hudson to King."""
from art import rectangle, room_window, metal, glass, circle

PLACE = dict(name="350 Hudson Street", at=[-74.00683372, 40.72765218],
             group="building", angle=-6.97749, replace=[[0, 0, 6, 6]],
             view=[0, 0, 20, 18.55, 57, 56])

stone = "cbbda6"
rib = "ded1bb"
deck = "aa9b88"
basalt = "494443"
sash = metal("353639")
zinc = metal("838585")


def crown(m, wall, pitch, end):
    # Smoothly rising attic above each end light, fluted under the coping.
    count = 6 if m.detail else 3
    for i in range(count):
        def point(k, out, top):
            t = k/count
            return wall.pt(end + (1 if not end else -1)*pitch*t,
                           34.3 + (1.95*(1-t*t) if top else 0), out)
        for a,b in [(i,i+1)] if not end else [(i+1,i)]:
            for depth, j, k in [(0,a,b),(-.33,b,a)]:
                m.quad(point(j,depth,False), point(k,depth,False),
                       point(k,depth,True), point(j,depth,True), rib)
            m.quad(point(a,0,True), point(b,0,True),
                   point(b,-.33,True), point(a,-.33,True), stone)
    if m.detail:
        for i in range(11):
            t = .18 + i*.057
            wall.panel(end + (1 if not end else -1)*pitch*t, 34.1,
                       .14, 1.65-1.8*t*t, "968671", .065)


def street(m, w, hudson):
    n = 9 if hudson else 7
    pitch = w.length/n
    for end in [0,w.length]:
        crown(m,w,pitch,end)
    w.box(w.length/2,6.47,w.length,.54,.32,sash,.08)
    w.box(w.length/2,34.06,w.length-2*pitch,.48,.27,stone,-.13)
    for i in range(1,n):
        u = pitch*i
        w.box(u,6.79,1.02,.46,27.84,rib,.09)
        w.box(u,34.63,.83,.4,.32,stone,.09)
        if m.detail:
            w.box(u,34.95,.63,.34,.16,rib,.09)
            w.box(u,2.64,.2,.27,.82,"f6e4c3",.09)
    for i in range(n):
        u = (i+.5)*pitch
        width = pitch-1.22
        lobby = hudson and i==4
        service = not hudson and i==3
        door = lobby or (not service and i in (1,n-2))
        sill = .1 if door or service else .93
        w.panel(u,sill,width,5.87-sill,"27262a",.06)
        if lobby:
            w.box(u,0,width+.22,.34,6.4,"bba884",.015)
            w.panel(u,.08,width-.36,5.85,"342f29",.25)
            w.box(u,5.33,width+.4,1.72,.25,sash,.75)
        if not service:
            d = .34 if lobby else .13
            span = width-(.88 if lobby else .31)
            w.panel(u,sill,span,3.45-sill,room_window("655e55",*w.pt(u,sill)),d)
            w.panel(u,3.91,span,1.37,glass("353942"),d)
            for j in range(1,6):
                if m.detail or j==3:
                    w.panel(u+(j/6-.5)*span,sill,.115,5.28-sill,sash,d+.075)
            if door:
                w.panel(u,.16,1.84,3.26,sash,d+.14)
                for dx in [-.44,.44]:
                    w.panel(u+dx,.36,.73,2.86,glass("736859"),d+.21)
        elif m.detail:
            for j in range(14):
                w.panel(u,.4+j*.32,width-.24,.12,basalt,.13)
        for floor in range(7):
            z = 7.38+floor*3.79
            w.panel(u,z-.13,width+.18,2.98,sash,.055)
            if service:
                if m.detail:
                    for j in range(9):
                        w.panel(u,z+j*.31,width,.09,"56575a",.14)
                continue
            tint = ("53606a","66737b","5a6670","475864")[(3*i+floor*5+floor//2)%4]
            w.panel(u,z,width,2.68,room_window(tint,*w.pt(u,z)),.125)
            w.panel(u,z+1.88,width,.105,sash,.19)
            for j in range(1,4):
                if m.detail or j==2:
                    w.panel(u+width*(j/4-.5),z,.11,2.68,sash,.255)
            if m.detail:
                w.box(u,z-.24,width+.29,.36,.13,"938779",.09)
                w.panel(u,z+2.87,width+.15,.13,"a29483",.07)


def roof(m):
    upper = rectangle(-.54,-.51,32.46,48.16)
    m.prism(upper,34.3,39,"767473",cap="e1ddcf")
    for i,w in enumerate(m.walls(upper)):
        count = 12 if i%2 else 8
        step = w.length/count
        for j in range(count):
            u = (j+.5)*step
            w.panel(u,34.64,step-.23,3.53,room_window("536673",*w.pt(u,34.64)),.075)
            if m.detail:
                w.panel(u,34.64,.11,3.53,sash,.15)
                w.panel(u,37.44,step-.23,.11,sash,.21)
        w.box(w.length/2,38.78,w.length,.32,.37,"c6bfb1")
    for x,y,a,b,h in [(-.69,-2.27,6.76,11.2,3.9),(6.71,4.75,4.66,4.42,2.8)]:
        m.box(x,y,39,a,b,h,"aaa59a",top="eae5d8",bottom=False)
        if m.detail:
            m.box(x,y,39+h-.18,a+.25,b+.25,.16,zinc)
            for j in range(5):
                m.box(x,y-b/2,40+j*.24,a*.62,.24,.12,sash)
    for j in range(8):
        y=2.2+j*2.4
        m.box(14.05,y,39,1.81,2.13,1.16,"adaaa2",top="d5d3ca",bottom=False)
        if m.detail:
            m.column(14.05,y,40.16,.65,.14,zinc,10,cap=sash)
    # Braced steel tower, full bearing plate under the staved tank.
    x,y=-7.74,-.33
    for i in [-1,1]:
        for j in [-1,1]:
            a,b=x+i*2.36,y+j*2.36
            m.box(a,b,39,.32,.32,4.34,sash,bottom=False)
            if m.detail:
                m.beam((a,b,39.14),(x-i*2.36,b,43.26),.105,sash,4)
                m.beam((a,b,39.14),(a,y-j*2.36,43.26),.105,sash,4)
    m.box(x,y,43.34,5.54,5.54,.31,sash)
    n=16 if m.detail else 10
    base = 43.65
    for z in ([43.76,44.34,45.14,46.22,47.36,48.27] if m.detail else [43.76,48.27]):
        m.column(x,y,base,2.32,z-base,"936c4f",n,cap=False)
        m.lathe(x,y,[(2.32,z),(2.39,z+.03),(2.39,z+.11),(2.32,z+.14)],sash,n)
        base = z+.14
    m.column(x,y,base,2.32,48.55-base,"936c4f",n,cap=False)
    m.column(x,y,48.55,2.48,1.06,"a3886d",n,upper=.16)
    m.cap(circle(x,y,2.48,n)[::-1],48.55,basalt)


def build(m):
    plan = rectangle(0,0,45.314,61.115)
    m.prism(plan,-.45,6.79,basalt,cap=False)
    m.prism(plan,6.79,34.3,stone,cap=deck)
    for i,w in enumerate(m.walls(plan)):
        if i!=1:
            street(m,w,i==3)
    roof(m)
