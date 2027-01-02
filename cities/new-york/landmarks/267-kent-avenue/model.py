"""Kent and South First. Local east follows South First toward Wythe."""
from art import metal, glass, room_window

PLACE = dict(name="267 Kent Avenue", group="building",
             at=[-73.96607158, 40.71562447], angle=-20.9,
             view=[-4, -3, 5.9, 19.88, 48, 51], frame=350, replace=[[0, 0, 4, 4]])

A, B = (-14.723, -11.454), (15.332, -11.398)
C, D = (15.061, 11.338), (-15.634, 11.353)
iron = metal("34363b")
coping = metal("666665")
render = "d9d3c6"
felt = "55555a"


def shop(m, wall, center, width, panes, entry=False):
    # Fluted jambs and a dark transom frame the storefront.
    sill = .08 if entry else .32
    span = (width - .54) / panes
    assert span > .35 and sill < 3.3
    wall.box(center, .04, width, .18, 4.03, "4b4541", .06)
    wall.panel(center, sill, width-.38, 3.83-sill, iron, .18)
    pane = room_window("739398", *wall.pt(center, sill))
    for i in range(panes):
        x = center + (i-(panes-1)/2)*span
        wall.panel(x, sill+.07, span-.095, 2.78-sill, pane, .22)
        wall.panel(x, 2.96, span-.095, .79, glass("506471"), .22)
        if m.detail:
            if i:
                wall.box(x-span/2, sill, .065, .13, 3.79-sill, iron, .195)
            if entry:
                wall.box(x, .15, span-.06, .09, .16, iron, .225)
                wall.box(x+(.42 if i == 0 else -.42)*span, .97, .052,
                         .12, .68, metal("cdb790"), .27)
    if m.detail:
        wall.box(center, 2.86, width-.39, .12, .085, iron, .19)
        for side in (-1, 1):
            for j in range(4):
                wall.box(center+side*(width/2-.03-.046*j), .1, .023, .06,
                         3.91, metal("655951"), .16)
        for j in range(int(width*8)-3):
            wall.panel(center-width/2+.23+j*.125, 3.85, .04, .19, "655951", .176)


def build(m):
    m.prism([A,B,C,D], 0, 4.98, render, felt)
    kent, south = m.wall(D,A), m.wall(A,B)
    for wall in (kent, south):
        wall.box(wall.length/2, 4.94, wall.length-.04, .24, .32, render, -.1)
        wall.box(wall.length/2, 5.26, wall.length-.03, .31, .09, coping, -.1)
        if m.detail:
            wall.panel(wall.length/2, 4.44, wall.length-.1, .035, "bcb6aa")
            for j in range(1, int(wall.length/2)):
                wall.panel(j*2, 4.11, .026, .81, "bcb6aa")
    for wall in (m.wall(B,C), m.wall(C,D)):
        wall.box(wall.length/2, 4.96, wall.length-.4, .2, .21, coping, -.16)

    for s,w,n,door in [(4.2,6.3,5,False),(11.5,5.76,4,False),
                       (16.5,3.7,2,True),(20.65,3.92,3,False)]:
        shop(m,kent,s,w,n,door)
    for s,w,n,door in [(2.25,3.94,3,False),(7.1,4.56,3,False),(11,2.6,2,True)]:
        shop(m,south,s,w,n,door)
    # Service end of the hall
    for s,w in [(16,4.6),(26.8,4.8)]:
        south.box(s,.04,w,.18,3.96,iron,.05)
        south.panel(s,.1,w-.32,3.58,metal("868784"),.18)
        if m.detail:
            for k in range(16):
                south.panel(s,.25+.21*k,w-.34,.036,"65686a",.21)
            south.box(s,3.69,w+.16,.4,.36,coping,.13)
    south.box(20,.04,1.42,.15,2.79,iron,.05)
    south.panel(20,.1,1.22,2.6,metal("686766"),.16)
    for x in (20,22.15):
        south.panel(x,3.29,1.65,.73,iron)
        south.panel(x,3.37,1.48,.55,room_window("587480",*south.pt(x,3.37)),.08)

    # Partial second floor, cut back inside the sign structure.
    upper = [kent.xy(kent.length-8.35), south.xy(8.0), south.xy(12.4),
             (-2.53,-2.0), kent.xy(kent.length-10.6)]
    m.prism(upper,4.98,8.26,render,"46484b")
    for i,wall in enumerate(m.walls(upper)):
        wall.box(wall.length/2,8.2,wall.length,.24,.16,iron,-.08)
        if i in (4,2,3):
            for s in ([1.1] if i == 4 else [2,4.2]):
                wall.panel(s,5.44,1.26,2.08,iron)
                wall.panel(s,5.55,1.03,1.84,room_window("455664",*wall.pt(s,5.55)),.075)
                wall.panel(s,6.61,1.09,.082,iron,.105)
        if m.detail:
            wall.panel(wall.length/2,7.68,wall.length-.03,.035,"b2aa9e")
    # Angled outdoor display. The heavy tubular post carries a rear lattice.
    sign = m.wall((-14.68,-4.15),(-7.56,-11.27))
    mid = sign.length/2
    m.column(*sign.xy(1.21,-.56),4.94,.43,13.15,iron,12)
    sign.box(mid,5.52,10.08,.23,12.68,iron)
    sign.panel(mid,5.68,9.82,12.36,"babdc0",.15)
    for x in (1.21,8.92):
        sign.box(x,5.59,.25,.36,12.49,iron,-.25)
    for k in range(11):
        sign.box(mid,5.7+k*1.22,10,.43,.15,coping,-.29)
    for k in range(2):
        for a,b in [(1.21,8.92),(8.92,1.21)]:
            m.beam(sign.pt(a,5.7+6.1*k,-.46),sign.pt(b,11.8+6.1*k,-.46),.105,iron,4)
    if m.detail:
        for x in (.22,9.63):
            for dx in (-.18,.18):
                sign.box(x+dx,5.6,.04,.1,12.41,iron,-.54)
            for j in range(34):
                sign.box(x,5.77+j*.36,.39,.07,.04,coping,-.54)

    for x in (-6,-1,4.5,10):
        m.box(x,-.5,4.95,2.12,3,.26,coping)
        m.box(x,-.5,5.21,1.87,2.76,.16,glass("78919a"))
        if m.detail:
            for y in (-1.25,-.5,.25):
                m.box(x,y,5.34,1.92,.063,.07,iron)
            m.box(x,-.5,5.35,.066,2.8,.09,iron)
    for x,y in [(-9,.2),(-4,-1),(6,6)]:
        m.column(x,y,4.95,.46,.68,iron,8)
        m.column(x,y,5.6,.64,.3,metal("999b96"),8,upper=.44)
    if m.detail:
        for j in range(26):
            x = -13.9+j*1.1
            start = -1.75 if x < -2 else -11
            m.box(x,(start+11)/2,4.97,.048,11-start,.05,"636365")
