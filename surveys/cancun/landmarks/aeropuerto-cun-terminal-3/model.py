"""Terminal 3 del Aeropuerto Internacional de Cancún · Benito Juárez, Quintana Roo."""

from math import cos, pi, sin
from art import circle, glass, lit, metal, rectangle, standing_seam, warm

PLACE = dict(
    name="Terminal 3 del Aeropuerto Internacional de Cancún",
    at=[-86.86888181, 21.037596512],
    angle=-33.7,
    group="building",
    view=[0, 13, 8, 16.34, 49, 32],
    detail=185,
    replace=[
        [-65, -20, 175, 54],
        [-106, 17, 14, 30],
        [-81, 27, 145, 6],
        [-51, 17, 14, 30],
        [-18, 17, 20, 32],
        [7, -53, 43, 25],
        [-68, -166, 6, 14],
        [84, -77, 120, 159],
        [-69, -143, 190, 28],
        [131, 101, 23, 202],
        [68, 17, 34, 34],
        [61, 60, 65, 54],
        [[37, 77], [94, 112], [11, 197], [-48, 159]],
    ],
    clear=[
        [-65, -20, 175, 54],
        [-106, 17, 14, 30],
        [-81, 27, 145, 6],
        [-51, 17, 14, 30],
        [-18, 17, 20, 32],
        [7, -53, 43, 25],
        [-68, -166, 6, 14],
        [84, -77, 120, 159],
        [-69, -143, 190, 28],
        [131, 101, 23, 202],
        [68, 17, 34, 34],
        [61, 60, 65, 54],
        [[37, 77], [94, 112], [11, 197], [-48, 159]],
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
    # T3's apron is an L. The east pier ends much farther north than
    # the inner landside hall. A separate wing runs west from check-in.
    hall(m, -159, -154, 26, -131, 14.9)
    hall(m, 26, -154, 142, -58, 17.62)
    hall(m, 26, -58, 142, 0, 14.59)
    hall(m, 120, 0, 142, 202, 15.7)
    hall(m, -150, -46, 26, 0, 11.92)
    hall(m, -13, -62, 26, -46, 9.23)
    hall(m, 52, 0, 83, 34, 9.55)
    hall(m, 27, 34, 92, 83, 11.86)
    windows(m, (-159, -154), (26, -154), 14.9)
    windows(m, (26, -154), (142, -154), 17.62)
    windows(m, (142, -154), (142, -58), 17.62)
    windows(m, (142, -58), (142, 0), 14.59)
    windows(m, (142, 0), (142, 202), 15.7)
    windows(m, (120, 202), (120, 0), 15.7)
    windows(m, (22, 0), (-148, 0), 11.92, 4.3)
    windows(m, (92, 83), (27, 83), 11.86, 4.1)
    canopy(m, (23, 0), (-150, 0), 8.67)
    for x in (-104, -51, -14):
        canopy(m, (x - 4, 8.61), (x - 4, 24.48), 7.72, 4.3)
    canopy(m, (-9, 24.45), (-153, 24.45), 5.58, 4.3)
    for j in range(8):
        gate(m, -142.7 + j * 35.9, -153.9, -90, 19 + 3 * (j % 2))
    for j in range(9):
        gate(m, 141.7, -125 + j * 38, 0, 18 + 2 * (j % 3))
    # Square recessed roof court inside the mechanical perimeter.
    m.box(81, -104, 17.62, 80, 56, 0.58, SLATE, bottom=False)
    m.box(81, -104, 18.2, 73, 50, 1.01, "e1d8c4", bottom=False)
    plant(m, 34, -145, 17.62, 12)
    plant(m, 133, -141, 17.62, 9, True)
    plant(m, 130, 16, 15.7, 19, True)
    plant(m, -142, -34, 11.92, 13)
    for j in range(6):
        monitor(m, 50 + j * 12.2, -103, 19.21, 3.17, 42)
    for j in range(14):
        monitor(m, -150 + j * 12, -141, 14.9, 4, 11)
    for j in range(9):
        monitor(m, -135 + j * 17, -15, 11.92, 4.1, 19)
    for j in range(5):
        monitor(m, 35 + j * 12, 59, 11.86, 3.6, 33)
    # Low belt of windows under the deep stone apron fascia.
    for a, b in (((-159, -154), (142, -154)), ((142, -154), (142, 202))):
        w = m.wall(a, b)
        w.box(w.length / 2, 4.14, w.length, 1.16, 0.49, "c9ad7c", 0.51)
        for j in range(4, int(w.length) - 3, 9):
            w.panel(j, 1.79, 7.65, 1.87, GLASS, 0.17)
            if m.detail:
                for k in (-2.4, 0, 2.4):
                    w.panel(j + k, 1.79, 0.18, 1.87, RIB, 0.22)
    for x, y in ((40, 83), (66, 98), (87, 117)):
        canopy(m, (x - 6, y - 3), (x - 83, y + 74), 8.9, 4.67)
    canopy(m, (85, 82), (85, 122), 6, 4.67)
    canopy(m, (61, 82), (61, 102), 6, 4.67)
