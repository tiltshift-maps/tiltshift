"""Croisic Building. The long south elevation runs along West 26th."""
from math import pi, sin, cos
from art import ashlar, brick, glass, metal, rectangle, room_window, standing_seam

PLACE = dict(name="220 Fifth Avenue (Croisic Building)",
             at=[-73.988453377, 40.743738523], angle=-28.98127,
             group="building", replace=[[0, 0, 3, 3]],
             view=[0, 0, 43, 18.53, 53, -36])

# Packed roof perimeter in the frame of the footprint's long edge.
PLAN = [(-19.47, -8.57), (19.24, -8.56), (19.24, 8.09),
        (1.53, 8.07), (1.48, 5.97), (-19.47, 6)]
IVORY = 'f1e4ca'
SHADE = 'a79079'
SASH = '522f2e'
OXIDE = metal('81443d')
COPPER = standing_seam('65a59b')
RIB = metal('34665f')


def curve(w, s, z, width, height, rise, paint, out):
    """Segmental head over a rectangular light."""
    w.panel(s, z, width, height-rise, paint, out)
    spring = z+height-rise
    def edge(i):
        a = pi*i/8
        return w.pt(s+width*.5*cos(a), spring+rise*sin(a), out)
    for i in range(8):
        w.model.tri(w.pt(s, spring, out), edge(i), edge(i+1), paint)


def point(w, s, z, width, h, color, out):
    w.model.tri(w.pt(s-width/2, z, out), w.pt(s+width/2, z, out),
                w.pt(s, z+h, out), color)


def gable(w, s, z, width, height, out):
    # Fold the copper flashing back into the sloping roof.
    point(w, s, z, width, height, '98c6b6', out)
    a, b, c = (w.pt(s-width/2, z, out), w.pt(s+width/2, z, out),
               w.pt(s, z+height, out))
    back = w.pt(s, z+height, out-1.74)
    w.model.quad(a, c, back, w.pt(s-width/2, z, out-1.74), COPPER)
    w.model.quad(c, b, w.pt(s+width/2, z, out-1.74), back, COPPER)
    if w.model.detail:
        w.model.column(*w.xy(s, out), z+height-.14, .12, .55, RIB, 4, upper=.02)


def shops(w, fifth):
    near = w.model.detail
    pitch = w.length/(4 if fifth else 9)
    openings = [(.55, .73), (2, 1.65), (3.45, .73)] if fifth else [
        (i+.5, .69) for i in range(9)]
    for i, (pos, span) in enumerate(openings):
        s, width = pos*pitch, span*pitch
        entry = fifth and i == 2
        curve(w, s, .18, width, 8.7, .55, SASH, .045)
        curve(w, s, 5.52, width-.24, 3.18, .5,
              room_window('617681', *w.pt(s, 5.52)), .09)
        w.panel(s, .31, width-.21, 4.43, glass('344e56'), .09)
        w.box(s, 4.76, width+.06, .24, .69, '393438', .08)
        if near:
            for j in (-1, 1):
                w.panel(s+j*width*.21, .28, .11, 7.94, SASH, .14)
            w.panel(s, 3.4, width, .2, OXIDE, .15)
            w.panel(s, 7.63, width-.15, .11, SASH, .15)
        if entry:
            for side in (-1, 1):
                t = s+side*1.46
                w.box(t, 0, .47, .63, 5.63, IVORY, .25)
                w.box(t, 0, .54, .72, 1.37, SHADE, .26)
                point(w, t, 5.63, .63, .53, IVORY, .57)
            point(w, s, 4.53, 2.94, 1.29, IVORY, .35)
            point(w, s, 4.49, 2.38, 1, '293737', .4)
            w.panel(s, .04, 2.38, 4.48, glass('233942'), .38)
            w.panel(s, 2.98, 2.4, .24, metal('d2a059'), .42)
            w.panel(s, 0, .09, 2.98, 'b98d54', .43)


