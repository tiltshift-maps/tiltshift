"""Robert Mook's double iron front and the loading side on Mercer."""
from art import brick, metal, glass, room_window

PLACE = dict(name="483–485 Broadway", group="building",
             at=[-74.00045323, 40.72180232], angle=57.073355,
             replace=[[0, 0, 1.6, 1.6]], view=[0, -28, 12, 20.12, 46, -65], frame=420)

ivory, pearl, sand = "e9ddc6", "fff2d9", "b8a68d"
oak, sash, rust = "774534", metal("453d39"), metal("80483c")
bays = [-6.23, -3.85, -1.47, 1.47, 3.85, 6.23]
floors = [(6.24, 4.21), (10.45, 3.95), (14.40, 3.64), (18.04, 3.43)]


def build(m):
    # Axes along the frontage and back toward Mercer. The intermediate
    # photogrammetric points lie on the straight runs to within a centimetre.
    m.prism([(-7.963, -30.402), (7.963, -30.398),
             (7.963, 30.403), (-7.963, 30.399)], 0, 21.8,
            brick("986555"), "bcb9ad")
    front = m.wall((0, -30.4), (1, -30.4))
    back = m.wall((0, 30.4), (-1, 30.4))

    def trim(wall, x, z, width, height, face, color, start=-.03):
        assert width > 0 and height > 0 and face > start
        if not m.detail and face <= .22:
            wall.panel(x, z, width, height, color, face)
            return
        wall.box(x, z, width, face-start, height, color, (face+start)/2)

    def iron(x, z, w, h, out, color=ivory, start=-.03):
        trim(front, x, z, w, h, out, color, start)

    iron(0, .01, 15.91, 21.88, .045, sand)
    # Pairs of three lights, separated by a stack of panelled piers.
    for level, (z, story) in enumerate(floors):
        h = story-.88
        for j, x in enumerate(bays):
            color = ("53616a", "65727a", "46545c")[(level+2*j) % 3]
            pane = room_window(color, *front.pt(x, z+.17))
            iron(x, z+.12, 1.99, h+.10, .10, sash)
            iron(x, z+.17, 1.86, h, .126, pane, .08)
            iron(x, z+.17+h*.49, 1.89, .065, .17, sash, .09)
            if m.detail:
                iron(x, z+.16, .043, h+.02, .159, sash, .095)
                iron(x, z+h+.23, 2.15, .11, .225, pearl)
                for side in (-1, 1):
                    iron(x+side*1.023, z+.135, .075, h+.063, .19)
        for x in (-5.04, -2.66, 2.66, 5.04):
            m.column(x, -30.57, z+.06, .224, story-.67, ivory,
                     12 if m.detail else 6, upper=.19)
            iron(x, z+story-.67, .54, .15, .45, pearl)
            if m.detail:
                for a, r, b in [(.09, .255, .115), (story-.83, .227, .085)]:
                    m.column(x, -30.57, z+a, r, b, pearl, 12)
        for x in (-7.48, 0, 7.48):
            iron(x, z+.05, .86, story-.42, .37)
            iron(x, z+story-.49, .93, .22, .48, pearl)
            if m.detail:
                iron(x, z+.23, .55, story-.88, .404, sand, .33)
                iron(x, z+.27, .44, story-.97, .433, ivory, .39)
                iron(x, z+story*.48, .20, .20, .469, pearl, .41)
        iron(0, z+story-.54, 15.84, .42, .323)
        iron(0, z-.13, 15.89, .26, .51, pearl)
        if m.detail:
            iron(0, z-.22, 15.86, .09, .42, sand)

    # Modillion cornice with seven consoles, the three pier heads breaking forward.
    iron(0, 21.42, 15.88, .86, .36)
    iron(0, 22.28, 15.91, .30, .83, pearl)
    for x in (-7.48, -5.04, -2.66, 0, 2.66, 5.04, 7.48):
        large = x == 0 or abs(x) > 7
        iron(x, 21.24, .45 if large else .34, 1.04, .72, pearl)
        if large:
            iron(x, 22.25, .88, .41, .926, ivory, .34)
        if m.detail:
            iron(x, 21.39, .12, .70, .76, sand, .64)
    for i in range(30):
        if m.detail:
            iron((i-14.5)*.492, 22.03, .192, .25, .754, ivory, .31)

    # Rustication and engaged columns below the shop fascia.
    iron(0, 5.16, 15.86, .86, .39)
    iron(0, 5.88, 15.85, .18, .59, pearl)
    for x in (-7.51, 0, 7.51):
        iron(x, 0, .78, 5.14, .38, sand)
        for i in range(11 if m.detail else 1):
            step = 4.84/(11 if m.detail else 1)
            iron(x, .08+i*step, .76, step-.036, .502, ivory, .29)
        iron(x, 4.92, .81, .93, .61, pearl)
    for x in (-5.04, -2.66, 2.66, 5.04):
        m.column(x, -30.61, .21, .30, 4.59, ivory, 14 if m.detail else 7, upper=.238)
        m.column(x, -30.61, 4.8, .25, .36, pearl, 10, upper=.39)
        iron(x, .03, .66, .31, .56)
        if m.detail:
            for dx in (-.195, 0, .195):
                m.column(x+dx, -30.88, 4.88, .05, .25, ivory, 6, upper=.106)
    for j, x in enumerate(bays):
        if j in (1, 5):
            iron(x, .02, 1.94, 4.98, .116, oak)
            iron(x, 3.61, 1.74, 1.25, .148, glass("384249"), .08)
            for dx in (-.443, .443):
                iron(x+dx, .62, .748, 2.74, .161, glass("344048"), .09)
                if m.detail:
                    iron(x+dx, 1.37, .66, .055, .216, "c49963", .13)
        else:
            iron(x, .06, 2.08, 1.16, .24)
            iron(x, 1.22, 1.87, 3.72, .131, room_window("485158", *front.pt(x, 1.22)))
            iron(x, 1.07, 2.09, .16, .34, pearl)
            if m.detail:
                iron(x, .24, 1.68, .63, .275, sand, .21)
                iron(x, .29, 1.56, .53, .30, ivory, .25)
            # Sloping cloth and drop valance.
            red = "c3423e"
            for s in (-1, 1):
                u = x+s*.96
                m.tri((u, -30.49, 3.78), (u, -31.5, 3.78), (u, -30.49, 4.92), red)
            m.quad((x-.96, -31.5, 3.78), (x+.96, -31.5, 3.78),
                   (x+.96, -30.49, 4.92), (x-.96, -30.49, 4.92), red)
            iron(x, 3.49, 1.92, .30, 1.12, red, 1.065)
    if m.detail:
        for i in range(31):
            iron((i-15)*.49, 5.72, .19, .16, .565, pearl, .36)

    # Mercer shutters and white hood mouldings, with a switching iron escape.
    def rear(x, z, w, h, out, paint=rust, start=-.04):
        trim(back, x, z, w, h, out, paint, start)

    rear(0, 5.45, 15.87, .59, .43)
    rear(0, 6.04, 15.9, .15, .52, sand)
    for j in range(6):
        x = (j-2.5)*2.51
        rear(x, .08, 2.08, 5.32, .08, "673f39" if j < 2 else "92534a")
        if m.detail:
            for k in range(14):
                rear(x, .33+k*.36, 2.02, .047, .115, rust, .05)
        for z, story in floors:
            rear(x, z+.19, 1.68, story-.87, .09, room_window("455355", *back.pt(x, z+.19)))
            rear(x, z+story-.68, 1.99, .24, .173, ivory)
            rear(x, z+.13, 1.84, .12, .18, sand)
            if m.detail:
                rear(x, z+story*.48, 1.74, .09, .14)
                for dx in (-.41, 0, .41):
                    rear(x+dx, z+.215, .045, story-.943, .123)
                for dx in (-1.038, 1.038):
                    rear(x+dx, z+story-.81, .19, .18, .136, ivory)
    for i in range(7):
        rear((i-3)*2.51, 0, .37, 5.45, .32)

    for i, (z, step) in enumerate(floors):
        x = -4.95 if i % 2 == 0 else 0
        rear(x, z, 5.16, .13, 1.27)
        rear(x, z+1.06, 5.16, .071, 1.27, rust, 1.18)
        n = 16 if m.detail else 4
        for j in range(n+1):
            rear(x-2.53+j*5.06/n, z+.12, .051, .96, 1.25, rust, 1.19)
        for dx in (-2.53, 2.53):
            rear(x+dx, z+1.06, .055, .06, 1.19)
        if i < 3:
            sign = 1 if i % 2 == 0 else -1
            for out in (.46, 1.09):
                m.beam(back.pt(x, z+.07, out), back.pt(x+4.95*sign, z+step+.07, out), .092, rust, 5)
            if m.detail:
                for k in range(1, 16):
                    rear(x+4.95*sign*k/16, z+step*k/16+.04, .29, .07, 1.13, rust, .42)

    roof(m)


