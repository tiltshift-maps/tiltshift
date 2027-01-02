"""Flatbush shop at the end of the row beside the Rockwell garden."""
from art import brick, glass, metal, room_window

# Counterclockwise around the shop from the shared Flatbush jamb in street order,
# with the exterior on the right as each edge is traversed.
A, B, C, D = (-10.38, .47), (-7.24, -5.23), (9.20, -.93), (8.51, 5.41)
PLAN = [A, B, C, D]
PLACE = dict(name="Meyers Uniforms – 63 Flatbush Avenue", group="building",
             at=[-73.97931492, 40.68708141], angle=0,
             view=[-4, -1.5, 5.8, 20.65, 64, 45],
             replace=[[0, 0, 2, 2]])

iron = metal("343739")
zinc = metal("a4a59e")
ivory = "f4ead3"
red = "b02e37"


def sash(w, s, z, width, height, detail):
    pane = room_window("526570", *w.pt(s, z))
    w.box(s, z, width, .14, height, "484d49", .045)
    w.panel(s, z+.09, width-.17, height-.18, pane, .135)
    w.box(s, z-.09, width+.17, .29, .11, "b3b2a3", .10)
    if detail:
        w.box(s, z+height*.46, width-.08, .09, .066, iron, .13)
        for side in (-1, 1):
            w.box(s+side*(width/2-.055), z+.03, .06, .072,
                  height-.06, zinc, .119)


def build(m):
    m.prism(PLAN, -.18, 11.28, brick("87675a"), "dad8ca")
    shop, garden, rear, party = m.walls(PLAN)
    shop.panel(3.25, 0, 6.49, 11.28, "929d90")
    garden.panel(8.49, 0, 16.97, 11.27, "908d88")
    # Smooth rendered flank with a single joint and the old vertical chase.
    garden.box(11.02, 0, .37, .19, 11.65, "827f79", .075)
    if m.detail:
        for s in (5.62, 14.5):
            garden.panel(s, .1, .038, 11.08, "74726f", .063)
        garden.panel(8.5, 6.1, 16.95, .042, "736f69", .064)
        garden.box(5.44, 10.19, 10.74, .115, .08, iron, .094)

    for z in (5.23, 8.32):
        for s in (1.39, 4.31):
            sash(shop, s, z, 1.23, 1.77, m.detail)
        for s in (1.14, 3.13, 5.12):
            sash(rear, s, z-.49, 1.12, 1.86, m.detail)

    # Three dark display lights and a separate door at the garden end.
    shop.box(3.23, 0, 6.37, .22, 3.23, iron, .087)
    for s in (.89, 2.28, 3.67):
        shop.panel(s, .35, 1.305, 2.67, glass("344653"), .222)
        shop.panel(s, 1.13, 1.30, .28, "445e83", .247)
        if m.detail:
            shop.box(s, 2.15, 1.34, .09, .077, iron, .216)
            shop.box(s, .29, 1.35, .13, .071, zinc, .23)
    shop.panel(5.31, .12, 1.43, 2.26, room_window("45565a", *shop.pt(5.31, .12)), .22)
    shop.panel(5.31, 2.48, 1.46, .55, glass("384146"), .22)
    if m.detail:
        shop.box(4.79, .87, .048, .14, .49, zinc, .263)
        shop.box(5.31, .03, 1.59, .43, .08, zinc, .19)
        shop.box(5.83, 2.53, .81, .44, .55, "73756c", .401)
        for j in range(5):
            shop.panel(5.83, 2.59+j*.09, .72, .047, iron, .636)
    shop.box(3.21, 3.16, 6.39, .46, 1.8, ivory, .21)
    shop.panel(3.21, 3.84, 6.23, 1.04, red, .46)
    if m.detail:
        shop.box(3.21, 4.96, 6.4, .51, .066, red, .221)
        shop.panel(3.21, 3.31, 6.18, .067, red, .465)
    for z in (5.54, 8.71):
        shop.box(6.03, z, .09, 1.52, .095, iron, .73)
    shop.box(6.03, 5.22, .22, .74, 3.96, red, 1.23)
    for side in (-1, 1):
        shop.box(6.03+side*.11, 5.32, .045, .62, 3.76, ivory, 1.23)

    rear.box(3.18, .02, 6.24, .23, 3.7, "515454", .087)
    rear.panel(1.17, .13, 1.54, 2.82, "747878", .23)
    rear.panel(4.05, .18, 3.75, 2.89, "868984", .23)
    rear.box(4.05, 3.07, 3.99, .48, .34, zinc, .219)
    if m.detail:
        for j in range(13):
            rear.panel(4.05, .3+.21*j, 3.73, .038, "585e60", .26)
        rear.box(1.73, .99, .07, .135, .35, iron, .24)

    for w, h in ((shop, .69), (garden, .36), (rear, .41), (party, .24)):
        w.box(w.length/2, 11.21, w.length-.08, .21, h, "aaa69b", -.096)
        if m.detail:
            w.box(w.length/2, 11.18+h, w.length-.045, .28, .066, zinc, -.088)
    # Folded fascia cap retains the same skyline in the overview.
    shop.box(3.25, 11.86, 6.47, .45, .145, "ddd8c9", -.04)
    garden.box(10.69, 11.24, 1.28, 1.15, .38, zinc, -1.16)
    garden.box(14.21, 11.23, .64, 1.57, .24, "b4b2a8", -4.46)
    if m.detail:
        garden.box(10.69, 11.58, 1.09, .96, .09, "e9e6d9", -1.16)
        for s in (13.4, 14.85):
            m.column(*garden.xy(s, -3.4), 11.22, .103, .42, zinc, 8)