def elevation(w, bays):
    near = w.model.detail
    pitch = w.length/bays
    shops(w, bays == 4)
    for z, h, proj in [(9.37,.38,.32), (13.24,.31,.28), (53.31,.25,.34),
                       (57,.47,.47), (70.58,.22,.26), (74.04,.46,.5)]:
        w.box(w.length/2, z, w.length, proj+.05, h, IVORY, proj/2)
        if near:
            w.panel(w.length/2, z-.18, w.length, .17, SHADE, .09)
    for i in range(bays):
        s = (i+.5)*pitch
        tracery = bays == 9 and 2 <= i <= 6
        if tracery:
            w.panel(s, 13.6, 3.39, 39.66, 'ab9784', .04)
            for offset in (-1.67, 1.67):
                w.box(s+offset, 13.58, .25, .39, 39.67, IVORY, .14)
            curve(w, s, 50.05, 3.16, 3.15, 1.33, SASH, .09)
        # Paired office sash, including the two narrow transitional courses.
        for floor in range(14):
            z = [10.22, 54, 71.07][floor-11] if floor >= 11 else 14.2+floor*3.61
            h = 2.5 if floor < 13 else 2.45
            tint = room_window('536974', *w.pt(s, z))
            if near:
                w.panel(s, z-.14, 3.18, .16, SHADE, .2)
                if tracery and floor < 11:
                    w.panel(s, z-.7, 3.1, .44, 'd7c8b2', .1)
                    point(w, s, z-.71, .84, .45, IVORY, .15)
            for sign in (-1, 1):
                t = s+sign*.82
                if near:
                    w.panel(t, z-.05, 1.51, h+.14, SASH, .13)
                    w.panel(t, z+1.23, 1.36, .087, SASH, .23)
                w.panel(t, z, 1.32, h, tint, .18)
        # Three-storey arcade with red metal spandrels and a moulded archivolt.
        curve(w, s, 57.5, 3.57, 12.8, 1.79, SHADE, .1)
        curve(w, s, 57.5, 3.28, 12.6, 1.64, SASH, .14)
        for j in range(3):
            z = 57.73+3.9*j
            tint = room_window('516671', *w.pt(s, z))
            if j == 2:
                curve(w, s, z, 3, 4.41, 1.5, tint, .19)
            else:
                w.panel(s, z, 3, 3.04, tint, .19)
                w.panel(s, z+3.07, 3.24, .67, OXIDE, .24)
                if near:
                    w.box(s, z+3.66, 3.4, .43, .14, SASH, .24)
            if near:
                w.panel(s, z+1.65, 3.08, .1, SASH, .27)
        for sign in (-1, 1):
            w.panel(s+sign*.81, 57.55, .105, 12.08, SASH, .26)
        if near:
            w.box(s, 70.87, .24, .46, 3.16, IVORY, .19)
            w.box(s, 53.49, .22, .39, 3.51, IVORY, .16)
            for sign in (-1, 1):
                point(w, s+sign*1.41, 70.37, .69, -.72, IVORY, .31)
    for i in range(bays+1):
        s = max(.29, min(w.length-.29, i*pitch))
        w.box(s, 57.4, .58, .57, 11.42, IVORY, .23)
        if near:
            w.box(s, 57.42, .21, .69, 11.74, 'fff1d9', .31)
            for z in (10, 53.72, 68.38, 73.65):
                w.box(s, z, .74, .65, .32, IVORY, .24)
            for z in (57.57, 68.15, 74.25):
                w.box(s, z, .82, .77, .22, SHADE, .26)
                w.box(s, z+.22, .73, .68, .18, IVORY, .26)
            w.model.column(*w.xy(s,.3), 68.8, .26, 1.66, IVORY, 4, upper=.04)
            w.box(s, 9.78, .54, .4, 3.33, IVORY, .12)
        height = 2 if i in (0, bays) else 1.08
        w.model.column(*w.xy(s,.23), 74.47, .32, height, IVORY, 4, upper=.04)


