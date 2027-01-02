"""The narrow industrial infill between the two larger West 27th lofts."""
from art import brick, glass, metal, room_window

PLACE = dict(name="534 West 27th Street", group="building",
             at=[-74.00396263, 40.75065566], angle=-28.68,
             replace=[[0, 0, 2, 2]], frame=370, view=[0, 14.8, 12, 20.32, 49, -171])

W, F = 5.98, 15.017
red = brick("995344")
side = brick("885448")
steel = metal("343337")
zinc = metal("817d76")
tar = "514e4e"


def build(m):
    def box(x, y, z, w, d, h, paint, **kw):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint, **kw)

    # The low back roof and the intermediate landing end at separate risers.
    box(0, (-F-9.64)/2, 0, W, F-9.64, 8.9, side, top=tar)
    box(0, -8.22, 0, W, 2.84, 22.6, side, top="aaa39a")
    box(0, (F-6.8)/2, 0, W, F+6.8, 22.5, red, top=tar)

    # Deep steel window reveals. Each of the five lights keeps its own shade.
    def sash(y, z, count, pitch, sign):
        span = pitch*count
        box(0, y+sign*.034, z, span+.16, .104, 1.96, steel)
        for i in range(count):
            x = (i-(count-1)/2)*pitch
            tint = room_window(("697779","899493","52626a")[(i+round(z))%3], x, y, z)
            box(x, y+sign*.092, z+.08, pitch-.086, .048, 1.8, tint)
            if m.detail:
                box(x, y+sign*.126, z+.93, pitch-.05, .053, .078, steel)
                box(x, y+sign*.124, z+.09, pitch-.08, .048, .04, zinc)
        box(0, y+sign*.10, z-.09, span+.24, .25, .105, metal("504540"))
        if m.detail:
            box(0, y+sign*.089, z+1.96, span+.22, .20, .08, "633b32")
            for s in [-1, 1]:
                box(s*(span/2+.105), y+sign*.07, z, .08, .16, 1.95, red)

    for i in range(5):
        sash(F, 5.06+3.46*i, 5, .905, 1)
    for i in range(3):
        sash(-9.64, 12.12+3.46*i, 4, .83, -1)

    # Black shop opening and two pairs of inset leaves under a pitched hood.
    box(0, F+.035, 0, 5.28, .11, 3.48, "282427")
    for x in (-1.77, -.59, .59, 1.77):
        box(x, F+.10, .06, 1.124, .075, 2.73, steel)
        box(x, F+.14, 2.88, 1.12, .055, .41, glass("414548"))
        if m.detail:
            box(x, F+.15, .28, .94, .06, 2.31, "302c2d")
            box(x+(.42 if x in (-1.77,.59) else -.42), F+.20, 1, .045, .075, .43, zinc)
    for s in (-1, 1):
        box(s*2.82, F+.04, 0, .32, .15, .48, steel)
    hood = metal("353236")
    for s in (-1, 1):
        x = s*2.95
        m.tri((x,F,3.95),(x,F,3.38),(x,F+1.84,3.38),hood)
    m.quad((-2.95,F,3.95),(-2.95,F+1.84,3.38),(2.95,F+1.84,3.38),(2.95,F,3.95),hood)
    box(0,F+.91,3.21,5.9,1.86,.17,hood)
    if m.detail:
        for x in (-2.38,0,2.38):
            m.beam((x,F,4.18),(x,F+1.78,3.36),.029,steel)
        for x in (-1.3,1.3):
            box(x,F+.94,3.16,.49,.24,.06,"c3b396")

    box(0, F-.065, 22.4, W, .29, .25, "764234")
    box(0, F-.065, 22.65, W, .36, .105, zinc)

    # High roof turns twice around the lower front court. Open steel at
    # the street, enclosed dark roof behind, with a pale rear service head.
    ring = [(-2.99,-6.8),(2.99,-6.8),(2.99,6.92),(.46,6.92),
            (.46,12.23),(-1.43,12.23),(-1.43,14.68),(-2.99,14.68)]
    m.prism(ring,22.5,23.07,steel,tar)
    box(0,-3.71,23.07,5.96,6.18,3.33,"827c73",top="d3cec3")
    for x in (-2.91, .39, 2.91):
        end = 14.6 if x<0 else 12.15 if x<1 else 6.84
        for j in range(6):
            y = -.61+(end+.61)*j/5
            box(x,y,23.04,.103,.108,3.25,steel)
        box(x,(end-.61)/2,26.28,.12,end+.74,.12,steel)
    for j in range(4):
        y = 1.08+1.89*j
        box(0,y,26.18,5.9,.095,.12,zinc)
        box(0,y-.91,26.11,5.69,1.67,.082,glass("404548"))
    for y, x, span in [(9.42,-1.26,3.3),(12.15,-1.26,3.3),(14.6,-2.21,1.4)]:
        box(x,y,26.17,span,.115,.12,steel)
    box(-1.51,14.6,23.04,.11,.11,3.25,steel)
    box(-1.51,13.39,26.28,.11,2.54,.12,steel)
    box(-1.51,12.18,23.04,.11,.11,3.25,steel)
    for x in (-2.87,2.87):
        box(x,-12.33,8.9,.21,5.35,.37,side)
    box(0,-14.90,8.9,5.54,.2,.37,side)
    box(.78,-12,8.9,1.58,1.84,.68,zinc)
    box(-1.55,-8.15,22.6,1.14,1.45,.66,steel)
    if m.detail:
        for x,y,z in [(.78,-12,9.58),(-1.55,-8.15,23.26)]:
            m.column(x,y,z,.45,.085,steel,12)
            for j in range(-3,4):
                box(x+.1*j,y,z+.085,.034,.6,.033,zinc)
