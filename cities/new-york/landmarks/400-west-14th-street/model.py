"""Joseph M. Dunn warehouse at the southwest corner of Ninth and 14th."""
from math import cos, sin
from art import brick, glass, room_window

PLACE = dict(name="400 West 14th Street", group="building",
             at=[-74.0057699, 40.7408167], angle=-29.07878,
             replace=[[0, 0, 4, 4]], view=[1, 2, 13, 19.36, 59, -100])

W, E, S, N = -7.811, 7.224, -17.108, 14.908
PLAN = [(W, -12.475), (-.087, -12.475), (-.087, S), (E, S), (E, N), (W, N)]
iron, edge, black = "322f30", "514949", "221f23"
stone, shade = "d9c3a4", "ae9077"
red, rust = brick("b35d43"), brick("984831")


def shop(m, wall, count):
    pitch = wall.length / count
    mid = wall.length / 2
    wall.box(mid, 0, wall.length, .18, 4.86, black)
    for i in range(count):
        x = pitch * (i + .5)
        width = pitch - .42
        office = count == 6 and i == 5
        door = (count == 6 and i == 4) or (count == 12 and i in (3, 6))
        if office:
            wall.panel(x, .06, width, 4.18, "61574e", .115)
            wall.box(x, 0, 1.49, .15, 2.67, iron, .15)
            wall.panel(x, .06, 1.27, 2.48, black, .24)
            wall.box(x, 4.02, width, .71, .25, iron, .43)
            if m.detail:
                wall.box(x+.47, .91, .09, .09, .38, stone, .26)
            continue
        sill = .21 if door else .65
        pane = room_window("685c55" if i%3 else "504d49", *wall.pt(x, sill))
        wall.panel(x, sill, width, 3.17-sill, pane, .13)
        wall.panel(x, 3.45, width, .69, glass("536063"), .13)
        if door:
            wall.box(x, .05, .12, .15, 3.14, edge, .15)
        if m.detail:
            wall.box(x, sill-.1, width+.07, .18, .1, edge, .14)
            wall.box(x, 3.26, width+.07, .16, .084, iron, .14)
            for side in (-1, 1):
                wall.box(x+side*(width/2+.03), .03, .1, .14, 4.17, iron, .16)
                if door:
                    wall.box(x+side*.15, 1, .038, .07, .63, shade, .16)
    for i in range(count+1):
        x = min(wall.length-.2, max(.2, pitch*i))
        wall.box(x, 0, .31, .28, 4.32, iron, .15)
        if m.detail:
            for z,w,h in [(0,.39,.42),(1.22,.36,.09),(3.75,.35,.12),(4.08,.4,.16)]:
                wall.box(x, z, w, .26, h, edge, .22)
            for d in (-.08,0,.08):
                wall.panel(x+d, 1.37, .033, 2.3, black, .305)
    for z,d,h,t in [(4.23,.42,.5,iron),(4.73,.63,.16,edge),(4.89,.73,.09,black)]:
        wall.box(mid, z, wall.length, d, h, t, .08)


