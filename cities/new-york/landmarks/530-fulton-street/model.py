"""Fulton Mall shop with a billboard over the upper lofts."""
from art import brick, metal, room_window, glass

PLACE = dict(name="530 Fulton Street", at=[-73.98173428, 40.68887994],
             group="building", angle=-26.961, replace=[[0, 0, 2, 2]],
             view=[.28, 20, 7.2, 20.6, 48, 206], anchor=[.28, 13, 14.65])


def build(m):
    buff = brick("ab805f")
    common = brick("956557")
    zinc = metal("75685f")
    dark = metal("39383b")
    alloy = metal("b3b4ae")
    deck = "827e79"
    # Coordinates along Fulton increase toward the Paxton (left in street view).
    mid = .28
    front = 21.02
    step = -3.12
    upper = [(-3.265, step), (3.84, step), (3.825, front),
             (-3.265, front), (-3.295, 8.75)]
    rear = [(-3.265, -21.02), (3.85, -21.02), (3.84, step),
            (-3.265, step), (-3.305, -17.83)]
    m.prism(upper, -.55, 14.1, buff, cap=deck)
    m.prism(rear, -.55, 8.3, common, cap="726f6b")

    def block(x, y, z, w, d, h, color):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, color)

    def face(x, z, w, h, paint, start, end):
        block(x, front+(start+end)/2, z, w, end-start, h, paint)

    # Stainless shop surround, narrow door pair to viewer's left.
    face(mid, 0, 6.94, 3.26, dark, 0, .08)
    for x in (-3.01, 3.57):
        face(x, 0, .31, 3.26, alloy, .08, .22)
    for i in range(6):
        x = mid+(i-2.5)*1.04
        sill = .09 if i >= 4 else .35
        face(x, sill, .96, 2.55-sill, room_window("426270", x, front, sill), .08, .115)
        face(x, 2.63, .96, .54, glass("324953"), .08, .115)
        if m.detail:
            face(x, .015, .975, sill-.025, zinc, .08, .15)
            face(x, 2.555, 1.035, .065, alloy, .08, .165)
            if i >= 4:
                face(x+(.38 if i == 4 else -.38), .85, .045, .59, alloy, .115, .19)
    if m.detail:
        for i in range(-3, 4):
            face(mid+1.04*i, .02, .055, 3.2, alloy, .08, .17)

    # Sloped orange awning and deep straight valance.
    face(mid, 3.26, 7, .65, zinc, 0, .19)
    eave = [(mid-3.47, front+1.2), (mid+3.47, front+1.2),
            (mid+3.47, front+1.32), (mid-3.47, front+1.32)]
    m.prism(eave, 3.06, 3.79, "c45e34", roof=[(x, y-1.08) for x,y in eave])
    face(mid, 2.78, 6.95, .34, "9d452d", 1.25, 1.35)

    # Two separate blank sign cabinets, upper one in a narrow brick reveal.
    face(mid, 3.91, 6.96, 3.19, alloy, 0, .17)
    face(mid, 4, 6.76, 3, "e8e3d8", .17, .205)
    face(mid, 7.19, 6.57, 5.94, dark, 0, .145)
    face(mid, 7.31, 6.36, 5.7, "abb4b2", .145, .18)
    if m.detail:
        for i in range(1, 6):
            face(mid-3.18+i*1.06, 7.32, .018, 5.68, "969f9e", .18, .195)
        for i in range(5):
            x = mid+(i-2)*1.32
            face(x, 13.155, .055, .075, dark, 0, .61)
            face(x, 13.06, .42, .125, zinc, .49, .68)
    # Brown pressed-metal cornice with a toothed lower course and end consoles.
    for z, h, d, color in [(13.25,.13,.25,zinc),(13.38,.48,.17,"654c43"),
                            (13.86,.15,.36,dark),(14.01,.25,.47,zinc),
                            (14.26,.15,.56,"513f39"),(14.41,.24,.5,zinc)]:
        face(mid, z, 7.04, h, color, -.16 if z >= 14.26 else 0, d)
    for x in (-2.97, 3.53):
        face(x, 13.39, .42, .47, "886c59", .17, .34)
    if m.detail:
        for i in range(-10, 11):
            face(mid+i*.28, 13.61, .135, .25, "ac9175", .17, .29)

    for z, y0, y1 in [(14.1, step, 20.86), (8.3, -21.02, step)]:
        for x in (-3.14, 3.70):
            block(x, (y0+y1)/2, z, .23, y1-y0, .36, common)
            block(x, (y0+y1)/2, z+.36, .24, y1-y0, .07, zinc)
        block(mid, y0+.115, z, 6.59, .23, .43, zinc)
        if m.detail:
            for i in range(1, 6):
                block(mid-3+i, (y0+y1)/2, z, .027, y1-y0-.55, .018, "696966")
    block(mid, 20.94, 14.1, 7.04, .16, .16, buff)

    # Rear loft sash and service elevation. Keep party faces blind.
    for y, floors in [(step, (8.98,11.74)), (-21.02, (.81,4.93))]:
        for z in floors:
            for i in (-1,0,1):
                x = mid+i*2.02
                if z == .81 and i == 1:
                    block(x, y-.045, 0, 1.42, .09, 2.85, zinc)
                    continue
                block(x, y-.04, z, 1.36, .08, 1.88, dark)
                block(x, y-.095, z+.1, 1.17, .03, 1.69, room_window("536873", x,y,z))
                block(x, y-.11, z-.11, 1.56, .22, .11, "c3ac90")
                if m.detail:
                    block(x,y-.12,z+.1,.055,.02,1.69,alloy)
                    block(x,y-.135,z+.95,1.17,.03,.055,zinc)
                    block(x,y-.08,z+1.88,1.57,.16,.17,"79503e")
    # Low roof service fittings kept below the street coping.
    for x,y,z in [(-1.7,1,14.1),(1.57,-6,8.3),(-1.4,-16,8.3)]:
        block(x,y,z,1.32,1.62,.13,dark)
        block(x,y,z+.13,1.2,1.5,.29,alloy)
        if m.detail:
            m.column(x,y,z+.42,.42,.055,dark,12)
            for j in range(-2,3):
                block(x+j*.13,y,z+.475,.032,.6,.025,zinc)
