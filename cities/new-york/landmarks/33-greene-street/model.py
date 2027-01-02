"""Grand and Greene. Local +x follows Grand towards Greene."""
from art import glass, room_window, brick

PLACE = dict(name="33–35 Greene Street", at=[-74.00232414, 40.72187238],
             angle=-33.117112, group="building", replace=[[0, 0, 3, 3]],
             view=[4, -3, 11, 19.54, 54, -13], frame=420)

S, N, E = -9.797, 10.06, 14.866
# West edge of the 5zhs ring (-15.648 to -15.650) fitted to command 125.
W = -15.02
COURT = -.121
IVORY, LIGHT, SHADE = "e4ddc9", "fff5dd", "ada99d"
IRON = "c7c3b4"
LEVELS = (0, 5.4, 10.05, 14.29, 18.32, 21.96)


def frontage(m, f, count, doors):
    length = f.length
    step = (length-.72)/count
    assert step > 2.2
    for row, (base, end) in enumerate(zip(LEVELS, LEVELS[1:])):
        top = end-.59
        for i in range(count):
            s = .36+step*(i+.5)
            door = row == 0 and i in doors
            sill = .14 if door else base + (.78 if row == 0 else .48)
            width = step - (.95 if row == 4 else .69)
            h = top-sill
            assert width > 1 and h > 2
            tone = ("475861", "546771", "384954", "66777b")[(row*3+i+i//3)%4]
            pane = room_window(tone, *f.pt(s, sill))
            f.panel(s, sill, width, h, pane, .04)
            if m.detail:
                # Deep jambs and two-over-two sash, shorter attic openings.
                for side in (-1, 1):
                    f.box(s+side*(width/2+.055), sill, .11, .2, h, LIGHT, .085)
                f.box(s, sill-.11, width+.28, .27, .11, IVORY, .09)
                f.panel(s, top, width+.24, .11, SHADE, .125)
                if row or door:
                    f.panel(s, sill, .06 if row else .105, h, IVORY, .085)
                else:
                    f.box(s, .28, width-.2, .1, .32, IRON, .015)
                bar = top-.78 if not row else sill+h*.51
                f.panel(s, bar, width, .09, LIGHT, .115)
                if door:
                    f.box(s, .16, width, .15, .37, SHADE, .065)
                    for side in (-1, 1):
                        f.box(s+side*.14, 1.05, .045, .16, .48, "987447", .09)
            else:
                f.panel(s, top-.78 if not row else sill+h*.51, width, .1, IVORY, .075)

        for i in range(count+1):
            s = .36+i*step
            height = end-base-.43
            if i in (0, 2, count-2, count):
                f.box(s, base, .64, .38, height, IVORY, .14)
                if m.detail:
                    for z, h in ((base+.22, .72), (base+1.3, height-1.56)):
                        f.panel(s, z, .39, h, SHADE, .355)
                        f.panel(s, z+.06, .3, h-.12, LIGHT, .385)
                    f.box(s, base+1.03, .69, .48, .14, LIGHT, .17)
            elif row != 4:
                if m.detail:
                    x, y = f.xy(s, .16)
                    m.column(x, y, base+.27, .215, height-.53, LIGHT, 6, upper=.176)
                    f.box(s, base, .52, .48, .27, IVORY, .14)
                    if row < 3:
                        f.box(s, base+1.28, .435, .44, .09, IVORY, .16)
                    m.column(x, y, base+height-.26, .18, .19, IVORY, 6, upper=.3)
                    f.box(s, base+height-.07, .58, .5, .07, LIGHT, .14)
                else:
                    f.box(s, base, .39, .38, height, LIGHT, .14)

    if m.detail:
        for i in range(2*count):
            s = (i+.5)*length/(2*count)
            f.box(s, 22, .21, .36, .89, IVORY, .15)
            f.box(s, 22.52, .29, .72, .37, LIGHT, .32)



def escape(m):
    # Stairs outside the landing rail, alternating direction at each level.
    def wire(a, b, radius=.026):
        m.wire(a, b, radius, LIGHT)

    x = E+1.52
    for j, z in enumerate(LEVELS[1:5]):
        m.box(E+.73, 0, z-.13, 1.6, 5.12, .13, IRON)
        for y in (-2.5, 2.5):
            wire((E, y, z-.97), (x, y, z), .058)
            wire((E, y, z+.97), (x, y, z+.97), .043)
            for k in range(1, 6 if m.detail else 2):
                u = E+1.52*k/(5 if m.detail else 1)
                wire((u, y, z), (u, y, z+.97))
        wire((x, -2.5, z+.97), (x, 2.5, z+.97), .046)
        n = 24 if m.detail else 6
        for k in range(1, n):
            y = -2.5+5*k/n
            wire((x, y, z), (x, y, z+.97))
        if j == 3:
            break
        rise = LEVELS[j+2]-z
        a = -1.92 if j%2 == 0 else 1.92
        for u in (x-.04, x+.56):
            wire((u, a, z), (u, -a, z+rise), .075)
            wire((u, a, z+.92), (u, -a, z+rise+.92), .04)
            for k in range(5):
                p = a*(1-k/2)
                t = z+rise*k/4
                wire((u, p, t), (u, p, t+.92))
        for k in range(17 if m.detail else 9):
            r = k/(16 if m.detail else 8)
            y = a*(1-2*r)
            wire((x-.04, y, z+r*rise), (x+.56, y, z+r*rise), .05)


def roof(m):
    # Registered lift housing and lower court, then estimated terrace fixtures.
    m.box(-12.86, -4.43, 23.2, 4.31, 2.61, 2.8, "958d81", top="c2bcb0")
    m.box(-10.69, -4.37, 23.2, .09, 1, 2.13, "575955")
    m.box(-3.6, .45, 23.2, 10.4, 14.9, .23, "a8a19a")
    m.box(-3.5, .2, 23.43, 3.5, 2.48, .34, "555b5d", top=glass("334852"))
    m.box(-5.6, 6.45, 23.43, 5.5, 2.8, 2.2, "777779", top="939294")
    m.box(5.3, 4.7, 23.2, 6.2, 8.9, .45, "99988e", top="d8d2c5")
    for x in (-5.3, -3.6, -1.9):
        m.box(x, -2.95, 23.43, .73, 1.95, .31, "636568")
    for x in (-8.36, 1.16):
        for y in (-4.7, -.8, 3.1):
            m.box(x, y, 23.43, .62, 3.5, .61, "535457", top="777853")
    for y in (S+.13, N-.13):
        start = W+.1 if y < 0 else -10.7
        m.box((start+E)/2, y, 23.2, E-start, .24, .24, IRON)
    m.box(E-.13, .13, 23.2, .24, N-S-.5, .24, IRON)
    if m.detail:
        for i in range(5):
            m.box(2.62+i*1.34, 4.7, 23.65, .055, 8.8, .07, "bab7ac")
        for y in (-.94, 1.34):
            m.box(-3.5, y, 23.77, 3.42, .08, .06, IRON)
        for x in (-5.17, -4.05, -2.95, -1.83):
            m.box(x, .2, 23.77, .065, 2.34, .08, "85858a")


def build(m):
    main = [(W,S), (E,S), (E,N), (-10.77,N), (-10.78,COURT), (-15.06,COURT)]
    m.prism(main, 0, 23.2, IVORY, cap="c9c5bb")
    m.prism([(-14.081,COURT), (-10.78,COURT), (-10.77,N), (-14.083,N)],
            0, 3.2, brick("927465"), cap="787771")
    frontage(m, m.wall(main[0], main[1]), 12, (4, 10))
    frontage(m, m.wall(main[1], main[2]), 8, (3, 6))
    # Continuous mitred cast-iron courses turn the exposed corner.
    def course(z, h, d, color):
        m.prism([(W,S-d), (E+d,S-d), (E+d,N), (E-.04,N),
                 (E-.04,S+.04), (W,S+.04)], z, z+h, color, bottom=True)

    for z in LEVELS[1:]:
        course(z-.43, .23, .38, IRON)
        course(z-.20, .2, .49, LIGHT)
        if m.detail:
            course(z-.53, .1, .33, SHADE)
            course(z-.25, .05, .43, IVORY)
    course(22.89, .24, .86, SHADE)
    course(23.13, .23, .95, LIGHT)
    # Blue canopy over the Grand Street entrance.
    m.box(W+.36+4.5*(E-W-.72)/12, S-.53, 3.34, 2.04, 1.16, .17, "354863")
    escape(m)
    roof(m)
