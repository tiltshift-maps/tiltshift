"""Puente Calinda · Benito Juárez, Quintana Roo."""

from art import metal, pavement

PLACE = dict(
    name="Puente Calinda",
    at=[-86.787707298, 21.143205488],
    angle=-23.98873,
    group="bridge",
    view=[0, 0, 1.4, 18.22, 61, 46],
    detail=145,
    roadCut=[[0, -1.4, 101.38, 27]],
    overpassCut=[[0, -1.4, 101.38, 27]],
    clear=[[0, -1.4, 101.38, 27]],
)


# Local chainage, transverse offset. The deck follows the survey line
# between its two end stations. The vertical curve is an estimate.
AXIS = [(-50.989, 0.0), (-16.88, -2.663), (18.089, -2.808), (50.989, -0.0)]
HALF = 50.989
CREST = 3.74
N = 5
EDGE = 10.6
STONE = "cec8b8"
STEEL = metal("c5d7d9")
ROAD = pavement("707479")


def point(u, v=0, dz=0):
    x = u * HALF
    for (a, ay), (b, by) in zip(AXIS, AXIS[1:]):
        if x <= b:
            break
    y = ay + (by - ay) * (x - a) / (b - a)
    return (x, y + v, 0.12 + CREST * (1 - u * u) + dz)


def build(m):
    def strip(a, b, v, w, low, high, tint, top=None):
        bottom = [
            point(a, v - w / 2, low),
            point(b, v - w / 2, low),
            point(b, v + w / 2, low),
            point(a, v + w / 2, low),
        ]
        roof = [
            point(a, v - w / 2, high),
            point(b, v - w / 2, high),
            point(b, v + w / 2, high),
            point(a, v + w / 2, high),
        ]
        m.quad(*roof, top or tint)
        m.quad(*bottom[::-1], tint)
        for j in range(4):
            k = (j + 1) % 4
            m.quad(bottom[j], bottom[k], roof[k], roof[j], tint)

    # Continuous girders, raised sidewalks, central divider and rails.
    n = N * 4 if m.detail else N * 2
    for i in range(n):
        a, b = 2 * i / n - 1, 2 * (i + 1) / n - 1
        strip(a, b, 0, EDGE * 2, -0.56, 0, STONE, ROAD)
        strip(a, b, 0, 0.58, 0.01, 0.37, "dccfb0")
        for side in (-1, 1):
            v = side * (EDGE - 0.27)
            strip(a, b, side * (EDGE + 7.4) * 0.5, EDGE - 7.4, 0, 0.19, STONE)
            strip(a, b, v, 0.31, 0.19, 0.61, "deddd0")
            strip(a, b, v, 0.22, 1.15, 1.31, STEEL)
            strip(a, b, side * 6.7, 0.94, -1.18, -0.56, "b9b5aa")
            if m.detail:
                for j in (1.4, 4.2):
                    strip(a, b, side * j, 0.68, -1.18, -0.56, "999c97")
                for s in (a, (a + b) * 0.5):
                    x, y, z = point(s, v, 0.61)
                    m.box(x, y, z, 0.16, 0.16, 0.56, STEEL, bottom=False)
                strip(a, b, v, 0.09, 0.86, 0.94, STEEL)
                for pos, col in ((0.48, "ebc771"), (7.17, "eee4cf"), (3.83, "eee4cf")):
                    end = (a + b) * 0.5 if pos == 3.83 else b
                    y = pos * side
                    m.quad(
                        point(a, y - 0.077, 0.047),
                        point(end, y - 0.077, 0.047),
                        point(end, y + 0.077, 0.047),
                        point(a, y + 0.077, 0.047),
                        col,
                    )
                # Closely spaced slats and a dark fascia below the walk.
                strip(a, b, side * (EDGE + 0.017), 0.13, -0.38, -0.16, "75888a")
                for k in range(1, 8):
                    if k == 4:
                        continue
                    x, y, z = point(a + (b - a) * k / 8, v, 0.61)
                    m.box(x, y, z, 0.074, 0.084, 0.56, "d5e1de", bottom=False)
    # Reinforced abutments and tapered retaining wings at both banks.
    for end in (-1, 1):
        x, y, z = point(end * (1 - 5 / HALF))
        m.box(x, y, -1.45, 1.1, EDGE * 2 - 0.21, z + 1.01, STONE, bottom=False)
        for side in (-1, 1):
            v = side * (EDGE - 0.24)
            a, b = sorted((end, end * (1 - 7.7 / HALF)))
            strip(a, b, v, 0.54, -1.68, -0.34, "b6b3a8")
            x, y, z = point(end, v, 0.17)
            m.box(x, y, z, 0.67, 0.69, 1.14, "e5e0cd")
            if m.detail:
                m.box(x, y, z + 1.14, 0.8, 0.78, 0.14, "efe9dc")
                m.box(x, y - side * 0.352, z + 0.69, 0.47, 0.079, 0.18, "d9a251")
                for j in range(4):
                    x, y, z = point(end * (1 - (j * 2 + 0.63) / HALF), side * 6.68, 0.064)
                    m.box(x, y, z, 1.19, 0.31, 0.043, "ece6cd", bottom=False)
    # Paired bent caps leave the central navigation channel open.
    for i in range(1, N):
        s = 2 * i / N - 1
        for side in (-1, 1):
            x, y, z = point(s, side * 4.62, -1.18)
            m.box(x, y, z - 0.85, 1.73, 8, 0.85, STONE, bottom=False)
            m.box(x, y, z - 0.22, 1.98, 8.36, 0.24, "e0d8c3", bottom=False)
            for v in (-2.36, 2.36):
                m.column(x, y + v, -2.1, 0.69, z + 1.25, "b4b6ad", 10 if m.detail else 6)
                if m.detail:
                    m.column(x, y + v, z - 1.44, 0.72, 0.59, "d2cdbf", 10, upper=1.06)
    # Central double-arm poles along the curving boulevard.
    for j in range(4):
        x, y, z = point((2 * j + 1) / 4 - 1)
        m.column(x, y, z, 0.19, 8.45, STEEL, 6, upper=0.11)
        for side in (-1, 1):
            m.beam((x, y, z + 8.31), (x, y + side * 1.9, z + 8.72), 0.098, STEEL, 5)
            m.box(x, y + side * 2.1, z + 8.64, 0.51, 1.04, 0.23, "c9ceca")
            m.light(x, y + side * 2.1, z + 8.52, 13, "ffe0b7", True)
