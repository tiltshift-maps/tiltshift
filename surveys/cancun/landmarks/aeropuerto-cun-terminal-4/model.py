"""Terminal 4 del Aeropuerto Internacional de Cancún · Benito Juárez, Quintana Roo."""

from math import cos, pi, sin
from art import circle, glass, lit, metal, rectangle, standing_seam, warm

PLACE = dict(
    name="Terminal 4 del Aeropuerto Internacional de Cancún",
    at=[-86.881587488, 21.047260658],
    angle=-33.7,
    group="building",
    view=[40, -8, 8, 16.29, 51, -32],
    detail=185,
    replace=[
        [-97, -21, 27, 282],
        [-85, -176, 53, 96],
        [-49, 141, 124, 68],
        [-2, -59, 174, 55],
        [-30, 16, 35, 101],
        [61, 5, 46, 68],
        [48, 74, 21, 85],
        [92, 71, 23, 76],
        [105, -78, 41, 14],
        [84, -29, 7, 88],
        [104, 26, 42, 21],
        [156, -41, 75, 158],
        [195, -16, 11, 176],
        [231, 1, 14, 135],
    ],
    clear=[
        [-97, -21, 27, 282],
        [-85, -176, 53, 96],
        [-49, 141, 124, 68],
        [-2, -59, 174, 55],
        [-30, 16, 35, 101],
        [61, 5, 46, 68],
        [48, 74, 21, 85],
        [92, 71, 23, 76],
        [105, -78, 41, 14],
        [84, -29, 7, 88],
        [104, 26, 42, 21],
        [156, -41, 75, 158],
        [195, -16, 11, 176],
        [231, 1, 14, 135],
    ],
)


LIMESTONE = "d3b892"
GLASS = glass("386271")
RIB = metal("e6e1d8")
CAP = standing_seam("d3d0c6")
SLATE = "8a9393"


