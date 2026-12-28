"""The broad-window half of the paired Livingston Street front."""
from art import brick, glass, metal, room_window

PLACE = dict(name="224 Livingston Street", group="building",
             at=[-73.98522262, 40.68921491], angle=-26.71359,
             frame=320, view=[0, 6, 8.3, 20.85, 58, -165], replace=[[0, 0, 2, 3]])

PLAN = [(-3.217, -9.3904), (3.217, -9.3943),
        (3.217, 9.3901), (-3.217, 9.3940)]


def build(m):
    red = brick("994d40")
    stone = "c8bba4"
    frame = metal("393538")
    zinc = metal("868682")
    m.prism(PLAN, 0, 16.05, brick("815447"), cap="676365")

    # Livingston is on the positive Y side. Positive X is left from the street.
    def front(x, z, w, h, finish, depth=.08, reach=.08):
        m.box(x, 9.392 + reach - depth/2, z, w, depth, h, finish)

    front(0, 4.64, 6.43, 9.83, red, .10, .06)
    for x, width in [(-2.865, .70), (2.73, .97)]:
        front(x, 4.64, width, 9.84, brick("a15445"), .16, .15)

    # Wide studio windows, grouped 2:1:2 about a single broad center light.
    for floor, sill in enumerate((4.94, 8.19, 11.78)):
        front(.14, sill-.10, 5.31, .135, stone, .23, .26)
        front(.14, sill, 4.28, 2.21, frame, .08, .13)
        left = -1.91
        for i, w in enumerate((.61, .61, 1.46, .61, .61)):
            x = left + w/2
            pane = room_window(("60747d", "53646a", "90a6b1")[floor], x, 9.54, sill)
            front(x, sill+.09, w, 2.04, pane, .04, .16)
            left += w+.05
            if m.detail and i in (1, 2):
                front(left-.025, sill+.02, .075, 2.17, frame, .06, .19)
        front(.14, sill+1.43, 4.20, .085, frame, .055, .20)
        lintel = (.68, .29, .26)[floor]
        front(.14, sill+2.21, 5.31, lintel, stone, .17, .21)
        if floor == 1:
            front(.14, sill+2.21, .37, .46, "d2c5ac", .12, .255)
        # Projecting window coolers, stacked against the eastern jamb.
        front(1.90, sill+1.52, .82, .56, "c1bbaf", .59, .75)
        front(1.90, sill+1.59, .70, .41, metal("484443"), .04, .78)
        if m.detail:
            for line in range(5):
                front(1.90, sill+1.63+line*.071, .67, .023, zinc, .03, .81)
            front(.14, sill+2.18, 4.30, .055, "47332e", .08, .18)

    # Rendered attic with a shallow double step and a brick string course.
    front(0, 14.38, 6.43, .14, "743d33", .22, .24)
    front(0, 14.51, 6.43, 1.57, "c4bba8", .39, .17)
    for z, width in [(16.08, 4.46), (16.43, 2.32)]:
        front(0, z, width, .35, "c4bba8", .39, .17)
    for x, w, z in [(0, 2.38, 16.78), (-1.69, 1.10, 16.43),
                    (1.69, 1.10, 16.43), (-2.72, .98, 16.08), (2.72, .98, 16.08)]:
        front(x, z, w, .07, zinc, .47, .21)

    # Glazed shop and narrow separate entry beneath unlettered red valance.
    front(0, 0, 6.43, 3.35, frame, .10, .09)
    for i, (x,w) in enumerate([(-2.36,1.36),(-.98,1.25),(.53,1.61),(2.14,1.45)]):
        door = i in (1, 3)
        z = .16 if door else .47
        front(x, z, w, 2.59-z, room_window("395057", x, 9.52, z), .05, .13)
        front(x, 2.69, w, .54, glass("526265"), .05, .13)
        if m.detail:
            front(x, z-.08, w, .08, zinc, .08, .17)
            if door:
                front(x-.44, .86, .06, .55, "e1ceb2", .15, .27)
    for x in (-3.10, 1.37, 3.06):
        front(x, 0, .21, 3.32, "82746c", .23, .25)
    front(0, 3.25, 6.43, .49, "801f2b", .74, .78)
    front(0, 3.74, 6.43, .99, "b42034", .78, .82)
    front(0, 4.73, 6.43, .11, frame, .9, .90)
    if m.detail:
        for i in range(17):
            front((i-8)*.38, 4.84, .035, .04, frame, .82, .86)

    # Service court. Rear openings and roof fittings are estimates.
    for z in (1, 5.29, 8.70, 12.12):
        for x in (-1.97, 0, 1.97):
            m.box(x, -9.43, z, 1.14, .12, 1.99, "513932")
            m.box(x, -9.51, z+.09, .97, .06, 1.78,
                  room_window("63787c", x, -9.51, z))
            if m.detail:
                m.box(x, -9.56, z+.96, 1, .07, .08, frame)
                m.box(x, -9.50, z-.09, 1.28, .29, .12, stone)
    for x in (-3.12, 3.12):
        m.box(x, -.1, 16.05, .18, 18.54, .24, red, top=zinc)
    m.box(0, -9.29, 16.05, 6.06, .18, .24, red, top=zinc)
    m.box(1.42, -6.52, 16.05, 1.44, 3.36, .17, "484546")
    for y in (-7.57, -6.52, -5.47):
        m.box(1.42, y, 16.22, 1.24, .94, .09, zinc, top=glass("586367"))
    for y in (-7.75, -3.8):
        m.column(-2.42, y, 16.05, .15, .49, zinc, 8)
        m.column(-2.42, y, 16.54, .21, .09, frame, 8)
