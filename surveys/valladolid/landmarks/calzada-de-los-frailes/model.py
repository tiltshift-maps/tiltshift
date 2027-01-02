"""Calzada de los Frailes. The five surveyed sections join at cross streets."""

from math import atan2, cos, sin, hypot, ceil
from art import metal, pavement, setts, rectangle, warm

PLACE = dict(
    name="Calzada de los Frailes",
    at=[-88.207395190, 20.688000628],
    angle=0,
    group="attraction",
    view=[-5, 5, 3.5, 19.37, 66, -103],
    detail=260,
)
# Local offsets from the corridor anchor. Preserve slight changes in heading.
AXIS = [
    (-261.64, -167.71),
    (-253.59, -165.64),
    (-224.37, -149.08),
    (-145.42, -92.96),
    (-74.31, -47.20),
    (115.50, 76.67),
    (232.83, 151.84),
    (263.62, 171.56),
]
IRON = metal("403b39")


def build(m):
    with m.drape():
        for j, ((x, y), (u, v)) in enumerate(zip(AXIS, AXIS[1:])):
            yaw = atan2(v - y, u - x)
            c, s = cos(yaw), sin(yaw)
            length = hypot(u - x, v - y)
            half = 3.15 if j < 5 else 2.625

            def point(d, t):
                return x + d * c - t * s, y + d * s + t * c

            # Short subdivisions stay close to the local terrain.
            n = ceil(length / 7)
            for i in range(n):
                mid = (i + 0.5) * length / n
                w = length / n
                m.cap(rectangle(*point(mid, 0), w, half * 2, yaw), 0.211, pavement("a58b74"))
                if not m.detail:
                    continue
                for side in (-1, 1):
                    m.cap(
                        rectangle(*point(mid, side * (half + 0.42)), w, 0.88, yaw),
                        0.235,
                        setts("dec8aa"),
                    )
                    m.cap(rectangle(*point(mid, side * (half - 0.14)), w, 0.23, yaw), 0.24, "d7c8aa")
                if i:
                    m.cap(rectangle(*point(i * w, 0), 0.12, half * 2, yaw), 0.222, "887767")
            if not m.detail or length < 45:
                continue
            for i in range(1, ceil(length / 33)):
                d = i * length / ceil(length / 33)
                for side in (-1, 1):
                    a, b = point(d, side * (half + 0.26))
                    m.column(a, b, 0.22, 0.074, 4.65, IRON, 5)
                    m.column(a, b, 0.22, 0.15, 0.45, IRON, 6, upper=0.095)
                    m.column(a, b, 4.72, 0.17, 0.33, warm("ffd195"), 5, upper=0.24)
                    m.column(a, b, 5.05, 0.29, 0.19, IRON, 5, upper=0.05)
                    m.light(a,b,4.75,10.4,"ffd194",True)
                for t in range(9):
                    p, q = point(d, (half + 0.26) * (t - 4) / 4), point(d, (half + 0.26) * (t - 3) / 4)
                    h = 4.32 + 0.37 * ((t - 4) / 4) ** 2
                    if t < 8:
                        m.beam((*p, h), (*q, 4.32 + 0.37 * ((t - 3) / 4) ** 2), 0.021, IRON, 4)
                    if t % 2:
                        m.column(*p, h - 0.105, 0.07, 0.12, warm("ffd184"), 5)
