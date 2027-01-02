"""The two street elevations share a four-light module, stretched on Greenwich."""
from math import pi, sin, cos
from art import brick, metal, glass, room_window

PLAN = [(-14.413, -10.488), (15.586, -10.486), (15.583, 8.95),
        (-1.731, 8.949), (-1.731, 12.278), (-14.416, 12.277)]
PLACE = dict(name="Tribeca Film Center", group="building",
             at=[-74.00991101, 40.71960793], angle=-6.91,
             view=[-1, -2, 17, 19.23, 43, 69], frame=390,
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-14.414, 11.36), (-1.732, 11.376),
                           (-1.732, 12.277), (-14.414, 12.277)]])

WALL = brick("a85844")
RED = brick("b7624d")
SAND = "dbc8a7"
SHADE = "9e8872"
IRON = metal("333134")
GREEN = metal("27514b")
ZINC = metal("797875")


def arch(m, w, x, pitch):
    # Each half has its own sash and a straight brick mullion at the crown.
    for side in (-1, 1):
        paint = room_window("465968", *w.pt(x + side*pitch*.45, 26))
        n = 7 if m.detail else 4
        for i in range(n):
            def point(j, r, out):
                a = (.5*pi-.21)*j/n
                return w.pt(x + side*r*pitch*cos(a), 26.15 + 2.13*r*sin(a), out)
            def strip(a, b, c, d, color):
                m.quad(*( (a,b,c,d) if side > 0 else (b,a,d,c) ), color)
            def foot(j):
                return w.pt(x + side*.74*pitch*cos((.5*pi-.21)*j/n), 25.82, .07)
            strip(foot(i+1), foot(i), point(i,.74,.07), point(i+1,.74,.07), paint)
            strip(point(i,.8,.12), point(i,.92,.12),
                  point(i+1,.92,.12), point(i+1,.8,.12), RED)
            if m.detail:
                strip(point(i,.74,.09), point(i,.8,.09),
                      point(i+1,.8,.09), point(i+1,.74,.09), IRON)
        if m.detail:
            w.panel(x+side*.43*pitch,26.1,.53*pitch,.065,IRON,.1)
    w.panel(x,25.68,pitch*1.6,.14,SAND,.12)
    w.box(x,27.87,.59,.4,.56,SAND,.22)


