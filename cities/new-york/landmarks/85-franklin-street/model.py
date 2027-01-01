"""The short, metal-fronted infill on Franklin, facing local north."""
from art import brick, glass, metal, window

PLACE = dict(name="85 Franklin Street", group="building",
             at=[-74.00483146, 40.71781994], angle=-30.88108,
             view=[0, 13.8, 6.72, 21.99, 40, -147], frame=320,
             replace=[[0, 0, 2, 3]], detail=62)


def build(m):
    # Meet the long masonry wall and the slightly inset yard return of 87.
    def west(y):
        return -3.582 - .010 * (y + 13.125) / 27.5

    def east(y):
        return 3.569 - .007 * (y + 14.365) / 28.73

    def strip(y, end, lo, hi, finish, roof, inset=False):
        left = -3.632 if inset else west(y)
        far = -3.632 if inset else west(end)
        m.prism([(left, y), (east(y), y), (east(end), end), (far, end)],
                lo, hi, finish, cap=roof)

    box = m.box
    masonry = brick("987565")
    deck = "898785"
    strip(-14.365, -13.125, 0, 4.1, masonry, False, True)
    strip(-14.365, -13.125, 4.1, 8.4, masonry, "99928b")
    strip(-13.125, -11.48, 0, 8.4, masonry, "99928b")
    strip(-11.48, 14.02, 0, 10.5, masonry, deck)
    strip(14.02, 14.365, 9.32, 10.81, "c8baa3", "ded2bd")
    box(0, 13.94, 10.5, 7.13, .16, .30, "c8baa3")

    # Limestone cheeks, a thin incised frieze with square stops.
    stone, pale = "d3c4ad", "e0d3bf"
    silver, edge = metal("a0a6a6"), metal("c6c9c3")
    sash = metal("373b3c")
    for sign in (-1, 1):
        w = .87 if sign > 0 else .90
        x = sign * (2.69 + w / 2)
        box(x, 14.19, 0, w, .35, 9.32, stone)
        box(x, 14.20, 0, w, .38, .28, "877c6e")
        if m.detail:
            for z in (1.73, 3.45, 5.24, 6.62, 8, 9.31):
                box(x, 14.37, z, w, .02, .018, "938777")
    for z in (10.34, 10.44, 10.54):
        box(-.015, 14.381, z, 7.13, .045, .037, "958876")
    for i in range(-3, 4):
        box(i * .93, 14.41, 10.31, .19, .09, .29, pale)
        if m.detail:
            box(i * .93, 14.37, 9.33, .018, .022, .99, "ae9e8b")
    box(-.015, 14.16, 10.74, 7.13, .49, .07, pale)

    # The showroom has one occupied display and one lit upper bay.
    for i, x in enumerate((-1.78, 0, 1.78)):
        pane = (window if i == 2 else glass)(("50606a", "394c54", "65737a")[i])
        box(x, 14.13, 5.96, 1.75, .18, 3.36, pane)
        box(x, 14.235, 8.30, 1.76, .075, .065, sash)
        for dx in (-.293, .293):
            box(x + dx, 14.245, 5.96, .044, .07, 3.36, sash)
            if m.detail:
                box(x + dx * 2, 14.237, 7.03, .555, .052, .035, sash)
        if x:
            display = (window if i == 0 else glass)("445861")
            box(x, 14.14, .49, 1.75, .18, 4.37, display)
            box(x, 14.25, 3.31, 1.76, .12, .09, silver)
            box(x, 14.20, 0, 1.77, .32, .49, "655e56")
            box(x, 14.25, .46, 1.79, .23, .07, edge)
        # Ribbed metal apron descends to the transom above the paired doors.
        z = 4.86 if x else 3.31
        box(x, 14.215, z, 1.78, .21, 5.96-z, silver)
        for j in range(-2, 3):
            box(x+j*.31, 14.351, z, .062, .105, 5.96-z, edge)
        if m.detail and not x:
            for dx in (-.47, .47):
                box(dx, 14.33, 4.36, .35, .03, .36, sash)
                for k in range(4):
                    box(dx, 14.36, 4.39+.085*k, .35, .04, .027, silver)
    for x in (-2.67, -.89, .89, 2.67):
        box(x, 14.29, 0, .10, .17, 9.32, edge)
        if m.detail:
            box(x, 14.386, .15, .042, .04, 9.15, silver)
    box(0, 14.30, 5.89, 5.41, .23, .085, edge)
    box(0, 14.16, 0, 1.69, .44, .115, "81796e")
    box(0, 14.06, .115, 1.68, .065, 3.195, glass("303e45"))
    for x in (-.79, 0, .79):
        box(x, 14.129, .115, .088, .095, 2.56, silver)
    for z in (.13, 2.60, 3.21):
        box(0, 14.13, z, 1.66, .10, .095, edge)
    if m.detail:
        for x in (-.105, .105):
            box(x, 14.21, 1.01, .036, .075, .48, metal("ad9266"))

    # Shadowed roof with low flashing and modest service penetrations.
    for x in (-3.48, 3.46):
        box(x, 1.26, 10.5, .17, 25.48, .19, "b4afa6")
        box(x, -12.92, 8.4, .16, 2.86, .17, "b4afa6")
    box(0, -14.27, 8.4, 7.1, .15, .17, "b4afa6")
    box(-2.11, -6.13, 10.5, 1.43, 1.94, .18, "696763")
    box(-2.11, -6.13, 10.68, 1.29, 1.8, .07, silver)
    if m.detail:
        for y in (-9, -3, 3, 9):
            box(0, y, 10.51, 6.74, .038, .018, "777674")
        for y in (-9.7, -8.8):
            m.column(2.71, y, 10.5, .16, .27, silver, 8)
    for z in (1.05, 5.12):
        for i, x in enumerate((-2.15, 0, 2.15)):
            pane = (window if i == 1 and z > 5 else glass)("48565b")
            box(x, -14.39, z, 1.48, .08, 2.46, pane)
            box(x, -14.45, z-.10, 1.69, .18, .12, stone)
            if m.detail:
                box(x, -14.45, z, .055, .06, 2.46, sash)
                box(x, -14.45, z+1.63, 1.50, .06, .065, sash)
