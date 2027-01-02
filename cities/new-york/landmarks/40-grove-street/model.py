from art import brick, glass, metal, room_window

PLACE = dict(name="40 Grove Street", group="building", at=[-74.00442738, 40.73259886],
             angle=-156.703, view=[0, -10.6, 8.8, 20.36, 39, 150],
             replace=[[0, 0, 2, 2]])

face = brick("995446")
common = brick("865446")
stone = "b9aa94"
frame = "e3dece"
iron = metal("393633")
shadow = "452f29"
roof = "c9c7bc"


def build(m):
    left, right, front, shoulder = -3.765, 3.787, -10.658, -9.389
    back = 6.782
    m.prism([(left, front), (3.384, front), (3.384, shoulder),
             (right, shoulder), (right, back), (left, back)], 0, 18.75, face, cap=roof)
    m.box(.011, 8.689, 0, 7.552, 3.814, 8.3, common, top="83827b")
    street = m.wall((left, front), (3.384, front))

    def sash(wall, s, z, width, height, triple=False):
        # One occupancy decision spans the fixed centre light and both sashes.
        pane = room_window(("587381", "476273", "72888f")[int(z+s) % 3], *wall.pt(s, z))
        wall.box(s, z-.04, width+.12, .10, height+.09, shadow, .038)
        wall.panel(s, z, width, height, frame, .108)
        wall.panel(s, z+.07, width-.13, height-.14, pane, .13)
        wall.box(s, z-.125, width+.19, .26, .12, stone, .09)
        if triple:
            for sign in (-1, 1):
                wall.panel(s+sign*.48, z+.025, .089, height-.05, frame, .155)
                if m.detail:
                    for dz in (.33, .66):
                        wall.panel(s+sign*.747, z+height*dz, .46, .042, frame, .16)
            wall.box(s, z+height+.056, width+.16, .15, .245, brick("69392e"), .06)
            if m.detail:
                for j in range(-11, 12):
                    wall.panel(s+.093*j, z+height+.066, .024, .224, "b58c73", .158)
        elif m.detail:
            wall.panel(s, z+height*.51, width-.09, .055, frame, .15)

    # Post-alteration brick front. Through-wall sleeves alternate with projecting ACs.
    for row, z in enumerate((3.69, 8.17, 11.91, 15.62)):
        for side, s in enumerate((1.76, 5.39)):
            sash(street, s, z, 2.06, 2.08 if not row else 1.91, True)
            vent = s + (.73 if side else -.73)
            depth = .39 if (row, side) in ((1, 0), (3, 1)) else .13
            street.box(vent, z-.88, .72, depth, .51, metal("85796a"), depth/2-.01)
            street.panel(vent, z-.833, .63, .415, iron, depth+.015)
            if m.detail:
                for j in range(4):
                    street.panel(vent, z-.78+.086*j, .59, .032, "aa9f89", depth+.043)

    # Low garden level with a barred wide opening and right-hand vestibule.
    for s, w in ((2.18, 3.03), (5.85, 1.74)):
        street.box(s, .018, w+.2, .12, 2.32, shadow, .046)
        street.box(s, 2.34, w+.27, .17, .27, brick("703d30"), .063)
        street.panel(s, .07, w, 2.21, stone, .13)
        street.panel(s, .12, w-.16, 2.06, glass("364b51"), .15)
        street.panel(s, 1.84, w-.09, .085, iron, .18)
        if s < 3:
            street.box(s, .018, w+.23, .29, .54, "887767", .12)
            for j in range(-8, 9, 1 if m.detail else 2):
                street.panel(s+j*.16, .55, .039, 1.61, iron, .208)
        else:
            for dx in (-.55, .55):
                street.panel(s+dx, .09, .077, 1.74, iron, .206)
            street.panel(s, .08, 1.05, .46, iron, .203)
            street.panel(s+.38, .78, .053, .46, "d5b379", .233)
            street.box(s, 0, 1.87, .52, .11, stone, .24)
    street.box(3.92, 3.05, .39, .1, .18, stone, .052)

    # Inferred rear apartments and the narrow court facing No. 42.
    court = m.wall((left, back), (left, front))
    upper = m.wall((right, back), (left, back))
    lower = m.wall((right, 10.596), (left, 10.596))
    for z in (1.12, 4.62, 8.85, 12.46, 16.01):
        for s in (1.31, 3.78, 6.23):
            sash(lower if z < 8 else upper, s, z, 1.23, 1.78)
        for s in (1.45, 4.82, 6.39):
            sash(court, s, z, .94, 1.61)

    # High street parapet and restrained tooth course above the blank attic band.
    m.box(-.19, -10.51, 18.75, 7.148, .296, 1.31, face)
    m.box(-.19, -10.52, 20.06, 7.148, .428, .14, iron)
    if m.detail:
        for j in range(35):
            m.box(-3.59+j*.2, -10.685, 19.89, .112, .16, .17, "743d31")
    for x, start in ((-3.675, -10.36), (3.696, shoulder)):
        m.box(x, (back+start)/2, 18.75, .18, back-start, .46, common, top=stone)
        m.box(x, 8.69, 8.3, .18, 3.81, .36, common, top=stone)
    m.box(.01, 6.69, 18.75, 7.16, .18, .38, common, top=stone)
    m.box(.01, 10.50, 8.3, 7.16, .18, .35, common, top=stone)
    m.box(1.84, -1.87, 18.75, 2.69, 3.02, 1.31, brick("795448"))
    m.box(1.84, -1.87, 20.06, 2.87, 3.2, .14, "555355")
    m.box(1.82, -1.94, 20.2, 1.53, .83, .16, metal("81837e"), top=glass("495962"))
    for x, y in ((2.98, -6.4), (3.08, 2.17), (-3.05, 4.46)):
        m.box(x, y, 18.75, .59, .95, 1.62, common)
        m.box(x, y, 20.37, .74, 1.07, .16, stone)
        for dy in (-.23, .23):
            m.column(x, y+dy, 20.53, .15, .41, "994f34", 8)
    for x, y in ((-1.9, -7.35), (.12, 3.21), (2.21, 4.09)):
        m.box(x, y, 18.75, .76, .88, .52, metal("94958c"))
        if m.detail:
            m.column(x, y, 19.27, .274, .06, iron, 10)
    if m.detail:
        for y in (-8.61, -8.11):
            m.box(-.16, y, 18.75, 6.82, .067, .076, "918e85")
