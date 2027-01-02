"""Iglesia de San Juan · Valladolid, Yucatán."""

from math import pi, sin, cos
from art import ashlar, glass, lit, metal, rectangle

PLACE = dict(
    name="Iglesia de San Juan",
    at=[-88.200252532, 20.68429465],
    angle=-0.9,
    group="building",
    view=[-5, 0, 7.6, 18.86, 62, 67],
    detail=121,
    replace=[[[23.28, -6.5], [23.29, 6.53], [-23.27, 6.58], [-23.28, -6.45]]],
    clear=[[[23.28, -6.5], [23.29, 6.53], [-23.27, 6.58], [-23.28, -6.45]]],
)

STONE = ashlar("d9c4a0")
TRIM = "f1e6ce"
IRON = metal("434040")
SHADOW = "433934"
OAK = "643e2a"
BELL = metal("91703f")
ROOF = "bfae96"


def cross(m, x, y, z, h):
    m.box(x, y, z, 0.094 * h, 0.094 * h, h, IRON)
    m.box(x, y, z + 0.62 * h, 0.12 * h, 0.61 * h, 0.084 * h, IRON)


def finial(m, x, y, z, r):
    if not m.detail:
        m.prism(
            rectangle(x, y, 2 * r, 2 * r),
            z,
            z + r * 2.91,
            TRIM,
            roof=rectangle(x, y, 0.12 * r, 0.12 * r),
        )
        return
    m.box(x, y, z, 2 * r, 2 * r, 0.44 * r, TRIM)
    m.prism(
        rectangle(x, y, r * 1.74, r * 1.74),
        z + 0.44 * r,
        z + 2.53 * r,
        TRIM,
        roof=rectangle(x, y, r * 0.4, r * 0.4),
    )
    if m.detail:
        m.column(x, y, z + r * 2.53, r * 0.27, 0.69 * r, STONE, 6, upper=0.03)


def bell(m, x, y, z, r):
    if not m.detail:
        m.column(x, y, z, r, 1.45 * r, BELL, 6, upper=0.44 * r)
        return
    m.lathe(
        x,
        y,
        [
            (r, z),
            (0.93 * r, z + 0.17 * r),
            (0.66 * r, z + 0.65 * r),
            (0.59 * r, z + 1.24 * r),
            (0.25 * r, z + 1.48 * r),
        ],
        BELL,
        12,
    )
    m.column(x, y, z - 0.33 * r, 0.14 * r, r * 0.51, IRON, 6)
    m.box(x, y, z + 1.47 * r, 0.15, 3 * r, 0.095, IRON)


def portal(m, w, s, z, d, h):
    w.arch(s, z, d + 0.91, h + 0.45, TRIM, 0.08, 16)
    w.arch(s, z, d + 0.36, h + 0.18, STONE, 0.13, 16)
    w.arch(s, z, d, h, SHADOW, 0.17, 16)
    w.arch(s, z, d - 0.23, h - 0.15, OAK, 0.19, 16)
    w.panel(s, z, 0.06, h - 0.2, SHADOW, 0.22)
    for k in (-1, 1):
        w.box(s + k * (d / 2 + 0.25), z, 0.36, 0.47, h - d / 2, STONE, 0.21)
        w.box(s + k * (d / 2 + 0.25), z + h - d / 2 - 0.16, 0.56, 0.62, 0.18, TRIM, 0.22)
        if m.detail:
            for j in range(4):
                w.panel(s + k * d * 0.24, z + 0.26 + j * 0.64, d * 0.39, 0.51, "4a3026", 0.24)
                w.panel(s + k * d * 0.24, z + 0.32 + j * 0.64, d * 0.32, 0.39, OAK, 0.26)
            m.light(*w.xy(s + k * (d / 2 + 0.68), 0.86), 1.13, 4.8, "ffbc76", True)


def eye(m, w, s, z, r):
    if not m.detail:
        w.arch(s, z - r * 0.56, 1.18 * r, 1.14 * r, SHADOW, 0.19, 5)
        return
    for radius, out, col in ((r, 0.11, TRIM), (0.79 * r, 0.16, STONE), (0.65 * r, 0.21, SHADOW)):
        n = 24 if m.detail else 12

        def at(i):
            return w.pt(s + radius * cos(i * 2 * pi / n), z + radius * sin(i * 2 * pi / n), out)

        for j in range(n):
            m.tri(w.pt(s, z, out), at(j), at(j + 1), col)