def roof(m):
    zinc, felt = metal("827f76"), "bda68d"
    for x in (-7.84, 7.84):
        m.box(x, 0, 21.8, .23, 60.8, .43, zinc, bottom=False)
    m.box(0, 30.27, 21.8, 15.4, .25, .38, zinc, bottom=False)
    # Re-register the notched CityGML upper plane against the right wall.
    outline = [(3.97, -9.15), (7.963, -9.1), (7.963, 13.32), (4.02, 13.30),
               (4.02, 2.5), (2.75, 2.5), (2.8, -1.49), (3.98, -1.47)]
    m.prism(outline, 21.8, 26.4, brick("996e55"), felt)
    for x, y, w, d, h in [(1, -20, 6.4, 3.1, 1.8), (0, 19, 6, 1.9, 1.95),
                           (1.25, 7, 4.6, 5, 2.2), (1, -5.6, 4.7, 5.8, 1.5)]:
        m.box(x, y, 21.8, w, d, h, "907662", top=felt, bottom=False)
    # Long roof lantern, segmented glazing and the adjacent mechanical curb.
    m.box(-4.8, .4, 21.8, 4, 22, .52, zinc, bottom=False)
    m.box(-4.8, .4, 22.32, 3.72, 21.75, .17, glass("899e9b"), bottom=False)
    for j in range(15 if m.detail else 8):
        m.box(-4.8, -10.24+j*21.28/(14 if m.detail else 7), 22.49,
              3.75, .087, .08, "dad6c7", bottom=False)
    for x in (-5.9, -3.8):
        for y in (13, 15.2):
            m.box(x, y, 21.8, 1.9, 2, 1.1, zinc, bottom=False)
            if m.detail:
                m.column(x, y, 22.9, .68, .12, metal("45484a"), 10)