def shop(m, w, n):
    span = w.length/(n//2)
    for i in range(n//2):
        x = span*(i+.5)
        door = i == (0 if n == 8 else 2)
        w.panel(x,.05,span-1,4.45,GREEN,.06)
        paint = room_window("384f50", *w.pt(x,1))
        sill = .32 if door else .83
        w.panel(x,sill,span-1.38,3.82-sill,paint,.1)
        w.panel(x,sill,.14,3.84-sill,GREEN,.15)
        w.panel(x,2.81,span-1.27,.16,GREEN,.16)
        if m.detail:
            for sign in (-1,1):
                w.panel(x+sign*(span-1.38)/4,2.95,.075,.87,GREEN,.17)
                if door:
                    w.box(x+sign*.19,1.1,.06,.12,.63,SAND,.2)
        if door:
            w.box(x,0,span-1.1,.86,.21,SHADE,.43)
    for i in range(n//2+1):
        x = min(w.length-.32,max(.32,i*span))
        width = .62 if i in (0,n//2) else 1.04
        w.box(x,0,width,.26,1.24,"bba691",.07)
        if m.detail:
            m.beam(w.pt(x,2.92,.01),w.pt(x,3.86,2.13),.082,IRON,4)
    # Mitred corner of the former loading canopy.
    corner = n == 12
    a,b = 0,w.length
    c,d = (-2.2,b) if corner else (0,b+2.2)
    m.quad(w.pt(c,3.84,2.2),w.pt(d,3.84,2.2),w.pt(b,4.38),w.pt(a,4.38),"82523e")
    w.box((c+d)/2,3.69,d-c,.13,.17,IRON,2.17)


def street(m, w, n):
    length = w.length
    pitch = (length-1)/n
    shop(m,w,n)
    for z,depth,h,color in [(4.53,.4,.51,SHADE),(13.16,.51,.43,SAND),
                            (28.65,.62,.26,SHADE),(28.91,.96,.46,SAND),
                            (32.91,.48,.31,SAND),(34.61,.32,.17,SAND)]:
        w.box(length/2,z,length,depth,h,color,depth*.45)
    w.box(length/2,34.76,2*pitch,.29,.39,RED)
    w.box(length/2,35.15,2*pitch+.13,.39,.13,SAND)
    if m.detail:
        for i in range(n*6):
            w.box((i+.5)*length/(6*n),28.44,.21,.33,.22,SAND,.18)
        for z,count in [(5.16,18),(29.5,8)]:
            for j in range(count):
                w.panel(length/2,z+.434*j,length,.063,"773d32",.024)
    for k in range(0,n,4):
        center = .5+(k+2)*pitch
        arch(m,w,center,pitch)
        for z in (13.94,17.87,21.8):
            w.panel(center,z-.13,1.62*pitch,.13,SAND,.125)
            w.panel(center,z+2.65,1.62*pitch,.39,SAND,.125)
        if m.detail:
            for sign in (-1,1):
                w.box(center+sign*.899*pitch,13.61,.12,.16,12.59,RED,.058)
    for i in range(n):
        x = .5+(i+.5)*pitch
        paired = i%4 in (1,2)
        for floor,z in enumerate((5.21,9.32,13.94,17.87,21.8,25.82,29.48)):
            if paired and floor == 5:
                continue
            s = x + ((.05 if i%4==1 else -.05)*pitch if paired and 2<=floor<=4 else 0)
            width = 1.36 if floor in (0,1) else 1.29
            h = (3.01,2.88,2.65,2.65,2.65,2.4,2.87)[floor]
            pane = room_window(("405665","526775","394958")[(i*3+floor+i//3)%3],*w.pt(s,z))
            w.panel(s,z,width,h,IRON,.055)
            w.panel(s,z+.1,width-.19,h-.2,pane,.086)
            if m.detail:
                w.panel(s,z+h*.51,width-.15,.085,IRON,.123)
                w.panel(s,z+h-.2,width,.12,"262226",.128)
            if floor == 0:
                w.panel(s,z+h,width+.06,.34,SAND,.11)
            if floor==1 or (not paired and 2<=floor<=5):
                w.panel(s,z-.12,width+.1,.12,SAND,.11)
                if m.detail:
                    w.panel(s,z-.52,.18,.095,IRON,.07)
            if m.detail and (floor in (1,6) or (not paired and 2<=floor<=5)):
                t = z+h
                m.quad(w.pt(s-.67,t,.1),w.pt(s+.67,t,.1),
                       w.pt(s+.93,t+.47,.1),w.pt(s-.93,t+.47,.1),RED)
        if not paired:
            for sign in (-1,1):
                at = x+sign*.91
                w.box(at,27.72,.29,.43,.92,SAND,.18)
                if m.detail:
                    w.box(at,28.27,.37,.62,.34,"e4d7be",.36)
                    w.box(at,27.64,.36,.37,.14,SHADE,.17)
    # Plain recessed tablet in lieu of the lettering.
    w.panel(length/2,8.58,5.43,.68,GREEN,.09)
    w.panel(length/2,8.64,5.29,.55,SAND,.13)


def roof(m):
    for wall in m.walls(PLAN):
        wall.box(wall.length/2,34,wall.length,.26,.64,WALL,-.13)
    m.prism([(-12.25,6.74),(-5.34,6.74),(-5.34,8.95),(-1.74,8.95),
             (-1.74,12.25),(-12.25,12.25)],34,36.7,"837371",ZINC)
    m.prism([(9.84,4.13),(12.36,4.13),(12.36,5.75),(15.55,5.75),
             (15.55,8.91),(9.84,8.91)],34,37,"827a71",ZINC)
    # Long gable over the southern roof room.
    m.box(6.28,-3.58,34,12.08,3.66,2.21,brick("885045"),top=False)
    for x,u in [(.24,12.32),(12.32,.24)]:
        y = -5.41 if x<1 else -1.75
        m.quad((x,y,36.21),(u,y,36.21),(u,-3.58,37.4),(x,-3.58,37.4),metal("985b4d"))
        m.tri((x,-5.41,36.21),(x,-1.75,36.21),(x,-3.58,37.4),WALL)
    m.box(-2,-1.21,34,3.1,10.7,.48,ZINC,top=glass("4b6068"))
    for i in range(8):
        m.box(-2,-6.52+i*1.51,34.45,3.14,.085,.1,"adb0a6")
    m.box(-2,-1.21,34.47,.1,10.7,.11,"adb0a6")
    m.box(-3.32,6.52,34,3.2,3.28,.85,ZINC)
    m.column(-3.32,6.52,34.8,1.49,1.78,"98745a",12)
    m.column(-3.32,6.52,36.58,1.57,.65,metal("b18a6b"),12,upper=.13)
    if m.detail:
        for z in (35,35.67,36.39):
            m.column(-3.32,6.52,z,1.52,.075,IRON,12)
    m.box(4.84,5.96,34,9.03,3.36,2.13,ZINC,top="bab4a6")
    for x in (1.53,4.72,7.91):
        m.box(x,1.63,34,2.35,4.71,1.52,"aba699")
        for y in (.62,2.74):
            m.column(x,y,35.52,.86,.26,IRON,10)
            if m.detail:
                m.column(x,y,35.78,.62,.06,ZINC,10)
                m.column(x,y,35.84,.2,.1,IRON,8)
    if m.detail:
        for x,y in [(-12,-7.8),(-11.91,2.1),(-6,-8.12),(13.55,-8)]:
            m.box(x,y,34,1.64,1.79,.49,ZINC,top="565453")


def build(m):
    m.prism(PLAN,0,34,WALL,"cec8ba")
    street(m,m.wall(PLAN[0],PLAN[1]),12)
    street(m,m.wall(PLAN[-1],PLAN[0]),8)
    court = m.wall(PLAN[2],PLAN[3])
    for i in range(6):
        for z in (9.5,13.94,17.87,21.8,25.82,29.48):
            x = 1.7+i*2.77
            court.panel(x,z,1.19,2.49,room_window("465460",*court.pt(x,z)),.06)
            if m.detail:
                court.panel(x,z-.14,1.32,.14,SHADE,.09)
                court.panel(x,z+1.24,1.21,.09,IRON,.1)
    roof(m)
