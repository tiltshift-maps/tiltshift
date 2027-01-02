"""Goelet Building, Broadway and East 20th Street."""
from math import cos, sin, pi
from art import brick, metal, room_window

PLACE = dict(name="Goelet Building", at=[-73.98953492, 40.73885609],
             angle=0, group="building", view=[-3, 4, 25, 19.13, 56, 150],
             frame=360, detail=52, replace=[[0, 0, 5, 5]])

# CCW from the East 20th Street end. Three chords turn the shop corner.
PLAN = [(21.51, 3.02), (-7.41, 18.93), (-9.58, 19), (-11.27, 18.08),
        (-12.97, 15.92), (-17.83, -7.16), (3.24, -18.78),
        (6.49, -12.89), (11.27, -15.53)]
STONE = "ebd2b6"
IRON = metal("314444")
CLAY = "a0523c"


def arcade(m, w, s, span, bend, entry):
    radius = span * (.37 if bend else .397)
    spring = 9.4 - radius
    foot = room_window("39535a", *w.pt(s, .3))
    upper = room_window("52656e", *w.pt(s, 5))
    w.panel(s, .18, radius*2, 4.37, foot, .065)
    n = (10 if bend else 21) if m.detail else 7
    w.arch(s, 4.55, radius*2, 4.85, upper, .065, n)
    w.box(s, 4.14, radius*2+.04, .19, .63, IRON, .11)
    # Pale corner voussoirs give way to striped arches on both streets.
    def point(i, r, out):
        a = pi*i/n
        return w.pt(s+r*cos(a), spring+r*sin(a), out)
    outer = radius + (.18 if bend else .42)
    for i in range(n):
        color = STONE if bend or i % 2 == 0 else CLAY
        m.quad(point(i,radius,.31), point(i,outer,.31),
               point(i+1,outer,.31), point(i+1,radius,.31), color)
        if m.detail:
            m.quad(point(i,radius,.08), point(i,radius,.31),
                   point(i+1,radius,.31), point(i+1,radius,.08), "92705a")
    if bend:
        x, y = w.xy(0, .16)
        m.column(x, y, 0, .315, 6.55, "ae8068", 10)
        if m.detail:
            for j in range(6):
                m.column(x, y, .36+j*1.09, .335, .19, STONE, 10)
            w.box(0, 6.25, .86, .75, .31, STONE, .14)
        w.box(s, 3.53, 2*radius, .85, .18, "292931", .45)
    else:
        for sign in (-1, 1):
            p = s+sign*(span/2+radius)/2
            width = span/2-radius
            w.box(p, 0, width, .35, spring, "c39d83", .14)
            if m.detail:
                w.box(p, spring-.31, width+.09, .48, .28, STONE, .18)
                for k in range(1, 9):
                    w.panel(p, k*.64, width, .04, "967864", .33)
    if entry:
        w.panel(s, .04, 1.42, 3.43, IRON, .14)
        for d in (-.32,.32):
            w.panel(s+d, .33, .55, 2.77, foot, .17)
    if m.detail:
        w.panel(s, spring-.08, radius*2, .14, IRON, .135)
        for t in ((0,) if bend else (-.36,.36)):
            w.panel(s+t*radius, 4.78, .12, spring-4.78+.91*radius, IRON, .13)
            if not entry:
                w.panel(s+t*radius, .2, .11, 3.92, IRON, .13)
        w.panel(s, .08, radius*2, .22, IRON, .15)


