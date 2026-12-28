"""Lucille Lortel Theatre. X runs along Christopher, Y into the house."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="Lucille Lortel Theatre", at=[-74.0057444, 40.73336562],
             angle=12.11436, group="building", replace=[[0, 0, 2, 2]],
             view=[-1.2, -13.1, 5.4, 21.09, 66, 24], frame=320, detail=52)

F, STEP, BACK = -13.692, -5.562, 14.039
L, RETURN, R = -8.125, -7.220, 7.496
gold = metal("b98848")
rim = metal("b5aaa0")
dark = metal("302f32")
cream = "eddfc8"


def frontage(m):
    w = m.wall((L, F), (R, F))
    w.panel(7.81, 0, 15.62, 11.2, cream, .025)
    w.panel(7.81, 0, 15.62, .39, "674e42", .055)
    w.panel(7.81, 3.12, 15.62, .63, "997b5e", .055)
    if m.detail:
        for i in range(9):
            w.panel(7.81, 4.46+i*.74, 15.62, .026, "c3ae97", .048)
    w.box(7.81, 10.42, 15.62, .12, .055, dark, .04)
    w.box(7.81, 11.2, 15.62, .26, .09, dark)
    for x in (.35, 3.96, 5.45, 9.4, 15.2):
        w.panel(x, 10.47, .53, .72, "ad9985", .065)
    # Paired tall openings at the ends, projection booth lights and vents.
    bays = [(x, 3.78, 1.08, 2.28) for x in (1.27, 3.19, 12.52, 14.38)]
    bays += [(x, 6.99, .68, 2.48) for x in (1.27, 3.19)]
    bays += [(x, 5.54, .72, 1.25) for x in (4.86, 6.56, 8.85, 10.55)]
    for x, z, width, h in bays:
        w.panel(x, z, width, h, "77695c", .072)
        w.panel(x, z+.07, width-.13, h-.13, room_window("415564", *w.pt(x, z)), .1)
        if m.detail:
            w.box(x, z-.04, width+.12, .19, .08, "d5c4a9", .1)
            w.panel(x, z+h*.5, width-.09, .06, rim, .14)
            for s in (-1, 1):
                w.panel(x+s*(width/2-.04), z, .055, h, cream, .132)
    w.box(10.55, 5.5, .65, .35, .38, rim, .24)
    w.panel(10.55, 5.56, .52, .25, dark, .43)
    for x in (6.56, 8.85):
        w.panel(x, 8.24, .72, .9, "544b46", .075)
        for j in range(6):
            w.panel(x, 8.27+j*.15, .74, .064, rim, .11)

    # Bronze vestibule, four doors with flanking glass and a ticket case.
    w.box(7.8, 0, 7.14, .15, 3.25, gold, .132)
    for i in range(6):
        x = 5.79+i*1.006
        w.panel(x, .13, .91, 2.21, glass("514343"), .24)
        w.panel(x, 2.46, .92, .66, warm("b88a5a") if i in (1, 4) else glass("875948"), .24)
        if m.detail:
            w.box(x, 1.04, .93, .08, .061, rim, .303)
            if 0 < i < 5:
                w.box(x+(.36 if i%2 else -.36), .85, .053, .1, .48, gold, .35)
    for x, out in ((3.07, .13), (4.75, .29), (12.46, .13)):
        w.box(x, .61, 1.12, .115, 1.55, gold, out)
        w.panel(x, .69, .98, 1.4, "e8d9bd", out+.08)
    for x, width in ((1.05, 1.92), (14.58, 1.52)):
        w.panel(x, 0, width, 2.85, "594638", .09)
        w.panel(x, 0, width-.17, 2.33, dark, .13)
        for s in (-1, 1):
            w.panel(x+s*width*.21, .91, width*.33, 1.2, glass("4e5152"), .17)
    # Unlettered enamel marquee, changeable side panels and tiled soffit.
    x = 7.8
    w.box(x, 3.3, 8.45, 3.24, 1.54, rim, 1.69, top="a69e92")
    w.panel(x, 3.36, 8.31, .94, "d3983e", 3.34)
    w.panel(x, 4.33, 8.31, .45, dark, 3.34)
    for sign in (-1, 1):
        sx = L+x+sign*4.225
        side = m.wall((sx, F-1.69-sign*1.62), (sx, F-1.69+sign*1.62))
        side.panel(1.62, 3.39, 3.05, .72, warm("e8dbbd"))
        side.panel(1.62, 4.17, 3.05, .59, dark)
        if m.detail:
            m.beam((L+x+sign*3.83, F-.11, 5.77),
                   (L+x+sign*3.83, F-3, 4.84), .029, dark)
    if m.detail:
        for j in range(8):
            for k in range(3):
                w.box(4.16+j*1.04, 3.245, .99, .96, .05, warm("eedab6"), .68+k*1.02)
    m.light(-.35, F-1.2, 2.9, 4, "ffc57e", False)


def build(m):
    clay = brick("95705a")
    roof = "d4cfc3"
    m.prism([(L,F),(R,F),(R,STEP),(L,STEP)], 0, 11.2, clay, cap=roof)
    m.prism([(RETURN,STEP),(R,STEP),(R,BACK),(RETURN,BACK)], 0, 9.6, clay, cap=roof)
    frontage(m)
    for left, start, end, z in ((L,F,STEP,11.2),(RETURN,STEP,BACK,9.6)):
        for x in (left+.105, R-.105):
            m.box(x, (start+end)/2, z, .21, end-start, .28, "99887a", top="c5b7a7")
        m.box((left+R)/2, end-.1, z, R-left-.42, .2, .28, "99887a", top="c5b7a7")
        if m.detail:
            for j in range(1, 11):
                m.box(left+j*(R-left)/11, (start+end)/2, z, .035, end-start-.42, .03, "bdb8ac")
    # Front service run and paired low banks over the hall.
    m.box(-6.87, -10.14, 11.2, .52, 5.9, .33, "978a7a")
    m.box(-5.92, -7.71, 11.2, 2.4, .74, .5, "86796d")
    m.box(-.47, -9.64, 11.2, .11, 7.76, .08, rim)
    for x in (-3.18, 3.12):
        m.box(x, -1.65, 9.6, 4.04, 3.74, .56, "938e84", top="eae4d8")
        for i in range(3):
            m.box(x, -2.69+i*1.05, 10.16, 3.96, .09, .09, rim)
        m.box(x, 1.5, 9.6, .94, 2.6, .65, rim)
        m.column(x, .85, 10.25, .41, .14, dark, 10)
    m.box(.66, 4.15, 9.6, 11.96, 1.24, 1.03, metal("8d8882"))
    for x in (-5.1, -2, 1.12, 4.24):
        m.box(x, 6.37, 9.6, 2.98, 2.77, 1.27, "a59b8f", top="dfd9cb")
        if m.detail:
            m.box(x, 6.38, 10.87, .076, 2.65, .059, rim)
    m.box(-4.45, 9.38, 9.6, 3.32, 3.22, 1.58, "766d62", top="aca99d")
    for x,y in ((-.7,9.7),(3.42,10.1),(4.76,11.09)):
        m.box(x,y,9.6,1.19,1.32,.75,rim)
        m.column(x,y,10.35,.46,.11,dark,10)
        if m.detail:
            for j in range(-2,3):
                m.box(x,y+j*.14,10.46,.67,.039,.035,rim)
