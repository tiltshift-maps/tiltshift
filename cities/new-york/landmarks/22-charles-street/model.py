"""Charles Street faces local north. Heights are above the sidewalk."""
from art import brick, glass, metal, room_window

PLACE = dict(name="22 Charles Street", group="building",
             at=[-74.00127733, 40.73500098], angle=10.977137,
             view=[.08, 8, 7.8, 20.95, 36, -171], detail=52, frame=340,
             replace=[[0, 0, 1.5, 1.5]])

F = 10.797
E = 3.003
IRON = metal("302f34")
COPING = "cebca2"
STONE = "87675a"
SASH = "ded0b4"
RED = brick("ae5141")
ROOF = "938e84"


def west(y):
    return -2.865 + (y + 11.22) * .00104


def build(m):
    b = m.box
    # Stack continuous courses, exposing the two south terraces.
    front = [(E, F), (west(F), F)]
    plan = [(west(-11.22), -11.22), (E, -11.22), (E, -7.76),
            (1.386, -7.76), (1.386, -5.031), (E, -5.031)] + front
    m.prism(plan, 0, 7.4, brick("95574a"), cap="796252")
    for y, base, top in [(-5.031, 7.4, 11.4), (-1.71, 11.4, 12.74)]:
        m.prism([(west(y), y), (E, y)] + front, base, top,
                brick("95574a"), cap=ROOF)

    # Street skin and garden level entrance. The tall stoop is next door.
    def face(x, z, w, h, depth, paint, back=-.015):
        b(x, F+(back+depth)/2, z, w, depth-back, h, paint)

    face(.08, 0, 5.84, 2.14, .055, "997768")
    face(.08, 2.14, 5.84, .14, .21, STONE)
    face(.08, 2.28, 5.84, 9.64, .045, RED)
    face(2.11, 0, 1.21, 1.96, .09, "392f2d")
    face(2.11, .04, .94, 1.78, .12, "343d43", .08)
    if m.detail:
        face(2.11, .83, .73, .84, .15, glass("465352"), .11)
        face(2.11, .18, .71, .49, .15, "485053", .11)
        face(1.79, .73, .09, .09, .19, metal("c69756"), .1)
    face(-.94, .12, 3.04, 1.73, .085, "463a38")
    for x in (-1.93, -.94, .05):
        face(x, .24, .85, 1.49, .11, room_window("495352", x, F, .24), .07)

    def guard(x, y, z, w, h, n):
        for level in (z, z+h):
            b(x, y, level, w+.04, .066, .054, IRON)
        for i in range(n+1):
            b(x-w/2+w*i/n, y, z+.035, .033, .035, h, IRON)

    # The front fence returns to the house at both ends and at the gate.
    guard(-.69, F+1.04, .09, 4.16, 1.08, 26 if m.detail else 10)
    guard(2.14, F+1.04, .09, 1.29, 1.08, 8 if m.detail else 4)
    for x in (-2.77, 1.39, 2.79):
        b(x, F+1.04, 0, .09, .095, 1.33, IRON)
        b(x, F+.54, 1.16, .06, 1.05, .06, IRON)
        if m.detail:
            for j in range(1, 6):
                b(x, F+.17*j, 0, .03, .035, 1.19, IRON)

    for floor, (z, h) in enumerate(((2.8, 2.29), (6.55, 1.87), (9.9, 1.43))):
        for i, x in enumerate((-1.95, .08, 2.11)):
            pane = room_window(("566064", "53616a", "5f696c")[i], x, F, z)
            face(x, z, .99, h, .102, SASH)
            face(x, z+.073, .84, h-.146, .131, pane, .09)
            face(x, z+h*.5, .89, .052, .159, SASH, .12)
            if m.detail:
                face(x, z+.05, .029, h-.1, .153, SASH, .12)
                for s in (-1, 1):
                    face(x+s*.48, z, .052, h, .146, "b7a588", .08)
            face(x, z+h, 1.09, .134, .17, STONE)
            face(x, z+h+.134, 1.25, .082, .246, "73554d")
            if m.detail:
                face(x, z+h+.216, 1.3, .047, .27, "a58069")
            if floor:
                face(x, z-.097, 1.12, .097, .204, STONE)
            else:
                face(x, 2.28, 1, .52, .12, "c9ae84")
                if m.detail:
                    face(x, 2.37, .8, .34, .146, "e0c699", .11)
                guard(x, F+.24, z+.02, 1, 1.74, 8 if m.detail else 4)
                for s in (-1, 1):
                    for dz in (.02, 1.76):
                        b(x+s*.5, F+.13, z+dz, .04, .24, .044, IRON)

    for z, h, d, color in [(11.92, .39, .125, COPING), (12.31, .1, .26, STONE),
                           (12.41, .18, .35, "e2cca7"), (12.59, .15, .44, COPING)]:
        face(.08, z, 5.84, h, d, color)
    if m.detail:
        for i in range(36):
            face(-2.72+.16*i, 12.093, .082, .217, .232, "f1dcb8", .11)

    # Glazed monitor above the western bays with a sloping sheet-metal back.
    b(-1.28, 9.57, 12.74, 2.25, 1.92, .27, IRON)
    for x, s in [(-2.405, -1), (-.155, 1)]:
        p = [(x, 8.61, 13.01), (x, 10.53, 13.01), (x, 10.53, 14.43)]
        m.tri(*(p if s > 0 else p[::-1]), IRON)
    m.quad((-2.405, 8.61, 13.01), (-.155, 8.61, 13.01),
           (-.155, 10.53, 14.43), (-2.405, 10.53, 14.43), metal("68605a"))
    b(-1.28, 10.53, 13.01, 2.25, .078, 1.42, glass("91a3a7"))
    for j in range(6):
        b(-2.38+.44*j, 10.58, 12.98, .052, .074, 1.47, IRON)
    b(-1.28, 10.53, 14.43, 2.37, .24, .07, IRON)

    # Low curbs, flues and south deck. Keep the exposed side court blank.
    for x in (-2.75, 2.9):
        b(x, 4.48, 12.74, .14, 12.36, .18, "b5a592")
    for x, y in [(-2.36, .04), (2.44, 4.15)]:
        b(x, y, 12.74, .61, .93, .64, RED)
        b(x, y, 13.38, .72, 1.03, .1, COPING)
        for dy in (-.22, .22):
            m.column(x, y+dy, 13.48, .12, .32, IRON, 8 if m.detail else 5)
    b(-.45, -7.97, 7.4, 3.47, 5.42, .1, "96765b")
    if m.detail:
        for j in range(18):
            b(-.45, -10.56+.297*j, 7.5, 3.44, .025, .013, "695441")
    guard(-.45, -10.63, 7.5, 3.4, .93, 16 if m.detail else 6)
    for x in (-2.15, 1.25):
        b(x, -7.82, 8.43, .05, 5.63, .054, IRON)
        for j in range(6):
            b(x, -10.63+j, 7.49, .045, .045, .96, IRON)
    for z, y in [(1.1, -11.22), (4.42, -11.22), (7.69, -5.031)]:
        for x in (-1.85, .08, 2.01):
            h = 2.34 if z > 7 and x == .08 else 1.63
            sill = z if h > 2 else z+.45
            b(x, y-.045, sill, 1.08, .12, h, STONE)
            b(x, y-.11, sill+.08, .92, .06, h-.16,
              room_window("586467", x, y, sill))
            if m.detail:
                b(x, y-.14, sill+h/2, .96, .048, .06, SASH)
