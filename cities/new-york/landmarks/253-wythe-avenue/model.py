"""The Wythe and North First corner. Local X runs down the long return."""
from art import brick, glass, metal, room_window

PLACE = dict(name="253 Wythe Avenue", group="building",
             at=[-73.96375367, 40.71618331], angle=-33.75,
             replace=[[0, 0, 1.6, 1.6]], view=[-2.4, .2, 4.5, 20.45, 56, 154])

cream, white, iron = "ece2cb", "fff8e6", metal("303839")
stone, shadow, zinc = "855948", "392e2b", metal("93968e")


def sash(w, s, z, width, height, front=False):
    assert width > .3 and height > .4
    pane = room_window("466475", *w.pt(s, z))
    w.panel(s, z, width, height, shadow, .025)
    w.panel(s, z+.055, width-.11, height-.11, cream, .05)
    w.panel(s, z+.12, width-.23, height-.24, pane, .075)
    w.box(s, z-.105, width+.15, .185, .105, stone, .055)
    if front:
        w.box(s, z+height, width+.17, .115, .155, "b08068", .035)
    w.panel(s, z+height*.49, width-.18, .065, white, .103)
    if w.model.detail:
        for f in (-1, 1):
            w.panel(s+f*(width-.23)/6, z+.12, .029, height-.24, cream, .098)
        for f in (.31, .705):
            w.panel(s, z+height*f, width-.23, .028, cream, .096)


def lamp(w, s):
    m = w.model
    path = [(0, 3.54), (.19, 3.7), (.41, 3.7), (.52, 3.58)]
    for (d, z), (e, h) in zip(path, path[1:]):
        m.beam(w.pt(s,z,d), w.pt(s,h,e), .026, iron)
    x, y = w.xy(s, .52)
    m.column(x, y, 3.465, .18, .12, iron, 10, upper=.052)
    m.column(x, y, 3.44, .17, .025, cream, 10)


def display(w, s, span, base):
    assert span > .5 and 0 < base < 2.1
    w.box(s, .02, span, .11, base-.02, cream, .026)
    w.panel(s, base, span, 2.74-base, iron, .05)
    w.panel(s, base+.07, span-.14, 2.6-base, room_window("43606a", *w.pt(s,base)), .083)
    w.box(s, 2.13, span, .055, .055, zinc, .1)
    if w.model.detail:
        for edge in (-1, 1):
            w.box(s+edge*(span/2-.036), base, .072, .09, 2.74-base, zinc, .081)
        w.box(s, base-.05, span+.04, .17, .05, stone, .065)
        for i in range(1,4):
            w.panel(s, base*i/4, span, .018, "bfb6a3", .1)


def build(m):
    # Match the quantized edges at 255 and at the back of the low shop.
    a, b = (-9.224,-2.585), (-8.775,2.625)
    c, d = (2.56,-2.866), (2.485,2.858)
    e, f = (8.415,-3.01), (8.694,2.987)
    high, low = [a,c,d,b], [c,e,f,d]
    m.prism(high, 0, 8.8, brick("b66649"), cap="bbb7a9")
    m.prism(low, 0, 3.9, brick("99513e"), cap="999993")
    front, side, back, annex = m.wall(b,a), m.wall(d,b), m.wall(c,d), m.wall(f,d)
    L = side.length
    front.panel(front.length/2, 0, front.length, 8.8, brick("944937"), .01)

    # A narrow stepped parapet around the pale, mostly empty upper roof.
    for ring, z, h in ((high,8.8,.62), (low,3.9,.19)):
        for w in m.walls(ring):
            w.box(w.length/2, z, w.length, .18, h, brick("99543f"), -.095)
            w.box(w.length/2, z+h, w.length, .22, .13, "c7bba6", -.11)
    for w in (front,side):
        w.box(w.length/2, 8.73, w.length-.06, .19, .22, stone, .055)
        w.box(w.length/2, 8.95, w.length-.06, .32, .12, "ca9674", .12)
        if m.detail:
            for i in range(int(w.length/.32)):
                w.box(.2+i*.32,8.57,.125,.14,.16,"a05941",.052)

    for z,h in ((3.91,1.85),(6.65,1.64)):
        for s in (.94,2.58,4.22):
            sash(front,s,z,.93,h,True)
        for s,width in ((2.38,.89),(5.82,.57),(7.52,.88)):
            sash(side,L-s,z,width,h)
        for s in (1.26,4.25):
            sash(back,s,z+.49,.88,h-.52)
    # Window AC at the party-wall end of the shop.
    front.box(4.22,3.88,.72,.41,.43,"d4d2bd",.24)
    front.panel(4.22,3.94,.59,.3,iron,.46)
    if m.detail:
        for i in range(5):
            front.panel(4.22,3.965+.055*i,.57,.023,zinc,.48)

    for w, s, span in ((front,2.59,5.16),(side,L-1.29,2.58)):
        w.box(s,2.74,span,.19,.56,cream,.075)
        w.box(s,3.3,span,.34,.095,white,.135)
        if m.detail:
            w.box(s,2.77,span,.24,.045,white,.115)
            w.box(s,3.215,span,.275,.085,white,.13)
    display(front,2.98,2.12,.55)
    display(side,L-1.45,2.15,.43)
    side.panel(L-4.22,.56,3.37,2.2,"f1eada",.026)
    # Brushed metal paired doors with kickplates, transom and brass pulls.
    front.box(1.035,.015,1.35,.115,2.725,zinc,.047)
    front.panel(1.035,2.22,1.21,.43,glass("607781"),.13)
    for x in (.72,1.35):
        front.panel(x,.37,.51,1.75,glass("304951"),.13)
        if m.detail:
            front.box(x,.065,.53,.045,.245,"b5b2a6",.116)
            front.box(x+(.23 if x<1 else -.23),.96,.09,.1,.15,metal("bd883d"),.16)
    front.box(4.63,.01,.89,.12,2.73,white,.045)
    front.panel(4.63,2.22,.77,.46,glass("344750"),.13)
    if m.detail:
        for z in (.26,1.19):
            for x in (4.445,4.815):
                front.panel(x,z,.307,.807,"d7cfba",.13)
                front.panel(x,z+.035,.247,.737,cream,.15)
        for w, xs in ((front,(1.04,3.62)),(side,(L-1.41,L-4.31))):
            for s in xs:
                lamp(w,s)
        side.box(L-5.48,.01,.36,.33,.5,iron,.14)
        m.beam(side.pt(L-5.48,.45,.15),side.pt(L-5.48,.54,.44),.18,iron,8)
    side.box(L-6.49,.01,.99,.11,2.7,iron,.03)
    side.panel(L-6.49,.15,.79,2.29,"434547",.105)

    # Service opening in the lower rear range.
    annex.box(2.14,.02,1.3,.11,2.79,"54463c",.04)
    annex.panel(2.14,1.06,1.07,1.56,glass("435462"),.12)
    annex.box(2.14,2.81,1.58,.18,.15,stone,.055)
    for x,y,z in ((-2.1,-2.18,8.8),(5.88,-1.7,3.9)):
        m.box(x,y,z,1.08,.71,.22,"706960")
        m.box(x,y,z+.22,.88,.55,.39,zinc)
        if m.detail:
            m.column(x,y,z+.61,.22,.045,iron,10)
            for i in range(4):
                m.box(x,y-.29,z+.27+i*.083,.74,.04,.032,"464945")
