"""The Sterling, facing across East 17th, with the old party wall to the west."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Sterling Building (14 East 17th Street)",
             at=[-73.99147463, 40.73737529], angle=-28.9, group="building",
             view=[0, 7, 19, 19.55, 48, -161], detail=49,
             replace=[[0, 0, 3, 4]])

W, F = 3.766, 12.94
stone, edge, shade = "d5c2a7", "efdfc0", "a58c73"
iron, bronze = metal("393537"), metal("70534a")
roof = "696469"


def build(m):
    b = m.box
    fine = m.detail
    # The inner angle of the high roof faces the vacant lot.
    b(0, 0, 0, 2*W, 2*F, 34.5, brick("996857"), top=roof, bottom=False)
    m.prism([(-W, 5.19), (-1.26, 5.19), (-1.26, -.71), (W, -.71),
             (W, F), (-W, F)], 34.5, 36.4, brick("a87960"), cap="80787a")
    b(-.36, -3.23, 34.5, 4.99, 2.65, 2.1, "796859", top="544f52")
    for x in (-W+.1, W-.1):
        b(x, -6.86, 34.5, .19, 11.95, .42, stone)
        b(x, 9.06, 36.4, .19, 7.76, .28, stone)
    b(0, -12.82, 34.5, 7.14, .21, .42, stone)
    b(1.23, 1.25, 36.4, 3.32, 2.52, .45, "55515a", top="847f79")
    for x in (.46, 1.99):
        b(x, 1.25, 36.85, 1.35, 2.21, .09, glass("657887"))
    for x, y in ((-2, -8.1), (1.7, -10.8), (2.82, -3.4), (-2.9, 10)):
        b(x, y, 36.4 if y>0 else 34.5, .88, 1.05, .65, "b4aca1")
        if fine:
            m.column(x, y, 37.05 if y>0 else 35.15, .35, .09, iron, 10)
    for x in (-2.95, 2.33):
        b(x, -11.92, 34.5, .76, 1.32, 2.37, brick("865643"), top=stone)
        for dy in (-.29, .29):
            m.column(x, -11.92+dy, 36.87, .19, .36, bronze, 8)
    if fine:
        for j in range(6):
            b(-.36, -4.57, 34.8+j*.24, 3.8, .12, .09, iron)
        for y in (.56, 1.25, 1.94):
            b(1.23, y, 36.94, 3.01, .07, .06, stone)

    front = m.wall((W, F), (-W, F))

    def band(z, h, d, color, width=7.52, x=0):
        b(x, F+d/2, z, width, d, h, color)

    def pane(wall, s, z, w, h, offset, tint, border=.09):
        assert w > 2*border and h > 2*border
        wall.panel(s, z, w, h, iron, offset)
        wall.panel(s, z+border, w-2*border, h-2*border, tint, offset+.035)
        if fine:
            wall.panel(s, z+h*.54, w-2*border, .073, iron, offset+.061)

    # A patch of old masonry survives below the former rowhouse gable.
    west = m.wall((-W, F), (-W, -F))
    back = m.wall((-W, -F), (W, -F))
    old = brick("b58972")
    west.panel(9.75, 0, 17.5, 13.8, old, .026)
    m.tri(west.pt(1, 13.8, .026), west.pt(18.5, 13.8, .026),
          west.pt(9.75, 16.3, .026), old)
    for s in (6.3, 17.45):
        west.box(s, 0, 1.13, .34, 34.91, brick("8e604f"), .11)
        west.box(s, 34.91, 1.24, .52, .17, stone, .11)
    for i,z in enumerate((6.38, 11, 15.08, 19.16, 23.25, 27.16, 31.02)):
        for wall, bays in ((west, (8.4, 11.2, 14.1) if i<2 else (3.45, 8.4, 11.2, 14.1, 21.8)),
                           (back, (1.54, W, 5.99))):
            for s in bays:
                pane(wall, s, z, 1.21, 2.18, .074,
                     room_window("485764", *wall.pt(s,z)))
                if fine:
                    wall.box(s, z-.13, 1.42, .24, .13, "bfaa91", .106)
                    wall.panel(s, z+2.18, 1.48, .23, "754a40", .05)
    # Street skin, display and narrow arched entry on the left.
    band(0, 5.18, .06, iron)
    band(5.18, 4.99, .1, stone)
    band(10.17, 12.25, .1, brick("c7ae8c"))
    band(22.42, 11.66, .1, stone)
    band(34.08, 2.32, .1, bronze)
    for x,w in ((-3.48,.54), (1.49,.36), (3.5,.49)):
        band(0, 4.82, .33, stone, w, x)
    for x,w in ((-2.56,1.24), (-.96,1.88), (.64,1.21), (2.46,1.43)):
        pane(front, W-x, .18, w, 3.1, .09, glass("456073"))
        if x<1:
            front.panel(W-x, 3.39, w-.04, .77, glass("69818c"), .118)
        if fine and (x>2 or x<-2):
            band(1.04,.66,.19,edge,.06,x+.39)
    front.arch(W-2.46, 3.4, 1.42, 1.25, glass("859398"), .133)
    band(4.16, .51, .25, bronze, 4.49, -.95)
    for x in (-3.27,3.27):
        for j in range(6):
            band(5.24+j*.74, .69, .29, edge, .95, x)
    # Three sides of the second-storey oriel.
    rim = [(-2.8,F+.1), (2.8,F+.1), (1.33,F+.69), (-1.33,F+.69)]
    m.prism(rim, 5.23, 9.75, iron, bottom=True)
    for a,c in zip(rim[1:],rim[2:]+rim[:1]):
        wall = m.wall(a,c)
        s = wall.length/2
        pane(wall,s,5.59,2*s-.13,3.04,.034,room_window("587182",*wall.pt(s,5.59)))
        wall.panel(s,8.8,2*s-.21,.64,glass("889696"),.04)
        if fine:
            for j in range(-3,4):
                wall.panel(s+j*(2*s-.22)/8,8.8,.033,.64,iron,.073)
    # Three rusticated floors, then a double-height order with relief spandrels.
    for i,z in enumerate((10.84,14.92,19,23.11,27.02,30.89)):
        attic = i==5
        w,h = (1,2.34) if attic else (1.44,2.68)
        for x in ((-2.42,-1.21,0,1.21,2.42) if attic else (-2.1,0,2.1)):
            pane(front,W-x,z,w,h,.134,room_window("526573",x,F,z))
            band(z-.16,.16,.35,edge,w+.22,x)
            if fine:
                for side in (-1,1):
                    band(z,h,.225,stone,.114,x+side*(w/2+.062))
                band(z+h,.14,.28,shade,w+.26,x)
                band(z+h+.14,.085,.32,edge,w+.31,x)
            if i==3:
                band(26.11,.54,.23,shade,1.38,x)
                if fine:
                    for j in range(-3,4):
                        m.ellipsoid(x+j*.154,F+.24,26.29+.026*j*j,.109,.087,.097,edge,6,4)
    for xs,z,h,r in (((-1.05,1.05),22.74,7.34,.268),
                      ((-1.815,-.605,.605,1.815),30.66,2.86,.105)):
        for x in xs:
            m.column(x,F+.24,z,r,h,edge,12 if fine else 7,r*.86)
            for base in (z,z+h-.21):
                band(base,.21,.54,stone,2*r+.2,x)
            if fine and r>.2:
                for side in (-1,1):
                    m.beam((x+.21*side,F+.42,29.74),(x+.21*side,F+.6,29.74),.14,edge,10)
    for z in (4.84,9.75,22.19,30.04,33.72,35.99):
        band(z,.23,.48,stone)
        band(z+.23,.16,.74,edge)
        if fine:
            band(z-.105,.105,.36,shade)
            for j in range(-11,12):
                band(z-.09,.09,.47,edge,.14,j*.31)
    if fine:
        for j in range(24):
            z=10.31+.49*j
            for x in (-3.38,3.38):
                front.panel(W-x,z,.73,.037,shade,.14)
    # Portholes and folded metal pediment.
    for x in (-2.29,0,2.29):
        for r,d,color in ((.45,.23,stone),(.345,.275,glass("313843"))):
            m.beam((x,F+.1,35.04),(x,F+d,35.04),r,color,14 if fine else 8)
    for y,sign in ((F+.33,1),(F-.1,-1)):
        m.tri((3.51*sign,y,36.36),(-3.51*sign,y,36.36),(0,y,37.64),bronze)
    for side in (-1,1):
        x=side*3.51
        slope = [(x,F-.1,36.36),(x,F+.33,36.36),(0,F+.33,37.64),(0,F-.1,37.64)]
        m.quad(*slope[::side], bronze)
        m.beam((x,F+.37,36.36),(0,F+.37,37.64),.14,bronze,6)
        if fine:
            m.beam((x*.7,F+.34,36.51),(0,F+.34,37.4),.049,stone,6)
