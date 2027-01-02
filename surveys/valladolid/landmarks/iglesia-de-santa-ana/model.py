"""Iglesia de Santa Ana · Valladolid, Yucatán."""

from math import pi, sin, cos
from art import ashlar, glass, lit, metal, rectangle

PLACE = dict(
    name="Iglesia de Santa Ana",
    at=[-88.196641129, 20.689892908],
    angle=-1.8,
    group="building",
    detail=132,
    view=[-2.9, 0, 5.7, 18.94, 61, 59],
    replace=[[0, 0, 27.88, 14.68], [19.42, 3.45, 10.99, 16.27]],
    clear=[[-4.6, -2.85, 39, 30.4], [19.42, 3.45, 10.99, 16.27]],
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


GOLD = "da9f40"
OCHRE = "cc8934"
CAP = "f1dfba"


def gateway(m):
    # Three contiguous freestanding arches and lateral wrought iron gates.
    x = -21.93
    for j in (-1, 0, 1):
        y = 4.32 * j
        spring = 3.33 if j == 0 else 2.92
        passage(m, x, y, 0.03, 1.83, spring, 0.8, GOLD)
        m.box(x, y, spring + 1.97, 0.82, 0.47, 0.32, CAP)
        finial(m, x, y, spring + 2.26, 0.28)
        cross(m, x, y, spring + 2.97, 0.58)
        if j:
            for z in (0.34, 1.85, 2.7):
                m.box(x, y, z, 0.07, 3.67, 0.082, IRON)
            for k in range(19 if m.detail else 9):
                a = k / (18 if m.detail else 8)
                yy = y + (a - 0.5) * 3.55
                m.wire((x, yy, 0.13), (x, yy, 2.81 + 0.27 * sin(a * pi)), 0.023, IRON)
        m.light(x - 0.52, y, spring + 0.49, 5.8, "ffcb87")
    for j in (-1.5, -0.5, 0.5, 1.5):
        y = j * 4.32
        m.box(x, y, -0.24, 0.91, 0.66, 3.42, GOLD)
        m.box(x, y, 3.18, 0.98, 0.78, 0.17, CAP)
        finial(m, x, y, 3.35, 0.22)


def build(m):
    m.box(0, 0, -0.48, 27.8, 14.56, 9.55, GOLD, top=ROOF)
    vault(m, -13.58, 13.88, 6.71, 9.07, 1.74)
    # Low east range, aligned to the separate roof beyond the nave.
    m.box(19.42, 3.46, -0.42, 11.04, 16.2, 5.39, OCHRE, top=ROOF)
    m.box(19.42, 3.46, 4.97, 11.27, 16.45, 0.25, CAP)
    m.box(19.42, 3.46, 5.22, 10.72, 15.91, 0.08, ROOF)
    east = m.wall((24.94, -4.64), (24.94, 11.56))
    for i in range(4):
        east.panel(2 + i * 4, 1.68, 1.24, 1.95, TRIM)
        east.panel(2 + i * 4, 1.83, 0.96, 1.66, SHADOW, 0.096)
    for k in (-1, 1):
        m.box(0, k * 7.01, 9.07, 27.8, 0.54, 0.42, OCHRE)
        m.box(0, k * 7.01, 9.49, 27.81, 0.55, 0.11, CAP)
        for j in range(7):
            finial(m, -13.54 + j * 4.47, k * 7.01, 9.6, 0.234)
        for j in (-9.55, 8.77):
            m.box(j, k * 7.27, 6.28, 0.84, 0.14, 1.41, STONE)
            m.box(j, k * 7.37, 6.39, 0.58, 0.07, 1.15, SHADOW)
    front = m.wall((-13.9, 7.28), (-13.9, -7.28))
    front.panel(7.28, 0.1, 3.82, 4.73, TRIM)
    portal(m, front, 7.28, 0.13, 2.41, 3.94)
    panel(m, front, 7.28, 6.06)
    south = m.wall((-13.9, -7.28), (13.9, -7.28))
    south.panel(14.27, 0.1, 3.69, 4.31, TRIM)
    portal(m, south, 14.27, 0.13, 2.18, 3.69)
    for w, s, h in ((front, 7.28, 4.83), (south, 14.27, 4.41)):
        m.tri(w.pt(s - 0.72, h, 0.102), w.pt(s + 0.72, h, 0.102), w.pt(s, h + 0.96, 0.102), TRIM)
        m.tri(
            w.pt(s - 0.19, h + 0.72, 0.129),
            w.pt(s + 0.19, h + 0.72, 0.129),
            w.pt(s, h + 1.16, 0.129),
            "ae4934",
        )
    # Lower triple row, taller central bay, two suspended bronze bells.
    x = -13.58
    m.box(x, 0, 9.07, 0.66, 5.18, 2.07, GOLD)
    for sign in (-1, 1):
        shoulder(m, x, sign * 2.59, 9.07, sign, 4.42, 1.84, GOLD)
        scroll(m, x - 0.37, sign * 2.91, 10.79, 0.48, sign, TRIM)
        m.prism(
            rectangle(x, sign * 6.96, 0.61, 0.62),
            9.56,
            11.26,
            GOLD,
            roof=rectangle(x, sign * 6.96, 0.22, 0.19),
        )
    for j in (-1, 0, 1):
        y = j * 1.61
        passage(m, x, y, 11.14, 0.556, 12.39, 0.6, GOLD)
        if j:
            bell(m, x, y, 11.54, 0.346)
        else:
            m.light(x - 0.63, 0, 12.08, 4.8, "ffce88")
    for sign in (-1, 1):
        for pos in (0.81, 2.41):
            m.box(x, pos * sign, 11.14, 0.65, 0.37, 2.12, GOLD)
            if pos > 2:
                finial(m, x, pos * sign, 13.26, 0.22)
    m.box(x, 0, 13.19, 0.68, 4.83, 0.24, GOLD)
    passage(m, x, 0, 13.43, 0.77, 14.26, 0.61, GOLD)
    for sign in (-1, 1):
        m.box(x, sign * 1.09, 13.43, 0.66, 0.48, 1.53, GOLD)
        finial(m, x, sign * 1.09, 14.96, 0.21)
    cross(m, x, 0, 15.22, 0.91)
    gateway(m)
    # West atrium and the south path have separate entrances.
    m.box(-18.36, 0, -0.21, 8.86, 14.33, 0.32, "d9c8ae")
    m.box(0.36, -12.63, -0.18, 2.55, 10.77, 0.29, "d8cbb9")
    for sign in (-1, 1):
        m.box(-21.92, sign * 12.12, -0.16, 0.44, 10.81, 1.31, GOLD)
        m.box(-21.92, sign * 12.12, 1.15, 0.52, 10.81, 0.115, CAP)
        m.tree(-18.42, sign * 11.56, 0, 6.83, "palm" if sign == 1 else "")
        m.tree(-9.27, sign * 13.53, 0, 5.57)
        stile(m, -16.37, sign * 5.81, 0.1, 2.36, 0.092)
    fence(m, (-21.89, -17.5), (-1.18, -17.5), 5, OCHRE)
    fence(m, (1.94, -17.5), (13.67, -17.5), 3, OCHRE)
    passage(m, 0.38, -17.51, 0.08, 1.31, 2.19, 0.56, STONE, True)
    # Small tiered basin in the fenced side garden.
    x, y = -14.27, -13.67
    m.column(x, y, 0, 1.56, 0.39, "ad5842", 16)
    m.column(x, y, 0.39, 1.4, 0.055, glass("739aa3"), 16)
    m.lathe(
        x,
        y,
        [
            (0.51, 0.44),
            (0.18, 0.79),
            (0.17, 1.11),
            (0.83, 1.26),
            (0.83, 1.4),
            (0.18, 1.44),
            (0.13, 1.81),
            (0.47, 1.97),
            (0.44, 2.05),
            (0.11, 2.1),
        ],
        TRIM,
        12,
    )
    if m.detail:
        for j in range(12):
            m.box(-22.47 + j * 0.78, 0, 0.11, 0.04, 14.28, 0.026, "b9a88e", bottom=False)
        for k in (-1, 1):
            for j in range(7):
                m.ellipsoid(
                    0.34 + k * 1.77,
                    -8.36 - j * 1.28,
                    0.48,
                    0.56,
                    0.74,
                    0.57,
                    "648448",
                    n=7,
                    rows=4,
                )
