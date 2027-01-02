"""Waverly Place, looking in from the west. Positive y runs into the lot."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="191 Waverly Place", at=[-74.00129508, 40.73481154],
             angle=-79.03, group="building", view=[0, -4.9, 7.9, 20.15, 34, 61],
             frame=320, detail=52, replace=[[0, 0, 2, 2]],
             buildingCut=[[3.17, -5.04, .21, 5.78], [-3.17, .78, .21, 7.60]])

F = 7.934
IRON = metal("302e32")
STONE = ashlar("976957")
DRESS = "b98365"
SASH = "38292a"
GOLD = "ad7c42"


def build(m):
    b = m.box
    # The two extra survey vertices mark the ends of the shared walls.
    ring = [(-3.2748, -7.9346), (3.2767, -7.9339), (3.276, -2.1302),
            (3.2747, 7.9346), (-3.2768, 7.934), (-3.2764, 4.58)]
    m.prism(ring, 0, 1.87, STONE, cap=False)
    m.prism(ring, 1.87, 15.09, brick("ac583c"), cap="999391")
    b(0, -F, 1.81, 6.53, .22, .14, DRESS)

    def trim(x, z, w, h, out, color, side=-1):
        b(x, side*(F+out/2-.01), z, w, out+.02, h, color)

    def sash(x, z, h, side, floor):
        w = 1.13 if side < 0 else 1.04
        pane = room_window(("506270", "354954", "465966")[floor % 3], x, side*7.94, z)
        trim(x, z, w+.16, h+.13, .065, SASH, side)
        trim(x, z+.07, w, h, .092, pane, side)
        trim(x, z-.105, w+.32, .135, .205, DRESS, side)
        if side < 0:
            trim(x, z+h+.13, w+.31, .27 if floor else .14, .122, STONE, side)
        if m.detail:
            trim(x, z+.07+h*.49, w+.05, .065, .135, SASH, side)
            if floor:
                trim(x, z+.07, .032, h, .106, SASH, side)
            if side < 0 and floor < 3:
                for i in range(7):
                    u = x+.17*(i-3)
                    m.wire((u, -8.1, z), (u, -8.1, z+.52), .017, IRON)
                b(x, -8.1, z+.49, 1.14, .045, .055, IRON)

    for side in (-1, 1):
        for floor, (z, h) in enumerate(((.36, 1.14), (2.4, 2.68), (6.02, 2.33),
                                       (9.29, 2.03), (12.28, 1.67))):
            for x in (-2.02, 0, 2.02):
                if x != -2.02 or floor > 1 or side > 0:
                    sash(x, z, h, side, floor)

    # Segmental transom between stone jambs and a projecting lintel shelf.
    door = -2.02
    trim(door, 1.89, 1.49, 3.25, .132, "382224")
    for s in (-1, 1):
        x = door+s*.84
        trim(x, 1.89, .22, 3.29, .234, STONE)
        trim(x, 4.67, .29, .12, .265, DRESS)
        x = door+s*.349
        trim(x, 2, .68, 2.61, .157, "633832")
        trim(x, 2.97, .47, 1.47, .177, glass("29343a"))
        if m.detail:
            trim(x, 2.17, .47, .62, .204, "472827")
            trim(x, 3, .037, 1.42, .202, GOLD)
            trim(door+s*.085, 2.8, .043, .32, .23, GOLD)
    trim(door, 4.63, 1.42, .055, .185, GOLD)
    for j in range(10):
        def arch(i):
            return (door-.7*cos(i*pi/10), -8.105, 4.69+.28*sin(i*pi/10))
        a, c = arch(j), arch(j+1)
        m.quad((a[0], a[1], 4.68), (c[0], c[1], 4.68), c, a, glass("48616c"))
        m.beam(a, c, .051, DRESS)
    trim(door, 5.14, 2.01, .19, .32, STONE)
    trim(door, 5.33, 2.16, .115, .43, DRESS)

    # Landing, individual stone treads and wrought iron.
    b(door, -8.47, 0, 1.8, 1.1, 1.9, STONE)
    for i in range(1, 10):
        y = -9.02-(i-.5)*.26
        b(door, y, 0, 1.8, .26, 1.9-i*.19, STONE)
        if m.detail:
            b(door, y-.02, 1.845-i*.19, 1.84, .29, .06, DRESS)
    for x in (door-.845, door+.845):
        m.beam((x, -8.14, 2.76), (x, -9.02, 2.76), .047, IRON)
        m.beam((x, -9.02, 2.76), (x, -11.36, 1.05), .047, IRON)
        for i in range(-1, 10):
            if not m.detail and i not in (-1, 0, 3, 6, 9):
                continue
            y = -8.16 if i < 0 else -9.02-i*.26
            z = 1.9-max(i, 0)*.19
            m.column(x, y, z-.09, .063 if i in (0, 9) else .033, .98, IRON, 6)
    for z in (.2, .95):
        b(1.13, -9.57, z, 4.12, .06, .065, IRON)
        b(3.16, -8.75, z, .06, 1.64, .065, IRON)
    for i in range(25):
        if m.detail or i % 6 == 0:
            b(-.91+i*.17, -9.57, 0, .042, .042, 1.1, IRON)
    # Recessed dark course behind two ranks of projecting masonry.
    for z, h, out, color in ((14.39,.105,.135,DRESS), (14.5,.37,.1,"70402f"),
                             (14.87,.13,.23,GOLD), (15,.16,.31,"80502e"),
                             (15.16,.095,.39,"c49757")):
        trim(0, z, 6.54, h, out, color)
    for i in range(18):
        x = (i-8.5)*.355
        trim(x, 14.52, .19, .35, .185, GOLD)
        if m.detail:
            trim(x, 14.69, .26, .15, .224, "c7904a")
            for dx in (-.089, .089):
                trim(x+dx, 15.015, .09, .098, .34, "d8ab69")

    for x in (-3.17, 3.17):
        b(x, 0, 15.09, .19, 15.86, .26, STONE)
    b(0, 7.83, 15.09, 6.15, .19, .26, STONE)
    if m.detail:
        for i in range(-7, 8):
            b(0, i, 15.09, 6.12, .033, .027, "817b76")
    for y in (-5.26, 4.75):
        b(2.76, y, 15.09, .62, 1.08, .86, brick("874332"))
        b(2.76, y, 15.95, .76, 1.22, .12, "bea389")
        for dy in (-.27, .27):
            m.column(2.76, y+dy, 16.07, .155, .32, "754434", 8)
    b(-1.73, .18, 15.09, 1.36, 2.08, .41, "6a6260")
    b(-1.73, .18, 15.5, 1.26, 1.96, .1, glass("61717a"))
    if m.detail:
        for y in (-.74, -.28, .18, .64, 1.1):
            b(-1.73, y, 15.6, 1.3, .05, .05, IRON)
    for x, y in ((.2, .9), (.7, -.5), (-.12, -.81)):
        m.column(x, y, 15.09, .14, .58, IRON, 8)
        m.column(x, y, 15.67, .21, .09, "b5afaa", 8)