def fence(m, a, b, count, tint):
    if not m.detail:
        count = max(1, count // 2)
    w = m.wall(a, b)
    gap = w.length / count
    w.box(w.length / 2, 0, w.length, 0.46, 0.69, tint)
    w.box(w.length / 2, 0.69, w.length, 0.53, 0.12, TRIM)
    for i in range(count + 1):
        w.box(i * gap, 0, 0.56, 0.56, 1.83, tint)
        finial(m, *w.xy(i * gap), 1.83, 0.36)
    for z in (1.02, 1.54):
        w.box(w.length / 2, z, w.length, 0.064, 0.072, IRON)
    n = count * (12 if m.detail else 4)
    for j in range(n):
        m.wire(
            w.pt(w.length * (j + 0.5) / n, 0.8), w.pt(w.length * (j + 0.5) / n, 1.76), 0.025, IRON
        )


def vault(m, x0, x1, w, z, rise):
    # Segmental masonry roof behind the coping.
    n = 16 if m.detail else 8

    def pt(x, j):
        a = pi * j / n
        return (x, -w * cos(a), z + rise * sin(a))

    for j in range(n):
        m.quad(pt(x0, j), pt(x1, j), pt(x1, j + 1), pt(x0, j + 1), ROOF)
        m.tri((x0, 0, z), pt(x0, j + 1), pt(x0, j), ROOF)
        m.tri((x1, 0, z), pt(x1, j), pt(x1, j + 1), ROOF)


MASONRY = ashlar("c3b7a3")


def tower(m, y):
    x = -21.83
    m.box(x, y, -0.55, 2.92, 2.89, 14.42, MASONRY)
    for z, size, d in [(0, 3.07, 0.47), (13.84, 3.18, 0.21), (14.05, 3.35, 0.18)]:
        m.box(x, y, z, size, size, d, STONE)
    for j, w in enumerate(m.walls(rectangle(x, y, 2.92, 2.89))):
        s = w.length / 2
        w.arch(s, 11.1, 1.21, 2.05, TRIM, 0.039)
        w.arch(s, 11.18, 0.98, 1.85, SHADOW, 0.073)
        if j != 1:
            bell(m, *w.xy(s, 0.17), 11.81, 0.304)
        if m.detail:
            w.panel(s, 6.48, 0.12, 0.75, SHADOW, 0.081)
            for k in range(24):
                w.panel(0.15, 0.54 + k * 0.55, 0.26 + (k % 2) * 0.1, 0.526, TRIM, 0.08)
                w.panel(w.length - 0.15, 0.54 + k * 0.55, 0.36 - (k % 2) * 0.1, 0.526, TRIM, 0.08)
            # Broken courses of exposed limestone.
            for k in range(20):
                for i in range(4):
                    u = 0.46 + i * 0.59 + 0.13 * sin(k * 3 + i)
                    if k in (11, 12) and abs(u - s) < 0.3:
                        continue
                    w.panel(
                        u,
                        0.87 + k * 0.49 + 0.08 * cos(i + k),
                        0.18 + 0.06 * cos(i * 3 + k),
                        0.12 + 0.06 * sin(k + i),
                        ("a79b85", "dfd1b8", "b4a48e")[(i + k) % 3],
                        0.054,
                    )
    m.prism(rectangle(x, y, 2.69, 2.69), 14.23, 19.69, "d1c6ac", roof=rectangle(x, y, 0.39, 0.39))
    for dx in (-1, 1):
        for dy in (-1, 1):
            finial(m, x + dx * 1.41, y + dy * 1.41, 14.23, 0.135)
            m.beam(
                (x + dx * 1.34, y + dy * 1.34, 14.25),
                (x + dx * 0.2, y + dy * 0.2, 19.68),
                0.046,
                STONE,
                4,
            )
    finial(m, x, y, 19.69, 0.23)
    m.light(x - 1.68, y, 12.7, 2.76, "ffce89")


def build(m):
    m.box(0.94, 0, -0.6, 44.49, 12.65, 10.17, MASONRY, top=ROOF)
    vault(m, -21.5, 22.85, 5.89, 9.57, 1.41)
    # West front stepped up behind the balustrade.
    m.box(-21.77, 0, -0.4, 1.86, 8.37, 10.95, "e4dbcc")
    m.box(-22.04, 0, 10.55, 1.33, 6.45, 0.77, "e6dfcf")
    w = m.wall((-22.7, 4.18), (-22.7, -4.18))
    w.panel(4.18, 0.2, 5.23, 5.32, STONE)
    w.panel(4.18, 0.22, 4.76, 5.07, "e6d5b9", 0.061)
    portal(m, w, 4.18, 0.23, 3.01, 4.44)
    for delta in (-2.44, 0, 2.44):
        eye(m, w, 4.18 + delta, 9.02 if delta == 0 else 8.28, 0.514)
    w.box(4.18, 6, 2.07, 0.21, 2.32, STONE, 0.095)
    w.panel(4.18, 6.21, 1.61, 1.94, glass("393e51"), 0.23)
    for j in range(5):
        for k in range(6):
            w.panel(
                3.57 + j * 0.31,
                6.28 + k * 0.3,
                0.249,
                0.237,
                lit(("935047", "926d39", "537e88", "77669b")[(j + k * 3) % 4]),
                0.27,
            )
    for center, width, z in [(0, 6.38, 11.32), (-3.66, 0.93, 10.55), (3.66, 0.93, 10.55)]:
        m.box(-22.55, center, z, 0.71, width, 0.16, STONE)
        m.box(-22.55, center, z + 0.8, 0.35, width, 0.14, TRIM)
        n = round(width / 0.23)
        for j in range(n):
            m.box(-22.55, center + width * ((j + 0.5) / n - 0.5), z + 0.16, 0.12, 0.1, 0.64, TRIM)
    cross(m, -22.52, 0, 12.24, 1.52)
    for sign in (-1, 1):
        tower(m, sign * 5.03)
        m.box(1.4, sign * 6.13, 9.57, 43.39, 0.49, 0.78, STONE)
        for j in range(8):
            x = -19.52 + j * 5.99
            m.box(x, sign * 6.29, 0.07, 0.79, 0.44, 9.84, MASONRY)
            finial(m, x, sign * 6.18, 10.35, 0.294)
        for j in range(6):
            x = -16.51 + j * 5.99
            m.box(x, sign * 6.34, 6.27, 0.95, 0.09, 1.56, SHADOW)
            m.box(x, sign * 6.41, 6.43, 0.65, 0.11, 1.22, glass("625549"))
        # Keep the atrium open on the central west approach.
        fence(m, (-31, sign * 2.6), (-31, sign * 9.8), 3, "e5c58b")
    for j in range(3):
        m.box(-23.03 - j * 0.36, 0, 0.01, 1.07, 6.04, 0.21 - j * 0.06, STONE)
    m.light(-23.76, 0, 7.1, 5.3, "ffda91")
