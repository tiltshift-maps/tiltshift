from art import brick, glass, metal, room_window

# Local x runs from Tenth Avenue toward the rear yard.
X, Y = 14.59, 6.68
PLACE = dict(name="136–138 Tenth Avenue", group="building",
             at=[-74.00586586, 40.74481889], angle=-29.14659,
             replace=[[0, 0, 3, 3]],
             frame=350, view=[-9, 0, 12, 20.24, 51, 129])

def build(m):
    iron = metal("373336")
    rust = metal("663e35")
    stone = "d8bb99"
    chalk = "ebebe4"
    roof = "bcb9b0"
    # Command 72, rear to avenue. Follow the registered low wing,
    # tower and podium, returning to the footprint at its street corner.
    north = [(X, 5.9145), (2.0576, 5.9724), (-10.9515, 5.9454),
             (-14.0293, 5.9466), (-14.0301, Y), (-X, Y)]
    m.prism([(-X, -Y), (X, -Y)] + north, 0, 20.75, brick("984836"), cap=roof)
    front = m.wall((-X, Y), (-X, -Y))
    back = m.wall((X, -Y), (X, Y))
    side = m.wall((-X, -Y), (X, -Y))
    side.panel(X, 0, 2*X, 20.74, brick("d7cfc1"))
    for z in (9.8,13.58,17.36):
        for s in (21.7,24.1):
            side.panel(s,z,1.07,1.68,room_window("54585c", *side.pt(s,z)),.085)
            if m.detail:
                side.box(s,z-.1,1.28,.21,.12,stone,.09)
    # Painted gallery base, broad display between separate doors
    front.panel(Y, 0, 2*Y, 4.76, chalk)
    front.box(Y, 4.57, 2*Y, .34, .24, "b7b1a4", .13)
    front.box(Y, 4.8, 2*Y, .45, .12, chalk, .18)
    for c,w in [(1.97,2.36),(6.38,5.58),(11.18,2.7)]:
        front.panel(c, .04, w, 3.55, "827f76", .07)
        front.panel(c, .12, w-.22, 3.31, glass("567078"), .1)
        front.box(c, 3.56, w+.24, .19, .15, chalk, .15)
        if m.detail:
            for s in (c-w/2,c+w/2):
                front.box(s, .01, .14, .16, 3.56, "cfcec6", .11)
            for n in ([-1,1] if w>4 else [0]):
                front.panel(c+n*.92, .08, .095, 3.4, iron, .14)
            front.panel(c, 2.58, w-.14, .095, iron, .14)
            front.panel(c, .06, w-.14, .2, iron, .14)
            if w<4:
                front.box(c+.17, .95, .055, .08, .66, stone, .19)

    for j in range(4):
        sill = 5.46+j*3.78
        for i,c in enumerate((2.02,5.11,8.18,11.32)):
            w = 1.68 if i in (0,3) else 1.82
            front.panel(c, sill-.07, w+.25, 2.68, "402f2a")
            front.panel(c, sill+.04, w, 2.44,
                        room_window("455664", *front.pt(c, sill+1.26)), .074)
            front.box(c, sill-.18, w+.34, .24, .16, stone, .095)
            if i!=2:
                span,mid = (5.34,Y) if i==1 else (2.15,c)
                front.box(mid, sill+2.57, span, .21, .31, stone, .075)
            if m.detail:
                front.panel(c, sill+1.18, w+.03, .092, iron, .115)
                front.box(c, sill+2.5, .38, .24, .53, "e5ceaf", .115)
                for dx in [-.5,.5]:
                    front.panel(c+dx*w, sill, .067, 2.5, iron, .115)
        for c in (1.65,4.15,6.68,9.21,11.71):
            back.panel(c, sill, 1.55, 2.28, room_window("52626a", *back.pt(c,sill)))
            if m.detail:
                back.panel(c, sill+1.12, 1.55, .09, iron, .08)
                back.box(c,sill-.15,1.78,.18,.15,stone,.06)
        # Iron galleries and alternating flights
        z = sill-.51
        left,right = (5.56,10.96) if j<3 else (4.94,9.48)
        mid = (left+right)/2
        front.box(mid,z,right-left,1.15,.14,rust,.61)
        front.box(mid,z+1.06,right-left,.085,.085,iron,1.14)
        for s in (left,right):
            front.box(s,z+1.06,.085,1.15,.085,iron,.61)
        count = 22 if m.detail else 6
        for k in range(count+1):
            front.box(left+(right-left)*k/count,z+.14,.052,.055,.93,rust,1.14)
        if j<3:
            a,b = (10.47,6.11) if j%2==0 else (6.11,10.47)
            for d in (.32,.99):
                for rise in (.14,1.05):
                    m.beam(front.pt(a,z+rise,d),front.pt(b,z+rise+3.78,d),
                           .078 if rise<1 else .042,iron,4)
            if m.detail:
                for k in range(1,16):
                    s = a+(b-a)*k/16
                    front.box(s,z+.14+3.78*k/16,.29,.74,.06,rust,.65)
                    front.box(s,z+.14+3.78*k/16,.044,.045,.91,iron,.98)
    for s in (8.75,9.33):
        front.box(s,16.34,.075,.08,5.14,iron,.8)
    for k in range(16):
        front.box(9.04,16.5+k*.32,.58,.07,.052,iron,.8)

    for h,d,t,color in [(19.8,.28,.17,iron),(19.97,.42,.5,metal("494849")),
                        (20.47,.72,.19,iron),(20.66,.82,.12,"777571")]:
        front.box(Y,h,2*Y,d,t,color,d/2-.015)
    if m.detail:
        for k in range(28):
            front.box(.2+.48*k,20.23,.18,.32,.25,iron,.4)

    # CityGML rooftop groups, translated into footprint registration.
    # Keep the headhouse door and south face in their survey positions.
    head = [(-X, 2.58), (-7.09, 2.58), (-7.09, 5.9534)] + north[2:]
    m.prism(head, 20.75, 24.55, brick("bab1a2"), cap=False)
    m.prism(head, 24.55, 24.7, "807d76", cap="d2cec1")
    if m.detail:
        m.box(-10.84,2.54,21,1.08,.1,2.14,metal("636568"))
    for x,y,w,d,h in [(-3.77,-3.94,2.12,5.48,24.4),
                      (7.24,2.37,2.9,4.84,25.2)]:
        m.box(x,y,20.75,w,d,h-20.9,brick("bab1a2"),bottom=False,top=False)
        m.box(x,y,h-.15,w,d,.15,"807d76",top="d2cec1")
        if m.detail:
            m.box(x,y-d/2-.04,21,1.08,.1,2.14,metal("636568"))
    for y in (3.13,4.47,5.81):
        m.box(-14.37,y,20.75,.58,.83,3.77,brick("76483a"))
        m.box(-14.37,y,24.52,.6,.87,.18,stone,top="d2cec1")
    m.box(0,-6.58,20.75,29.18,.2,.31,"a4998a")
    edge = north[:2] + [head[2]]
    m.prism([(x, y-.2) for x,y in reversed(edge)] + edge, 20.75, 21.06, "a4998a")
    m.box(14.49,-.385,20.75,.2,12.19,.31,"a4998a")
    for y in (-4.9,-1.86):
        m.box(10.83,y,20.75,2.16,1.76,.25,iron,top=glass("77868a"))
        if m.detail:
            for k in (-.54,0,.54):
                m.box(10.83+k,y,21,.06,1.76,.055,"cecdc3")
    if m.detail:
        for x in (-5.8,1.9,4.8,8.6):
            m.column(x,5.47,20.75,.17,.86,iron,8)
            m.column(x,5.47,21.61,.23,.12,"928e83",8)
