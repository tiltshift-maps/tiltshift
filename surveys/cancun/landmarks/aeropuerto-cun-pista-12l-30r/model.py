"""Pista 12L–30R del Aeropuerto Internacional de Cancún · Benito Juárez, Quintana Roo."""

from art import rectangle

PLACE = dict(
    name="Pista 12L–30R del Aeropuerto Internacional de Cancún",
    at=[-86.870025321, 21.047636521],
    angle=-33.7,
    group="building",
    view=[0, 0, 0, 13.55, 37, 33.7],
    detail=540,
)


# Runway paint is laid above the region's common apron layer.
WHITE = "f2eee0"


def build(m):
    half = 2800 // 2
    edge = 45 / 2
    with m.drape():

        def bar(x, y, w, d, z=0.28, tint=WHITE):
            m.cap(rectangle(x, y, w, d), z, tint)

        for x in range(-half, half, 50):
            bar(x + 25, 0, 50, 45, 0.17, "686968")
            for k in (-1, 1):
                bar(x + 25, k * (edge - 1), 50, 0.9)
        if not m.detail:
            # Preserve the draped surface and edge strokes at 50 m intervals.
            # From the city view the threshold bars merge into two fields.
            for side in (-1, 1):
                for k in (-1, 1):
                    bar(side * (half - 24), k * edge * 0.47, 29, edge * 0.74)
                    bar(side * (half - 397), k * 12.5, 52, 6)
                for x in range(60, half - 90, 120):
                    bar(side * x, 0, 63, 1.5)
            return
        for x in range(0, half - 152, 60):
            for s in (-1, 1):
                if x or s == 1:
                    bar(x * s, 0, 30, 1.06)
        for s, letters in ((1, "12L"), (-1, "30R")):
            for k in (-1, 1):
                for j in range(6):
                    bar(s * (24 - half), k * (3 + 3.25 * j), 30, 1.92)
                bar(s * (397 - half), k * 12.5, 52, 6)
                for x, n in ((155, 3), (295, 3), (590, 2), (745, 1), (890, 1)):
                    for j in range(n):
                        bar(s * (x - half), k * (10 + 2.8 * j), 22, 1.66)

            # Each glyph faces the arriving aircraft. u is to the right
            # of the pilot and v points down the runway from its threshold.
            def stroke(u, v, w, d):
                bar(s * (v - half), -s * u, d, w)

            for digit, c in zip(letters[:2], (-6, 6)):
                if digit == "1":
                    stroke(c, 65, 2.4, 26)
                    stroke(c - 2.15, 76, 2, 3.5)
                else:
                    for v in (53, 77):
                        stroke(c, v, 9, 2)
                    if digit != "0":
                        stroke(c, 65, 9, 2)
                    stroke(c + 3.5, 71, 2, 10)
                    stroke(c + (-3.5 if digit == "2" else 3.5), 59, 2, 10)
                    if digit == "0":
                        stroke(c - 3.5, 65, 2, 22)
                        stroke(c + 3.5, 65, 2, 2)
            stroke(-4, 101, 2, 23)
            if letters[-1] == "L":
                stroke(1, 90.5, 8, 2)
            else:
                for v in (101, 111.5):
                    stroke(0.5, v, 7, 2)
                stroke(4, 106.25, 2, 8.5)
                for j in range(5):
                    stroke(1 + j * 0.77, 99 - j * 2.1, 2.27, 2.1)
        if m.detail:
            for x in range(-half + 12, half, 60):
                for k in (-1, 1):
                    m.light(x, k * (edge - 0.25), 0.55, 6, "fff1dc", True)
            for s in (-1, 1):
                for k in range(-18, 19, 3):
                    m.light(s * (half - 3), k, 0.55, 5, "61eab1", True)
