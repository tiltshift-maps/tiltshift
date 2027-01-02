"""The narrow co-op on Block Beautiful. Local +Y faces East 19th."""
from art import brick, glass, metal, room_window

F = 13.662
W = 2.644
PLACE = dict(name="130 East 19th Street", at=[-73.98603114, 40.73661221],
             group="building", angle=-28.58672, view=[0, 9, 8.2, 20.49, 48, -157],
             replace=[[0, 0, 1, 1]])

iron = metal("302e31")
cap = metal("494549")
clay = brick("a2644e")
stone = "904f3f"
cream = "f0e4cb"
roof = "57545a"


def build(m):
    b = m.box
    # Continuous party walls under three registered CityGML roof surfaces.
    b(0, 0, 0, 2*W, 2*F, 14.9, brick("865548"), top=roof, bottom=False)
    b(0, (F+.8)/2, 14.9, 2*W, F-.8, .6, clay, top="827268", bottom=False)
    m.prism([(-W, 1.01), (-1.09, 1.01), (-1.09, .81), (W, .81),
             (W, 8.51), (-W, 8.51)], 15.5, 17.4, brick("785144"), cap=roof)
    b(0, F+.016, 0, 5.28, .032, 3.08, cream)
    b(0, F+.016, 3.08, 5.28, .032, 11.4, clay)
    b(0, F+.065, 3.03, 5.28, .14, .13, "d0bda7")

    def sash(x, y, z, w, h, front=False):
        sign = 1 if y > 0 else -1
        paint = room_window("48616a", x, y, z)
        b(x, y+sign*.06, z-.06, w+.13, .12, h+.12, "392b29")
        b(x, y+sign*.13, z, w, .036, h, paint)
        b(x, y+sign*.16, z+h*.49, w+.02, .04, .066, iron)
        if m.detail:
            for dx in (-w/2, w/2):
                b(x+dx, y+sign*.156, z, .044, .05, h, "b59478" if front else cap)
            b(x, y+sign*.10, z-.14, w+.29, .24, .12, stone)
        if front:
            b(x, y+.095, z+h+.05, w+.25, .205, .18, stone)
            b(x, y+.14, z+h+.23, w+.41, .31, .095, "b7775a")
            if m.detail:
                b(x, y+.12, z+h+.17, w+.32, .27, .06, "7a4435")

    for z, h in [(3.87, 2.49), (7.86, 2.28), (11.50, 2.06)]:
        for x in (-1.64, 0, 1.64):
            sash(x, F, z, .96, h, True)
    for z in (.81, 4.01, 7.9, 11.59):
        for x in (-1.56, 0, 1.56):
            sash(x, -F, z, .9, 1.78 if z < 1 else 2.04)
    # Pale garden floor, separate transom and right-hand entrance.
    for x in (0, 1.64):
        sash(x, F, .55, 1.04, 1.9)
    b(-1.64, F+.075, .08, 1.27, .15, 2.59, "302528")
    b(-1.64, F+.16, 2.17, 1.09, .05, .4, glass("604936"))
    for x in (-2.31, -.97):
        b(x, F+.15, .05, .13, .3, 2.62, "fff0d6")
    for z, w, d in [(2.66, 1.57, .32), (2.79, 1.72, .42)]:
        b(-1.64, F+d/2, z, w, d, .13, cream)
    b(-1.64, F+.33, 0, 1.51, .66, .12, "a18f83")
    if m.detail:
        for x in (-1.89, -1.39):
            b(x, F+.16, .32, .43, .05, .56, "594034")
            b(x, F+.16, 1, .43, .05, 1.03, glass("51423b"))
        b(-2.47, F+.22, 2.04, .21, .27, .32, iron)
        b(-2.47, F+.36, 2.09, .14, .04, .21, "eac391")
        for x in (0, 1.64):
            b(x, F+.35, .15, 1.4, .52, .35, iron)
            b(x, F+.35, .5, 1.32, .45, .23, "506342")

    # Deep bracketed metal crown.
    for z, d, h, tint in [(14.45,.18,.16,iron), (14.61,.13,.52,cap),
                          (15.13,.59,.14,iron), (15.27,.67,.16,cap),
                          (15.43,.73,.12,"645859")]:
        b(0, F+d/2, z, 5.28, d, h, tint)
    if m.detail:
        for n in range(11):
            x = (n-5)*.49
            b(x, F+.22, 14.78, .14, .4, .35, iron)
            b(x, F+.265, 14.99, .18, .5, .14, cap)
            b(x, F+.16, 14.68, .115, .29, .1, cap)

    # Penthouse glazing, terrace rails and a small cluster of roof services.
    for x in (-1.65, -.55, .55, 1.65):
        sash(x, 8.51, 15.69, .91, 1.46)
    for x in (-.35, 1.42):
        b(x, .77, 15.56, 1.35, .11, 1.63, iron)
        b(x, .70, 15.63, 1.24, .04, 1.48, room_window("495765", x, .81, 15.63))
    for x in (-2.55, 2.55):
        b(x, 11.05, 15.5, .16, 5.08, .36, stone)
        b(x, -6.43, 14.9, .16, 14.46, .26, stone)
        b(x, -6.43, 15.16, .18, 14.46, .065, "af9480")
    for y, z in ((13.35, 15.5), (-4.42, 14.9)):
        b(0, y, z+.91, 5.14, .073, .075, iron)
        for i in range(-6, 7):
            b(i*.417, y, z, .04, .055, .91, iron)
    b(0, -1.86, 14.9, 4.85, 5.17, .08, "897360")
    b(0, -13.56, 14.9, 4.94, .19, .25, stone)
    b(-1.86, 4.98, 17.4, 1.03, 1.83, .16, "9e9890")
    b(-1.86, 4.98, 17.56, .86, 1.68, .09, glass("647880"))
    b(-1.88, 6.72, 17.4, .89, .95, .55, metal("a39e92"))
    m.column(-1.88, 6.72, 17.95, .32, .045, iron, 10)
    if m.detail:
        for i in range(3):
            b(-1.86, 4.46+i*.52, 17.65, .9, .04, .04, cap)
        for x in (-2.5, 2.5):
            b(x, 10.98, 16.41, .065, 4.8, .07, iron)
            for j in range(9):
                b(x, 8.63+j*.57, 15.86, .047, .047, .55, iron)
