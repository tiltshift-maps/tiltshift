"""14 West 23rd. Local north faces the street, west is viewer's right."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="14 West 23rd Street", at=[-73.99037791, 40.74158235],
             angle=-29, group="building", view=[0, 10, 14, 20.32, 36, -155],
             detail=52, replace=[[0, 0, 3, 5]])

F = 14.182
W, E = -4.265, 4.24
stone = ashlar("e2cfac")
cream = "f7e7c9"
shade = "b29978"
sash = metal("493e35")
iron = metal("393b39")
roof = "635f5d"


def build(m):
    # Both party lines follow the custom neighbors, including the loft.
    def slab(back, front):
        return [(W, back), (E, back), (E, front), (W, front)]

    m.prism(slab(-F, F), 0, 20.9, brick("97725e"), roof)
    m.prism(slab(-6.46, F), 20.9, 22.34, brick("ad8970"), "bfa17e")
    m.prism(slab(-6.46, 7.54), 22.34, 25.5, brick("806656"), roof)

    def face(x, y, z, w, h, tint):
        m.quad((x+w/2, y, z), (x-w/2, y, z),
               (x-w/2, y, z+h), (x+w/2, y, z+h), tint)

    def trim(x, z, width, height, depth, tint):
        m.box(x, F+depth/2, z, width, depth, height, tint)

    # Shop, central recessed doors between display lights, separate west lobby.
    trim(0, 0, 8.47, 4.96, .04, iron)
    for x, width in [(-3.45, 1.10), (-1.81, 1.76), (.02, 1.68), (1.78, 1.68), (3.42, 1.24)]:
        face(x, F+.06, .16, width, 3.13, room_window("56747a", x, F, .16))
        if m.detail:
            trim(x, 2.55, width, .095, .11, iron)
            trim(x, 0, width, .16, .12, sash)
            if abs(x)<1:
                trim(x, .16, .07, 2.4, .13, iron)
                for dx in (-.12, .12):
                    trim(x+dx, .89, .035, .59, .16, "cca869")
    for x in (-4.12, -2.855, -.907, .895, 2.716, 4.12):
        trim(x, 0, .22 if abs(x)>2 else .09, 3.4, .24, cream)
    trim(0, 3.34, 8.47, 1.58, .28, "e4dfd0")
    trim(0, 3.28, 8.47, .1, .32, sash)

    # Five continuous vertical axes. Deep spandrels above the tall showroom.
    for row, (base, height) in enumerate([(4.98, 3.62), (9.69, 3.10),
                                          (13.95, 3.01), (18.09, 2.91)]):
        trim(0, base-.06, 8.47, height+.06, .06, shade)
        for i in range(-2, 3):
            x = i*1.54
            pane = room_window(("53666c", "617578", "495f69")[(i+row)%3], x, F-.5, base)
            face(x, F+.09, base, 1.24, height, pane)
            rail = base+height*(.72 if row == 0 else .51)
            trim(x, rail, 1.27, .095, .16, sash)
            if m.detail:
                for dx in (-.62, .62):
                    trim(x+dx, base, .069, height, .165, sash)
                for dz in (0, height-.07):
                    trim(x, base+dz, 1.24, .07, .16, sash)
                if not row:
                    for dx in (-.285, .285):
                        trim(x+dx, rail+.08, .034, base+height-rail-.08, .14, sash)
                    trim(x, rail+.54, 1.22, .04, .14, sash)
        for i in range(6):
            outer = i in (0, 5)
            x = (i-2.5)*1.54 if not outer else (-3.97 if not i else 3.97)
            w = .51 if outer else .25
            trim(x, base-.05, w, height+.1, .235, stone)
            if m.detail:
                trim(x, base+.09, w-.115, height-.18, .26, cream)
                for dz in (0, height-.1):
                    trim(x, base+dz, w+(.02 if outer else .07), .1, .29, cream)
        crown = base+height
        top = (9.69, 13.95, 18.09, 21.34)[row]
        trim(0, crown, 8.47, top-crown, .215, stone)
        trim(0, crown, 8.47, .125, .34, cream)
        trim(0, top-.16, 8.47, .16, .355, cream)
        if m.detail and row < 3:
            trim(0, crown+.16, 8.47, .06, .265, shade)
            trim(0, top-.28, 8.47, .065, .285, cream)
            for x in (-3.85, -2.31, -.77, .77, 2.31, 3.85):
                trim(x, crown+.23, .035, top-crown-.52, .235, shade)
    # Short central pediment interrupting the second-storey transom.
    for sign in (-1, 1):
        m.beam((0, F+.18, 7.82), (.62*sign, F+.18, 7.59), .085, cream, 6)
    trim(0, 21.34, 8.47, 1, .21, stone)
    for z, h, depth, tint in [(21.38,.13,.37,shade), (21.52,.15,.44,cream),
                               (21.92,.17,.57,cream), (22.09,.1,.61,shade),
                               (22.19,.15,.68,cream)]:
        trim(0, z, 8.47, h, depth, tint)
    if m.detail:
        for i in range(-15, 16):
            trim(i*.268, 21.67, .155, .25, .46, cream)

    # Set-back terrace and loft, dark roof with a transverse roof light.
    for i in range(-2, 3):
        x = i*1.51
        face(x, 7.58, 22.46, 1.36, 2.55, room_window("41545b", x, 7.54, 22.46))
    for x in (-4.15, 4.14):
        m.box(x, 10.86, 22.34, .17, 6.64, .55, stone)
        m.box(x*.9, 11.4, 22.34, .48, 4.6, .52, "654934")
        m.box(x*.9, 11.4, 22.86, .4, 4.53, .49, "46593b")
    m.box(0, 14.05, 22.34, 8.45, .24, .54, stone)
    m.box(0, 14.05, 23.33, 8.45, .055, .065, iron)
    for i in range(-5, 6):
        m.box(i*.82, 14.05, 22.88, .05, .06, .45, iron)
    if m.detail:
        for i in range(19):
            m.box(0, 7.85+i*.32, 22.345, 6.87, .028, .015, "89745d")
    m.box(.6, 3.37, 25.5, 5.75, 2.18, .16, metal("8c8881"))
    for i in range(6):
        m.box(-1.72+i*.93, 3.37, 25.66, .84, 1.97, .07, glass("34444c"))
    for x, y, w, d, h in [(-3.2, .5, 1.51, 3.1, 1.05), (-2.4,-1.7,1.1,1.16,.8)]:
        m.box(x, y, 25.5, w, d, h, metal("a09d90"), top="cbc6b5")
        for dy in ((-.7,.7) if d>2 else (0,)):
            m.column(x, y+dy, 25.5+h, .42, .09, iron, 10)
    for x in (-4.14, 4.13):
        m.box(x, -10.32, 20.9, .16, 7.71, .38, "a18a77")
    for i in range(3):
        x = (i-1)*2.28
        for j in range(5):
            z = 1.34+j*4.06
            tint = room_window("475862", x, -F, z)
            m.quad((x-.65,-F-.035,z), (x+.65,-F-.035,z),
                   (x+.65,-F-.035,z+2.45), (x-.65,-F-.035,z+2.45), tint)
            if m.detail:
                m.box(x,-F-.06,z-.11,1.51,.18,.12,shade)
                m.box(x,-F-.055,z+1.18,1.32,.065,.07,sash)
