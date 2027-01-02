"""Faro de Punta Cancún · Benito Juárez, Quintana Roo."""

from math import cos, sin, tau

from art import circle, glass, lit, metal

PLACE = dict(
    name="Faro de Punta Cancún",
    at=[-86.740832168, 21.138060795],
    angle=0,
    group="building",
    view=[0, 0, 6.6, 20.05, 69, -61],
    detail=94,
    clear=[[0, 0, 7, 7]],
)

RED = "b02b2d"
WHITE = "f5eee1"
RAIL = metal("773a32")
IRON = metal("4f514f")


def polar(r, a, z):
    return (r * cos(a), r * sin(a), z)


def handrail(m, r, z, start, turn, rise, count):
    def base(j):
        return polar(r, start + turn * j / count, z + rise * j / count)

    for i in range(count):
        x, y, h = base(i)
        x1, y1, h1 = base(i + 1)
        m.beam((x, y, h), (x, y, h + 0.77), 0.024, RAIL, 4)
        m.beam((x, y, h + 0.77), (x1, y1, h1 + 0.77), 0.032, RAIL, 5)
        if m.detail:
            m.wire((x, y, h + 0.39), (x1, y1, h1 + 0.39), 0.017, RAIL)


def build(m):
    # Low, irregular reef skirt under the foot of the tower.
    rock = [
        (-4, -1.8),
        (-2.8, -3.4),
        (-0.6, -3.1),
        (1.3, -3.24),
        (2.43, -1.77),
        (3.3, -0.58),
        (2.54, 0.82),
        (2.23, 2.37),
        (0.5, 3.75),
        (-1.6, 3.21),
        (-2.7, 2.2),
        (-3.51, 0.82),
    ]
    crest = [(0.77 * x, 0.77 * y) for x, y in rock]
    m.prism(rock, -2.1, 0.58, "86775e", cap="b2a58d", roof=crest)
    if m.detail:
        for i, (x, y) in enumerate(rock):
            m.column(
                0.87 * x,
                0.87 * y,
                -0.69,
                0.65 + 0.17 * (i % 3),
                1.05 + 0.1 * (i % 4),
                ("97846a", "948576", "a09480")[i % 3],
                5,
                upper=0.32,
                phase=i,
            )
    m.column(0, 0, 0.57, 1.89, 0.2, "c5afa1", 16)
    m.column(0, 0, 0.77, 1.55, 0.14, "d7bbab", 16)
    z0 = 0.91
    n = 32 if m.detail else 16
    for j in range(7):
        m.column(0, 0, z0 + j * 1.44, 0.967, 1.44, RED if j % 2 == 0 else WHITE, n, cap=False)

    # Open-tread stair, rising to the cantilevered gallery over the sixth band.
    floor = z0 + 6 * 1.44
    start = -2.4
    turn = tau * 1.78
    count = 51 if m.detail else 34
    for j in range(count):
        a = start + turn * j / count
        b = a + turn / count
        t = z0 + (floor - z0) * (j + 1) / count
        tread = [
            polar(r, angle, 0)[:2] for r, angle in ((0.93, a), (1.51, a), (1.51, b), (0.93, b))
        ]
        m.prism(tread, t - 0.066, t, IRON, bottom=m.detail)
        m.beam(
            polar(1.46, a, t - (floor - z0) / count - 0.064),
            polar(1.46, b, t - 0.064),
            0.047,
            IRON,
            4,
        )
    handrail(m, 1.48, z0, start, turn, floor - z0, count)
    m.column(0, 0, floor - 0.19, 1.04, 0.12, WHITE, n, upper=1.5)
    m.column(0, 0, floor - 0.07, 1.5, 0.1, WHITE, n)
    handrail(m, 1.45, floor + 0.03, start + turn, tau - 0.59, 0, 22 if m.detail else 12)

    # Glazed lantern, pale mullions, domed cap and single red finial.
    sill = z0 + 10.08
    m.column(0, 0, sill, 0.975, 0.1, WHITE, n)
    m.column(0, 0, sill + 0.1, 0.855, 0.78, glass("567583"), 12)
    for j, w in enumerate(m.walls(circle(0, 0, 0.87, 12))):
        x, y = w.a
        m.column(x, y, sill + 0.09, 0.059, 0.81, WHITE, 6)
        w.panel(w.length / 2, sill + 0.32, 0.29, 0.31, lit("ffe5ac"), 0.023)
    m.column(0, 0, sill + 0.88, 1, 0.13, WHITE, n)
    m.lathe(
        0,
        0,
        [
            (1, sill + 1.01),
            (0.91, sill + 1.24),
            (0.72, sill + 1.47),
            (0.42, sill + 1.65),
            (0.1, sill + 1.75),
        ],
        WHITE,
        n,
    )
    m.column(0, 0, sill + 1.73, 0.15, 0.19, RED, 8)
    m.light(0, 0, sill + 0.52, 12, "ffdb90", True)