def lights(m, w, s, span, bend, extension):
    count = 1 if bend else 3
    width = min(span*.78, 1.92) if bend else span*.735
    step = width/count
    for base, floors, rise in [(10.73,3,4.4), (24.12,4,4.12), (40.91,1,3.45)]:
        height = rise*floors-.18
        w.panel(s, base, width, height, STONE, .05)
        if m.detail:
            for sign in (-1, 1):
                w.box(s+sign*(width/2-.07), base, .14, .17, height, "d6b697", .102)
            w.box(s, base+height-.11, width+.07, .23, .15, STONE, .12)
        for j in range(floors):
            z = base+j*rise+.24
            h = rise-(.74 if floors==1 else 1.15)
            if j:
                w.panel(s, z-1.10, width-.44, .64,
                        "a4583e" if extension else "b66b50", .085)
                if m.detail:
                    w.panel(s, z-1.01, width-.63, .46, "934633", .10)
                    w.panel(s, z-.95, width-.78, .34, "be7356", .12)
            for i in range(count):
                x = s+(i-(count-1)/2)*step
                pane = step-(.48 if bend else .48)
                tint = room_window(("465968","5b717b","425864")[(i+j)%3], *w.pt(x,z))
                w.panel(x, z, pane, h, tint, .105)
                if m.detail:
                    w.panel(x, z+h*.57, pane, .095, IRON, .14)
                    w.panel(x, z+h-.15, pane, .15, "463f39", .145)
                    w.box(x, z-.085, pane+.19, .24, .105, STONE, .125)


def roof(m):
    # CityGML plane corners brought back onto the lot grid.
    for top, ring in [
        (49.1, [(-9.64,1.54),(-6.27,.79),(-4.14,11.04),(-7.52,11.72)]),
        (48, [(-14.02,-9.16),(-6.45,-13.34),(-4.64,-10.15),
              (-9.02,-7.78),(-8.70,-7.15),(-11.89,-5.40)]),
        (47.8, [(14.8,-1.46),(17.96,-3.16),(20.21,.90),(17.11,2.66)])]:
        m.prism(ring, 44.6, top, "ab9685", cap="eee9da")
    for x,y,r in [(3,2,1.94), (.5,-12,1.37)]:
        for a in (-1,1):
            for b in (-1,1):
                m.box(x+a*.77*r,y+b*.77*r,44.6,.18,.18,3.2,IRON)
                if m.detail:
                    m.beam((x+a*.77*r,y+b*.77*r,44.65),
                           (x-a*.77*r,y+b*.77*r,47.75),.055,IRON)
        m.box(x,y,47.74,2*r,2*r,.24,IRON)
        m.column(x,y,47.98,r,2*r,"a47c57",14)
        m.column(x,y,47.98+2*r,r+.14,.75,"776657",14,.05)
        if m.detail:
            for k in range(4):
                m.column(x,y,48.2+k*.56*r,r+.03,.085,IRON,14)
    for x,y in [(-2,5),(-3,-2),(3,-6),(10,-6)]:
        m.box(x,y,44.6,1.55,3,.43,"b1a799",-.5,top="fcf7e6")
        if m.detail:
            m.box(x,y,45.03,1.2,2.65,.06,"849596",-.5)


def build(m):
    m.prism(PLAN, 0, 44.6, brick("bd6948"), cap="ede8d9")
    for i,w in enumerate(m.walls(PLAN)):
        length = w.length
        w.box(length/2,44.6,length,.23,1.1,"b88061",-.12,top=STONE)
        if i >= 5:
            continue
        count = 4 if i == 0 else 3 if i == 4 else 1
        bend = count == 1
        span = length/count
        for z,d,h,color in [(10.25,.42,.37,STONE),(23.79,.24,.22,STONE),
                            (40.46,.38,.35,"a75840"),(44.47,.46,.42,"984b36"),
                            (44.89,.58,.23,"c37a56")]:
            w.box(length/2,z,length+.04,d,h,color,d*.42)
        if m.detail:
            for z in (10.1,40.31,44.25):
                w.box(length/2,z,length,.34,.125,"86432e",.14)
            for j in range(int(length/.34)):
                w.panel(.17+j*.34, 10.25, .105, .21, "957961", .41)
        for j in range(count):
            s = span*(j+.5)
            extension = i == 0 and j == 0
            if extension:
                w.panel(s,0,span,44.45,brick("c78b67"),.024)
            if m.detail and not bend:
                w.panel(s,24,span-.28,16.3,brick("cc8260"),.022 if not extension else .038)
            arcade(m,w,s,span,bend,i == 2 or extension or (i == 4 and j == 2))
            lights(m,w,s,span,bend,extension)
    roof(m)
