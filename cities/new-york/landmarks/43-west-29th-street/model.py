"""Narrow wholesale loft between the taller 29th Street blocks."""
from art import brick, glass, metal, room_window

PLACE = dict(name="43 West 29th Street", at=[-73.9892691, 40.74655956],
             angle=-29, group="building", replace=[[0, 0, 2, 2]],
             frame=320, view=[0, -11.5, 8.65, 21.24, 34, 31])

# City footprint, retaining both junctions with the adjoining surveys.
PLAN = [(-4.034, -13.198), (4.039, -13.196), (4.039, -12.019),
        (4.034, 13.199), (-4.039, 13.197), (-4.038, 9.448)]
iron = metal("363937")
edge = metal("73756a")
clay = brick("785344")
stone = "bd9e79"


def build(m):
    m.prism(PLAN, 0, 15.48, clay, cap="726e67")

    def front(x, z, w, h, depth, paint, start=-.02):
        assert min(w, h, depth-start) > 0
        m.box(x, -13.2-(start+depth)/2, z, w, depth-start, h, paint)

    # Dark, full-width shop head with a separate upper floor entry at right.
    front(0, .08, 7.55, 4.23, .066, iron)
    for j, (x, width) in enumerate([(-2.88, 1.37), (-1.36, 1.47), (.2, 1.47),
                                     (1.54, 1.05), (2.99, 1.28)]):
        door = j in (3, 4)
        sill = .17 if door else .44
        front(x, sill, width, 2.59-sill, .105, glass("38505a"), .06)
        front(x, 2.76, width, .99, .106, glass("72898b"), .06)
        if m.detail:
            front(x, 3.2, width, .05, .145, edge, .09)
            if door:
                front(x-.36, .88, .05, .67, .21, stone, .09)
                front(x, .17, width, .15, .144, edge, .09)
            else:
                front(x, .14, width, .22, .127, edge, .05)
    front(2.2, 0, .19, 3.81, .23, iron)
    front(0, 3.82, 7.61, .51, .24, metal("555548"))
    front(0, 4.33, 7.95, .16, .44, edge)
    front(-.73, 2.6, 5.88, .14, .53, iron)

    # Bonded side piers with darker inset courses and pale caps.
    for side in (-1, 1):
        x = side*3.67
        front(x, 0, .69, 15.18, .18, brick("89614e"))
        front(x, 0, .7, .55, .26, "837566")
        if m.detail:
            for i in range(21):
                front(x, 4.68+i*.49, .63, .16, .228, "a07960", .16)
            front(x-side*.31, 4.51, .09, 10.53, .255, iron, .16)

    for level, sill in enumerate((4.95, 8.47, 11.99)):
        front(0, sill-.1, 6.64, 2.88, .096, iron)
        for j in range(6):
            x = (j-2.5)*1.08
            pane = room_window(("54717b", "607a81", "455f6e")[level],
                               x, -13.2, sill)
            front(x, sill, 1.014, 2.67, .129, pane, .084)
            if m.detail:
                front(x, sill+2.01, 1.055, .075, .199, iron, .12)
                front(x, sill+2.55, 1.01, .06, .15, edge, .11)
        for x in (-1.08, 1.08):
            front(x, sill-.05, .098, 2.79, .218, iron, .085)
        front(0, sill-.24, 6.72, .17, .316, stone)
        front(0, sill+2.79, 6.68, .15, .26, edge)
        if m.detail:
            front(0, sill-.38, 6.56, .1, .19, iron)
            for i in range(9):
                front((i-4)*.73, sill+2.98, .46, .108, .123, "986f56")
    front(0, 15.1, 7.98, .19, .33, iron)
    front(0, 15.29, 8.04, .19, .5, edge)
    if m.detail:
        for i in range(15):
            front((i-7)*.52, 14.95, .144, .15, .297, stone)

    # Yard elevation and roof services. Keep all roof work inside the lot.
    for z in (1.13, 5.11, 8.63, 12.15):
        for x in (-2.4, 0, 2.4):
            m.box(x, 13.22, z, 1.55, .09, 2.13, room_window("495d65", x, 13.2, z))
            if m.detail:
                m.box(x, 13.27, z-.13, 1.8, .24, .13, "ac937c")
                m.box(x, 13.28, z, .073, .075, 2.13, iron)
                m.box(x, 13.29, z+1.33, 1.55, .113, .06, iron)
    for x in (-3.91, 3.91):
        m.box(x, 0, 15.48, .21, 26.36, .24, "998878")
    m.box(0, 13.06, 15.48, 7.59, .23, .24, stone)
    m.box(1.31, 10.34, 15.48, 3.75, 4.39, 2.35, brick("815e4c"))
    m.box(1.31, 10.34, 17.83, 3.94, 4.58, .17, "888681")
    m.box(.42, 8.12, 15.48, 1, .12, 2, iron)
    for y in (-5.2, 1.3):
        m.box(1.95, y, 15.48, 1.52, 1.8, .42, edge)
        m.column(1.95, y, 15.9, .56, .19, iron, 12 if m.detail else 8)
        if m.detail:
            for i in range(5):
                m.box(1.95, y+(i-2)*.17, 16.09, .84, .05, .04, edge)
    if m.detail:
        m.box(2.93, 1.2, 15.48, .14, 13.5, .13, iron)
        for y in (-5.2, 1.3, 7.88):
            m.box(2.47, y, 15.48, .9, .11, .12, edge)
        m.box(2.16, 8, 15.48, .32, .37, .65, edge)
