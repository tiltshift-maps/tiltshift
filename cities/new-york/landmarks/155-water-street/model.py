"""Edward Cole's factory at Water, Pearl and Anchorage Place."""
from art import brick, glass, metal, room_window

SW = (-5.01376, -11.67881)
SE = (9.58138, -12.31885)
NE = (10.53845, 9.53069)
NW = (-14.37351, 10.62317)
PLAN = [SW, SE, NE, NW]
# Inboard strip along the displaced south edge of generated command 34.
PLACE = dict(name="155 Water Street · The Dumbo Loft", group="building",
             at=[-73.98779158, 40.7033133], angle=0, detail=52, frame=420,
             view=[0, -2, 12.5, 19.78, 56, -39],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[NW, (-13.94, 9.60), (10.493, 8.54), NE]])

IRON = metal("363638")
STONE = "968675"
SASH = "e1dcd0"


def bay(m, w, s, z, width, height, base=False, door=False, key=False):
    """Segmental header, pale infill over a square transom and asymmetric sash."""
    h = z + height
    frame = IRON if base else SASH
    pane = room_window("324049" if base else "52616a", *w.pt(s, z))
    w.panel(s, z, width, height, frame, .045)
    w.panel(s, z+.09, width-.18, height-.19, pane, .078)
    count = 4 if m.detail else 2
    def arc(j, rise, d):
        t = 2*j/count - 1
        return w.pt(s+t*(width/2+.055), h+.18*(1-t*t)+rise, d)
    for j in range(count):
        def strip(a, b, d, color):
            m.quad(arc(j,a,d), arc(j+1,a,d), arc(j+1,b,d), arc(j,b,d), color)
        strip(-.015, .31, .105, "804538")
        if m.detail:
            strip(.26, .32, .14, "bd7960")
            strip(-.045, .02, .145, "502f29")
            m.quad(arc(j,0,.025), arc(j+1,0,.025),
                   arc(j+1,0,.105), arc(j,0,.105), "55332c")
        m.quad(w.pt(s+width*(j/count-.5), h-.03, .052),
               w.pt(s+width*((j+1)/count-.5), h-.03, .052),
               arc(j+1,0,.052), arc(j,0,.052), frame)
    if not m.detail:
        w.panel(s, z-.105, width+.16, .12, STONE, .10)
        return
    if not door:
        w.box(s, z-.12, width+.19, .26, .13, STONE, .065)
    for side in (-1,1):
        w.panel(s+side*(width/2+.045), z, .09, height, "603d32", .063)
    split = height*(.59 if not base else .72)
    w.panel(s, z+split, width, .10, frame, .114)
    w.panel(s if base else s-width*.11, z, .085, split, frame, .114)
    if base:
        if key:
            w.box(s,h+.12,.25,.18,.42,STONE,.09)
        if door:
            w.panel(s,z+.22,width,.27,IRON,.13)
            for i in range(-2,3):
                w.panel(s+i*width/6,z+split,.045,height-split,IRON,.12)
            w.panel(s,z+(split+height)/2,width,.05,IRON,.12)
            for t in (-.12,.12):
                w.box(s+t,z+1,.04,.09,.48,"caa676",.16)
        else:
            w.box(s,h-.20,width+.32,.41,.30,IRON,.17)
    else:
        if pane.kind == 66 and int(s*13+z*7)%5 < 2:
            drop = .44 if int(z+s)%2 else .87
            w.panel(s,h-drop-.11,width-.19,drop,"ac9c84",.104)
        w.panel(s,z+split+.11,width-.18,.075,"34434a",.108)


