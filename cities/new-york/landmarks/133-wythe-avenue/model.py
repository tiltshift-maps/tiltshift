"""Wythe faces local -Y. Local X increases toward the apartment door."""
from art import brick, metal, room_window

PLACE = dict(name="Café Mogador Williamsburg · 133 Wythe Avenue",
             at=[-73.95995109, 40.71973063], angle=-129.46039,
             group="building", replace=[[0, 0, 3, 4]],
             frame=320, view=[0, -7.8, 4.9, 20.98, 69, 156])

F = -8.329
MAIN = [(-3.727, F), (3.678, F), (3.681, 5.351), (1.992, 5.351),
        (-1.681, 5.464), (-3.723, 5.464)]
STEM = [MAIN[4], MAIN[3], (1.994, 10.491), (-1.679, 10.491)]
IRON = metal("555459")
IVORY = "e8dfce"
SAND = "c5b397"
BLUE = "285f96"


def build(m):
    box = m.box
    m.prism(MAIN, 0, 9.27, brick("bf7053"), "696564")
    m.prism(STEM, 0, 3.7, brick("955749"), "847d72")
    box(0, F, 0, 7.34, .055, 3.32, brick("994839"))
    box(-.025, F, 9.23, 7.39, .32, .22, "995343")
    box(-.025, F, 9.45, 7.4, .39, .08, "d2b8a1")
    for x in (-3.62, 3.57):
        box(x, -1.48, 9.27, .17, 13.52, .21, "94594a")
    box(-.025, 5.24, 9.27, 7.36, .2, .2, "915d51")

    # Set the joinery in successive shallow reveals, with one light per bay.
    def opening(x, y, sill, w, h, rear=False, shop=False):
        side = 1 if rear else -1
        assert w > .23 and h > .4
        frame = SAND if shop else IVORY
        pane = room_window("4b6269" if shop else "7894a4", x, y, sill if shop else sill+.1)
        box(x, y, sill, w, .16, h, frame)
        box(x, y+side*.081, sill+.09, w-.15, .044, h-.18, pane)
        if shop or w > 1.1:
            box(x, y+side*.11, sill+.06, .067, .048, h-.12, frame)
        if m.detail:
            box(x, y+side*.08, sill-.05, w+.1, .22, .085, "cdbda8")
            for z in ([.78, 1.76, 2.28] if shop else [h*.52]):
                box(x, y+side*.115, sill+z, w-.11, .043, .048, frame)
            if not shop:
                box(x, y, sill+h, w+.17, .092, .14, brick("ab5d45"))

    for z in (3.83, 6.81):
        for x, w in [(-2.54, 1.24), (-.13, 1.26), (2.28, .99)]:
            opening(x, F, z, w, 1.69)
        for x, y in [(-2.65, 5.464), (-.1, 5.418), (2.72, 5.351)]:
            opening(x, y, z+.04, 1.02, 1.58, True)
    for x in (-.92, .15, 1.22):
        opening(x, 10.491, .32, .99, 2.53, True, True)
    opening(-2.8, F, .075, 1.08, 2.93, shop=True)
    opening(2.28, F, .075, 1.03, 2.93, shop=True)
    box(-2.04, F, 0, .34, .38, 3.16, brick("ac5940"))
    for j in range(4):
        opening(-1.42+j*.86, F, .09, .854, 2.92, shop=True)
    box(2.28, F-.14, 2.65, .92, .08, .29, metal("685e50"))

    # Fabric hood, folding valance and square projecting blade.
    a, b = -3.54, 1.62
    edge = F-1.65
    m.quad((a, edge, 2.98), (b, edge, 2.98), (b, F, 3.53), (a, F, 3.53), BLUE)
    for x in (a, b):
        m.tri((x, F, 3.53), (x, F, 2.98), (x, edge, 2.98), "234571")
    box(-.96, edge, 2.69, 5.16, .055, .31, BLUE)
    box(-.96, edge, 2.94, 5.2, .085, .058, IVORY)
    box(1.47, F-.9, 3.14, .063, 1.88, .067, IRON)
    box(1.47, F-1.78, 2.96, .56, .23, .42, metal("383335"))
    if m.detail:
        for x in (-2.81, -.99, .78):
            m.beam((x, F, 3.54), (x, F-.61, 3.72), .031, IRON)
            m.column(x, F-.61, 3.55, .16, .17, IRON, 10, upper=.04)
        for x in (-2.03, 1.53):
            box(x, F-.66, 0, .09, 1.35, .1, IRON)
            box(x, F-.66, .89, .07, 1.35, .065, IRON)
            for i in range(9):
                box(x, F-.065-i*.155, .08, .034, .034, .84, IRON)
        for x in (-3.23, -2.38, 1.89):
            box(x, F-.12, .96, .036, .1, .28, IRON)

    # Two offset landings, open stair and continuous drop ladder.
    def bar(p, q, r=.031):
        m.beam(p, q, r, IRON, 4)

    for x, z in [(2.23, 3.31), (.02, 6.29)]:
        box(x, F-.445, z, 1.44, .91, .105, IRON)
        for dx in (-.68, .68):
            box(x+dx, F-.865, z+.09, .046, .046, .94, IRON)
            bar((x+dx, F, z-.54), (x+dx, F-.81, z+.05))
            if (dx > 0) == (x > 1):
                box(x+dx, F-.43, z+1, .046, .87, .046, IRON)
        box(x, F-.865, z+1, 1.42, .053, .057, IRON)
        if m.detail:
            for i in range(-4, 5):
                box(x+i*.14, F-.865, z+.1, .023, .026, .92, IRON)
    for y in (F-.86, F-.24):
        for z in (3.36, 4.33):
            bar((1.59, y, z), (-.02, y, z+2.98), .046)
        box(-.02, y, 6.32, .048, .048, 1, IRON)
        box(1.59, y, 3.38, .048, .048, .98, IRON)
    n = 14 if m.detail else 7
    for j in range(n):
        box(1.59-1.61*j/n, F-.55, 3.36+2.98*j/n, .21, .68, .05, IRON)
    for x in (2.04, 2.55):
        box(x, F-.91, 2.25, .048, .065, 7.69, IRON)
        box(x, F-.45, 9.34, .045, .94, .056, IRON)
    for i in range(24 if m.detail else 12):
        box(2.295, F-.91, 2.33+i*(.32 if m.detail else .64), .52, .043, .036, IRON)

    # Low roof plant and exhausts.
    box(-.06, -.72, 9.27, 1.92, 2.2, .18, "514c49")
    box(-.06, -.72, 9.45, 1.71, 1.99, .61, metal("716d67"))
    box(-.06, -.72, 10.06, 1.82, 2.12, .09, "575657")
    for x, y, z in [(2.76, -5.45, 9.27), (-2.48, 3.77, 9.27),
                    (1.12, 7.16, 3.7), (-.83, 8.96, 3.7)]:
        box(x, y, z, .79, .8, .22, "555356")
        m.column(x, y, z+.22, .26, .46, metal("a49e90"), 8)
        if m.detail:
            m.column(x, y, z+.68, .34, .11, IRON, 10, upper=.18)
    if m.detail:
        for j in range(6):
            box(-.06, -1.73, 9.52+j*.085, 1.49, .062, .03, IRON)
