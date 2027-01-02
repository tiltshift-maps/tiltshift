"""54 Jay, looking across the open corner at Water Street."""
from art import brick, metal, glass, room_window, window

PLACE = dict(name="54 Jay Street", at=[-73.98687772, 40.70328258],
             group="building", angle=-2.562, replace=[[0, 0, 1.6, 1.6]],
             view=[8.1, -.5, 5.4, 21.52, 48, -68], frame=350)

# In the block frame the survey spans +/-10.591 and +/-2.925.
# Stop at the south skin of the generated house to the north.
WEST, EAST, SOUTH, NORTH = -10.591, 10.591, -2.925, 2.0
REAR, STEP = -3.96, 8.90
WIDTH = NORTH - SOUTH
CY = (SOUTH + NORTH) / 2
red = brick("b55c44")
iron = metal("302e31")
zinc = metal("858684")
sash = "efe5d6"


def build(m):
    def course(a, b, z, top, paint, lid):
        assert a < b and z < top
        m.box((a+b)/2, CY, z, b-a, WIDTH, top-z, paint, top=lid, bottom=False)

    # Single-storey rear, two-storey street wall and recessed apartment.
    course(WEST, REAR, -.24, 4.5, "b7aca0", "c6c2b6")
    course(REAR, EAST, -.24, 7.02, "c7c2ba", "a99584")
    course(REAR, STEP, 7.02, 10.31, "c7c2ba", "cdc9bd")
    face = m.wall((EAST, SOUTH), (EAST, NORTH))
    slider = m.wall((STEP, SOUTH), (STEP, NORTH))
    back = m.wall((REAR, NORTH), (REAR, SOUTH))
    for wall, base, high in [(face, -.24, 7.26), (slider, 7.02, 3.29)]:
        wall.box(WIDTH/2, base, WIDTH, .09, high, red, .045)
        m.box(wall.a[0]-.09, SOUTH-.018, base, .36, .036, high, red)

    def opening(wall, c, z, w, h, pane, split=False, out=.09):
        assert .26 < w and .3 < h and w/2 < c < wall.length-w/2
        wall.panel(c, z, w, h, "493d38", out+.024)
        wall.panel(c, z+.055, w-.11, h-.11, sash, out+.04)
        wall.panel(c, z+.108, w-.216, h-.216, pane, out+.06)
        if split:
            wall.panel(c, z+.06, .068, h-.12, sash, out+.08)
        else:
            wall.panel(c, z+h*.47, w-.12, .063, sash, out+.08)
        if m.detail:
            wall.box(c, z-.055, w+.085, .19, .088, "c9b49e", out+.075)
            for u in (c-w/2+.032, c+w/2-.032):
                wall.box(u, z+.04, .048, .10, h-.08, "765042", out+.04)
            wall.box(c, z+h, w+.035, .11, .067, "8b4837", out+.024)
            if not split:
                wall.panel(c, z+h*.48+.065, w-.22, .045, "615952", out+.075)

    for i, c in enumerate((1, 2.45, 3.9)):
        opening(face, c, 4.3, .84, 1.75,
                room_window(("596769", "415962", "52636a")[i], *face.pt(c, 4.3)))
    opening(slider, 2.46, 7.08, 1.78, 2.14,
            room_window("435761", *slider.pt(2.46, 7.08)), True)
    for z in (4.85, 7.62):
        for c in (1.29, 3.63):
            opening(back, c, z, 1.1, 1.47, room_window("58656a", *back.pt(c, z)), out=0)

    # Separate residential door, glazed bar entrance and broad display.
    face.box(2.46, .01, 4.48, .084, 3.06, iron, .13)
    for c, w, z, pane in [(.72, .76, .26, glass("553f38")),
                          (1.74, .85, .17, window("574e47")),
                          (3.54, 2.11, .54, glass("455556"))]:
        assert w > .15 and .15 < z < 2.3
        face.panel(c, z, w, 2.47-z, pane, .195)
        face.panel(c, 2.56, w, .418, glass("514e48"), .195)
        if m.detail:
            for u in (c-w/2, c+w/2):
                face.box(u, .09, .047, .09, 2.92, iron, .204)
            face.box(c, 2.49, w, .08, .055, iron, .213)
            if c < 2:
                face.box(c, 1.13, w, .078, .067, iron, .216)
                face.box(c+.23, .94, .033, .065, .17, zinc, .267)
    face.panel(3.54, .145, 2.1, .33, "aa9d8e", .199)
    face.box(3, 3.03, 3.76, .43, .26, iron, .275)
    if m.detail:
        for i in range(8):
            face.box(2.625+i*.26, .16, .225, .035, .292, "b8ac9a", .208)
        for i in range(4):
            face.box(3, 3.065+.052*i, 3.66, .04, .022, metal("514d48"), .49)
        face.box(1.25, .005, 1.96, .33, .083, "968a7e", .215)

    # Raised end piers and the wrought guard across the sunken parapet.
    course(EAST-.12, EAST+.09, 7.02, 7.54, red, "77483c")
    for y in (SOUTH+.28, NORTH-.28):
        m.box(EAST-.015, y, 7.54, .21, .56, .36, red, top="755042")
        m.box((STEP+EAST-.12)/2, y + (-.19 if y < CY else .19),
              7.02, EAST-.12-STEP, .18, .79, "beb6aa", top=zinc)
    m.box(EAST, CY, 7.87, .062, WIDTH-.94, .062, iron)
    n = 23 if m.detail else 9
    for i in range(n):
        m.box(EAST, CY-1.84+3.68*i/(n-1), 7.54, .036, .036, .33, iron)
    if m.detail:
        m.box(EAST, CY, 7.60, .048, WIDTH-1.09, .038, iron)
        for i in range(3):
            m.box(STEP+.42+.36*i, CY, 7.02, .34, WIDTH-.48, .025, "af9581")

    # Roof edging, dark rear skylight, vent cluster and condenser on curb.
    for a, b, z in [(WEST, REAR, 4.5), (REAR, STEP, 10.31)]:
        for y in (SOUTH+.075, NORTH-.075):
            m.box((a+b)/2, y, z, b-a, .15, .19, "957c70", top=zinc)
        for x in (a+.075, b-.075):
            m.box(x, CY, z, .15, WIDTH-.3, .19, "926858", top=zinc)
    m.box(-6.48, -.13, 4.5, 1.33, 2.34, .24, zinc, top=glass("625853"))
    if m.detail:
        for y in (-.79, -.13, .53):
            m.box(-6.48, y, 4.74, 1.33, .055, .04, zinc)
    m.box(-.23, -1.69, 10.31, 1.21, .98, .16, "807a73")
    m.box(-.23, -1.69, 10.47, 1.08, .87, .56, "b6b3a7")
    m.column(-.23, -1.69, 11.03, .324, .055, iron, 12)
    for x, y in [(-1.54, -.51), (-1.05, -.1), (1.22, -2.05)]:
        m.column(x, y, 10.31, .14, .49, zinc, 8)
        m.column(x, y, 10.8, .198, .08, iron, 8)
    if m.detail:
        for i in range(6):
            m.box(-.23, -2.13, 10.55+i*.07, .9, .032, .031, iron)
