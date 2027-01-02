"""34 West 22nd Street. Local +X runs west along the row, +Y to the rear."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="34 West 22nd Street", group="building",
             at=[-73.99205711, 40.74148013], angle=150.98769,
             replace=[[0, 0, 3, 5]], frame=320, view=[0, -12.6, 11.5, 20.54, 30, -158])

F = 14.288
W = 3.802
buff = brick("aa8c74")
side = brick("896856")
stone = ashlar("d6c4a9")
cream = "efdbb8"
shadow = "705949"
sash = metal("c69462")
iron = metal("373942")
lead = metal("807b75")
tar = "57555a"


def roof(m):
    # Registered changes of plane at 6.86, 14.87 and 22.95 m from street.
    m.box(0, 0, 0, 2*W, 2*F, 19.2, side, top=tar, bottom=False)
    m.box(0, -2.81, 19.2, 2*W, 22.956, 2.9, buff, top=tar, bottom=False)
    m.box(0, -10.86, 22.1, 2*W, 6.856, .4, buff, top=lead, bottom=False)
    # Keep a maintenance margin around the high central housing.
    m.box(.14, -3.42, 22.1, 6.18, 7.68, 4.18, "696364", bottom=False)
    m.box(.14, -3.42, 26.28, 6.42, 7.93, .22, lead, top="827e7b", bottom=False)
    for x in (-1, 1):
        for lo, hi, z in ((-F, -7.432, 22.5), (-7.432, 8.668, 22.1), (8.668, F, 19.2)):
            m.box(x*(W-.095), (lo+hi)/2, z, .19, hi-lo, .29, side, top=stone, bottom=False)
    m.box(0, F-.1, 19.2, 7.22, .2, .29, side, top=stone, bottom=False)
    for x, y, z in ((-2.5, -9, 22.5), (2.3, 2, 22.1), (2.3, 3.65, 22.1)):
        m.box(x, y, z, 1.22, 1.34, .68, lead, top="b7b2a6", bottom=False)
        if m.detail:
            m.column(x, y, z+.68, .43, .07, iron, 10)
            for i in (-1, 0, 1):
                m.box(x+i*.19, y, z+.75, .046, .73, .04, lead, bottom=False)
    for y in (10.45, 12.5):
        m.box(-.36, y, 19.2, 3.55, .88, .25, lead, top=glass("899899"), bottom=False)
        if m.detail:
            for x in (-1.4, -.36, .68):
                m.box(x, y, 19.45, .07, .87, .05, iron, bottom=False)
    if m.detail:
        for i in range(7):
            m.box(1.67, .57, 23.3+i*.14, 1.7, .14, .08, iron)


def build(m):
    roof(m)

    # A projection is anchored in its backing, with depth measured from the lot line.
    def face(x, z, w, h, depth, paint, start=-.04):
        assert min(w, h, depth-start) > 0
        m.box(x, -F-(depth+start)/2, z, w, depth-start, h, paint)

    def teeth(z, length, count, d, h=.105):
        if m.detail:
            gap = length/count
            for i in range(count):
                face((i-(count-1)/2)*gap, z, gap*.51, h, d, cream, -.02)

    # Iron shop, left residential portal, right shop entry and plate glass.
    face(0, .02, 7.56, 4.5, .06, iron)
    for x, w, sill, head in ((-2.2, 1.53, .13, 3.02), (.57, 2.87, .58, 3.56),
                             (2.78, 1.18, .11, 3.31)):
        face(x, sill, w, head-sill, .095, glass("364857" if x<0 else "54707c"), .03)
        face(x, head+.14, w, .52, .104, glass("495865"), .02)
        if m.detail:
            for s in (-1, 1):
                face(x+s*(w/2+.04), sill, .075, head+.66-sill, .152, metal("272831"), .045)
            if x != .57:
                face(x+.48, 1.01, .055, .48, .21, cream, .075)
                face(x, .14, w-.05, .16, .143, iron, .08)
    for x in (-3.23, -1.17):
        face(x, .05, .31, 3.84, .217, iron)
        face(x, .05, .38, .48, .29, lead)
        face(x, 2.7, .36, .32, .28, lead)
    face(-2.2, 3.03, 2.51, .14, .38, iron)
    face(-2.2, 3.87, 2.57, .17, .34, iron)
    face(1.22, 4.25, 4.67, .4, .17, iron)
    face(1.22, 4.21, 4.78, .07, .29, lead)
    face(.57, .46, 3.07, .11, .22, lead)

    for s in (-1, 1):
        face(3.6*s, 0, .36, 8.6, .19, iron)
        face(3.6*s, 4.51, .38, 4.08, .235, stone)
        face(3.47*s, 4.55, .09, 3.92, .28, cream)
        if m.detail:
            for j in range(16):
                face(3.62*s, 4.64+j*.24, .105, .15, .29, shadow, .2)
    face(0, 8.17, 7.1, .61, .18, stone)
    face(0, 8.73, 7.55, .13, .33, cream)
    teeth(8.61, 7.37, 41, .25)
    face(0, 8.22, .39, .69, .42, stone)
    if m.detail:
        for s in (-1, 1):
            chain = [(s*x, -F-.236, z) for x,z in
                     ((.13,8.71),(.32,8.38),(.57,8.28),(.79,8.32),(.98,8.48))]
            for a,b in zip(chain,chain[1:]):
                m.beam(a,b,.092,cream,6)

    # Each row has its own opening widths, transom height and pier treatment.
    rows = [(4.68, 8.09, 3.28, 1.57, 7.43), (9.31, 11.84, 3.15, 1.26, 10.61),
            (12.64, 15.02, 3.15, 1.05, 13.84), (15.92, 18.03, 3.15, 1.05, 16.98),
            (19.36, 21.21, 2.93, .98, 20.29)]
    for floor,(z,head,span,pier,bar) in enumerate(rows, 2):
        half = .185 if floor==6 else .116
        openings = [(-span,-pier-half),(-pier+half,pier-half),(pier+half,span)]
        face(0,z-.07,2*span+.14,head-z+.14,.074,shadow)
        for k,(l,r) in enumerate(openings):
            x = (l+r)/2
            pane = room_window(("59717e","45606d","6c8188")[(floor+k)%3],x,-F,z)
            face(x,z,r-l,head-z,.115,pane,.055)
            if floor!=3 or k!=1:
                face(x,bar,r-l,.082,.186,sash,.097)
            if floor==2 and k==1:
                face(0,z,.086,head-z,.204,sash,.09)
            if m.detail:
                for edge in (l+.026,r-.026):
                    face(edge,z,.052,head-z,.156,sash,.085)
        for s in (-1,1):
            x = pier*s
            face(x,z-.03,2*half,head-z+.06,.214,stone if floor==6 else sash)
            if m.detail:
                face(x,z+.07,.084,head-z-.14,.246,cream,.18)
                face(x,head-.09,2*half+.1,.11,.284,cream,.16)
        face(0,z-.12,2*span+.21,.12,.27,stone)
        face(0,head,2*span+.15,.114,.23,sash)
        if floor in (3,4):
            face(0,head+.114,6.47,.085,.29,cream)
            teeth(rows[floor-1][0]-.236,6.33,33,.213)
    for s in (-1,1):
        x = s*3.51
        face(x,8.87,.54,9.96,.112,shadow)
        face(x,8.89,.56,.55,.195,stone)
        for j in range(19 if m.detail else 1):
            face(x,9.47+j*.489,.53,.45 if m.detail else 9.25,.166,buff,.08)
        face(x,18.05,.42,.87,.251,stone)
        if m.detail:
            face(x,18.21,.22,.42,.28,shadow,.2)
            face(x,18.68,.51,.15,.32,cream,.18)
        for j in range(4):
            face(s*3.21,19.47+j*.52,.48,.11,.159,stone)
    face(0,18.13,.42,.7,.31,stone)
    face(0,18.83,7.55,.19,.39,stone)
    teeth(18.716,6.28,31,.275)
    for x in (-2,0,2):
        face(x,21.23,.33,.48,.32,stone)
        if m.detail:
            face(x,21.48,.44,.14,.39,cream,.21)
    face(0,21.64,7.43,.48,.24,stone)
    face(0,21.71,7.49,.076,.32,cream)
    teeth(22.09,7.34,34,.36,.18)
    face(0,22.1,7.55,.29,.48,lead)
    face(0,22.39,7.57,.18,.59,cream)
    face(0,22.55,7.59,.14,.65,lead,-.21)

    for floor in range(5):
        z = 1.22+floor*3.72
        for x in (-2.32,0,2.32):
            m.box(x,F+.018,z,1.44,.084,2.17,room_window("445865",x,F,z))
            m.box(x,F+.065,z-.13,1.68,.21,.13,stone)
            if m.detail:
                m.box(x,F+.071,z+1.02,1.45,.09,.083,iron)
                m.box(x,F+.055,z+2.17,1.67,.16,.16,shadow)
