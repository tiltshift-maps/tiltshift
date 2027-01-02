"""The Moir store at the southwest corner of Sixth and West 23rd."""
from math import sin, cos, pi
from art import glass, metal, room_window

PLACE = dict(name="711 Sixth Avenue", group="building",
             at=[-73.99317205, 40.74286319], angle=-29,
             replace=[[0, 0, 3, 3]], frame=350, view=[.5, .6, 12, 20.12, 49, -110])

PLAN = [(-9.289, -3.994), (9.245, -4.108), (9.243, 4.054), (-9.291, 4.048)]
STONE, LIGHT, COVE = "c6bdb0", "e5ded0", "948b81"
IRON, SASH, STEEL = metal("777773"), metal("393e41"), metal("494748")


def opening(m, w, x, z, tint):
    # Segmental light with a shallow archivolt and projecting keystone.
    n = 10 if m.detail else 4
    w.panel(x, z, 1.72, 2.52, tint, .062)
    spring = z + 2.52
    def arc(i, rim):
        t = pi*i/n
        return w.pt(x+(.86+rim)*cos(t), spring+(.36+rim)*sin(t), .062)
    for i in range(n):
        m.tri(w.pt(x, spring, .062), arc(i, 0), arc(i+1, 0), tint)
        m.quad(arc(i, 0), arc(i, .15), arc(i+1, .15), arc(i+1, 0), IRON)
    w.panel(x, z+1.36, 1.74, .083, SASH, .105)
    if m.detail:
        w.box(x, spring+.27, .23, .24, .32, LIGHT, .11)
        w.box(x, z-.10, 1.98, .33, .14, LIGHT, .12)
        for side in (-1, 1):
            w.box(x+side*.9, z, .09, .14, 2.52, SASH, .065)
        w.panel(x, spring-.05, 1.72, .075, SASH, .112)


def elevation(m, w, count):
    length = w.length
    pitch = (length-.54)/count
    for z in (9.38, 13.64, 17.9):
        w.box(length/2, z, length, .43, .24, LIGHT, .175)
        if m.detail:
            w.box(length/2, z-.15, length, .31, .13, COVE, .121)
            w.box(length/2, z+.52, length, .28, .1, IRON, .102)
        for i in range(count):
            x = .27+(i+.5)*pitch
            sill = z+.79
            opening(m, w, x, sill, room_window("49616c", *w.pt(x, sill)))
        for i in range(count+1):
            end = i in (0, count)
            if end:
                x = .325 if i == 0 else length-.325
                w.box(x, z+.24, .64, .33, 3.86, STONE, .137)
                if m.detail:
                    for j in range(8):
                        w.box(x, z+.28+j*.48, .635, .10, .407, LIGHT, .34)
            else:
                x = .27+i*pitch
                if m.detail:
                    m.column(*w.xy(x, .115), z+.84, .195, 2.48, IRON, 10, upper=.158)
                    w.box(x, z+.24, .49, .34, .6, COVE, .15)
                    for h, r in ((.74, .25), (.89, .22), (3.19, .21), (3.34, .265)):
                        m.column(*w.xy(x, .115), z+h, r, .117, LIGHT, 8)
                    w.box(x, z+3.45, .59, .4, .24, STONE, .17)
                else:
                    w.box(x, z+.28, .37, .31, 3.35, IRON, .14)
    w.box(length/2, 22, length, .27, .84, STONE, .04)
    # Open crest, shortened next to the stair house.
    run = length-(3.68 if count == 7 else 0)
    w.box(run/2, 23.58, run, .09, .075, IRON, .045)
    if m.detail:
        w.box(run/2, 23.06, run, .08, .064, IRON, .045)
    num = round(run/(.33 if m.detail else 1.25))
    for j in range(num+1):
        w.box(.08+(run-.16)*j/num, 22.82, .07, .08, .89, IRON, .045)


def storefront(m, w, count):
    length = w.length
    bay = (length-.36)/count
    for i in range(count):
        x = .18+(i+.5)*bay
        lobby = count == 7 and i == 6
        door = lobby or i == 1
        for z, h in ((.09, 3.98), (5.32, 3.52)):
            pane = room_window("36505a" if z < 1 else "567481", *w.pt(x, z))
            w.panel(x, z, bay-.1, h, pane, .051)
            w.panel(x, z+h-.99, bay-.08, .103, IRON, .09)
            if m.detail or door:
                w.panel(x, z, .085, h, SASH, .124)
            if m.detail and z > 1:
                w.panel(x, z+h-1.39, bay-.11, .31, glass("253845"), .12)
        if door and m.detail:
            for dx in (-.14, .14):
                w.box(x+dx, 1, .05, .2, .64, LIGHT, .095)
        if lobby:
            for dx in (-.98, .98):
                w.box(x+dx, 0, .38, .48, .76, COVE, .21)
                m.column(*w.xy(x+dx, .18), .76, .215, 3.24, LIGHT, 10)
                w.box(x+dx, 4, .55, .55, .31, STONE, .24)
            m.column(*w.xy(x), 3.13, .99, .16, metal("88604a"), 16)
    for i in range(count+1):
        w.box(.18+i*bay, 0, .16, .21, 9.1, IRON, .098)
    for z, h, paint in ((4.1, 1.19, STONE), (8.87, .35, COVE)):
        w.box(length/2, z, length, .32, h, paint, .106)
        if m.detail:
            w.box(length/2, z+.06, length, .44, .105, LIGHT, .19)
            w.box(length/2, z+h-.13, length, .39, .09, IRON, .17)


def escape(m, w):
    x = 7.9
    for floor in range(4):
        z = 5.31+floor*4.26
        w.box(x, z, 5.64, 1.51, .135, STEEL, .72)
        w.box(x, z+1.07, 5.64, .085, .085, STEEL, 1.43)
        n = 20 if m.detail else 5
        for i in range(n+1):
            w.box(x-2.75+5.5*i/n, z+.13, .063, .068, .96, STEEL, 1.43)
        for side in (-1, 1):
            edge = x+side*2.75
            w.box(edge, z+1.07, .083, 1.46, .085, STEEL, .7)
            if m.detail:
                m.beam(w.pt(edge, z-.94), w.pt(edge, z+.04, 1.32), .059, STEEL)
        if floor:
            for out in (.48, 1.28):
                m.beam(w.pt(x-2, z, out), w.pt(x+2, z-4.18, out), .09, STEEL, 4)
            if m.detail:
                for i in range(1, 16):
                    w.box(x-2+i*.25, z-i*.261, .27, .87, .072, STEEL, .88)


def build(m):
    m.prism(PLAN, 0, 22.6, STONE, cap="d6d3c7")
    avenue = m.wall(PLAN[1], PLAN[2])
    street = m.wall(PLAN[2], PLAN[3])
    for w, count in ((avenue, 3), (street, 7)):
        storefront(m, w, count)
        elevation(m, w, count)
    escape(m, street)
    m.box(-7.48, 2.26, 22.6, 3.60, 3.55, 3.56, "ada699")
    m.box(-7.47, 2.26, 26.16, 3.63, 3.57, .14, "dfdcd2")
    m.box(-7.5, -1.52, 22.6, 2.95, 2.38, .24, "807d78")
    for x in (-8.15, -6.85):
        m.box(x, -1.5, 22.84, 1.13, 1.92, .94, metal("a7aca9"))
        for y in (-2, -1):
            m.column(x, y, 23.78, .4, .09, STEEL, 8)
            if m.detail:
                m.column(x, y, 23.87, .135, .07, IRON, 8)
