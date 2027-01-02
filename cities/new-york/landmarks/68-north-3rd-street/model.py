"""North Third runs along local +X toward Wythe."""
from art import brick, glass, metal, room_window

PLACE = dict(name="68 North 3rd Street", at=[-73.9630807, 40.71728205],
             angle=-39.7945, group="building", replace=[[0, 0, 2, 2]],
             view=[.8, 1, 7, 20.28, 48, -69], frame=360)

A, B, C, D = (-6.7714, -4.2313), (6.7746, -4.2314), (6.7719, 4.2314), (-6.7742, 4.2313)
ink = metal("292e36")
navy = metal("202e49")
stone = "ebd6b6"
bronze = metal("49342f")


def return_trim(m, z, h, projection, color, run=13.54):
    # A single folded fascia, with the end of the Wythe run at the lot line.
    x, y = C
    m.prism([(x-.07, B[1]), (x+projection, B[1]),
             (x+projection, y+projection), (x-run, y+projection),
             (x-run, y-.07), (x-.07, y-.07)], z, z+h, color, bottom=True)


def apartments(m, wall, bays):
    length = wall.length
    for floor, z in enumerate((4.68, 8.04, 11.4)):
        wall.panel(length/2, z+1.63, length, .12, stone, .018)
        for i, s in enumerate(bays):
            pane = room_window(("526575", "435664", "62727b")[(floor+2*i)%3], *wall.pt(s, z))
            wall.box(s, z, .98, .09, 1.99, ink, .023)
            wall.panel(s, z+.075, .813, 1.84, pane, .079)
            wall.box(s, z+1.99, 1.23, .15, .22, stone, .048)
            wall.box(s, z-.135, 1.13, .23, .135, "c3ac92", .09)
            if m.detail:
                for dx in (-.55, .55):
                    wall.box(s+dx, z+1.63, .13, .12, .36, stone, .04)
                wall.panel(s, z+.98, .9, .066, ink, .098)
                wall.panel(s, z+1.84, .82, .08, "36404a", .1)
    # Paired brackets and recessed coffers below the projecting crown.
    for i in range(len(bays)):
        pitch = length/len(bays)
        mid = (i+.5)*pitch
        wall.box(mid, 14.38, pitch-.65, .11, .41, metal("67483a"), .17)
        for sign in (-1, 1):
            s = mid+sign*(pitch/2-.17)
            wall.box(s, 14, .16, .32, .98, bronze, .15)
            if m.detail:
                wall.box(s, 14.62, .21, .28, .32, metal("624539"), .33)
                wall.box(s, 14.13, .18, .13, .18, "805a42", .32)
        if m.detail:
            wall.box(mid, 14.45, pitch-.84, .08, .26, bronze, .22)
            wall.box(mid, 14.51, .13, .1, .13, "967358", .27)
            for j in range(5):
                wall.box(mid+(j-2)*(pitch-.86)/5, 14.86, .11, .16, .12, "92684d", .25)


