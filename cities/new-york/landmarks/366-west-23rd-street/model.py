"""366 West 23rd Street. Local north is toward 23rd, west toward the diner."""
from art import brick, glass, metal, room_window

PLACE = dict(name="366 West 23rd Street", at=[-74.00119228, 40.74618006],
             angle=-28.31, group="building", frame=320, view=[0, 6, 9, 20.95, 51, -144],
             replace=[[0, 0, 2, 2]])


def build(m):
    box = m.box
    iron = metal("303238")
    trim = "555353"
    stone = "afa69a"
    flashing = metal("858482")
    # Split the measured polygon at the west return.
    west, east, back, front = -3.729, 3.483, -3.173, 10.003
    m.prism([(west, back), (east, back), (east, front), (west, front)],
            0, 16.91, brick("897668"), cap="dbd8cd")
    m.prism([(-2.99, -10.506), (east, -10.506), (east, back), (-2.99, back)],
            0, 3.6, brick("836459"), cap="aaa69c")
    box(-.123, front, 3.5, 7.2, .09, 13.41, brick("998e83"))

    # Small commercial frontage and separate western stair entrance.
    box(-.12, 10.06, 0, 7.18, .16, 3.54, "393b3b")
    for x, w, door in [(-2.98, 1.06, True), (-1.5, 1.29, False),
                       (-.13, 1.21, True), (1.28, 1.43, False), (2.75, 1.34, False)]:
        box(x, 10.16, .08, w, .09, 2.64, iron)
        box(x, 10.22, .25 if door else .46, w-.12, .05,
            1.91 if door else 1.7, glass("425565" if x < -2 else "547578"))
        box(x, 10.22, 2.25, w-.12, .05, .38, glass("758789"))
        if door and m.detail:
            box(x+.34, 10.29, .87, .045, .08, .46, "c1ad84")
    box(.55, 10.21, 2.71, 5.79, .39, .86, "232b28")
    box(.55, 10.42, 2.8, 5.62, .06, .68, "75423c")
    box(.55, 10.55, 2.51, 5.76, 1.04, .2, "275441")
    box(-.12, 10.19, 3.57, 7.2, .4, .16, trim)
    if m.detail:
        for x in (-1.6, 1.94, 2.8):
            box(x, 10.51, 0, .76, .48, .65, "38474c")
            for i in range(3):
                box(x+.22*(i-1), 10.51, .65, .21, .4, (.27,.43,.34)[i], "597147")

    def sash(x, z, w, h, side, divisions=1):
        y = 10.05 if side == 1 else back
        pane = room_window("435260", x, y+side*.12, z)
        box(x, y+side*.05, z, w, .11, h, "393533")
        box(x, y+side*.12, z+.09, w-.16, .05, h-.18, pane)
        box(x, y+side*.1, z-.11, w+.22, .26, .13, stone)
        if m.detail:
            box(x, y+side*.16, z+h*.49, w-.1, .05, .065, iron)
            for i in range(1, divisions):
                box(x+w*(i/divisions-.5), y+side*.16, z, .07, .06, h, iron)
            if side == 1:
                box(x, 10.15, z+h, w+.27, .22, .21, trim)
                box(x, 10.18, z+h+.21, w+.39, .31, .08, "68635e")

    for i in range(4):
        z = 4.22 + 3.13*i
        h = 1.69 if i == 3 else 1.98
        sash(-2.41, z, 1.15, h, 1)
        if i == 0:
            sash(1.18, z, 3.68, h, 1, 4)
        else:
            for x in (-.13, 2.16):
                sash(x, z, 1.15, h, 1)
        for x in (-2.35, -.13, 2.09):
            sash(x, z, 1.02, 1.77, -1)

        # Fire balconies over the two western bays with diagonal flights.
        deck = z-.4
        box(-1.32, 10.61, deck, 4.18, 1.1, .11, iron)
        for rail in (.24, 1.05):
            box(-1.32, 11.14, deck+rail, 4.22, .06, .06, iron)
        for x in (-3.39, .75):
            box(x, 10.61, deck+1.05, .06, 1.1, .06, iron)
            if m.detail:
                m.beam((x, 10.05, deck-.54), (x, 11.12, deck), .044, iron, 4)
                for j in range(5):
                    box(x, 10.12+j*.21, deck+.11, .04, .04, .94, iron)
        n = 24 if m.detail else 6
        for j in range(n+1):
            box(-3.39+4.14*j/n, 11.14, deck+.11, .04, .04, .94, iron)
        if i < 3:
            for y in (10.34, 10.98):
                m.beam((-2.27,y,deck+.11), (.32,y,deck+3.13), .073, iron, 4)
            if m.detail:
                for k in range(1,15):
                    box(-2.27+2.59*k/15, 10.66, deck+.08+3.02*k/15,
                        .19, .69, .053, iron)
        if m.detail and i in (1,3):
            box(2.16, 10.32, z+.08, .8, .41, .43, "c4bcb0")
            box(2.16, 10.54, z+.14, .68, .04, .29, trim)

    for x in (-3.18, -2.68):
        box(x, 11.23, 2.99, .05, .06, 1.02, iron)
    for j in range(4):
        box(-2.93, 11.23, 3.05+j*.24, .5, .06, .04, iron)
    # Dark recessed frieze under the projecting cap.
    for z,d,h,c in [(15.87,.32,.14,trim),(16.01,.19,.67,"514d49"),
                    (16.68,.61,.15,trim),(16.83,.83,.21,flashing)]:
        box(-.123, 10+d/2, z, 7.2, d, h, c)
    if m.detail:
        for j in range(15):
            box(-3.51+j*.484, 10.26, 16.19, .14, .42, .49, "746d64")
    for x in (-3.63,3.39):
        box(x, 3.41, 16.91, .18, 13.16, .27, flashing)
    box(-.12, -3.06, 16.91, 6.8, .2, .24, flashing)
    box(.24, -10.39, 3.6, 6.46, .2, .21, flashing)
    # Pale raised roof enclosure, small rooflight and back service curb.
    box(1.37, 2.29, 16.91, 2.26, 4.51, 2.16, "9b9186", top="e1ded2")
    box(1.37, 2.29, 19.07, 2.43, 4.68, .13, "edeadd")
    box(1.37, 2.62, 19.2, .97, 1.18, .16, flashing, top=glass("596674"))
    box(-1.36, -1.41, 16.91, 3.17, 1.46, .32, flashing, top="c5c1b7")
    box(2.87, -.91, 16.91, .68, 1.17, 1.07, brick("926954"))
    box(.92, -6.1, 3.6, 1.62, 1.09, .51, "827f76")
    if m.detail:
        for x in (.58,1.25):
            m.column(x,-6.1,4.11,.27,.09,iron,8)
        box(.22, 1.25, 16.91, .09, .93, 1.86, trim)
        for y in (-1.86,-1.42,-.98):
            box(-1.36,y,17.23,3.16,.05,.06,stone)