def mansard(m, base, crown, fifth):
    x, y, width, depth = base
    a, b, u, v = crown
    m.prism(rectangle(*base), 74.5, 81.72, COPPER, '464543', rectangle(*crown))
    for k, wall in enumerate(m.walls(rectangle(*base))):
        if k == 2 or k == (3 if fifth else 1):
            continue
        inset = [(depth-v)/2+b-y, (width-u)/2+x-a, 0, (width-u)/2+a-x][k]
        for row, count in enumerate((3, 5) if k else (1, 2)):
            z = 74.76+3.57*row
            width_d = 1.36 if not row else .92
            h = 2.32 if not row else 1.82
            out = -.04-row*inset*.47
            for j in range(count):
                s = wall.length*(.5+(j-(count-1)/2)*.155)
                wall.box(s, z, width_d+.31, 1.27, h, RIB, out-.61)
                wall.panel(s, z+.12, width_d, h-.18,
                           room_window('3d5a60', *wall.pt(s, z)), out+.08)
                gable(wall, s, z+h, width_d+.62, 1.32-row*.62, out+.06)
                if m.detail:
                    point(wall, s, z+h, width_d+.1, .9-row*.51, RIB, out+.11)
                    wall.panel(s, z+.93, width_d, .09, RIB, out+.13)
    if m.detail:
        lower, upper = rectangle(*base), rectangle(*crown)
        for i in range(4):
            j = (i+1)%4
            for t in (.08, .25, .42, .58, .75, .92):
                def between(r):
                    return tuple(a*(1-t)+b*t for a, b in zip(r[i], r[j]))
                m.beam((*between(lower),74.5), (*between(upper),81.72), .054, RIB, 4)
    for wall in m.walls(rectangle(*crown)):
        wall.box(wall.length/2, 81.56, wall.length, .24, .24, RIB)
    if m.detail:
        for i in range(3):
            m.box(a, b+(i-1)*v*.29, 81.76, u*.79, v*.25, .04,
                  glass('768587') if fifth else '333337')


def build(m):
    m.prism(PLAN, 0, 74.5, brick('b09a84'), 'ac9e88')
    walls = list(m.walls(PLAN))
    for w, count in zip(walls, (9, 4)):
        for z, h, color in [(0, 13.55, ashlar('dedad1')), (13.55, 39.76, brick('e1cdb2')),
                            (53.31, 21.19, ashlar('e2d2ba'))]:
            w.panel(w.length/2, z, w.length, h, color, .019)
        elevation(w, count)

    # Secondary light openings above the low roof at 222. Leave west wall blind.
    for k, n in [(2, 7), (4, 8)]:
        w = walls[k]
        for i in range(n):
            s = (i+.5)*w.length/n
            for j in range(14):
                z = 24.9+j*3.54
                w.panel(s, z, 1.17, 2.16, room_window('50626a', *w.pt(s, z)), .07)
                if m.detail:
                    w.panel(s, z-.14, 1.44, .15, 'cfbfa5', .12)
                    w.panel(s, z+1.07, 1.18, .1, SASH, .14)

    mansard(m, (-15.12,-1.29,8.7,14.56), (-14.78,-.95,4.18,10.76), False)
    mansard(m, (14.69,-.235,9.1,16.65), (14.455,-.43,3.87,11.86), True)
    m.prism([(-10.77,-8.55), (10.14,-8.55), (10.14,-6.81), (-10.77,-6.81)],
            74.5, 78.4, COPPER, False,
            [(-10.77,-6.83), (10.14,-6.83), (10.14,-6.11), (-10.77,-6.11)])
    m.box(-.315,-6.46,78.38,21,.74,.12,RIB)
    for j in range(5):
        x = -.2+4.14*(j-2)
        m.box(x,-7.52,74.78,1.83,1.84,2.4,RIB)
        w = m.wall((x-1,-8.44),(x+1,-8.44))
        w.panel(1,74.96,1.48,2.03,room_window('465c66',x,-8.44,74.96))
        gable(w,1,77.18,2.04,1.02,.06)

    m.box(-9.49,3.24,74.5,3.1,5.42,2.4,'8b837a',top='dfd8c8')
    m.prism([(1.63,3.49),(3.07,3.49),(3.07,2.2),(5.95,2.2),
             (5.95,8.07),(1.53,8.07)],74.5,79.7,'ab9984','dbd3c1')
    m.prism([(5.95,2.94),(12.52,2.94),(12.52,5.5),(10.31,5.5),
             (10.31,8.07),(5.95,8.07)],74.5,81.8,'89766b','836156')
    for x in (-5.41,2.18):
        m.box(x,-2.7,74.5,4.45,1.65,.5,'776e63',top=glass('97a6a6'))
        if m.detail:
            for j in range(-3,4):
                m.box(x+j*.66,-2.7,75,.07,1.65,.08,IVORY)
    if m.detail:
        for x,y,z in [(-9.4,4,76.9),(4.4,4,79.7),(-3,3,74.5)]:
            m.box(x,y,z,1.86,1.94,.8,'bebbad')
            m.column(x,y,z+.8,.68,.18,'554f48',8)
