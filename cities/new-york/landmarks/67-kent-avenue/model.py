"""Kent at North Tenth. Local x follows the factory toward Wythe."""
from art import brick, metal, room_window

PLACE = dict(name="67 Kent Avenue · Former Ko-Rec-Type Factory",
             at=[-73.95945856, 40.72138563], angle=-39.2532, group="building",
             view=[-10, 3, 7, 18.51, 58, 162], replace=[[0, 0, 4, 4]])

buff = brick("d0c1a6")
cream = brick("ded4bf")
base = brick("514c49")
stone = "e1d8c3"
iron = metal("49494a")
zinc = metal("877f73")


def build(m):
    # Six contiguous CityGML cells, re-registered to the photogrammetric edges.
    west, east, north = -63.90, 57.50, 16.47
    joint = -57.05
    # Follow both segments of command 16 to the back wall at the 5 mm mesh grid.
    corner = 27.955
    m.prism([(-63.89, -13.71), (27.98, -13.71), (27.98, -14.325),
             (27.985, -17.39), (corner, -22.86),
             (57.51, -22.86), (east, north), (-9.8, north), (-9.8, -5.65),
             (-46.3, -5.65), (-46.3, -6.28), (west, -6.28)],
            0, 11.56, buff, "c4c1b6")
    m.prism([(joint, -6.28), (-46.3, -6.28), (-46.3, -5.65),
             (-36.72, -5.65), (-36.72, -2.77), (-30.76, -2.77),
             (-30.76, -5.65), (-9.8, -5.65), (-9.8, north), (joint, north)],
            0, 13.9, buff, "d3cfc3")
    for y, end, h in [(-6.28, 5.5, 20.3), (5.5, 8.76, 13.5), (8.76, north, 10.5)]:
        m.prism([(west, y), (joint, y), (joint, end), (west, end)],
                0, h, cream, "ccc8ba")
    m.box(-33.74, -4.21, 0, 5.96, 2.88, 18.8, brick("997260"), top="aaa398")

    kent = m.wall((west, north), (west, -13.71))
    tenth = m.wall((east, north), (west, north))
    wythe = m.wall((east, -22.86), (east, north))
    rear = m.wall((-63.89, -13.71), (27.98, -13.71))
    back = m.wall((corner, -22.86), (east, -22.86))
    for wall in (kent, tenth, wythe, back):
        wall.panel(wall.length/2, 0, wall.length, 3.05, base, .04)
        if m.detail:
            wall.box(wall.length/2, 3.03, wall.length-.12, .16, .11, zinc)

    def sash(wall, s, z, w, h, panes=2):
        paint = room_window("3e5158", *wall.pt(s, z))
        wall.panel(s, z, w, h, paint, .12)
        if m.detail:
            wall.panel(s, z-.1, w+.2, h+.2, iron, .075)
            wall.box(s, z-.16, w+.34, .27, .13, stone, .04)
            for i in range(1, panes):
                wall.panel(s+w*(i/panes-.5), z, .067, h, iron, .16)
            for dz in (.34, .69):
                wall.panel(s, z+h*dz, w, .062, iron, .2)

    def shutter(wall, s, w, h):
        wall.panel(s, 0, w+.38, h+.2, iron, .09)
        wall.panel(s, .05, w, h-.05, metal("68625e"), .14)
        wall.box(s, h+.2, w+.56, .47, .25, zinc, .1)
        if m.detail:
            for i in range(1, int(h*4)):
                wall.panel(s, i*.25, w, .046, iron, .19)

    # Office corner with paired storeys of triplets and narrow inset spandrels.
    for wall, centre in [(kent, 3.02), (tenth, 118.3)]:
        wall.panel(centre, 3.24, 4.38, 6.31, "ab9f8f", .05)
        for i in (-1, 0, 1):
            s = centre+1.43*i
            sash(wall, s, 3.31, 1.17, 2.03, 1)
            sash(wall, s, 7.18, 1.17, 2.2, 1)
            sash(wall, s, .65, 1.13, .85)
        for i in (-1.5, -.5, .5, 1.5):
            wall.box(centre+i*1.43, 3.15, .14, .28, 6.54, stone)
        for z in (3.16, 9.57):
            wall.box(centre, z, 4.68, .42, .15, stone)
    sash(kent, 6.5, 7.18, 1.24, 2.2)
    kent.panel(6.5, 4.47, 1.38, 2.46, "c4b7a3", .06)
    kent.panel(6.72, 0, 2.27, 3.38, iron, .09)
    for s in (6.22, 7.22):
        kent.panel(s, .07, .91, 2.51, metal("383737"), .14)
        kent.panel(s, 2.72, .91, .48, "585859", .14)
        if m.detail:
            kent.box(s, 1.09, .39, .09, .06, zinc, .18)
    kent.box(6.72, 3.38, 2.68, .44, .22, stone, .1)
    for z in (4.8, 8.9):
        sash(kent, 9.01, z, 1.19, 2.47)
    for s in (10.96, 20.53, 22.34):
        kent.box(s, 0, .45, .34, 18.38, buff)
    for z in (14.66, 18.22):
        kent.box(16.65, z, 11.72, .38, .18, stone)
    tower_side = m.wall((joint, 5.5), (west, 5.5))
    for z in (14.38, 17.18):
        sash(tower_side, 1.12, z, .98, 1.86)
    for s in (24.6, 27.47):
        sash(kent, s, 6.84, 1.71, 1.65, 3)
    # Tenth Street factory sash, four clerestories over the first run.
    for i in range(24):
        sash(tenth, 113.36-1.91*i, 6.31, 1.42, 2.71)
    for i in range(4):
        sash(tenth, 111.96-3.94*i, 10.65, 2.93, 1.37, 6)
    for i in range(6):
        s = 111-7.8*i
        if i in (1, 4):
            shutter(tenth, s, 5.43, 4.72)
        else:
            for ds in (-2, 0, 2):
                sash(tenth, s+ds, 4.3, .96, .66)
    tenth.box(91, 5.91, 46.85, .32, .17, stone)
    tenth.box(106.13, 12.63, 16.65, .24, .15, zinc)
    tenth.box(100.75, 13.19, 13.45, .32, .87, buff)
    # Less documented eastern wing. Keep substantial infill and blind bays.
    for wall, n, gates in [(tenth, 10, (2, 3, 8)), (wythe, 6, (1, 4)), (back, 4, (2,))]:
        pitch = (67.3 if wall is tenth else wall.length)/n
        # Keep all openings on their original axes. Only the first blind
        # bay loses width where the taller building meets the low hall.
        inset = corner-27.29 if wall is back else 0
        if wall is back:
            pitch = (east-27.29)/n
        for i in range(n):
            s = (i+.5)*pitch-inset
            if i in gates:
                shutter(wall, s, 4.3, 4.46)
            elif i % 3:
                for d in (-.9, .9):
                    sash(wall, s+d, 3.85, 1.28, .82)
            if i % 5 != 0:
                sash(wall, s, 7.09, 4.29, 2.03, 6)
            if m.detail:
                wall.box(max(0, s-pitch/2)+.28, 3.24, .37, .21, 7.72, cream)
    for i in range(5):
        sash(rear, 30.92+2.84*i, 7.31, 1.87, 1.96)

    # Metal perimeter copings and the exposed foundation of the capped vent.
    for wall, s, w, z in [(kent, 3.85, 7.7, 10.5), (kent, 9.34, 3.2, 13.5),
                          (kent, 16.86, 11.74, 20.3), (kent, 26.46, 7.36, 11.56),
                          (tenth, 33.65, 67.3, 11.56), (tenth, 90.93, 47.2, 13.9),
                          (tenth, 117.97, 6.8, 10.5), (wythe, 19.66, 39.3, 11.56)]:
        wall.box(s, z-.09, w-.08, .41, .23, zinc, -.09)
    m.box(-61, 2, 20.3, 1.84, 1.68, .76, buff)
    for x in (-61.69, -60.31):
        for y in (1.4, 2.6):
            m.box(x, y, 21.06, .31, .31, .87, cream)
    m.box(-61, 2, 21.93, 2.29, 2.08, .18, iron)
    m.box(-58, -5.43, 20.3, 1.12, 1.26, 1.19, buff, top=zinc)
    for x, y, z in [(-50, 12, 13.9), (-46, 12, 13.9), (-19, 14, 13.9),
                    (-7, -4, 11.56), (-3, -4, 11.56), (1, -4, 11.56), (40, -15, 11.56)]:
        m.box(x, y, z, 1.73, 1.47, .43, zinc, top=iron)
        if m.detail:
            m.column(x, y, z+.43, .48, .42, zinc, 8)
            m.column(x, y, z+.85, .61, .1, iron, 8)
