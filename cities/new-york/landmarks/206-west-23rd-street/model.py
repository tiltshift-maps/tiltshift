"""206 West 23rd Street, looking toward the saloon from across 23rd."""
from art import brick, glass, metal, room_window

PLACE = dict(name="206 West 23rd Street", group="building",
             at=[-73.99624059, 40.74406821], angle=-28.98348,
             view=[0, 8, 9.3, 20.55, 61, -143], detail=52,
             replace=[[0, 0, 3, 4]])

F = 12.508
iron = metal("302e33")
copper = metal("ad8051")
trim = "bf896a"
wood = "65362a"
tar = "403b3d"


def build(m):
    b = m.box
    # The returns are successive drops of two stories and one story.
    for back, front, z, roof in ((-1.14, F, 17.2, "cec8bb"),
                                 (-5.78, -1.14, 11.1, "908b82"),
                                 (-F, -5.78, 7.4, "726e69")):
        mid = (front + back) / 2
        b(0, mid, 0, 7.856, front-back, z, brick("ba8063"), top=roof, bottom=False)
        for x in (-3.82, 3.82):
            b(x, mid, z, .19, front-back, .32, "997362", top="c9b79f")
        b(0, back+.11, z, 7.44, .21, .32, "947468", top="d0bda5")
        levels = {17.2: (11.65, 14.81), 11.1: (8.15,), 7.4: (1, 4.56)}
        for sill in levels[z]:
            for x in (-2.56, -.86, .86, 2.56):
                b(x, back-.042, sill, 1.09, .09, 1.79, room_window("50616a", x, back, sill))
                if m.detail:
                    b(x, back-.09, sill-.11, 1.27, .19, .11, "c2aa91")
                    b(x, back-.1, sill+.91, 1.1, .04, .065, iron)

    # Street elevation. Positive x is the viewer's left.
    def face(x, z, w, h, depth, paint):
        b(x, F+depth/2, z, w, depth, h, paint)

    face(0, 4.52, 7.85, 3.1, .055, iron)
    for i, (s, h, step) in enumerate(((4.65, 2.43, 1.43), (8.08, 2.21, 1.31),
                                      (11.48, 2.22, 1.31), (14.89, 1.81, 1.31))):
        face(0, s-.05, step*5+.12, h+.15, .105, tar)
        for j in range(-2, 3):
            x = j*step
            face(x, s, step-.088, h, .145, room_window("64879b", x, F, s))
            if abs(j) == 1:
                face(x, s+h*.53, step-.04, .083, .19, iron)
            if m.detail:
                for edge in (-1, 1):
                    face(x+edge*(step/2-.027), s, .048, h, .171, iron)
                face(x, s+h-.044, step-.1, .044, .178, iron)
        face(0, s-.115, step*5+.26, .115, .23, "c6b398")
        if i:
            face(0, s+h+.12, 7.83, .19, .071, brick("ad7054"))
            if m.detail:
                for j in range(-16, 17):
                    face(j*.22, s+h+.115, .028, .207, .083, trim)

    # Three recessed brick panels per spandrel, repeated on the parapet.
    face(0, 17.2, 7.856, .58, .01, brick("b77d61"))
    b(0, F-.135, 17.2, 7.43, .27, .58, brick("b77d61"))
    for z in (10.79, 14.19, 17.43):
        for x, w in ((-2.47, 1.53), (0, 2.98), (2.47, 1.53)):
            face(x, z, w, .08, .116, trim)
            face(x, z+.26, w, .07, .119, trim)
            for side in (-1, 1):
                face(x+side*(w/2-.047), z+.08, .094, .18, .112, trim)
    b(0, F-.06, 17.78, 7.85, .54, .14, "d1b092")

    # Mahogany folding frontage and separate west lobby.
    face(0, 0, 7.84, 4.51, .086, wood)
    for j in range(7):
        x = -3.13 if j == 0 else -1.81+(j-1)*.997
        w = .99 if j == 0 else .84
        face(x, .39, w, 2.29, .134, glass("35474e" if j else "26313c"))
        face(x, 2.82, w, .42, .139, glass("766052"))
        if m.detail:
            face(x, .08, w, .19, .155, "462923")
            face(x, 2.68, w+.045, .09, .174, wood)
            if j in (0, 1, 6):
                face(x-.31, .98, .055, .49, .217, copper)
    for x in (-3.78, -2.48, 3.78):
        face(x, 0, .21, 3.38, .21, "512c25")
        face(x, 0, .29, .32, .26, tar)
    face(.59, 3.36, 6.56, 1.04, .291, copper)
    face(.59, 3.43, 6.41, .9, .33, "201f26")
    face(-3.22, 3.42, .92, .95, .23, iron)
    if m.detail:
        for x in (-2.1, .55, 3.17):
            b(x, F+.24, 4.43, .062, .51, .063, iron)
            b(x, F+.46, 4.34, .19, .145, .115, iron, top="685949")
    # Blank blade suspended from a diagonal arm.
    b(3.21, F+1, 8.43, .084, 2.04, .092, iron)
    m.beam((3.21, F, 7.51), (3.21, F+1.93, 8.46), .045, iron)
    for y in (.59, 1.83):
        b(3.21, F+y, 7.92, .049, .048, .5, iron)
    b(3.21, F+1.21, 5.66, .1, 1.51, 2.32, "242330")

    # Pale membrane, long curb and vents on the west, plant near the drop.
    b(-2.59, 6.2, 17.2, 1.35, 8.91, .14, "b6ada0")
    for y in (2.7, 5.3, 9.36):
        b(-2.62, y, 17.34, .63, .73, .39, "948a7c")
        if m.detail:
            m.column(-2.62, y, 17.73, .21, .12, iron, 8)
    for x,y,z in ((.63,.19,17.2), (2.31,.19,17.2), (-1,-3.69,11.1), (2,-8.2,7.4)):
        b(x, y, z, 1.42, 1.26, .13, tar)
        b(x, y, z+.13, 1.27, 1.15, .49, "b3aba1")
        if m.detail:
            m.column(x, y, z+.62, .411, .06, iron, 12)
            for j in range(-2, 3):
                b(x+j*.128, y, z+.68, .034, .61, .033, "988e83")
