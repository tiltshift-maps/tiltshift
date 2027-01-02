"""West 26th loft, local +Y faces the street."""
from art import ashlar, brick, circle, glass, metal, room_window

PLACE = dict(name="142 West 26th Street", group="building",
             at=[-73.99327795, 40.74535886], angle=-28.98073,
             replace=[[0, 0, 3, 3]], view=[0, 13, 30, 19.30, 25, -158], frame=330)

F = 13.482
W = 13.073
buff = brick("b29678")
sand = ashlar("d5c4aa")
edge = "ebdabe"
shadow = "786354"
iron = metal("344342")
sash = metal("b5b4a5")
slate = metal("51595b")


def build(m):
    fine = m.detail
    box = m.box
    box(0, 0, 0, W, 2*F, 48, brick("9c7963"), top="d6d1c4", bottom=False)

    def front(x, z, w, h, paint, depth, start=-.03):
        assert min(w, h, depth-start) > 0
        box(x, F+(depth+start)/2, z, w, depth-start, h, paint)

    # Three loft bays. The pier faces run past the recessed spandrels.
    front(0, 9.45, 13.06, 38.48, buff, .045)
    for x in (-6.19, -2.06, 2.06, 6.19):
        front(x, 9.55, .65, 37.65, buff, .205, .02)
        if fine:
            for dx in (-.278, .278):
                front(x+dx, 9.76, .068, 33.02, "c7ac8a", .248, .18)
        front(x, 42.42, .72, .45, sand, .3)
        front(x, 42.87, .81, .17, edge, .36)
        if fine:
            front(x, 42.49, .29, .28, shadow, .33, .28)
            front(x, 42.55, .17, .16, edge, .37, .31)

    for i in range(10):
        z = 10.05 + 3.69*i
        for j, x in enumerate((-4.125, 0, 4.125)):
            h = 2.45 if i < 9 else 2.29
            paint = room_window(("587385", "466374", "69808a")[(i*2+j)%3], x, F-2, z)
            front(x, z, 3.42, h, paint, .103, .025)
            front(x, z-.15, 3.49, .15, sand, .26)
            if fine:
                front(x, z+h, 3.46, .105, shadow, .17)
                frame = iron if 4 <= i <= 6 else sash
                for dx in ((0,) if 4 <= i <= 6 else (-.56, .56)):
                    front(x+dx, z+.01, .083, h-.02, frame, .18, .085)
                front(x, z+h*.47, 3.4, .074, frame, .217, .081)
                if i < 9:
                    front(x, z+2.82, 3.32, .43, shadow, .092, .03)
                    front(x, z+2.87, 3.2, .33, "ba9976", .124, .075)
                    for dx in (-1.38, 0, 1.38):
                        front(x+dx, z+2.93, .2, .2, sand, .156, .1)

    # The deep shelf is below the attic windows.
    for z, w, h, d, paint in ((42.98, 13.05, .24, .45, shadow),
                              (43.22, 13.06, .28, .69, sand),
                              (43.5, 13.05, .11, .76, edge),
                              (46.3, 13.04, 1.42, .24, sand),
                              (47.72, 13.07, .28, .38, edge),
                              (8.7, 13.03, .71, .35, sand),
                              (9.41, 13.06, .2, .6, shadow),
                              (9.61, 13.07, .16, .68, edge)):
        front(0, z, w, h, paint, d)
    if fine:
        for i in range(25):
            x = (i-12)*.513
            front(x, 9.14, .22, .27, edge, .53, .32)
            front(x, 43.01, .21, .21, sand, .59, .421)
            front(x, 46.61, .35, .79, "beab91", .29, .21)

    # Stone end pilasters enclose the metal two-storey shop front.
    for x in (-6.07, 6.07):
        front(x, .04, .92, 8.66, sand, .31)
        for z in (0, 4.16, 7.96):
            front(x, z, .93, .54, "c1af98", .405)
        if fine:
            for dx in (-.26, 0, .26):
                front(x+dx, 4.83, .112, 3, edge, .37, .28)
    front(0, .02, 11.21, 8.68, iron, .093)
    front(0, 3.98, 11.32, .89, metal("385450"), .29)
    for i in range(6):
        x = (i-2.5)*1.85
        front(x, 5, 1.63, 3.44, room_window("344f59", x, F, 5), .14, .072)
        if fine:
            front(x, 7.65, 1.68, .105, iron, .21, .12)
            front(x, 5.02, .061, 3.4, iron, .19, .11)
            front(x-.84, 8.14, .27, .4, slate, .243)
            front(x, 4.12, 1.58, .6, iron, .35, .27)

    for x, w in ((-4.71, 1.47), (-2.05, 3.33), (.84, 2.06), (3.78, 3.34)):
        door = x in (-4.71, .84)
        z = .09 if door else .36
        front(x, z, w, 3-z, glass("304655" if door else "719098"), .155, .068)
        front(x, 3.18, w, .71, glass("62797c"), .16, .07)
        if door:
            front(x, .12, .098, 2.85, iron, .232, .13)
            if fine:
                for dx in (-.16, .16):
                    front(x+dx, .88, .056, .78, sash, .26, .13)
        elif fine:
            for dx in (-1.04, 0, 1.04):
                front(x+dx, 3.2, .065, .67, iron, .22, .14)
    front(-4.69, 3.85, 2, .22, iron, 1.08)
    front(.83, 3.015, 9.43, .14, iron, .27)

    # Yard sash openings, grouped around the center masonry web.
    for floor in range(11):
        z = 5.75 + 3.69*floor
        for x in (-5.27, -3.42, -1.59, 1.59, 3.42, 5.27):
            box(x, -F-.031, z, 1.19, .115, 2.26, room_window("506371", x, -F, z))
            if fine:
                box(x, -F-.062, z-.135, 1.4, .24, .135, "b8a590")
                box(x, -F-.09, z+1.07, 1.22, .09, .087, iron)

    # Correct the CityGML offset and end the shaft on the east party line.
    box(4.996, 5.08, 48, 3.08, 6.48, 3.5, brick("927462"), top="93908b")
    box(3.44, 3.18, 48, .1, 1.25, 2.35, slate)
    for x in (-6.39, 6.39):
        box(x, 0, 48, .24, 26.96, .43, "b4a593")
    for y in (-13.34, 13.34):
        box(0, y, 48, 12.54, .255, .43, "cdbfa9")

    for x, y, w, d in ((-2.27, -7.34, 2.64, 3.7), (-4.76, 6.78, 1.65, 2.23),
                       (1.63, 4.3, 2.33, 2.3), (3.45, -1.05, 1.92, 2.6)):
        box(x, y, 48, w, d, .69, slate, top="adaead")
        if fine:
            for dy in (-.21*d, .21*d):
                m.column(x, y+dy, 48.69, .19*d, .12, iron, 10)
    # Dark round vessels on steel frames, including their bottom plates.
    for x, y, r, lift, height in ((-1.1, -10.38, 1.35, 2.24, 2.97),
                                 (1.01, 1.19, 1.49, 3.65, 3.36)):
        n = 16 if fine else 9
        z = 48+lift
        for dx in (-.59*r, .59*r):
            for dy in (-.59*r, .59*r):
                box(x+dx, y+dy, 48, .19, .19, lift, iron)
            if fine:
                for sign in (-1, 1):
                    m.beam((x+dx, y-.59*r*sign, 48.13),
                           (x+dx, y+.59*r*sign, z-.06), .066, iron, 4)
        m.cap(circle(x, y, r, n)[::-1], z, iron)
        m.column(x, y, z, r, height, "766358", n, cap=False)
        if fine:
            for dz in (.08, .92, 1.77, height-.19):
                m.column(x, y, z+dz, r+.04, .09, iron, n)
        m.column(x, y, z+height, r, .71, slate, n, upper=.12)
