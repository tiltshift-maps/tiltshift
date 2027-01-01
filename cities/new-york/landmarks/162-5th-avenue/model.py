"""Flatiron Institute, formerly the Union Exchange Bank Building."""
from math import pi, sin, cos
from art import brick, glass, metal, room_window

PLACE = dict(name="Flatiron Institute", at=[-73.99080343, 40.74058125],
             angle=-28.86, group="building", view=[2, -2, 25, 18.83, 49, -36],
             detail=52, replace=[[0, 0, 3, 3]])

# CityGML perimeter in street axes, including the short corner bevel.
plan = [(-20.89, -11.675), (23.327, -11.637), (24.241, -10.705),
        (24.197, 8.525), (-13.623, 8.522), (-13.627, 16.31), (-20.89, 16.298)]
cream, pale, shade = "ddceba", "f3e5ce", "a99a87"
iron, recess = metal("343439"), "433e3c"
sills = [10.1, 14.4, 18.29, 22.18, 26.07, 29.96, 34.42, 38.52, 42.92]


def street(m, w, count):
    length = w.length
    avenue = count == 6
    spacing = (length - (4.6 if avenue else 3.6))/(count-1)
    edge = 1 if avenue else 4

    def ledge(z, depth, h, color):
        w.box(length/2, z, length, depth+.04, h, color, depth/2-.02)

    # Stone plinth, rusticated double-height piers and the two entrance blades.
    w.panel(length/2, 0, length, 9, cream)
    ledge(0, .09, .72, "928579")
    spans = ([1, 2, 2, 1] if avenue else [3, 3, 2, 2, 2, 2, 2, 2])
    unit = (length-1.1)/sum(spans)
    cursor = .55
    for k, n in enumerate(spans):
        half = n*unit/2
        s = cursor+half
        width = 2*half-.86
        entry = not avenue and k < 2
        w.panel(s, .12, width, 8.22, iron, .12)
        for j in range(n):
            x = s+(j-(n-1)/2)*width/n
            w.panel(x, 5.18, width/n-.23, 2.94, room_window("536368", *w.pt(x, 5.18)), .16)
            if m.detail:
                w.panel(x, 7.48, width/n-.18, .12, iron, .2)
        if avenue and k == 3:
            w.panel(s, .1, width, 4.8, pale, .17)
            w.arch(s, .12, width-.48, 4.02, "493429", .22)
            w.panel(s, 3, width-.42, .12, iron, .25)
        else:
            panes = 4 if entry else n+1
            for j in range(panes):
                x = s+(j-(panes-1)/2)*width/panes
                w.panel(x, .18 if entry else .48, width/panes-.14, 3.55,
                        glass("789093" if entry else "44575d"), .18)
            if entry:
                w.box(s, 3.86, width+.3, 2.42, .28, iron, 1.18)
                if m.detail:
                    for sign in (-1, 1):
                        w.box(s+sign*.12, .48, .055, .11, 2.75, pale, .26)
                        m.beam(w.pt(s+sign*width*.38, 4.12, 2.1),
                               w.pt(s+sign*width*.38, 6.15, .1), .035, iron)
        if m.detail:
            w.box(cursor, .72, .78, .24, 7.58, cream, .04)
            w.box(cursor, 7.94, 1, .38, .34, pale, .09)
        cursor += 2*half

    for z, d, h, tint in [(8.35,.29,.49,shade),(8.84,.66,.32,pale),
                          (13.67,.34,.34,pale),(33.25,.35,.6,shade),
                          (33.85,.47,.24,pale),(42.1,.38,.31,pale),
                          (45.62,.58,.38,shade),(46,1.12,.44,cream),
                          (46.44,1.21,.22,pale),(46.66,.53,1.04,cream)]:
        ledge(z,d,h,tint)
    if m.detail:
        for z in (9.32, 17.65, 21.54, 25.43, 29.32, 33, 41.88, 47.49):
            ledge(z,.18,.13,pale)
        for i in range(9):
            w.panel(length/2, 14.6+1.98*i, length, .06, shade, .046)
        for i in range(count*3):
            w.box((i+.5)*length/(count*3),45.57,.29,.75,.44,pale,.5)

    for i in range(count):
        s = length/2+(i-(count-1)/2)*spacing
        end = min(i,count-1-i)
        arcade = end >= edge
        pediment = end == edge-1 or end == 0
        for j,z in enumerate(sills):
            width = (1.73 if avenue else 1.31) + (.13 if j==8 else 0)
            h = [3.12,2.65,2.65,2.65,2.65,2.65,2.96,2.98,2.31][j]
            tint = room_window("556975", *w.pt(s,z))
            if j == 7 and arcade:
                w.arch(s,z,width+.34,h+.26,recess,.08,8)
                w.arch(s,z,width,h,tint,.13,8)
                if m.detail:
                    r = width/2+.18
                    def point(a, radius):
                        return w.pt(s+radius*cos(a),z+h-width/2+radius*sin(a),.18)
                    for a in range(8):
                        t, u = a*pi/8, (a+1)*pi/8
                        m.quad(point(t,r),point(t,r+.18),point(u,r+.18),point(u,r),pale)
            else:
                if m.detail:
                    w.panel(s,z-.08,width+.16,h+.16,recess,.077)
                w.panel(s,z,width,h,tint,.12)
            if m.detail:
                w.panel(s,z+h*.51,width,.105,iron,.16)
                w.box(s,z-.17,width+.36,.36,.17,cream,.08)
                if j in (0,1,3,5,7):
                    w.box(s,z+h+.04,.35,.3,.35,shade,.08)
            if j==6 and pediment:
                w.box(s,z+h+.08,width+.66,.57,.18,shade,.21)
                for color,span,tip,out in [(cream,width+.74,.97,.36),(shade,width+.1,.7,.39)]:
                    m.tri(w.pt(s-span/2,z+h+.26,out),w.pt(s+span/2,z+h+.26,out),
                          w.pt(s,z+h+tip,out),color)
        if arcade:
            w.box(s-spacing/2,34.1,.31,.28,6.52,pale,.05)
            if m.detail:
                w.box(s-spacing/2,40.39,.63,.43,.29,cream,.14)
                w.panel(s,37.74,1.4,.42,shade,.09)
        if m.detail:
            w.box(s-spacing/2,42.41,.38,.29,3.2,cream,.12)
            w.box(s,33.39,.32,.28,.32,pale,.32)
        size = .66 if pediment else .36
        w.box(s,47.7,size,.48,size,cream,.16)
        if m.detail:
            m.column(*w.xy(s,.16),47.7+size,size*.49,.25,pale,6,upper=.08)


