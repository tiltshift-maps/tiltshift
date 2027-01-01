"""224 Fifth Avenue. Local +X looks out across Fifth, +Y runs uptown."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="224 Fifth Avenue", at=[-73.9883142683, 40.7439039908],
             group="building", angle=-28.99166, replace=[[0, 0, 3, 3]],
             frame=340, view=[14, -.89, 11.5, 20.66, 45, -53], anchor=[14, -.89, 23])

HIGH = [(2.213, 3.227), (-9.284, 3.215), (-9.3, -5.01),
        (5.64, -5.02), (17.866, -5.034), (17.851, 3.246)]
LOW = [(-9.284, 3.215), (-18.742, 3.262), (-18.722, -.514),
       (-14.946, -.494), (-14.951, -4.998), (-9.3, -5.01)]


def build(m):
    box = m.box
    iron = metal("393538")
    trim = metal("625b59")
    stone = "b4a9a4"
    deck = "969593"
    masonry = brick("946c5b")
    # Recess the street wall behind the stone rainscreen.
    m.prism(HIGH[:4] + [(17.49, -5.033), (17.49, 3.245)], 0, 22, masonry, deck)
    m.prism(LOW, 0, 5.2, masonry, "777677")

    def face(y, z, w, h, paint, x=17.86, d=.36):
        box(x-d/2, y-.894, z, d, w, h, paint)

    def panel(y, z, w, h, tint=stone):
        if m.detail:
            face(y, z, w, h, "817974", 17.816, .34)
            n = max(1, round(h/1.12))
            for j in range(n):
                face(y, z+j*h/n+.014, w-.024, h/n-.028, tint, 17.86, .055)
        else:
            face(y, z, w, h, tint, 17.86, .38)

    def pane(y, z, w, h, color):
        face(y, z, w, h, room_window(color, 17.4, y-.894, z), 17.56, .055)

    # Two slightly proud end caps and a dropped central parapet.
    for side in (-1, 1):
        panel(side*3.71, 0, .84, 22.94)
        panel(side*2.88, 21.9, .82, 1.04)
        face(side*3.3, 22.94, 1.68, .07, trim, 17.89, .54)
    for z, h in [(6.58, 1.14), (10.65, 1.14), (13.94, 1.14),
                 (17.23, 1.14), (20.52, 1.38)]:
        if not m.detail:
            panel(0, z, 6.58, h)
            continue
        for j in range(8):
            panel((j-3.5)*.8225, z, .8225, h, ("b3a6a1", "b8aca8", "b5aaa6")[j%3])
    face(0, 21.9, 4.94, .16, trim, 17.88, .46)

    # Four recessed ribbons. Narrow operable lights drop past the first sill.
    for row, top in enumerate((10.65, 13.94, 17.23, 20.52)):
        base = top-(2.93 if row == 0 else 2.15)
        face(0, base, 6.58, top-base, iron, 17.51, .02)
        if row == 0:
            for j in range(4):
                panel((j-1.5)*1.22, base, 1.22, .54)
        for s in (-1, 1):
            for offset, w in ((1.22, 2.34), (2.865, .715)):
                sill = base+(.54 if not row and offset < 2 else 0)
                tint = ("435664", "647782", "394c5b", "526370")[(row+int(s>0)+int(offset>2))%4]
                pane(s*offset, sill+.08, w, top-sill-.19, tint)
                if m.detail and offset > 2:
                    for edge in (-.324, .324):
                        face(s*offset+edge, sill+.06, .055, top-sill-.74, trim, 17.605, .05)
                    face(s*offset, sill+.51 if not row else sill+.09, .7, .07, trim, 17.61, .06)
            face(s*2.44, base, .095, top-base, iron, 17.64, .105)
        face(0, base, .09, top-base, trim, 17.65, .11)
        face(0, top-.75, 6.58, .085, iron, 17.63, .08)
        face(0, base, 6.58, .07, trim, 17.775, .26)

    # Deep two-storey portal, cylindrical columns, separate lobby to the right.
    face(0, 0, 6.58, 6.58, iron, 17.51, .02)
    face(0, 3.14, 6.58, .93, iron, 17.65, .13)
    for s in (-1, 1):
        m.column(17.73, s*2.12-.894, 0, .235, 6.58, iron, 12)
        if m.detail:
            m.column(17.73, s*2.12-.894, 0, .25, .17, trim, 12)
    for y, w in [(-2.76, .9), (-1.41, .93), (-.46, .85), (.46, .85), (1.41, .93), (2.76, .9)]:
        pane(y, .12, w, 2.96, "3f5960")
        pane(y, 4.11, w, 2.4, "36444b")
        if y < -1 or 1 < y < 2:
            face(y, .1, w, .83, "95aba9", 17.6, .05)
        if m.detail:
            face(y, 2.58, w, .07, trim, 17.61, .06)
            if abs(y)<1 or y>2:
                face(y-.29, .88, .045, .62, metal("cdb99b"), 17.68, .12)
    if m.detail:
        for j in range(6):
            m.column(17.7, j*1.1-3.644, 6.535, .078, .045, warm("ffdfa6"), 8)
        face(0, 0, 6.55, .065, trim, 17.88, .36)

    for z in (6.15, 9.46, 12.77, 16.08, 19.39):
        for y in (-3.53, -1.03, 1.47):
            box(-9.337, y, z, .105, 1.38, 1.91, room_window("42515a", -9.3, y, z))
            if m.detail:
                box(-9.39, y, z-.1, .19, 1.61, .12, stone)
                box(-9.405, y, z+.95, .05, 1.39, .065, iron)

    # Roof curbs, low service boxes and a paired condenser bank.
    for y in (-4.91, 3.12):
        box(4.12, y, 22, 26.81, .17, .27, stone)
    box(-9.18, -.89, 22, .16, 7.85, .27, stone)
    box(17.48, -.894, 22, .22, 8.23, .14, stone)
    for x,y,w,d,h in [(1.5, -2.1, 3.6, 2.7, .7), (6.1, .83, 3.1, 2.9, .85),
                      (13, .67, 2.7, 1.47, .54), (14.7, 1.46, .9, .85, .43)]:
        box(x, y, 22, w, d, h, metal("777c7c"))
        box(x, y, 22+h, w+.1, d+.1, .07, "cbc9bf")
        if m.detail:
            for k in range(3):
                box(x, y-d/2, 22.12+k*.11, w*.75, .07, .05, trim)
    for x in (12.42, 13.58):
        m.column(x, .67, 22.61, .49, .09, iron, 12)
        if m.detail:
            m.column(x, .67, 22.7, .13, .045, deck, 8)
            for j in range(4):
                box(x, .67, 22.7, .94, .032, .028, deck, angle=j*.7854)
    if m.detail:
        box(9.7, 1, 22, 4.1, .24, .19, metal("c6bfaf"))
        box(-12, -2.95, 5.2, 2.65, 1.13, .21, trim, top=glass("68777c"))
