"""Terminal 2 del Aeropuerto Internacional de Cancún · Benito Juárez, Quintana Roo."""

from math import cos, pi, sin
from art import circle, glass, lit, metal, rectangle, standing_seam, warm

PLACE = dict(
    name="Terminal 2 del Aeropuerto Internacional de Cancún",
    at=[-86.874368353, 21.03985449],
    angle=-33.7,
    group="building",
    view=[-26, -31, 7, 16.43, 50, 24],
    detail=185,
    replace=[
        [0, 25, 310, 63],
        [-28, -55, 193, 37],
        [16, -16, 122, 42],
        [-83, -8, 87, 19],
        [71, -27, 11, 54],
        [-151, 75, 29, 53],
        [116, 87, 54, 56],
        [-164, 25, 37, 53],
        [-166, -25, 24, 74],
        [-167, -103, 98, 98],
        [-123, -6, 62, 17],
    ],
    clear=[
        [0, 25, 310, 63],
        [-28, -55, 193, 37],
        [16, -16, 122, 42],
        [-83, -8, 87, 19],
        [71, -27, 11, 54],
        [-151, 75, 29, 53],
        [116, 87, 54, 56],
        [-164, 25, 37, 53],
        [-166, -25, 24, 74],
        [-167, -103, 98, 98],
        [-123, -6, 62, 17],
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
    # The long main building separates the bus side and the B apron.
    hall(m, -151, 18, 154, 54, 10.44)
    hall(m, -45, -38, 76, 18, 9.08)
    hall(m, 76, 0, 151, 18, 8.13)
    hall(m, -124, -71, 68, -38, 12.85)
    hall(m, -47, -47, 62, 16, 14.53)
    hall(m, -181, 13, -151, 47, 8.74)
    hall(m, -135, -1, -45, 18, 7.64)
    hall(m, -130, -15, -45, -1, 6.87)
    hall(m, 67, -67, 103, -62, 6.91)
    windows(m, (-124, -71), (68, -71), 12.85)
    windows(m, (152, 54), (-150, 54), 10.44, 4.4, 11)
    windows(m, (76, -36), (76, 0), 9.08, 4.1)
    canopy(m, (150, 54), (-138, 54), 7.7)
    for x in (94, 115, 137, -142, -161):
        canopy(m, (x - 4, 61.7 if x > 0 else 47), (x - 4, 113 if x > 0 else 98), 7.38, 4.2)
    for x in (-79, -46, -13, 20, 53):
        # Low boarding porches on the B apron.
        m.box(x, -73.82, 0.28, 10.7, 5.81, 4.11, "ccb597", top="e9ddc3")
        m.light(x, -77.8, 4.31, 9, "ffe0ae", True)
    # Offset octagonal A satellite with a narrow elevated neck.
    cx, cy = -167, -103
    m.box(-131, -61, 3.92, 17, 10, 5.83, "c2b198", top="d5d5ce")
    m.box(-163, 2.84, 3.72, 16, 22.68, 5.63, "c2b198", top="dbdad4")
    m.box(-167, -32, 3.91, 14, 54, 6.36, "bca688", top="d7d6cb")
    for side in (-1, 1):
        m.box(-167 + 7.04 * side, -32, 5.2, 0.18, 52, 3.28, GLASS)
    for y in (-16, -38):
        m.column(-167, y, 0, 1.83, 4.01, "baa37e", 8)
    outer = circle(cx, cy, 48.5, 8, pi / 8)
    m.prism(outer, -0.6, 14.67, LIMESTONE, cap="ebe6d6")
    m.column(cx, cy, 14.67, 44.1, 1.35, SLATE, 8, upper=35, phase=pi / 8)
    m.column(cx, cy, 16.02, 35, 1.8, "cfcabc", 8, upper=7, phase=pi / 8)
    m.column(cx, cy, 17.82, 6.5, 0.71, GLASS, 8, phase=pi / 8)
    for i, w in enumerate(m.walls(outer)):
        w.panel(w.length / 2, 5.7, w.length - 0.57, 6.65, GLASS, 0.14)
        w.box(w.length / 2, 12.63, w.length, 1.53, 0.58, RIB, 0.39)
        if m.detail:
            for j in range(7):
                w.panel(w.length * (j + 0.5) / 7, 5.7, 0.28, 6.65, RIB, 0.2)
        a = (i + 1) * 45
        if a not in (45, 90):
            gate(m, cx + 44.54 * cos(a * pi / 180), cy + 44.54 * sin(a * pi / 180), a)
    plant(m, -33, -34, 14.53, 9)
    plant(m, 82, 36, 10.44, 7)
    for x in range(-132, 80, 21):
        monitor(m, x, 37, 10.44, 4.5, 14)
    for x in range(-35, 59, 16):
        monitor(m, x, -9, 14.53, 4.4, 30)
    # Radial ribs and the lantern ring remain legible from overhead.
    for j in range(8):
        a = (j + 0.5) * pi / 4

        def spoke(rad, h):
            return cx + rad * cos(a), cy + rad * sin(a), h

        m.beam(spoke(6.3, 17.97), spoke(35, 16.19), 0.29, RIB, 4)
        m.beam(spoke(35, 16.19), spoke(44, 14.8), 0.29, RIB, 4)
        m.light(*spoke(49, 11.8), 14, "ffcb8c", True)
    m.column(cx, cy, 18.53, 5.7, 0.34, metal("91a4aa"), 8, phase=pi / 8)
    for w in m.walls(outer):
        w.panel(w.length / 2, 10.97, w.length - 0.7, 0.31, lit("e7c98b"), 0.27)
        if m.detail:
            for j in range(5):
                w.box((j + 0.5) * w.length / 5, 0.08, 0.6, 1, 5.66, LIMESTONE, 0.35)
    for y in range(-54, -8, 7):
        m.box(cx, y, 10.27, 14.7, 0.4, 0.24, RIB, bottom=False)
    for x in (-79, -46, -13, 20, 53):
        m.box(x, -76.76, 0.22, 7.6, 0.12, 3.46, GLASS)
        m.box(x, -77.38, 3.86, 11.27, 2.44, 0.38, RIB)
