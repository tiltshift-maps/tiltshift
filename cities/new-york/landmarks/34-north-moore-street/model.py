from art import brick, glass, metal, room_window

PLACE = dict(name="34–36 North Moore Street", group="building",
             at=[-74.00783313, 40.71968631], angle=-7.29,
             replace=[[0, 0, 4, 5]], view=[0, 10, 14, 19.89, 39, 174],
             frame=340)

F = 12.69
stone = "dbc3a1"
iron = metal("282932")
sash = "413b38"
terra = "91473a"
bays = (-6.08, -3.6, -1.12, 1.36, 3.84, 6.32)
levels = ((5.55, 2.79), (9.68, 2.36), (13.31, 2.27),
          (16.85, 2.23), (20.34, 2.18), (23.77, 2.13))


def panel(m, x, y, z, w, h, color):
    a, b = x - w/2, x + w/2
    m.quad((b,y,z), (a,y,z), (a,y,z+h), (b,y,z+h), color)


def facade(m):
    for row, (z, h) in enumerate(levels):
        head = z+h
        edge = -7.42
        for j, x in enumerate(bays):
            pane = room_window(("657782", "506371", "73818a")[(j+2*row)%3], x, F, z)
            m.box(x, F+.025, z, 1.37, .09, h, sash)
            panel(m, x, F+.08, z+.08, 1.17, h-.17, pane)
            if m.detail:
                panel(m, x, F+.09, z+h*.48, 1.19, .065, sash)
                if j == 1 and row in (2, 3):
                    m.box(x, F+.25, z+.06, .74, .44, .45, "afa79b")
                    panel(m, x, F+.48, z+.12, .6, .32, "57585a")
            if row:
                m.box(x, F+.09, z-.1, 1.49, .26, .1, stone)
            # Short runs of stone course stop against each dark jamb.
            end = x-.685
            panel(m, (edge+end)/2, F+.035, head-.27, end-edge, .18, stone)
            edge = x+.685
            if row in (0, 5):
                m.box(x, F+.06, head, 1.71, .2, .24, stone)
            else:
                # Segmental brick heads with pale springers.
                for side in (-1, 1):
                    panel(m, x+side*.775, F+.045, head-.09, .18, .31, stone)
                if m.detail:
                    for k in range(-2, 2):
                        a, b = k*.34, (k+1)*.34
                        y = F+.095
                        m.quad((x+b,y,head-.23*b*b), (x+a,y,head-.23*a*a),
                               (x+a,y,head+.22), (x+b,y,head+.22), terra)
                else:
                    panel(m, x, F+.09, head, 1.36, .22, terra)
            if m.detail:
                m.box(x, F+.105, head+.24, 1.79, .22, .075, "ab927d")
        panel(m, (edge+7.78)/2, F+.035, head-.27, 7.78-edge, .18, stone)

    for z, depth, h, color in ((4.32,.23,.28,iron), (4.6,.35,.23,stone),
                               (5.39,.23,.16,stone), (26.63,.24,.14,terra),
                               (26.77,.32,.49,"a35445"), (27.26,.44,.15,"743e37"),
                               (27.41,.53,.11,"bf7862")):
        m.box(.15, F+depth/2-.02, z, 15.18, depth, h, color)
    if m.detail:
        for i in range(38):
            x = -7.25+i*.4
            m.box(x, F+.325, 26.83, .33, .09, .36, "88463d")
            panel(m, x, F+.38, 26.89, .22, .24, "bf7560")
            for dx in (-.1,.1):
                m.box(x+dx, F+.18, 26.5, .1, .22, .13, "803e36")


def storefront(m):
    for x in bays:
        m.box(x, F+.055, .55, 2.09, .15, 3.77, "484342")
        panel(m, x, F+.14, 3.02, 1.86, 1.11, glass("485454"))
        for dx in (-.46,.46):
            panel(m, x+dx, F+.145, .79, .77, 2.06, glass("334047"))
            if m.detail:
                m.box(x+dx*.35, F+.18, 1.43, .045, .08, .43, "bf996b")
    for x in (-4.84,-2.36,2.6,5.08):
        m.box(x, F+.1, .5, .36, .32, 3.82, iron)
        if m.detail:
            m.box(x, F+.17, 3.96, .43, .36, .22, "3e4143")
            panel(m, x, F+.27, .85, .1, 3, "4c5050")
    for x in (-7.23,.12,7.52):
        for z in (1.16,2.14,3.12,4.08):
            m.box(x,F+.075,z,.36 if x != .12 else .38,.22,.14,stone)
    m.box(.14,F+.57,0,14.99,1.29,.56,"837971")
    for i in range(3):
        m.box(.12,F+1.36+i*.29,0,4.15,.29,.42-i*.14,"a99b86")
    for sign in (-1,1):
        x = .12+sign*4.82
        m.box(x,F+1.15,1.43,5.25,.07,.07,iron)
        n = 20 if m.detail else 5
        for k in range(n+1):
            m.wire((x-2.6+5.2*k/n,F+1.15,.55),(x-2.6+5.2*k/n,F+1.15,1.46),.028,iron)