def elevation(m, wall, count):
    shop(m, wall, count)
    pitch = wall.length/count
    mid = wall.length/2
    group = 3 if count == 6 else 4
    for j in range(count//group+1):
        x = min(wall.length-.22, max(.22, pitch*group*j))
        wall.box(x, 4.98, .43, .19, 15.1, red, .015)
    for level,z in enumerate((5.13,8.72,12.31,15.9)):
        h = 2.58 if level==0 else 2.34
        wall.panel(mid,z+h-.08,wall.length,.18,stone,.125)
        for j in range(count//group):
            x = pitch*group*(j+.5)
            wall.box(x,z-.13,pitch*group-.48,.28,.13,shade,.07)
        for i in range(count):
            x = pitch*(i+.5) + (.14 if i%group==0 else -.14 if i%group==group-1 else 0)
            w = 1.38 if count==12 else 1.32
            tint = ("56646b","48555f","647076","505960")[(i*3+level)%4]
            wall.panel(x,z,w,h,black,.048)
            wall.panel(x,z+.074,w-.15,h-.15,room_window(tint,*wall.pt(x,z)),.075)
            if m.detail:
                wall.box(x,z+h,w+.17,.24,.29,stone,.064)
                wall.panel(x,z+h*.49,w-.09,.085,iron,.109)
                wall.box(x,z-.065,w+.1,.24,.075,stone,.143)
                for d in (-1,1):
                    wall.box(x+d*w/2,z,.069,.13,h-.025,iron,.033)
            else:
                wall.panel(x,z+h,w+.17,.29,stone,.16)
    for z,d,h,t in [(18.92,.31,.19,stone),(19.15,.28,.14,rust),
                    (19.84,.36,.19,rust),(20.03,.43,.2,"995740")]:
        wall.box(mid,z,wall.length,d,h,t,.045)
    if m.detail:
        for j in range(count):
            x = pitch*(j+.5)
            wall.box(x,19.38,pitch-.32,.2,.32,rust,.037)
            wall.panel(x,19.44,pitch-.5,.2,"b76346",.15)
            for k in range(6):
                wall.box(x+(k-2.5)*pitch/6,19.7,.18,.26,.14,"aa5638",.063)


def escape(m):
    x, y = E+1.17, 6.9
    for i,z in enumerate((5.02,8.61,12.2,15.79)):
        m.box(E+.54,y,z,1.34,5.24,.13,iron)
        for side in (-1,1):
            b = y+side*2.55
            m.box(E+.56,b,z+1.04,1.22,.065,.075,black)
            for u in (E+.13,x):
                m.box(u,b,z+.13,.065,.066,.91,black)
            if m.detail:
                m.beam((E,b,z-.77),(x,b,z+.04),.049,iron,4)
        m.box(x,y,z+1.04,.075,5.12,.075,black)
        posts = 24 if m.detail else 6
        for j in range(1,posts):
            m.box(x,y-2.55+5.1*j/posts,z+.13,.044,.045,.91,iron)
        if i==3:
            continue
        for u in (E+.32,E+.95):
            m.beam((u,y-.99,z+.09),(u,y+1,z+3.66),.08,iron,4)
        for j in range(1,13 if m.detail else 7):
            f = j/(13 if m.detail else 7)
            m.box(E+.635,y-.99+1.99*f,z+.09+3.57*f,.68,.15,.064,iron)


def roof(m):
    for a,b in zip(PLAN,PLAN[1:]+PLAN[:1]):
        wall = m.wall(a,b)
        wall.box(wall.length/2,19.68,wall.length,.21,.55,rust,-.105)
    m.box(2.115,-15.24,19.7,4.36,3.63,2.7,brick("896051"),top="bbb7ae")
    for y in (-11,-9,5.5,7.5):
        m.box(-6.32,y,19.7,1.49,1.59,.84,"98928a")
        if m.detail:
            m.column(-6.32,y,20.54,.53,.07,iron,10)
            m.column(-6.32,y,20.61,.18,.07,"a9a69b",8)
    if m.detail:
        for x,y in [(-4,3),(-4,-5),(3,-7),(1,1),(-5,6)]:
            m.column(x,y,19.7,.14,.54,edge,6)
            m.column(x,y,20.24,.22,.1,"b5b3ac",6)
    # Angled advertisement structure with an empty face and raking stays.
    angle = -.52
    def pt(s,d,z):
        return (.67+s*cos(angle)-d*sin(angle),10.45+s*sin(angle)+d*cos(angle),z)
    m.box(*pt(0,0,21.24),12.7,.21,9.75,"cec4bc",angle)
    for s in (-5.7,-1.9,1.9,5.7):
        m.box(*pt(s,-.16,19.7),.18,.22,10.99,iron,angle)
        m.beam(pt(s,-3.52,19.7),pt(s,-.17,29.76),.102,iron,4)
        if m.detail:
            m.beam(pt(s,-3.52,19.8),pt(s,-.16,19.8),.12,edge,4)
            m.beam(pt(s,-.1,20.86),pt(s,.95,20.86),.049,iron,4)
            m.box(*pt(s,.95,20.84),.52,.27,.21,edge,angle)
    for z in (21.28,30.94):
        m.box(*pt(0,-.1,z),12.84,.34,.112,edge,angle)
    if m.detail:
        for z in (23.8,26.1,28.4):
            m.box(*pt(0,-.23,z),12.57,.13,.11,iron,angle)


def build(m):
    m.prism(PLAN,0,19.7,red,cap="d6d0c3")
    elevation(m,m.wall((E,S),(E,N)),12)
    elevation(m,m.wall((E,N),(W,N)),6)
    escape(m)
    roof(m)