def roof(m):
    # Terrace, meeting pavilion and skylight over the east part of the loft.
    m.box(8,-5,47.7,26,11,.1,"9d8772")
    m.box(9,2.5,47.7,17,10,3.58,metal("485052"))
    m.box(9,2.5,51.28,18,10.8,.42,iron,top="ede9dc")
    for w,n in [(m.wall((.5,-2.5),(17.5,-2.5)),8),
                (m.wall((17.5,-2.5),(17.5,7.5)),5)]:
        for i in range(n):
            s = (i+.5)*w.length/n
            w.panel(s,48,w.length/n-.14,2.85,room_window("65848a",*w.pt(s,48)))
    m.box(-3.1,.35,47.7,6.6,5.8,.76,glass("718b94"))
    m.box(-3.1,5.59,47.7,6.6,4.66,2.6,"afa99e",top="e7e0d4")
    m.box(19.42,2.5,47.7,2.76,10,1.22,"bdb6ac",top="eae3d5")
    if m.detail:
        for x in (-4.7,-2):
            m.box(x,5.91,50.3,1.55,1.82,.59,"b4afa5",top="776f66")
        for y in (-1.4,6.2):
            m.column(19.4,y,48.92,.8,.5,"ada59a",8,cap="817b75")
    for i in range(3):
        m.box(4.5+5*i,-8.35,47.8,4,1.17,.56,"51504a",top="748048")
    # Lower west return, screened plant, twin fan deck and service tank.
    m.prism([(-20.74,-10.38),(-11.27,-10.5),(-11.29,-7.23),(-18.25,-7.29),
             (-18.25,-5.72),(-20.74,-5.69)],47.7,50.3,"c9c2b7",cap="ede6db")
    m.box(-17.25,5.3,47.7,6.9,21.6,2.6,"87837f",top="625f5c")
    m.box(-10,1.1,47.7,7.1,10.8,2.25,"777677")
    m.box(-10,5,49.95,6.9,2.4,.7,"c5c6bd")
    for x in (-11.6,-8.4):
        m.column(x,-.4,49.95,1.47,.53,"b6b6ac",12,cap=iron)
        if m.detail:
            for i in range(4):
                m.box(x,-.4,50.48,2.43,.18,.05+i*.012,"918d84",i*pi/4)
    for y in (-3,1,5,8.7):
        m.box(-17.4,y,50.3,3.8,2.56,.83,"bfb9ad")
    m.column(-17.28,13,50.3,2.22,3.35,"92725a",12)
    m.column(-17.28,13,53.65,2.42,1.12,"786556",12,upper=.12)
    if m.detail:
        for z in (50.65,51.83,53.3):
            m.column(-17.28,13,z,2.26,.11,iron,12,cap=False)
        for i in range(6):
            m.box(-6+i*1.18,.35,48.46,.09,5.8,.09,iron)
        for i in range(5):
            m.box(2+3*i,-5.7,47.81,1.8,.91,.71,"d7c8b5")


def build(m):
    m.cap(plan,47.7,"8a8580")
    for i,w in enumerate(m.walls(plan)):
        face = i<3
        m.quad(w.pt(0,0),w.pt(w.length,0),w.pt(w.length,47.7),w.pt(0,47.7),
               brick("d7c9b6" if face else "a5826b"))
        if i in (0,2):
            street(m,w,18 if i==0 else 6)
        elif i==1:
            for z,d,h in [(8.84,.66,.32),(13.67,.34,.34),(33.85,.47,.24),
                          (42.1,.38,.31),(46,1.21,.66)]:
                w.box(w.length/2,z,w.length+d*.8,d,h,pale,d*.47)
        else:
            for z in sills:
                for s in {3:[12+2.85*k for k in range(9)],4:[2,5],5:[2,5],6:[6,9,12]}[i]:
                    if (i==3 and z<22.1 and s<32) or (i==6 and z<10.3):
                        continue
                    w.panel(s,z,1.39,2.23,room_window("46555a",*w.pt(s,z)),.06)
                    if m.detail:
                        w.panel(s,z+1.14,1.4,.1,iron,.13)
                        w.panel(s,z,.08,2.23,iron,.13)
    roof(m)