def escape(m):
    for i, (level, _) in enumerate(levels):
        z = level-.13
        m.box(.12,F+.59,z,4.38,1.21,.105,iron)
        m.box(.12,F+1.16,z+1.03,4.4,.075,.075,iron)
        n = 24 if m.detail else 6
        for k in range(n+1):
            x = -2.04+4.32*k/n
            m.wire((x,F+1.16,z+.1),(x,F+1.16,z+1.04),.024,iron)
        for x in (-2.04,2.28):
            m.wire((x,F,z+1.05),(x,F+1.16,z+1.05),.034,iron)
            if m.detail:
                m.wire((x,F,z-.54),(x,F+1.12,z),.043,iron)
        if i:
            low = levels[i-1][0]-.13
            for y in (F+.29,F+.91):
                m.beam((1.23,y,low),(-.99,y,z+.08),.09,iron,4)
            if m.detail:
                for t in (0, .5, 1):
                    x = 1.23-2.22*t
                    h = low+(z-low)*t
                    m.wire((x,F+.91,h),(x,F+.91,h+.91),.029,iron)
                for k in range(1,16):
                    m.box(1.23-2.22*k/16,F+.6,low+(z-low)*k/16,.17,.62,.055,iron)
                m.wire((1.23,F+.91,low+.91),(-.99,F+.91,z+.91),.03,iron)
            else:
                m.quad((1.23,F+.29,low),(1.23,F+.91,low),
                       (-.99,F+.91,z),(-.99,F+.29,z),iron)


def terrace(m):
    for x in (-7.31,7.66):
        m.box(x,0,26.9,.24,25.34,1.07,"956656",top="b6a18a")
    m.box(.17,-12.55,26.9,14.72,.28,1.07,"9d7261")
    m.box(.17,12.53,26.9,14.72,.32,1.07,brick("a55140"))
    m.box(.17,12.55,27.97,14.78,.39,.065,"b27964")
    # Registered CityGML return, including the notch at the southeast.
    outline = [(.34,-1.03),(4.51,-1.03),(4.51,1.24),(7.53,1.24),
               (7.53,7.31),(.34,7.31)]
    m.prism(outline,26.9,29.82,"827974",cap="605e5b")
    m.box(2.57,3.14,29.82,3.86,6.91,.025,"474944",top=glass("779398"))
    m.box(2.57,6.54,29.845,3.88,.12,.055,"d0cfc5")
    if m.detail:
        for i in range(4):
            m.box(1.14+i*.95,3.12,29.845,.08,6.92,.045,"d0cfc5")
        for i in range(7):
            m.box(2.57,.1+i,29.845,3.88,.09,.055,"d0cfc5")
    for x in (1.4,3.32,5.24,6.82):
        panel(m,x,7.32,27.24,1.38,2.18,glass("53666b"))
    m.box(-3.45,2.44,26.9,6.04,6.02,.59,"656057",top="504d4c")
    m.box(-3.4,-5.9,26.9,6.47,9.16,.13,"425743")
    m.box(3.6,-6.47,26.9,6.64,9.58,.12,"857261")
    if m.detail:
        for i in range(14):
            m.box(3.6,-10.88+.66*i,27.02,6.61,.026,.012,"594f46")
        for i in range(5):
            m.box(-3.45,.46+i,27.49,5.98,.045,.032,"6b645e")
        m.box(5.3,-6.92,27.02,.23,7.7,.22,"726b67")
        for y in (-10,-7,-4):
            m.box(5.57,y,27.02,.51,.2,.18,"9d958c")
    for y in (-10,-7,-4,9.7):
        m.box(6.38,y,27.02 if y<0 else 26.9,1.14,1.76,.72,"aaa69a")
        if m.detail:
            m.column(6.38,y,27.74 if y<0 else 27.62,.43,.08,metal("494942"),10)
    for x,y in ((-5.83,9.1),(-2.9,10.45),(1.8,-9.2),(1.8,-5.4)):
        m.box(x,y,27.02 if y<0 else 26.9,1.24,1.5,.5,"735c4b")
        m.column(x,y,27.52 if y<0 else 27.4,.69,.87,"4c6544",7,upper=.42)


def build(m):
    wall = [(-7.65,-F),(7.795,-F),(7.795,F),(-7.44,F),
            (-7.44,11.76),(-7.54,11.76)]
    m.prism(wall,0,26.9,brick("ac5141"),cap="91887c")
    m.prism([(7.795,-F),(8.039,-F),(8.006,11.77),(7.795,11.77)],
            0,26.6,brick("96604c"))
    facade(m)
    storefront(m)
    escape(m)
    for z,h in levels:
        for x in bays:
            m.box(x,-F-.025,z,1.31,.1,h,room_window("52616b",x,-F,z))
            if m.detail:
                m.box(x,-F-.08,z-.12,1.48,.21,.12,"b89f87")
                m.box(x,-F-.09,z+h*.5,1.32,.05,.08,sash)
    terrace(m)