def build(m):
    water, pearl, rear, west = list(m.walls(PLAN))
    m.prism(PLAN, 0, 1.4, brick("884437"), cap=False)
    m.prism(PLAN, 1.4, 5.62, brick("b45640"), cap=False)
    m.prism(PLAN, 5.62, 24.6, brick("a8654d"), cap="dedcd0")
    for w in (water, pearl, west, rear):
        L = w.length
        w.box(L/2,24.60,L,.30,.27,brick("8a5040"),-.15)
        w.box(L/2,24.87,L,.34,.09,STONE,-.17)
        if w is rear:
            continue
        for z in (1.38,5.51,16.64,24.18):
            if w is water and z == 1.38:
                w.box(1.26,z,2.52,.20,.135,STONE,.04)
                w.box((L+4.86)/2,z,L-4.86,.20,.135,STONE,.04)
                continue
            w.box(L/2,z,L,.20,.135,STONE,.04)
        if m.detail:
            w.box(L/2,24.32,L,.30,.14,brick("804537"),.055)
            w.panel(L/2,5.40,L,.105,"603a30",.04)

    # Water has a broad blind wedge next to the bridge. Pearl runs to the stair.
    for w, first, pitch, n in ((water,3.69,2.99,4),(pearl,1.92,3.0,7)):
        for j in range(n):
            s = first+j*pitch
            for k in range(5):
                bay(m,w,s,5.68+3.71*k,2.00,2.86 if k<3 else 2.70)
            door = (w is water and j == 0) or (w is pearl and j == 6)
            z = (.04 if w is water else 1.35) if door else 1.65
            bay(m,w,s,z,2.12,4.94-z,True,door,door or (w is pearl and j==3))
            if m.detail and w is pearl and 0<j<6:
                w.panel(s,.19,1.76,.94,IRON,.055)
                for t in (-.51,0,.51):
                    w.panel(s+t,.24,.43,.81,glass("43494a"),.09)
            if m.detail and j<n-1:
                w.panel(s+pitch/2,5.68,.075,18.46,"874834",.04)

    # Raised north entrance and loading shutters.
    for i in range(8):
        pearl.box(19.92,0,2.45,2.62-i*.27,(i+1)*.17,STONE,(2.62-i*.27)/2)
    if m.detail:
        for t in (18.78,21.06):
            for i in range(8):
                pearl.box(t,(i+1)*.17,.055,.055,.92,IRON,2.48-i*.27)
            m.beam(pearl.pt(t,1.09,2.48),pearl.pt(t,2.28,.59),.044,IRON)
        water.box(3.69,2.61,2.36,.65,.15,IRON,.28)
    water.panel(3.69,2.80,2.15,2.13,brick("a34e38"),.16)

    for k in range(5):
        for j,(s,b) in enumerate(((1.88,1.76),(4.94,1.82),(8.1,1.78),
                                  (11.55,1.48),(14.42,1.16))):
            lift = .56 if j>=3 else .1
            bay(m,west,s,5.68+3.71*k+lift,b,2.69-lift)
        if k:
            for j in range(6):
                bay(m,rear,2.53+j*3.93,5.85+3.71*k,1.78,2.53)
    for s in (2.25,5.48,8.65):
        bay(m,west,s,1.47,1.85,3.27,True)

    # Register the six-corner stair house to the diagonal facade.
    bulk = [(-4.274,-5.58),(-5.836,-1.77),west.xy(14.73),
            west.xy(20.33),(-3.274,-6.77),(-3.836,-5.395)]
    m.prism(bulk,24.6,27.1,brick("965942"),cap="575553")
    for s,b,d,h in ((9,2.8,2.5,1.38),(12.55,3.3,2.8,1.85),(6.2,1.5,1.3,.82)):
        west.box(s,24.61,b,d,h,metal("999692"),-2.7)
        west.box(s,24.61+h,b+.12,d+.12,.10,metal("66686a"),-2.7)
        if m.detail:
            for t in (-.21,.21):
                m.column(*west.xy(s+t*b,-2.7),24.71+h,.175*b,.08,IRON,10)
    if m.detail:
        for i in range(1,15):
            s = i*1.45
            depth = 13.2+.43*s
            pearl.box(s,24.605,.046,depth,.03,"c3c1b7",-depth/2-.37)
