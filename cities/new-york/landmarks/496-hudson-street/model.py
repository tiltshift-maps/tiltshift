from art import glass, metal, room_window

# X runs into the block. The north party wall crosses the low wing.
F, B, S, N = -9.819, 3.771, -3.666, 3.054
PLACE = dict(name="496 Hudson Street", group="building",
             at=[-74.00615024, 40.73288105], angle=-7.23,
             view=[-7, -.3, 7.65, 20.91, 62, 81],
             replace=[[0, 0, 1.4, 1.4]],
             buildingCut=[[.33, 2.577, 19.94, .954]])

plaster = "e7e1d3"
stone = "c4bba9"
sash = "a89d87"
reveal = "504b42"
iron = metal("312f30")
roof = "aaa9a1"


def light(w, x, z, width, h, divisions=1, street=False):
    pane = room_window("486073" if street else "50656b", *w.pt(x, z))
    w.panel(x, z-.06, width+.14, h+.14, reveal, .025)
    w.panel(x, z, width, h, pane, .05)
    w.box(x, z-.11, width+.21, .15, .095, stone, .05)
    for i in range(divisions+1):
        w.panel(x-width/2+i*width/divisions, z, .065, h, sash, .079)
    w.panel(x, z+h*.48, width, .067, sash, .08)
    if w.model.detail:
        for y in (z, z+h-.05):
            w.box(x, y, width+.04, .05, .05, sash, .075)
        if street:
            for i in range(divisions):
                w.panel(x-width/2+(i+.5)*width/divisions, z, .029, h, sash, .097)
            for y in (.24, .74):
                w.panel(x, z+h*y, width, .028, sash, .098)


def storefront(w):
    w.box(3.35, .02, 6.65, .17, .23, "817767", .06)
    w.panel(3.35, .21, 6.32, 3.05, "423b36")
    for x, width in ((1.07, 1.42), (5.89, 1.08)):
        w.box(x, .11, width+.05, .46, .15, stone, .22)
        w.panel(x, .24, width, 2.9, "867a68", .06)
        w.panel(x, .28, width-.12, 2.23, "574941", .08)
        w.panel(x, .69, width-.3, 1.68, glass("374953"), .1)
        w.panel(x, 2.61, width-.12, .48, glass("34424c"), .11)
        if w.model.detail:
            w.box(x+.28, .98, .045, .06, .37, metal("c89659"), .16)
            w.panel(x, .35, width-.32, .25, "716354", .11)
    w.box(3.55, .18, 3.46, .29, .68, plaster, .133)
    w.panel(3.55, .86, 3.46, 2.27, glass("466576"), .13)
    for x in (1.81, 2.93, 4.15, 5.29):
        w.box(x, .86, .062, .1, 2.29, "4e433b", .17)
    w.box(3.55, .76, 3.51, .29, .19, "526860", .31)
    w.box(4.11, 3.15, 4.96, .47, .23, "864932", .2)
    w.box(4.11, 3.37, 5.04, .51, .057, "b17859", .21)
    if w.model.detail:
        w.box(1.07, 3.15, 1.51, .19, .095, stone, .085)
        for x in (.27, 1.73, 6.48):
            w.box(x, .24, .104, .16, 2.91, "ded4bd", .09)
        for x in (.83, 1.31):
            w.panel(x, .69, .042, 1.68, sash, .14)
        for y in (1.24, 1.81):
            w.panel(1.07, y, 1.16, .045, sash, .14)


