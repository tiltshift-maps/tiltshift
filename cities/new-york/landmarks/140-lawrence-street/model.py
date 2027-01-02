"""Lawrence Street shop house. Street is at positive X."""
from art import brick, glass, metal, room_window

PLACE = dict(name="140 Lawrence Street", group="building",
             at=[-73.98649446, 40.69196477], angle=-2.129,
             replace=[[0, 0, 1.6, 1.6]], view=[6.4, 0, 6.1, 20.92, 46, -54], frame=385)

iron = metal("413633")
bronze = metal("957850")
frame = metal("272c34")
pale = metal("cbc5b6")
red = brick("984e40")
roof = "d7d3c9"


def build(m):
    # The neighbour's coping returns around the corner above its shop wall.
    main = [(-3.3, -2.995), (8.52, -2.995), (8.52, 3.035), (-3.3, 3.035)]
    inset = main[:2] + [(8.52, 2.96), (8.16, 2.96), (8.16, 3.035), main[-1]]
    m.prism(main, -.45, 10.93, red, False)
    m.prism(inset, 10.93, 11.04, red, False)
    m.prism(main, 11.04, 11.98, red, roof)
    m.prism([(-8.52, -2.995), (-3.3, -2.995), (-3.3, 3.035),
             (-5.97, 3.035), (-5.97, 2.995), (-8.52, 2.995)],
            -.45, 3.3, brick("805648"), "747475")
    front = m.wall((8.52, -3), (8.52, 3))
    back = m.wall((-3.3, 3), (-3.3, -3))

    def strip(z, w, d, h, paint):
        front.box(3, z, w, d, h, paint, d/2)

    # Tall sash openings with raised hoods and narrow stone stools.
    for face in (front, back):
        for row, z in enumerate((3.55, 6.3, 9.0)):
            if face is front and not row:
                continue
            for i, s in enumerate((1.15, 3, 4.85)):
                h = (1.96 if row == 1 else 1.76)
                tint = room_window(("526372", "42596a", "536474")[i], *face.pt(s, z))
                face.box(s, z-.06, 1.07, .08, h+.13, iron, .04)
                face.panel(s, z, .91, h, tint, .096)
                face.box(s, z-.14, 1.19, .22, .105, "917b68", .11)
                if face is front:
                    face.box(s, z+h+.06, 1.27, .2, .155, "633f32", .1)
                if m.detail:
                    sash = pale if row == 1 else iron
                    for dx in (-.473, .473):
                        face.box(s+dx, z, .055, .05, h, sash, .101)
                    face.box(s, z+h*.49, .9, .05, .052, sash, .101)
                    face.box(s, z+h-.04, .9, .05, .04, sash, .101)
                    if face is front:
                        face.box(s, z+h+.215, 1.39, .255, .065, iron, .1275)
                        face.box(s, z+h+.015, 1.16, .16, .05, bronze, .08)
                if face is front and i == 1:
                    face.box(s, z-.035, .67, .38, .365, pale, .26)
                    face.panel(s, z+.01, .57, .26, frame, .46)
                    if m.detail:
                        for k in range(4):
                            face.panel(s, z+.04+.06*k, .53, .023, pale, .47)

    # Continuous shop surround, recessed dark right entry and brass display above.
    strip(-.35, 5.94, .115, 6.29, frame)
    for z, h, widths in ((.2, 2.18, (1.55, 1.55, 1.19, 1.07)),
                         (3.4, 1.83, (1.55, 2.26, 1.55))):
        left = .16
        for i, width in enumerate(widths):
            s = left+width/2
            paint = room_window("426373", *front.pt(s, z))
            front.panel(s, z, width, h, paint, .14)
            if z > 3:
                front.panel(s, z+h+.085, width, .41, glass("31424b"), .14)
            if m.detail:
                front.box(left-.05, z-.09, .09, .12, h+(.62 if z > 3 else .18),
                          bronze if z > 3 else iron, .17)
                if i == 3:
                    front.box(left+.14, .88, .045, .16, .48, pale, .2)
                if z > 3 and i != 1:
                    front.box(s, z, .048, .08, h, bronze, .15)
            left += width+.1
    strip(2.43, 5.89, .43, .86, metal("aaa59c"))
    strip(3.29, 5.92, .27, .1, bronze)
    strip(5.85, 5.98, .34, .17, iron)
    if m.detail:
        strip(2.38, 5.92, .45, .05, iron)
        strip(5.23, 5.68, .21, .085, bronze)
        strip(6.02, 5.95, .4, .058, pale)
        for s in (.12, 5.88):
            front.box(s, -.2, .17, .21, 2.58, iron, .17)

    strip(11.2, 5.94, .14, .62, iron)
    strip(11.82, 5.98, .46, .24, metal("493b36"))
    for s in (.29, 2.08, 3.92, 5.71):
        front.box(s, 11.18, .205, .33, .64, iron, .165)
        if m.detail:
            front.box(s, 11.66, .295, .43, .16, "604939", .215)
            front.box(s, 11.26, .13, .08, .34, "695349", .35)
    if m.detail:
        strip(11.135, 5.93, .23, .065, "694e40")
        strip(12.06, 5.98, .51, .07, iron)

    for y in (-2.89, 2.91):
        m.box(2.61, y, 11.98, 11.82, .17, .23, "897b71", top=pale)
        m.box(-5.91, y, 3.3, 5.22, .16, .19, "796057")
    m.box(-3.2, .01, 11.98, .2, 5.62, .23, "897b71", top=pale)
    m.box(8.39, .01, 11.98, .26, 5.62, .23, iron)
    # Low housings and a cluster of service pipes at the rear of the white roof.
    for x, y, z, w, d, h in ((1.8, 2, 11.98, 1.6, 1, .42),
                              (5.7, -.93, 11.98, .84, 1.28, .27),
                              (-2, 1.93, 11.98, .86, .94, .51),
                              (-6.8, 1.8, 3.3, 1.18, 1.3, .68)):
        m.box(x, y, z, w, d, .12, iron)
        m.box(x, y, z+.12, w-.1, d-.1, h, metal("91938e"), top=pale)
        if m.detail:
            m.column(x, y, z+.12+h, .305, .04, frame, 10)
            m.column(x, y, z+.16+h, .095, .025, pale, 8)
    for x, y, h in ((-2.55, -.95, 1.04), (-2, -.61, .68), (-2.43, .22, .86)):
        m.column(x, y, 11.98, .155, h, metal("786258"), 8)
        m.column(x, y, 11.98+h, .207, .1, iron, 8)
