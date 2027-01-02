"""Francisco Cantón Rosado · ochre walks, eight beds and a fountain court."""

from math import cos, sin, pi, tau
from art import lit, metal, pavers, turf, water

SITE = [(-51, -38), (-41, -53), (42, -53), (53, -43), (53, 42), (42, 52), (-51, 52)]
PLACE = dict(
    name="Parque Francisco Cantón Rosado",
    at=[-88.20171293, 20.690204524],
    angle=1.8,
    group="attraction",
    view=[0, 0, 2.5, 18.23, 47, 165],
    detail=150,
    clear=[SITE],
    cut=[SITE],
)
STONE = "e3cdb0"
WHITE = "fff8e5"
IRON = metal("344740")


def build(m):
    m.prism(SITE, -0.18, 0.12, STONE, cap=pavers("c48d72"))
    n = 32 if m.detail else 16
    m.column(0, 0, 0.12, 14, 0.15, STONE, n, cap=turf("739558"))
    m.column(0, 0, 0.27, 6.7, 0.24, "c8b28a", n, upper=6.42)
    m.column(0, 0, 0.51, 6.46, 0.44, STONE, n, cap=water("42afac"))
    m.column(0, 0, 0.95, 1.65, 0.33, "ceb692", n, upper=1.18)
    m.column(0, 0, 1.28, 0.86, 0.9, STONE, 12, upper=0.59)
    m.column(0, 0, 2.18, 0.6, 0.34, "d6bea2", n, upper=2.1, cap=water("6cbfb6"))
    # A plain finial leaves out the figurative sculpture.
    m.column(0, 0, 2.52, 0.36, 0.65, STONE, 8, upper=0.2)
    for k in range(8):
        a = k * pi / 4
        c, s = cos(a), sin(a)

        def polar(r, b=0):
            return (r * cos(a + b), r * sin(a + b))

        # Wedge boundaries terminate at the square perimeter walk.
        pts = [(21, 3), (40, 3), (40, 35), (17.1, 12.1), (19.8, 8.2)]
        if k % 2:
            pts = [(y, x) for x, y in reversed(pts)]
        arm = (k // 2) * pi / 2
        bed = [(x * cos(arm) - y * sin(arm), x * sin(arm) + y * cos(arm)) for x, y in pts]
        m.prism(bed, 0.12, 0.37, STONE, cap=turf("739e57" if k % 2 else "668f50"))
        for i, (x, y) in enumerate([(25, 7), (34, 8), (25, 13), (36, 18), (32, 23), (36, 28)]):
            if k % 2:
                x, y = y, x
            m.tree(
                x * cos(arm) - y * sin(arm),
                x * sin(arm) + y * cos(arm),
                0.4,
                7.6 + (k * 5 + i * 3) % 7,
                "palm" if i == 2 else "oak",
            )
        for i in (-29, -14, 0, 14, 29):
            if not k % 2:
                m.tree(47 * c - i * s, 47 * s + i * c, 0.13, 8 + (k + i) % 4, "oak")
        x, y = polar(19.6, pi / 8)
        m.column(x, y, 0.12, 0.13, 3.65, IRON, 6)
        m.column(x, y, 3.77, 0.28, 0.45, lit("ffe8b8"), 6, upper=0.36)
        m.light(x, y, 4, 10.5, "ffca86", True)
        if not m.detail:
            continue
        m.column(x, y, 4.22, 0.43, 0.26, IRON, 6, upper=0.08)
        for rad, offset in [(15.5, 0), (43.4, -0.24), (43.4, 0.24)]:
            if rad > 40 and k % 2:
                continue
            bx, by = polar(rad, offset)
            m.box(bx, by, 0.55, 0.65, 3.7, 0.2, WHITE, a)
            m.box(bx + 0.28 * c, by + 0.28 * s, 0.7, 0.14, 3.7, 0.6, WHITE, a)
            for side in [-1, 1]:
                m.box(bx - side * s * 1.45, by + side * c * 1.45, 0.12, 0.55, 0.23, 0.47, WHITE, a)
        for step in range(4):
            angle = a + tau * step / 32
            m.box(14 * cos(angle), 14 * sin(angle), 0.27, 0.16, 2.45, 0.41, WHITE, angle)
        m.column(13.97 * c, 13.97 * s, 0.27, 0.22, 0.77, WHITE, 8)
        if k % 2 == 0:
            m.light(5 * c, 5 * s, 1.15, 6.8, "73e3f7")
