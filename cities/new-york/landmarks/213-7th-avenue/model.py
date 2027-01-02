from art import brick, glass, metal, room_window

PLACE = dict(name="213 Seventh Avenue", at=[-73.99575249, 40.74350312],
             angle=-118.98, group="building", replace=[[0, 0, 2, 3]],
             view=[0, -7.8, 8.6, 20.35, 61, 98])

# X runs downtown. Y measures depth into the block.
FRONT, BACK = -9.089, 9.089
W = 5.492
rose = brick("b67464")
side = brick("a56754")
iron = metal("293039")
edge = metal("545151")
stone = "d1ae95"


def build(m):
    def block(y0, y1, z, top, roof):
        m.box(0, (y0+y1)/2, z, W, y1-y0, top-z, side, top=roof, bottom=False)

    block(FRONT, BACK, 0, 5.2, "99918a")
    block(FRONT, 5.64, 5.2, 13.9, "bda691")
    block(FRONT, 3.42, 13.9, 14.48, "ab998c")
    block(-7.28, 3.42, 14.48, 17.3, "e1dccf")

    # Layer the reveals out from the surveyed wall.
    def face(x, z, w, h, depth, paint, out=0, y=FRONT, sign=-1):
        assert min(w, h, depth) > 0
        m.box(x, y+sign*(out+depth/2), z, w, depth, h, paint)

    def glazing(y, z, h, width, n, sign=-1, split=.55):
        pitch = width/n
        assert pitch > .09 and h > split+.13 and split > .08
        def panel(x, base, w, height, d, color, offset):
            face(x, base, w, height, d, color, offset, y, sign)
        panel(0, z, width+.08, h, .085, iron, 0)
        for i in range(n):
            x = (i-(n-1)/2)*pitch
            tint = room_window(("64849a", "58738a", "7992a2")[(i+round(z))%3], x, y, z)
            panel(x, z+.045, pitch-.075, h-.09, .04, tint, .085)
            if m.detail:
                panel(x, z+split, pitch-.065, .075, .055, iron, .125)
                panel(x+pitch/2, z, .065, h, .095, iron, .085)
                if i in (0, n//2, n-1):
                    panel(x, z+.075, pitch-.16, .045, .04, edge, .125)

    # Recessed dark shop surround, separate right-hand apartment entrance.
    face(0, 0, 5.48, 5.74, .105, iron)
    for x, w in [(-2.12, .82), (-1.08, 1.14), (.08, 1.08), (1.07, .78), (2.08, .91)]:
        face(x, .1, w, 2.16, .055, glass("806e5f" if x < 1.5 else "42525b"), .105)
        if m.detail:
            face(x, 2.02, w, .05, .04, edge, .16)
            face(x, .1, w, .09, .04, edge, .16)
    for x in (-.45, 1.78):
        face(x, .83, .05, .52, .08, metal("cab593"), .16)
    face(0, 2.32, 5.49, .53, .31, metal("383739"))
    face(0, 2.83, 5.45, .05, .33, edge)
    glazing(FRONT-.105, 2.93, 2.19, 4.86, 5, split=.59)
    face(0, 5.16, 5.45, .57, .16, metal("353336"), .105)

    for z, h, y in [(5.74, 2.27, FRONT), (8.58, 2.27, FRONT),
                    (11.42, 2.48, FRONT), (14.49, 2.72, -7.28)]:
        for x in (-2.546, 2.546):
            face(x, z, .4, h, .19, rose, y=y)
        glazing(y, z, h, 4.58, 5, split=.49)
        face(0, z-.065, 4.78, .085, .25, stone, y=y)
        if z < 14:
            face(0, z+h, W, .57, .18, rose)
            if m.detail:
                face(0, z+h+.43, 4.76, .065, .215, "974f41")
        if m.detail and z != 11.42:
            face(1.87, z+.03, .66, .43, .44, "ccc5b6", .12, y)
            face(1.87, z+.09, .56, .31, .03, edge, .56, y)
            for i in range(4):
                face(1.87, z+.13+i*.065, .52, .023, .03, "929593", .59, y)

    # Projecting glass screens and full-height blade mullions on the upper loft.
    for i in range(6):
        x = (i-2.5)*.916
        face(x, 11.89, .066, 2.18, .34, iron)
        if i < 5:
            face(x+.458, 12.02, .85, 1.82, .09,
                 room_window("7094aa" if i != 2 else "526d84", x+.458, FRONT, 11.42), .18)
    face(0, 11.93, 4.67, .09, .31, iron)
    face(0, 14.42, W, .09, .23, edge)
    for x in (-2.64, 2.64):
        m.box(x, -8.18, 14.48, .21, 1.82, .45, rose)
    for z, y in [(5.75, 5.64), (8.61, 5.64), (11.49, 5.64), (14.52, 3.42)]:
        glazing(y, z, 2.14, 3.92, 3, 1, .74)

    for z, y in [(5.2, 8.98), (13.9, 5.52), (14.48, -9.03)]:
        m.box(0, y, z+.92, 5.32, .085, .075, iron)
        for i in range(7):
            m.box((i-3)*.87, y, z, .065, .065, .93, iron)
        if m.detail:
            m.box(0, y, z+.36, 5.32, .055, .055, iron)
    for z, start, end in [(5.2, 5.64, 8.98), (13.9, 3.42, 5.52)]:
        for x in (-2.61, 2.61):
            m.box(x, (start+end)/2, z+.92, .085, end-start, .075, iron)
            for i in range(3):
                m.box(x, start+i*(end-start)/3, z, .065, .065, .93, iron)
    for x in (-2.655, 2.655):
        m.box(x, -1.93, 17.3, .18, 10.7, .22, rose, top=stone)
    m.box(0, -1.93, 17.3, 5.12, 10.7, .035, "e5e0d4")
    m.box(1.62, 2.44, 17.33, 1.16, 1.31, .58, metal("827e76"))
    m.column(1.62, 2.44, 17.91, .43, .06, iron, 12)
    m.box(2.02, -2.29, 17.33, .79, .91, .24, edge, top=glass("94aab4"))
    m.column(-.96, -.71, 17.33, .13, .70, edge, 8)
    if m.detail:
        for i in range(6):
            m.box(1.62, 2.19+i*.1, 17.97, .64, .035, .035, "ada89f")
        for i in range(8):
            m.box(0, -6.8+i*1.34, 17.335, 5.06, .027, .02, "c8c4ba")