def shop(m, w, n):
    w.box(4.23, .02, 8.43, .22, 3.58, navy, .07)
    n.box(.82, .035, 1.64, .2, 3.55, navy, .06)
    for wall, start, count, pitch in ((w, .2, 6, 1.13), (n, .2, 1, 1.33)):
        for i in range(count):
            s = start+(i+.5)*pitch
            wall.panel(s, .72, pitch-.075, 2.29, glass(("586d77","71818a","475c67")[i%3]), .2)
            if m.detail:
                wall.box(s, .67, pitch-.055, .08, .05, ink, .18)
                for j in range(5):
                    wall.panel(s+(j-2)*pitch/5, .15, .026, .5, "131d2d", .195)
    for i, (lo, hi) in enumerate(((.2,2.46),(2.46,4.72),(4.72,6.98),(6.98,8.12))):
        w.panel((lo+hi)/2, 3.09, hi-lo-.08, .44, glass("394956"), .2)
        if m.detail:
            w.box((lo+hi)/2, 3.42, .095, .1, .24, "ffdbac" if i%2 else "c1d4dd", .32)
    n.panel(.865, 3.09, 1.24, .44, glass("394956"), .2)
    w.box(7.55, .14, 1.1, .1, 2.87, "ed7835", .17)
    w.panel(7.55, .34, .84, 2.55, glass("425765"), .235)
    w.box(7.55, 0, 1.48, .59, .14, "987563", .27)
    if m.detail:
        w.box(8, .9, .042, .1, .88, ink, .26)
    m.column(6.93, 4.36, 0, .15, 3.6, navy, 12)
    for z, h, d, paint in ((3.59,.13,.48,ink),(3.72,.52,.42,navy),(4.24,.15,.55,ink),
                            (4.39,.045,.57,"8f8b81")):
        return_trim(m,z,h,d,paint,1.7)

    # Third Street shop openings and the separate residential entrance.
    for s, z, width in ((5.72,.3,1.04),(7.73,1.58,.88),(9.44,1.58,.88)):
        n.box(s, z, width, .12, 3.32-z, ink, .03)
        n.panel(s, z+.08, width-.15, 3.16-z, glass("465560"), .11)
        n.box(s, 3.32, width+.24, .16, .19, "b5937b", .055)
        n.box(s, z-.12, width+.18, .21, .12, "ad917d", .08)
        if m.detail:
            n.panel(s, 2.75, width-.1, .067, ink, .135)
            if z > 1:
                for j in range(-2,3):
                    n.panel(s+j*.14, z, .033, 3.31-z, ink, .145)
    n.box(12.27, 0, 1.6, .15, 3.32, "362e2c", .05)
    n.panel(12.27, .22, 1.16, 2.38, "543e34", .15)
    n.panel(12.27, 2.73, 1.16, .46, glass("34434c"), .15)
    for sign in (-1,1):
        s = 12.27+sign*.815
        n.box(s, 0, .2, .32, 3.26, bronze, .14)
        if m.detail:
            n.box(s, 3, .26, .46, .32, "705445", .22)
            n.panel(12.27+sign*.27, 1.16, .43, 1.27, glass("34424b"), .18)
    n.box(12.27, 3.32, 2.02, .61, .27, bronze, .27)
    n.box(12.27, 3.59, 2.18, .73, .095, "866d55", .33)
    n.box(12.27, 0, 1.45, .49, .19, "827770", .24)


def build(m):
    m.prism([A,B,C,D], 0, 15.54, brick("a74937"), cap="938e87")
    w, n = m.wall(B,C), m.wall(C,D)
    shop(m,w,n)
    for z,h,d,c in ((14.1,.14,.19,bronze),(14.24,.74,.17,metal("382825")),
                    (14.98,.16,.48,bronze),(15.14,.26,.39,metal("62463a")),
                    (15.4,.14,.53,bronze)):
        return_trim(m,z,h,d,c)
    apartments(m,w,(1.13,3.28,5.46,7.58))
    apartments(m,n,(.92,5.72,7.73,12.27))
    for s,z in ((5.72,11.4), (7.73,8.04), (.92,8.04)):
        n.box(s,z,.69,.48,.39,"c4b7a8",.22)
        if m.detail:
            n.panel(s,z+.065,.55,.25,metal("6a6760"),.48)
    # Low perimeter flashing, square access hood and pale roof light.
    for wall in m.walls([A,B,C,D]):
        wall.box(wall.length/2,15.54,wall.length-.17,.16,.17,"b5b1a7",-.09)
    m.box(-.94,-.68,15.54,2.13,1.59,.68,brick("805b4d"))
    m.box(-.94,-.68,16.22,2.23,1.69,.1,metal("686362"))
    m.box(2.32,-.24,15.54,1.48,1.31,.21,"665f59")
    m.box(2.32,-.24,15.75,1.28,1.11,.12,glass("c1cccc"))
    if m.detail:
        for dx in (-.22,.22):
            m.box(2.32+dx,-.24,15.87,.055,1.1,.04,"847f76")
    for x,y in ((-4.6,-2.7),(4.94,2.45),(4.65,-.9)):
        m.column(x,y,15.54,.14,.46,ink,8)
        m.column(x,y,16,.21,.08,"bbb4ab",8)
