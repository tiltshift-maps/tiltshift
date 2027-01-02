"""Iron Lofts. Local X runs along 21st Street, Y into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Iron Lofts", at=[-73.99197724, 40.7411161], angle=-29,
             group="building", replace=[[0, 0, 2, 2]],
             frame=320, view=[0, -13.45, 14, 20.97, 24, 28])


def build(m):
    clay = brick("a77c60")
    rear = brick("865645")
    iron = metal("948a7d")
    dark = metal("493f39")
    pale = "ddcdb4"
    stone = "c0ae95"
    F = -13.51

    # The surveyed outer piers flank a shallow recessed metal window wall.
    plan = [(-4.109, F), (-2.97, F), (-2.97, F+.29), (2.97, F+.29),
            (2.97, F), (4.102, F), (4.109, 13.51), (3.169, 13.51),
            (-4.103, 13.512), (-4.1035, 9.724)]
    base = [(x if abs(x) > 3 else (3.57 if x > 0 else -3.57), y)
            for x, y in plan]
    m.prism(base, 0, 4.29, clay, cap=False)
    m.prism(plan, 4.29, 22.72, clay, cap="817972", bottom=True)

    def trim(x, z, w, h, out, paint, back=.28):
        # out measures forward of the main brick plane.
        assert min(w, h, out+back) > 0
        m.box(x, F+(back-out)/2, z, w, out+back, h, paint)

    def pane(x, y, z, w, h, paint):
        assert w > 0 and h > 0
        m.quad((x-w/2, y, z), (x+w/2, y, z),
               (x+w/2, y, z+h), (x-w/2, y, z+h), paint)

    # Storefront with separate left vestibule and right shop door.
    trim(0, 0, 7.14, 4.29, -.24, dark, .29)
    for x in (-3.49, -1.78, 1.78, 3.49):
        trim(x, 0, .16, 4.19, -.035, iron)
    trim(0, 2.55, 6.82, .19, .015, iron)
    trim(0, 2.74, .16, 1.44, -.06, iron)
    for x in (-2.635, 2.635):
        pane(x, F+.21, .12, 1.43, 2.35, glass("34454a"))
        trim(x, 0, 1.5, .12, -.09, iron)
        if m.detail:
            for edge in (-.68, .68):
                trim(x+edge, .12, .07, 2.34, -.14, iron)
            trim(x+.48, .85, .05, .66, -.035, pale)
            trim(x, 2.14, 1.35, .06, -.12, iron)
    trim(0, 0, 3.4, .66, -.045, iron)
    pane(0, F+.16, .66, 3.4, 1.89, glass("537078"))
    for x in (-2.635, -.89, .89, 2.635):
        pane(x, F+.18, 2.74, 1.54 if abs(x)>2 else 1.62, 1.39,
             glass("957461" if x < -2 else "748687"))
    trim(0, 4.13, 7.86, .16, .08, iron)
    trim(0, 4.29, 5.94, .59, 0, clay, .29)
    trim(0, 4.88, 6.22, .25, .18, stone)
    if m.detail:
        for i in range(1, 10):
            trim(-3.41+i*.155, 2.74, .024, 1.39, -.13, dark)
        for i in range(1, 9):
            trim(-2.635, 2.74+i*.154, 1.55, .022, -.12, dark)
        for i in range(5):
            trim(0, .16+i*.072, .77, .04, -.015, dark)
        for x in (-3.73, 3.73):
            trim(x, 3.72, .18, .83, .1, iron, 0)
            for z in (3.75, 4.2, 4.53):
                r = .15 if z == 4.2 else .11
                m.quad((x-r, F-.12, z), (x, F-.12, z-r),
                       (x+r, F-.12, z), (x, F-.12, z+r), pale)
            trim(x, 0, .64, .74, .03, stone, 0)

    for row in range(5):
        z = 5.13 + 3.39*row
        trim(0, z, 5.94, 2.43, -.235, dark, .29)
        for x in (-1.96, 0, 1.96):
            tint = room_window(("577483", "718792", "455f70")[(row+int(x))%3], x, F, z)
            pane(x, F+.192, z+.055, 1.64, 2.32, tint)
            trim(x, z+1.15, 1.69, .084, -.125, dark)
            if m.detail:
                for dx in (-.84, .84):
                    trim(x+dx, z, .045, 2.43, -.105, iron)
                trim(x, z+.02, 1.65, .055, -.08, iron)
        for x in (-.98, .98):
            trim(x, z, .30, 2.43, -.012, iron)
            if m.detail:
                trim(x, z+.03, .23, 2.36, .01, stone)
        if row < 4:
            trim(0, z+2.43, 5.94, .96, .005, iron, .29)
            trim(0, z+3.18, 6.02, .21, .103, stone)
            trim(0, z+2.46, 5.94, .12, .067, stone)
            if m.detail:
                for x in (-1.96, 0, 1.96):
                    trim(x, z+2.64, 1.64, .46, .03, "b8aa97", 0)
                for x in (-.98, .98):
                    for dx in (-.12, -.04, .04, .12):
                        trim(x+dx, z+3.09, .052, .09, .114, pale, 0)

    # Jack arch, central key, paired long corbels and eight cornice blocks.
    trim(0, 21.12, 5.94, 1.6, 0, clay, .29)
    trim(0, 21.12, 5.94, .09, .05, dark)
    trim(0, 21.21, .58, .97, .13, pale)
    trim(0, 22.18, 8.12, .18, .2, stone)
    trim(0, 22.36, 8.16, .36, .12, iron)
    trim(0, 22.72, 8.18, 1.02, .11, clay, 1.86)
    trim(0, 23.74, 8.18, .22, .61, stone, 1.86)
    trim(0, 23.96, 8.2, .14, .71, pale, 1.86)
    for i in range(8):
        x = (i-3.5)*.78
        trim(x, 23.22, .26, .52, .45, stone, -.09)
        if m.detail:
            trim(x, 23.53, .34, .13, .52, pale, -.11)
    for side in (-1, 1):
        x = side*3.51
        trim(x, 20.52, .48, 1.66, .23, stone, 0)
        trim(x, 22.18, .67, 1.56, .54, stone, 0)
        trim(x, 22.91, .73, .16, .59, pale, -.1)
        trim(side*.98, 20.23, .29, .89, .17, stone)
        if m.detail:
            for dx in (-.16, 0, .16):
                trim(x+dx, 20.62, .068, 1.53, .29, pale, -.21)
                trim(side*.98+dx*.56, 20.31, .041, .77, .22, pale, -.15)
            trim(x, 23.15, .43, .42, .565, dark, -.51)
            trim(x, 23.24, .24, .24, .61, pale, -.54)
            trim(x, 20.39, .31, .25, .3, pale, 0)
            for i in range(12):
                a = side*(.36+i*.21)
                b = a*1.12
                m.quad((a,F-.025,21.22),(a+.032,F-.025,21.22),
                       (b+.032,F-.025,22.16),(b,F-.025,22.16),"c49c75")
    if m.detail:
        for x in (-.17, 0, .17):
            trim(x, 21.28, .05, .79, .17, stone, -.1)

    # Set-back duplex and lower rear membrane within the party walls.
    m.box(0, -5.575, 22.72, 8.19, 12.15, 4.38, rear, top="898989")
    m.box(0, 7.005, 22.72, 8.19, 13.01, .28, rear, top="635f5d")
    for x in (-2.52, 0, 2.52):
        pane(x, -11.68, 24.18, 2.22, 2.38, room_window("546974", x, -11.68, 24.18))
        pane(x, .53, 23.48, 2.22, 3.1, room_window("536878", x, .53, 23.48))
        if m.detail:
            for y in (-11.71, .56):
                m.box(x, y, 24.18 if y < 0 else 23.48, .065, .14, 2.38 if y < 0 else 3.1, dark)
    for row in range(6):
        z = .86 if not row else 5.14+(row-1)*3.39
        for x in (-2.58, -.86, .86, 2.58):
            pane(x, 13.55, z, 1.24, 2.24, room_window("4b616b", x, 13.55, z))
            if m.detail:
                m.box(x, 13.53, z-.1, 1.45, .23, .12, stone)
                m.box(x, 13.57, z+1, 1.25, .16, .07, dark)
    for x in (-3.96, 3.96):
        m.box(x, 7, 23, .22, 13, .43, rear, top=stone)
    m.box(0, 13.37, 23, 7.7, .24, .43, rear, top=stone)
    for y in (5.4, 7.1):
        m.box(2.8, y, 23, 1.15, 1.24, .71, iron, top="aaa9a0")
        if m.detail:
            m.column(2.8, y, 23.71, .39, .09, dark, 10)
