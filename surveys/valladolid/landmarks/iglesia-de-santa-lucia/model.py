"""Iglesia de Santa Lucía · Valladolid, Yucatán."""

from math import pi, sin, cos
from art import ashlar, glass, lit, metal, rectangle

PLACE = dict(
    name="Iglesia de Santa Lucía",
    at=[-88.202295074, 20.699026432],
    angle=-11.1,
    group="building",
    detail=132,
    view=[-1.7, 0, 5.6, 19.03, 60, 65],
    replace=[[0, 0, 24.93, 11.92], [16.62, -0.85, 7.58, 7.62]],
    clear=[[-4, 0, 34, 28], [16.62, -0.85, 7.58, 7.62]],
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


def passage(m, x, y, z, r, spring, depth, paint, side=False):
    # Suspended ring with full depth, open on both sides.
    n = 16 if m.detail else 8

    def corner(i, dx, outer):
        a = pi * i / n
        t = r + 0.27 if outer else r
        return (
            (x + t * cos(a), y - dx, spring + t * sin(a))
            if side
            else (x + dx, y + t * cos(a), spring + t * sin(a))
        )

    for i in range(n):
        for d in (-depth / 2, depth / 2):
            pts = [
                corner(i, d, False),
                corner(i, d, True),
                corner(i + 1, d, True),
                corner(i + 1, d, False),
            ]
            m.quad(*(pts if d > 0 else pts[::-1]), paint)
        for outer in (True, False):
            pts = [
                corner(i, -depth / 2, outer),
                corner(i + 1, -depth / 2, outer),
                corner(i + 1, depth / 2, outer),
                corner(i, depth / 2, outer),
            ]
            m.quad(*(pts if outer else pts[::-1]), paint if outer else TRIM)
    for k in (-1, 1):
        if side:
            m.box(x + k * (r + 0.135), y, z, 0.27, depth, spring - z, paint)
        else:
            m.box(x, y + k * (r + 0.135), z, depth, 0.27, spring - z, paint)


def shoulder(m, x, y, z, sign, length, rise, tint):
    # Curved shoulder between the gable and the parapet.
    def point(j, d, base):
        t = j / 14
        return x + d, y + sign * t * length, z if base else z + 0.29 + rise * (1 - t) ** 2

    for j in range(14):
        for d in (-0.28, 0.28):
            pts = [
                point(j, d, True),
                point(j + 1, d, True),
                point(j + 1, d, False),
                point(j, d, False),
            ]
            m.quad(*(pts if d * sign > 0 else pts[::-1]), tint)
        pts = [
            point(j, -0.28, False),
            point(j, 0.28, False),
            point(j + 1, 0.28, False),
            point(j + 1, -0.28, False),
        ]
        m.quad(*(pts if sign > 0 else pts[::-1]), TRIM)
        if m.detail:
            m.beam(point(j, -0.31, False), point(j + 1, -0.31, False), 0.11, TRIM, 5)


def scroll(m, x, y, z, r, sign, paint):
    def p(t):
        a = 2.6 * pi * t
        s = r * (1 - 0.82 * t)
        return (x, y + sign * s * sin(a), z + s * cos(a))

    n = 20 if m.detail else 6
    for j in range(n):
        m.beam(p(j / n), p((j + 1) / n), 0.095 if m.detail else 0.12, paint, 5 if m.detail else 4)


def panel(m, w, s, z):
    w.box(s, z, 1.94, 0.23, 2.56, STONE, 0.09)
    w.panel(s, z + 0.15, 1.55, 2.26, glass("454c54"), 0.25)
    for row in range(6 if m.detail else 0):
        for col in range(4):
            tint = ("b58851", "486c8d", "803e33", "737d64", "546284")[(col + row * 3) % 5]
            w.panel(
                s + 0.36 * (col - 1.5),
                z + 0.23 + 0.355 * row,
                0.327,
                0.318,
                lit(tint) if row in (1, 4) else tint,
                0.289,
            )
    w.box(s, z - 0.04, 2.16, 0.47, 0.12, TRIM, 0.15)


def stile(m, x, y, z, height, r):
    m.column(x, y, z, r, height, IRON, 8, upper=r * 0.72)
    m.box(x, y, z + height, 0.48, 0.48, 0.12, IRON)
    m.column(x, y, z + height + 0.12, 0.2, 0.47, lit("e9b679"), 6, upper=0.25)
    m.column(x, y, z + height + 0.59, 0.35, 0.35, IRON, 8, upper=0.045)
    m.light(x, y, z + height + 0.35, 6.8, "ffce87", True)


WALL = ashlar("b4a58c")
PALE = "d6c9af"
STONE = ashlar("bc9f7c")
RUST = "ae492b"


def garden(m):
    # Gate set back from Calle 42, leaving the nave axis clear.
    x = -18.98
    m.box(-15.64, 0, -0.26, 6.8, 3.18, 0.41, "ccbfa9")
    for sign in (-1, 1):
        m.box(x, sign * 7.91, -0.25, 0.44, 11.73, 1.11, "e8d8b3")
        m.box(x, sign * 7.91, 0.86, 0.52, 11.77, 0.12, PALE)
        for j in range(4):
            y = sign * (2.04 + 3.91 * j)
            m.box(x, y, -0.21, 0.74, 0.72, 2.45, TRIM)
            m.box(x, y, 2.24, 0.85, 0.84, 0.12, PALE)
            m.box(x, y, 2.36, 0.96, 0.96, 0.1, TRIM)
            m.lathe(x, y, [(0.21, 2.46), (0.33, 2.67), (0.23, 2.94), (0.045, 3.37)], RUST, 10)
        for z in (1.21, 1.88):
            m.box(x, sign * 7.91, z, 0.09, 11.71, 0.076, IRON)
        n = 54 if m.detail else 23
        for i in range(n):
            y = sign * (2.1 + 11.57 * (i + 0.5) / n)
            m.wire((x, y, 0.96), (x, y, 2.06), 0.028, IRON)
        for j in range(5):
            y = sign * (0.29 + j * 0.31)
            m.box(-18.99, y, 0.18, 0.056, 0.043, 1.72, IRON)
        for z in (0.34, 1.73):
            m.box(-18.99, sign * 0.84, z, 0.082, 1.66, 0.08, IRON)
        m.tree(-16.59, sign * 9.2, 0, 7.32, "palm")
        m.tree(-7.72, sign * 11.34, 0, 6.51)
        stile(m, -18.04, sign * 3.26, 0.01, 2.77, 0.075)
        for k in range(4 if m.detail else 0):
            m.ellipsoid(
                -14.37 - 1.27 * k, sign * 2.4, 0.44, 0.76, 0.51, 0.55, "5d7747", n=7, rows=4
            )
    for j in range(20):

        def pt(k):
            a = pi * k / 20
            return (x, 2.04 * cos(a), 2.39 + 1.04 * sin(a))

        m.beam(pt(j), pt(j + 1), 0.047, IRON, 5)
    cross(m, x, 0, 3.43, 0.54)


def build(m):
    # A shallow round vault and lower eastern sanctuary.
    m.box(0, 0, -0.48, 24.77, 11.77, 9.49, WALL, top=ROOF)
    m.box(16.49, -0.87, -0.42, 7.94, 7.43, 7.54, WALL, top=ROOF)
    m.box(12.46, -0.88, -0.27, 0.36, 7.38, 7.36, WALL)
    m.box(16.52, -0.87, 7.12, 8.24, 7.79, 0.24, PALE)
    vault(m, -12.05, 12.37, 5.58, 9.01, 1.52)
    for sign in (-1, 1):
        m.box(0, 5.72 * sign, 9.01, 24.78, 0.43, 0.66, WALL)
        m.box(0, 5.72 * sign, 9.67, 24.78, 0.49, 0.14, PALE)
        for j in range(6):
            x = -11.98 + j * 4.75
            m.box(x, 5.9 * sign, -0.28, 0.72, 0.61, 9.86, WALL)
            finial(m, x, 5.88 * sign, 9.81, 0.31)
            if j != 5:
                m.box(x + 2.4, 5.89 * sign, 6.84, 0.84, 0.15, 1.41, PALE)
                m.box(x + 2.4, 6.01 * sign, 6.94, 0.59, 0.1, 1.17, glass("544d43"))
        for x in (-11.91, 11.19):
            m.prism(
                rectangle(x, sign * 6.27, 1.23, 1.06),
                -0.26,
                8.81,
                WALL,
                roof=rectangle(x, sign * 5.99, 0.71, 0.5),
            )
    front = m.wall((-12.385, 5.885), (-12.385, -5.885))
    portal(m, front, 5.885, 0.14, 2.59, 4.26)
    panel(m, front, 5.885, 5.75)
    side = m.wall((-12.38, -5.885), (12.38, -5.885))
    portal(m, side, 12.14, 0.12, 1.92, 3.32)
    if m.detail:
        # Irregular patches in the lime finish and floral stone surround.
        for i in range(11):
            for j in range(9):
                u = 0.71 + i * 1.02 + 0.19 * sin(3 * j + i)
                if abs(u - 5.885) < 2.1:
                    continue
                front.panel(
                    u,
                    j * 0.93 + 0.46 + 0.13 * cos(i + j),
                    0.36 + 0.13 * cos(i * 2 + j),
                    0.19 + 0.09 * sin(i + j),
                    ("a69579", "c7b59c", "bca989")[(i + j) % 3],
                    0.034,
                )
        for sign in (-1, 1):
            for j in range(7):
                for k in range(4 if m.detail else 0):
                    a = pi * k * 0.5
                    front.panel(
                        5.885 + sign * 1.53 + 0.088 * cos(a),
                        0.37 + 0.38 * j + 0.088 * sin(a),
                        0.073,
                        0.073,
                        "947756",
                        0.466,
                    )
    x = -12.09
    m.box(x, 0, 9.01, 0.66, 11.78, 0.77, WALL)
    m.box(x, 0, 9.78, 0.71, 11.83, 0.19, PALE)
    # Two lower bell openings, single upper one, and six curling shoulders.
    for sign in (-1, 1):
        shoulder(m, x, 2.02 * sign, 9.97, sign, 3.58, 2.41, WALL)
        passage(m, x, 1.016 * sign, 9.97, 0.59, 11.34, 0.55, WALL)
        bell(m, x, 1.016 * sign, 10.53, 0.428)
        m.box(x, 1.93 * sign, 9.97, 0.62, 0.66, 2.36, WALL)
        finial(m, x, sign * 4.07, 10.67, 0.31)
        scroll(m, x - 0.36, 4.97 * sign, 10.66, 0.57, sign, PALE)
        scroll(m, x - 0.35, 2.54 * sign, 12.36, 0.44, sign, PALE)
        m.light(x - 0.79, sign * 1.69, 10.47, 3.58, "ffc88c")
    m.box(x, 0, 9.97, 0.65, 0.88, 2.23, WALL)
    m.box(x, 0, 12.16, 0.62, 4.03, 0.43, WALL)
    passage(m, x, 0, 12.59, 0.54, 13.91, 0.59, WALL)
    bell(m, x, 0, 13.16, 0.319)
    for sign in (-1, 1):
        m.box(x, 0.97 * sign, 12.59, 0.63, 0.43, 1.81, WALL)
        shoulder(m, x, 1.18 * sign, 12.59, sign, 0.91, 1.44, WALL)
        scroll(m, x - 0.35, 1.39 * sign, 14.31, 0.31, sign, TRIM)
        finial(m, x, sign * 0.99, 14.4, 0.23)
    m.box(x, 0, 14.71, 0.72, 1.81, 0.14, PALE)
    cross(m, x, 0, 14.85, 1.41)
    garden(m)
