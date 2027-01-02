"""Iglesia de la Candelaria · Valladolid, Yucatán."""

from math import pi, sin, cos
from art import ashlar, metal, rectangle

PLACE = dict(
    name="Iglesia de la Candelaria",
    at=[-88.204196999, 20.693361335],
    angle=2.4,
    group="building",
    view=[1, 1, 5.4, 18.97, 57, -62],
    detail=121,
    replace=[
        [
            [-4.43, -9.25],
            [-4.44, -14.02],
            [17.8, -14.01],
            [17.79, -5.88],
            [22.15, -5.89],
            [22.15, 6.02],
            [17.79, 6.01],
            [17.79, 21.56],
            [-9.8, 21.55],
            [-9.79, 13.88],
            [-15.17, 13.88],
            [-15.17, 12.5],
            [-21.4, 12.49],
            [-21.39, -9.26],
        ]
    ],
    clear=[
        [
            [-4.43, -9.25],
            [-4.44, -14.02],
            [17.8, -14.01],
            [17.79, -5.88],
            [22.15, -5.89],
            [22.15, 6.02],
            [17.79, 6.01],
            [17.79, 21.56],
            [-9.8, 21.55],
            [-9.79, 13.88],
            [-15.17, 13.88],
            [-15.17, 12.5],
            [-21.4, 12.49],
            [-21.39, -9.26],
        ]
    ],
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


RED = "ba5141"
PALE = "d5795d"


def opening(m, w, s, z, r, spring, top, pointed=False):
    # Open stucco spandrel. Shape both reveals to the same profile.
    if pointed:
        profile = [
            (-1, 0),
            (-0.91, 0.08),
            (-0.91, 0.23),
            (-0.76, 0.26),
            (-0.69, 0.48),
            (-0.5, 0.55),
            (-0.29, 0.64),
            (0, 0.94),
        ]
        profile += [(-u, v) for u, v in profile[-2::-1]]
        if not m.detail:
            profile = [profile[i] for i in (0, 3, 5, 7, 9, 11, 14)]
    else:
        n = 12 if m.detail else 6
        profile = [(-cos(i * pi / n), sin(i * pi / n)) for i in range(n + 1)]
    for (u, h), (v, k) in zip(profile, profile[1:]):
        a, b = s + r * u, s + r * v
        p, q = spring + r * h, spring + r * k
        for offset in (0, -0.43):
            face = [
                w.pt(a, p, offset),
                w.pt(b, q, offset),
                w.pt(b, top, offset),
                w.pt(a, top, offset),
            ]
            m.quad(*(face if offset == 0 else face[::-1]), RED)
        m.quad(w.pt(a, p, 0), w.pt(a, p, -0.43), w.pt(b, q, -0.43), w.pt(b, q, 0), TRIM)
        m.quad(
            w.pt(a, p, 0.024),
            w.pt(b, q, 0.024),
            w.pt(b, q + 0.13, 0.024),
            w.pt(a, p + 0.13, 0.024),
            TRIM,
        )
    for side in (-1, 1):
        w.box(s + side * (r + 0.14), z, 0.28, 0.43, top - z, RED, -0.215)
        w.box(s + side * (r + 0.05), z, 0.12, 0.49, spring - z, TRIM, -0.21)
        w.box(s + side * (r + 0.1), spring - 0.12, 0.34, 0.62, 0.17, TRIM, -0.19)


def build(m):
    # The block opening onto Calle 44 combines the chapel and a lower wing.
    m.box(-1.9, 0, -0.4, 38.8, 11.82, 9.63, RED, top=ROOF)
    vault(m, -21.29, 17.39, 5.48, 9.23, 1.09)
    m.box(-14.8, 9.18, -0.3, 12.98, 6.5, 5.99, PALE, top=ROOF)
    m.box(-0.96, 9.69, -0.3, 14.72, 7.56, 4.87, RED, top=ROOF)
    m.box(11.96, 13.56, -0.4, 11.12, 15.27, 6.32, RED, top=ROOF)
    m.box(-1.11, 17.45, -0.3, 14.98, 7.94, 4.71, PALE, top=ROOF)
    m.box(12.4, 13.48, 5.92, 9.7, 14.68, 0.15, TRIM)
    w = m.wall((17.52, 5.9), (17.52, 21.17))
    portal(m, w, 2.2, 0.11, 1.88, 3.24)
    for i in range(3):
        s = 6 + i * 3.6
        w.panel(s, 1.16, 1.7, 2.21, TRIM)
        w.panel(s, 1.29, 1.39, 1.94, SHADOW, 0.092)
        for j in range(5):
            w.panel(s - 0.55 + j * 0.275, 1.3, 0.037, 1.92, IRON, 0.135)
    for k in (-1, 1):
        m.box(-1.95, k * 5.72, 9.23, 38.81, 0.43, 0.62, RED)
        m.box(-1.95, k * 5.72, 9.85, 38.81, 0.49, 0.14, TRIM)
        for j in range(8):
            finial(m, -21.08 + j * 5.47, k * 5.72, 9.99, 0.271)
    # Three circular lights and a serrated frame under the bell gable.
    w = m.wall((17.5, -5.91), (17.5, 5.91))
    portal(m, w, 5.91, 0.13, 2.91, 4.42)
    w.panel(5.91, 5.57, 2.61, 2.11, TRIM, 0.102)
    w.panel(5.91, 5.78, 2.11, 1.68, SHADOW, 0.16)
    for j in range(7):
        w.panel(4.92 + j * 0.33, 5.79, 0.048, 1.66, IRON, 0.22)
        w.panel(4.69 + j * 0.406, 7.65, 0.23, 0.25, TRIM, 0.15)
    for k in (-1, 1):
        eye(m, w, 5.91 + 2.19 * k, 7.44, 0.61)
        for j in range(5):
            w.panel(5.91 + 1.36 * k, 5.68 + j * 0.42, 0.22, 0.22, TRIM, 0.14)
        w.box(5.91 + 5.73 * k, 0, 0.34, 0.22, 9.99, STONE, 0.049)
    eye(m, w, 5.91, 8.54, 0.59)
    w.box(5.91, 9.23, 11.82, 0.49, 0.81, RED, -0.23)
    w.box(5.91, 9.23, 11.82, 0.57, 0.095, TRIM, -0.23)
    for sign in (-1, 1):
        s = 5.91 + sign * 1.04
        opening(m, w, s, 10.04, 0.76, 11.34, 12.46)
        bell(m, 17.26, sign * 1.04, 10.51, 0.408)
        m.light(17.98, sign * 1.04, 11.34, 2.85, "ffd18a")
        for j in range(10):
            u = (j + 0.5) / 10
            h = 2.47 * (1 - u) ** 1.25 + 0.29 * sin(3 * pi * u) ** 2
            w.box(5.91 + sign * (2.08 + 3.83 * u), 10.04, 0.384, 0.43, h, RED, -0.215)
        finial(m, 17.28, sign * 3.64, 11.42, 0.23)
        finial(m, 17.28, sign * 1.48, 12.46, 0.24)
    w.box(5.91, 12.46, 2.72, 0.43, 0.22, RED, -0.215)
    w.box(5.91, 12.68, 1.39, 0.43, 0.78, RED, -0.215)
    w.arch(5.91, 12.52, 0.84, 0.91, TRIM, 0.043)
    cross(m, 17.25, 0, 13.46, 1.1)
    # The arcade is hollow. Its lobed openings face the plaza and the side court.
    m.box(19.86, 0, 0.01, 5, 11.87, 0.14, STONE)
    m.box(19.87, 0, 4.84, 4.92, 11.86, 0.48, RED, top=ROOF)
    front = m.wall((22.32, -5.92), (22.32, 5.92))
    for i in range(3):
        opening(m, front, 1.975 + i * 3.94, 0.14, 1.69, 2.78, 4.84, True)
        m.light(21.02, -3.94 + i * 3.94, 3.82, 5.31, "ffcc82", True)
    for side in (-1, 1):
        a, b = (17.5, 5.92 * side), (22.32, 5.92 * side)
        opening(
            m, m.wall(a, b) if side == -1 else m.wall(b, a), 2.41, 0.14, 2.13, 2.65, 4.84, True
        )
        finial(m, 22.05, side * 5.67, 5.59, 0.29)
    front.box(5.92, 5.32, 11.89, 0.58, 0.28, TRIM, -0.21)
    for i in range(38 if m.detail else 0):
        front.panel(0.17 + i * 0.31, 5.36, 0.136, 0.12, PALE, 0.119)
    # Setback side path and a short exterior stair by the western return.
    fence(m, (-18.3, -10.76), (17.82, -10.76), 10, RED)
    fence(m, (17.82, -10.76), (17.82, -6.12), 2, RED)
    for j in range(14 if m.detail else 0):
        m.box(-17 + j * 0.39, -7.11, -0.1, 0.39, 2.2, 0.29 + j * 0.19, TRIM)
    m.light(17.94, -5.29, 2.21, 5.27, "ffce97")