def escape(m, w):
    # The south continuation and lower end of each flight belong to 494.
    end = 6.71
    for z, start in ((4.12, 4.67), (7.44, 4.67), (10.46, 2.65)):
        mid, width = (end+start)/2, end-start
        w.box(mid, z-.12, width, 1, .12, iron, .52)
        for h in (.1, .93):
            w.box(mid, z+h, width, .052, .05, iron, 1)
            w.box(start, z+h, .05, 1, .05, iron, .51)
        n = round(width/(.16 if m.detail else .45))
        for i in range(n+1):
            w.box(start+i*width/n, z, .037, .04, .94, iron, 1)
        for i in range(1, 6 if m.detail else 3):
            w.box(start, z, .04, .04, .94, iron, i/(6 if m.detail else 3))
        for x in (start+.12, mid, end-.16):
            m.beam(w.pt(x,z-.59,.02), w.pt(x,z-.1,.87), .036, iron, 4)
    for top, x, slope in ((10.46, 4.22, 1.17), (7.44, 5.07, 1.42)):
        bottom = top-(end-x)*slope
        for d in (.27, .85):
            for h in (0, .77):
                m.beam(w.pt(x,top+h,d), w.pt(end,bottom+h,d), .039, iron, 4)
        if m.detail:
            for i in range(int((end-x)/.22)):
                s = x+.12+i*.22
                z = top-(s-x)*slope
                w.box(s, z, .215, .59, .045, iron, .56)
                if i%3 == 0:
                    w.box(s, z, .037, .038, .77, iron, .85)


def build(m):
    wing = [(B,.052),(5.742,.052),(5.742,-1.038),(6.72,-1.791),
            (11.673,-1.791),(11.672,3.055),(9.979,3.055),(B,N)]
    main = [(F,S),(B,S),(B,N),(F,N)]
    m.prism(main, 0, 13.56, plaster, roof)
    m.prism(wing, 0, 7, "c1b09d", "bdb7ab")
    front = m.wall(main[3], main[0])
    storefront(front)
    for z,h in ((4.32,2.01), (7.64,1.67)):
        for x in (1.15,3.36,5.57):
            light(front,x,z,1.05,h,street=True)
    light(front,1.15,10.66,.9,1.59,street=True)
    light(front,4.36,10.66,2.88,1.59,3,True)
    escape(m,front)
    # Stepped stucco crown with a shallow inset field and narrow coping.
    front.box(3.36,13.55,6.72,.24,.2,plaster,-.12)
    front.box(3.42,13.75,4.68,.24,.36,plaster,-.12)
    front.box(3.42,14.11,4.76,.31,.065,stone,-.12)
    front.box(3.36,13.52,6.7,.12,.067,stone,.02)
    front.panel(3.42,13.82,4.32,.2,"d3caba",.024)
    back = m.wall(main[1],main[2])
    for z in (7.72,10.74):
        for x in (1.17,3.30,5.55):
            light(back,x,z,1,1.66)
    end = m.wall(wing[4],wing[5])
    side = m.wall(wing[3],wing[4])
    for z in (1.12,4.31):
        for x in (1.22,3.56):
            light(end,x,z,.92,1.63)
            light(side,x,z,.8,1.59)
    for y in (S+.09,N-.09):
        m.box(-2.91,y,13.56,13.31,.18,.18,stone)
    m.box(B-.09,-.306,13.56,.18,6.35,.16,stone)
    for a,b in zip(wing,wing[1:]):
        w=m.wall(a,b)
        w.box(w.length/2,7,w.length,.135,.16,"948779",-.07)
    for x,y in ((-6.38,S+.32),(.24,N-.33)):
        m.box(x,y,13.56,.97,.58,1.01,"947663")
        m.box(x,y,14.57,1.08,.63,.11,stone)
        for dx in (-.25,.25):
            m.column(x+dx,y,14.68,.124,.34,iron,8)
    for x,y in ((-3.92,.44),(-2.32,-.89),(.32,.27)):
        m.box(x,y,13.56,1.1,.92,.25,"786e61")
        m.box(x,y,13.81,1.16,.98,.09,metal("d9d4c5"))
        m.box(x,y,13.9,.95,.78,.09,glass("869da3"))
        if m.detail:
            m.box(x,y,13.99,.044,.8,.045,stone)
    if m.detail:
        for x in (-7.4,-5.4,-3.4,-1.4,.6,2.6):
            m.box(x,-.3,13.56,.027,6.3,.024,"938e87")
        for x,y in ((-4.8,1.9),(-1.1,1.8),(2.57,-2.3)):
            m.column(x,y,13.56,.104,.52,metal("70675c"),8)
            m.column(x,y,14.08,.16,.065,iron,8)
