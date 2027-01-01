from art import brick, glass, metal, room_window, warm

PLACE = dict(name="31 East 21st Street", group="building",
             at=[-73.98849097, 40.73961788], angle=-29.438096,
             replace=[[0, 0, 2, 2]], frame=340, view=[0, -9.5, 9.8, 21.31, 47, 33])

W, F, R = 7.814, -10.576, 10.575
ivory = brick("e0cfaf")
common = brick("98715c")
iron = metal("353336")
paint = "f2ede3"
zinc = metal("918f86")


def build(m):
    box = m.box
    # Stop the core behind the window reveals and shop threshold.
    box(0, .1195, 0, W, R-F-.24, 17.23, common, top=False)
    box(0, -.0005, 17.23, W, R-F, .06, "585555")
    for side in (-1, 1):
        for y, d in ([(0, 21.151)] if side == 1 else [(-6.133, 8.886), (5.6325, 9.885)]):
            box(side*3.807, y, 17.29, .20, d, .61, common)
        box(0, -.0005+side*10.4555, 17.29, W-.40, .24, .61,
            ivory if side == -1 else common)
        if m.detail:
            box(side*3.807, 0, 17.9, .2, 20.75, .055, zinc)
    box(0, F+.07, 17.9, W, .34, .075, zinc)

    def front(x, z, w, h, color, depth=.24, out=0):
        box(x, F+depth/2-out, z, w, depth, h, color)

    # Two widely spaced double sashes per floor, each with an outboard sleeve.
    front(0, 3.12, W, .83, ivory)
    for floor, sill in enumerate((3.95, 7.26, 10.57, 13.88)):
        front(0, sill, 2.34, 1.94, ivory)
        front(0, sill+1.94, W, 1.41 if floor == 3 else 1.37, ivory)
        for sign in (-1, 1):
            x = sign*2.12
            front(sign*3.4885, sill, .837, 1.94, ivory)
            front(x, sill, 1.90, 1.94, iron, .13, -.11)
            pane = room_window(("536271", "455665", "69757b")[(floor+sign)%3], x, F, sill)
            front(x, sill+.085, 1.74, 1.77, pane, .045, -.065)
            front(x, sill+.05, .105, 1.84, iron, .065, -.025)
            front(x, sill-.09, 2.04, .09, "b8a689", .31, .07)
            ac = x+sign*.54
            front(ac, sill-.66, .78, .46, iron, .11, .11)
            if m.detail:
                front(x, sill+.91, 1.77, .058, iron, .045, -.034)
                front(ac, sill-.61, .65, .36, zinc, .12, .22)
                for j in range(4):
                    front(ac, sill-.56+j*.071, .53, .032, iron, .035, .25)
                if (floor, sign) in ((0,-1), (2,1), (3,-1)):
                    front(x, sill+1.43, 1.73, .41, "a49b88", .02, -.04)

    # Painted shopfront with separate left entry, central doors and display.
    for a, b, h in [(-3.907,-3.47,2.31), (-2.53,-1.53,2.31),
                    (.49,1.05,2.31), (3.34,3.907,2.31), (1.05,3.34,.91)]:
        x = (a+b)/2
        front(x, 0, b-a, .16, iron)
        front(x, .16, b-a, h-.16, paint)
        front(x, .89, b-a, .07, "d5cfc0", .10, .09)
        if m.detail:
            front(x, .21, b-a-.13, .60, "ddd9cd", .04, .04)
    front(0, 2.31, W, .81, paint)
    for z, depth in [(2.31,.07),(3,.12),(3.1,.18)]:
        front(0, z, W, .07, "ded9ca", depth, depth)
    for x in (-3, -1.025, -.015):
        frame = iron if x == -3 else paint
        front(x, 0, .94 if x == -3 else 1.01, 2.31, frame, .07, -.17)
        front(x, .19, .80, 2, glass("514740") if x == -3 else glass("765943"), .04, -.13)
        if m.detail:
            if x == -3:
                front(x,.19,.038,2,iron,.04,-.09)
                for z in (.68,1.18,1.68):
                    front(x,z,.8,.045,iron,.04,-.09)
            else:
                front(x+(.36 if x < -.5 else -.36),.88,.042,.43,zinc,.08,-.05)
    front(2.195,.91,2.29,1.40,iron,.14,-.10)
    front(2.195,1,2.13,1.23,warm("876954"),.06,-.04)
    if m.detail:
        for x in (-1.8,.77,3.62):
            front(x,1.06,.34,1.14,"39383a",.045,.045)
        for x in (-3,.0,1.36,3.10):
            front(x,2.61,.10,.23,zinc,.16,.16)
            front(x,2.64,.08,.13,warm("fff4d0"),.07,.22)

    # Yard elevation, inferred. No openings in the party walls.
    for level in range(5):
        for x in (-2.12, 2.12):
            z = .64+level*3.31
            box(x,R+.03,z,1.61,.06,1.96,iron)
            box(x,R+.08,z+.09,1.44,.04,1.78,room_window("52616a",x,R,z))
            if m.detail:
                box(x,R+.12,z+.09,.075,.04,1.78,iron)
                box(x,R+.12,z+.98,1.44,.04,.06,iron)
                box(x,R+.10,z-.09,1.8,.20,.09,"b4997d")

    # Registered west-side lift housing, with a folded metal coping.
    box(-2.227,-.50,17.29,3.36,2.38,3.96,brick("976a50"))
    box(-2.207,-.50,21.25,3.40,2.5,.15,zinc)
    box(-.51,-.5,17.32,.08,1.05,2.17,metal("655f56"))
    for x,y in ((1.62,-4.9),(-1.55,6.3)):
        box(x,y,17.29,1.05,1.39,.34,zinc)
        box(x,y,17.63,.87,1.21,.10,glass("48535a"))
        if m.detail:
            for dy in (-.29,0,.29):
                box(x,y+dy,17.73,.88,.045,.05,zinc)
    if m.detail:
        for x,y in ((2.8,4.5),(-3,-6.1),(2.8,6.1)):
            m.column(x,y,17.29,.13,.62,zinc,8)
            m.column(x,y,17.91,.19,.09,iron,8)
