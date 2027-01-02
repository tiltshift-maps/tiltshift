"""David Zwirner, 20th Street. Street runs along the negative Y face."""
from art import glass, metal, room_window

PLACE = dict(name="David Zwirner — 537 West 20th Street", group="building",
             at=[-74.00721974, 40.74676469], angle=-28.87,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, -10.3, 11, 19.78, 27, 13])

W, E, F, B = -15.07, 15.62, -13.12, 13.12
concrete, pale, shade = "c8c3b9", "d3cfc6", "bcb9b1"
deck, coping = "797978", metal("d1d0c8")
oak, bronze = "945032", metal("633e30")


def build(m):
    def block(a, b, c, d, z, h, paint, top=None):
        assert b > a and d > c and h > 0
        m.box((a+b)/2, (c+d)/2, z, b-a, d-c, h, paint, top=top)

    # Separate the street skin from the structural L to recess the lights.
    back = F + .28
    block(W, E, back, B, 0, 6.6, shade, deck)
    block(W, E, back, -5.2, 6.6, 11.9, concrete, "b5aea4")
    block(5.98, E, -5.2, 8.8, 6.6, 11.9, shade, deck)
    block(W, 1.66, -11.32, -5.2, 18.5, 4.8, concrete, deck)
    block(1.66, E, back, -5.2, 18.5, 4.8, pale, deck)
    block(5.98, E, -5.2, 6.28, 18.5, 4.8, shade, deck)
    block(1.66, 6.55, back, -7.53, 23.3, 3.3, concrete, "b0aba2")
    block(11.57, E, -8, -2.26, 23.3, 3.6, shade, deck)
    block(7.35, E, -2.26, 2.96, 23.3, 3.5, "989690", "52585a")
    for a, b, c, d in [(7.35, 7.67, -2.26, 2.96), (7.67, E, -2.26, -1.98),
                       (7.67, E, 2.64, 2.96)]:
        block(a, b, c, d, 26.8, 1.7, "aaa9a2", coping)

    def skin(a, b, lo, hi, paint):
        block(a, b, F, back, lo, hi-lo, paint)

    def opening(a, b, z, h, pane, trim=.085):
        t = trim
        assert min(b-a, h) > 2*t
        if not m.detail:
            block(a, b, F+.1, back, z, h, pane)
            return
        for u, v in [(a, a+t), (b-t, b)]:
            block(u, v, F+.055, back, z, h, oak)
        for k in (z, z+h-t):
            block(a+t, b-t, F+.055, back, k, t, bronze if k > z else oak)
        block(a+t, b-t, F+.15, back, z+t, h-2*t, pane)

    # Planked doors flank the two unequal expanses of display glass.
    skin(W, -13.6, 0, 3.8, concrete)
    skin(1.66, 6.55, 0, 3.8, concrete)
    skin(15.22, E, 0, 3.8, concrete)
    for a, b in [(-13.6, -8.9), (10.2, 15.22)]:
        block(a, b, F+.115, back, 0, 3.8, bronze)
        if m.detail:
            for i in range(16):
                end = b-1.1 if a > 0 and i < 10 else b
                block(a, end, F+.06, F+.115, i*.2375, .215,
                      ("975536", "86472d", "a75e38", "985132", "904929")[i % 5])
    block(14.16, 15.18, F+.08, F+.115, 0, 2.34, "773e2b")
    entry = room_window("526369", -3.72, F, .2)
    for a, b in [(-8.9, -5), (-5, -3.72), (-3.72, -2.44), (-2.44, 1.66), (6.55, 10.2)]:
        opening(a, b, 0, 3.8, entry if -5 <= a < -2.44 else glass("667d80"), .15)
    if m.detail:
        for x in (-3.8, -3.64, 14.29):
            block(x-.023, x+.023, F-.025, F+.09, .83, .74, metal("d2ab79"))

    west = [-11.9, -8.94, -5.98, -3.02, -.06]
    east = [7.98, 10.91, 13.84]
    last = 3.8
    for row, (z, h) in enumerate([(5.52, 3.02), (10.05, 2.38), (14.29, 2.38), (18.77, 2.38)]):
        left = W if row < 3 else 1.66
        skin(left, E, last, z-.35, shade if row == 0 else pale)
        skin(left, E, z-.35, z, concrete)
        start = left
        for i, x in enumerate(west+east if row < 3 else east):
            a, b = x-.76, x+.76
            skin(start, a, z, z+h, concrete)
            color = ("405364", "506678", "384b59", "596d7a")[(i+row*3) % 4]
            opening(a, b, z, h, room_window(color, x, F, z))
            if m.detail:
                block(a, b, F-.07, F+.05, z-.045, .045, bronze)
            start = b
        skin(start, E, z, z+h, concrete)
        last = z+h
        if row == 2:
            skin(W, 1.66, last, 18.5, pale)
    skin(1.66, E, last, 23.3, pale)
    skin(1.66, 6.55, 23.3, 26.6, concrete)

    # Private rooms overlook the skylights. Short east return above hall.
    for y, xs, levels in [(-5.2, west + [3.15], 4), (8.8, east, 3), (6.28, east, 1)]:
        for j in range(levels):
            z = 19.1 if y == 6.28 else 7.35 + 3.85*j
            for x in xs:
                block(x-.83, x+.83, y, y+.07, z, 2.28, bronze)
                block(x-.73, x+.73, y+.07, y+.11, z+.1, 2.08,
                      room_window("506674", x, y, z))
                if m.detail:
                    block(x-.03, x+.03, y+.11, y+.16, z+.1, 2.08, coping)
    for y in (-2.8, .3, 3.4):
        for z in (7.35, 11.2, 15.05, 19.1):
            block(5.87, 5.98, y-.75, y+.75, z, 2.05, room_window("485d69", 5.98, y, z))

    # Four north lights, each with a folded opaque back and glazed upright.
    for i in range(4):
        y = -4.15+4.02*i
        a, b = -13.45, 4.42
        block(a, b, y, y+3.28, 6.6, .22, "474e52")
        def section(x):
            return (x, y, 6.82), (x, y+3.28, 6.82), (x, y+3.28, 8.32)
        l, r = section(a), section(b)
        m.tri(*r, shade)
        m.tri(*l[::-1], shade)
        m.quad(l[0], r[0], r[2], l[2], "d5d1c5")
        m.quad(r[1], l[1], l[2], r[2], glass("7f9daa"))
        block(a, b, y+3.19, y+3.36, 8.27, .1, coping)
        if m.detail:
            for k in range(13):
                x = a+.05+(b-a-.1)*k/12
                block(x-.04, x+.04, y+3.25, y+3.35, 6.82, 1.45, coping)

    # Copings, roof garden strips, setback service door and ventilation plant.
    for a, b, y, z in [(W, E, B, 6.6), (W, 5.98, -5.2, 23.3), (5.98, E, 8.8, 18.5),
                        (1.66, 6.55, F+.22, 26.6), (6.55, E, F+.22, 23.3)]:
        block(a+.04, b-.04, y-.22, y-.02, z, .12, pale, coping)
    for a, b, y, z in [(-14.2, .9, -12.95, 18.5), (7.2, 14.9, 7.7, 18.5),
                        (7.2, 14.9, -12.75, 23.3), (-14.3, 4.8, 12, 6.6)]:
        block(a, b, y, y+.77, z, .15, "857e71", "878a62")
    block(-12, -10, -11.46, -11.32, 18.5, 2.39, oak)
    for x, y, z in [(9, .35, 26.8), (11.35, .35, 26.8), (13.7, .35, 26.8),
                    (9.2, 4.5, 23.3), (12, 4.5, 23.3)]:
        block(x-.86, x+.86, y-1.23, y+1.23, z, .9, metal("a4a9a7"))
        if m.detail:
            for v in (y-.56, y+.56):
                m.column(x, v, z+.9, .5, .09, "525c60", 12)
                m.column(x, v, z+.99, .15, .055, coping, 8)
    if m.detail:
        for i in range(12):
            block(-11.94, -11.06, -11.53, -11.46, 18.65+i*.19, .11, bronze)