def hall(m, x0, y0, x1, y1, h, tint=LIMESTONE):
    outline = rectangle((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)
    m.prism(outline, -0.8, h, tint, cap=CAP)
    for w in m.walls(outline):
        w.panel(w.length / 2, h - 1.04, w.length, 0.72, RIB, 0.075)


def windows(m, a, b, h, base=5.2, pitch=9):
    w = m.wall(a, b)
    count = max(1, round(w.length / pitch))
    width = w.length / count
    if not m.detail:
        w.panel(w.length / 2, base, w.length, h - base - 1.7, GLASS, 0.13)
        for j in range(2, count, 6):
            w.panel(width * (j + 0.5), base + 0.41, width * 0.74, 1.32, warm("95a69e"), 0.2)
        return
    for j in range(count):
        s = width * (j + 0.5)
        color = warm("9ba9a1") if j % 7 == 2 or j % 11 == 4 else GLASS
        w.panel(s, base, width - 0.49, h - base - 1.7, color, 0.13)
        if m.detail:
            w.box(s - width / 2 + 0.12, 0.08, 0.75, 0.83, h - 0.24, LIMESTONE, 0.29)
            for k in (-0.25, 0, 0.25):
                w.panel(s + k * width, base, 0.115, h - base - 1.7, RIB, 0.18)
            w.panel(s, base + 1.45, width - 0.58, 0.13, RIB, 0.2)
    w.box(w.length / 2, base - 0.53, w.length, 0.93, 0.43, "eee6d1", 0.43)


def plant(m, x, y, h, n, vertical=False):
    if not m.detail:
        # Keep the broad rhythm of the service banks in the map view.
        for j in range(0, n, 3):
            a, b = (x, y + j * 8) if vertical else (x + j * 8, y)
            m.box(a, b, h, 5, 5, 1.52, SLATE, top="abb3b5", bottom=False)
        return
    for j in range(n):
        a, b = (x, y + j * 8) if vertical else (x + j * 8, y)
        m.box(a, b, h, 5, 4, 1.45, "9c9f9b", top="b5b9b0", bottom=False)
        if m.detail:
            for s in (-1.23, 1.23):
                m.column(a + s, b, h + 1.45, 0.92, 0.24, "666f71", 8)


def gate(m, x, y, angle, length=19):
    # Articulated passenger bridge, a turning cab, and the apron wheel bogie.
    a = angle * pi / 180

    def pt(u, v=0):
        return x + u * cos(a) - v * sin(a), y + u * sin(a) + v * cos(a)

    # Fixed vestibule and an apron guide stripe ending at the cab.
    m.box(*pt(1.9), 4.34, 4.9, 4.86, 4.84, "cec7b6", a, top="edece2")
    m.light(*pt(3.2, -2.7), 7.58, 12, "ffce89", True)
    if m.detail:
        m.column(*pt(3), 0.04, 0.59, 4.37, SLATE, 6)
        m.box(*pt(length * 0.52), 4.53, 1.1, 3.57, 3.56, RIB, a)
        m.box(*pt(length + 8), 0.24, 11, 0.21, 0.07, "e5b551", a, bottom=False)
        m.box(*pt(length + 3), 0.25, 0.21, 3.42, 0.07, "e5b551", a, bottom=False)
    m.box(*pt(length / 2), 4.74, length, 3.18, 3.12, "d9d6cb", a, top="f3efe5")
    m.column(*pt(length), 4.38, 2.19, 3.83, "b9c2c1", 8)
    m.column(*pt(length - 2), 0, 0.54, 4.87, SLATE, 6)
    if m.detail:
        m.box(*pt(length + 1.91), 4.68, 1.54, 3.47, 3.19, "424645", a)
        m.box(*pt(length - 2), 0.53, 2.51, 3.97, 0.65, "636970", a)
        for s in (-1, 1):
            m.box(*pt(length * 0.5, s * 1.61), 5.81, length - 0.3, 0.11, 1, GLASS, a)
            m.box(*pt(length - 2, s * 1.72), 0.05, 1.38, 0.54, 1.01, "343a3f", a)
        m.light(*pt(length - 4, 2.4), 6, 7, "ffcb96", True)


def canopy(m, a, b, depth, z=5.15):
    w = m.wall(a, b)
    # Covered walk. Only the attached frontage has glass entry doors.
    attached = z > 5.11
    w.box(w.length / 2, z, w.length, depth, 0.63, RIB, depth * 0.5)
    w.box(
        w.length / 2, z + 0.63, w.length - 0.5, depth * 0.23, 0.17, glass("729399"), depth * 0.47
    )
    w.box(w.length / 2, z - 0.14, w.length, 0.23, 0.19, lit("ebc58e"), depth - 0.2)
    if attached:
        w.box(w.length / 2, 0.09, w.length, depth + 0.85, 0.14, "bcbaa9", depth * 0.5)
        for j in range(0, round(w.length) - 8, 18):
            m.light(*w.xy(j + 5, depth * 0.82), z - 0.48, 10, "ffd694", True)
    n = max(2, round(w.length / 13))
    if not m.detail:
        n = 2
    for j in range(n):
        s = w.length * (j + 0.5) / n
        m.column(*w.xy(s, depth * 0.67), 0, 0.36, z, "c4baad", 6)
        if m.detail:
            w.box(s, z - 0.42, 0.31, depth, 0.48, SLATE, depth * 0.5)
            if attached:
                w.panel(s, 0.22, 5.4, 3.72, GLASS, 0.24)
                w.panel(s, 3.65, 5.4, 0.24, lit("ffe3a5"), 0.32)
                w.box(s, 0.22, 0.18, 0.24, 3.48, RIB, 0.34)
            for sign in (-1, 1):
                m.beam(
                    w.pt(s, z - 1.53, depth * 0.67),
                    w.pt(s, z - 0.27, depth * (0.67 + 0.28 * sign)),
                    0.15,
                    RIB,
                    4,
                )
            m.light(*w.xy(s, depth * 0.48), z - 0.52, 7, "ffdbac", True)


def monitor(m, x, y, z, w, d):
    # Raised daylight slot over a recessed steel curb.
    m.box(x, y, z, w + 0.74, d + 0.68, 0.48, SLATE, bottom=False)
    m.box(x, y, z + 0.48, w, d, 0.31, glass("6c939f"), bottom=False)
    if m.detail:
        for j in range(1, max(2, round(d / 4))):
            m.box(
                x,
                y + d * (j / max(2, round(d / 4)) - 0.5),
                z + 0.79,
                w + 0.22,
                0.16,
                0.16,
                RIB,
                bottom=False,
            )


def build(m):
    # Departure face to the east, aircraft pier to the west.
    hall(m, 123, -113, 181, 34, 15.97, "cfcbc1")
    hall(m, 41, -83, 84, 34, 18.16, "beb6a3")
    hall(m, 84, -82, 123, -73, 12.31)
    hall(m, 84, 16, 123, 34, 12.23)
    hall(m, -86, -85, 41, -33, 19.12)
    hall(m, -45, -33, -15, 65, 11.49)
    hall(m, 41, 34, 52, 112, 10.44)
    hall(m, 84, 34, 99, 104, 10.18)
    windows(m, (181, -113), (181, 34), 15.97, 5.1, 10)
    windows(m, (-86, -85), (41, -85), 19.12, 7.1, 11)
    windows(m, (41, -33), (-15, -33), 19.12, 7.1)
    windows(m, (-45, 65), (-45, -33), 11.49, 4.8)
    canopy(m, (181, -110), (181, 32), 13, 6.41)
    canopy(m, (193, -100), (193, 70), 6, 5.1)
    canopy(m, (199, 6), (227, 6), 7, 5.1)
    canopy(m, (227, -63), (227, 66), 9, 5.1)
    # Bent lower end, straight pier and quarter-circle sweep at the head.
    hall(m, -108, -152, -86, 115, 18.28, "c6bda8")
    tail = [
        (-90, -218),
        (-72, -218),
        (-60, -194),
        (-79, -163),
        (-86, -132),
        (-108, -152),
        (-108, -181),
    ]
    m.prism(tail, -0.6, 20.01, "d2cab0", cap=CAP)
    windows(m, (-108, 115), (-108, -152), 18.28, 6.6, 10)
    windows(m, (-86, -33), (-86, 115), 18.28, 6.6)
    n = 14 if m.detail else 8
    arc = [
        (-48 + 60 * cos(pi - i * pi * 0.925 / n), 115 + 60 * sin(pi - i * pi * 0.925 / n))
        for i in range(n + 1)
    ]
    head = [(-108, 115), (-38, 115), arc[-1], *arc[-2:0:-1]]
    m.prism(head, -0.3, 18.55, "d4c3aa", cap="e9e5d9")
    m.column(-48, 143, 18.55, 25, 0.55, "b7c6c6", 20, upper=21)
    for w in m.walls(head):
        if w.length < 38:
            w.panel(w.length / 2, 6.6, w.length - 0.37, 9.44, GLASS, 0.1)
    for j in range(7):
        gate(m, -107.8, -140 + j * 40, 180, 20 + j % 2 * 3)
    for a in (165, 132, 98, 62, 25):
        gate(m, -48 + 59 * cos(a * pi / 180), 115 + 59 * sin(a * pi / 180), a, 22)
    gate(m, -93, -204, 211, 18)
    gate(m, -106, -179, 201, 21)
    # Daylight slots and rooftop ventilation banks.
    plant(m, -101, -136, 18.28, 29, True)
    plant(m, -70, -74, 19.12, 11)
    plant(m, 134, -105, 15.97, 15, True)
    # Repeated shallow folds over the broad departure hall.
    for j in range(6):
        x = 141 + j * 6.3
        monitor(m, x, -39, 15.97, 2.28, 127)
    for j in range(8):
        x = -84 + j * 15.3
        for side in (-1, 1):
            u = x + 7.65
            e = u + side * 7.65
            a, b = sorted(((u, 21.05), (e, 19.17)))
            m.quad(
                (a[0], -69, a[1]),
                (b[0], -69, b[1]),
                (b[0], -34, b[1]),
                (a[0], -34, a[1]),
                CAP if side == 1 else "b7c1bf",
            )
        for y in (-69, -34):
            face = [(x, y, 19.12), (x + 15.3, y, 19.12), (x + 7.65, y, 21.05)]
            m.tri(*(face if y == -69 else face[::-1]), GLASS)
        m.box(x + 7.65, -51.5, 20.89, 1.6, 35.2, 0.27, glass("78a2b2"), bottom=False)
    for y in range(-135, 105, 19):
        monitor(m, -92, y, 18.28, 4.1, 12)
    for j in range(5):
        monitor(m, 48 + j * 7, -24, 18.16, 3.3, 89)
    for i, w in enumerate(m.walls(head)):
        if w.length < 38:
            w.box(w.length / 2, 16.3, w.length, 1.49, 0.53, RIB, 0.46)
            w.panel(w.length / 2, 11.4, w.length - 0.32, 0.29, lit("eac78d"), 0.19)
            if m.detail:
                for j in range(3):
                    w.box((j + 0.5) * w.length / 3, 6.59, 0.28, 0.44, 9.65, RIB, 0.32)
    for w in m.walls(tail):
        w.panel(w.length / 2, 6.62, w.length - 0.75, 9.73, GLASS, 0.22)
        w.box(w.length / 2, 16.74, w.length, 1.24, 0.44, RIB, 0.42)
    m.column(-48, 143, 19.1, 18, 0.67, glass("668799"), 20, upper=16)
