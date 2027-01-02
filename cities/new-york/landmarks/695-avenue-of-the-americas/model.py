"""The Ehrich store, looking up Sixth from West 22nd."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Ehrich Brothers Department Store", group="building",
             at=[-73.99354529, 40.74271303], angle=-29,
             replace=[[0, 0, 5, 5]], view=[5, -4, 12, 18.65, 47, -23])

ivory = "e3d5bd"
high = "f6ebd4"
shadow = "b4a28a"
iron = metal("604c41")
frame = "857469"
slate = "54565b"
zinc = metal("a7adac")


def frontage(m, a, b, street, widths):
    wall = m.wall(a, b)
    length = wall.length
    close = m.detail
    south = street == 22
    east = street == 6
    # Lintels, sill courses, bracket bed and projecting crown.
    for z, depth, h, paint in [(6.44, .48, .31, iron), (11.47, .38, .26, shadow),
                                (16, .32, .2, ivory), (20.6, .49, .34, high),
                                (24.65, .55, .32, shadow), (25.49, 1.03, .41, high)]:
        wall.box(length/2, z, length, depth+.08, h, paint, depth/2-.04)
    if close:
        for z in (6.79, 11.77, 21.03, 25.35):
            wall.box(length/2, z, length, .73, .11, ivory, .32)

    offset = 0
    for i, weight in enumerate(widths):
        w = weight*length/sum(widths)
        c = offset+w/2
        red = south and i < 6
        stone = street == 23 and i >= 3
        face = "ad6049" if red else ("c8b8a4" if stone else ivory)
        edge = "ce8365" if red else high
        shop = "343335" if red or street == 23 else iron
        wall.panel(c, 6.75, w, 18.71, brick(face) if red else face, .045)
        wall.panel(c, .01, w, 6.42, shop, .06)
        door = (east and i in (1, 3, 5)) or (south and i in (4, 5, 7)) or (street == 23 and i == 1)
        wall.panel(c, .13 if door else .44, w-.7, 3.27 if door else 2.96,
                   glass("508587" if east or i == 8 else "434d51"), .12)
        wall.panel(c, 3.68, w-.72, 1.98, glass("716c63"), .12)
        if close:
            for j in range(1, 6):
                wall.panel(c+(j-3)*(w-.7)/6, .15, .085, 5.56, shop, .17)
            wall.panel(c, 4.68, w-.66, .083, shop, .18)
            wall.box(c, 3.42, w-.18, .36, .19, shop, .16)
            if door:
                for s in (c-.98, c+.98):
                    wall.box(s, .02, .12, .22, 3.35, iron, .1)
                wall.panel(c, 2.7, 2, .15, iron, .2)
            if east or (south and i >= 6):
                wall.panel(offset+.35, .45, .53, 2.8, "639692", .21)
                wall.panel(offset+.35, .61, .33, 2.47, "cda46b", .24)

        # Giant order through the third and fourth floors.
        if not stone:
            wall.box(offset+.34, 11.89, .68, .36, 8.62, edge, .15)
        if close:
            wall.box(offset+.34, 20.19, .82, .53, .32, face, .24)
            for delta in (-.16, 0, .16):
                wall.panel(offset+.34+delta, 12.3, .072, 7.6, face, .36)
            wall.box(c, 15.9, w-.69, .46, .18, edge, .2)
            for j in range(4 if not stone else 2):
                wall.box(offset+.28+j*w/(2 if stone else 4), 24.93,
                         .33, .85, .53, edge, .38)
        for floor, (z, h) in enumerate(((7.12, 4.04), (12.21, 3.53),
                                         (16.4, 3.96), (21.38, 3.03)), 2):
            count = (2 if floor == 5 else 1) if stone else (
                (4 if floor == 5 else 3) if south else (4 if floor == 5 else 2))
            step = (w-(.61 if stone else .84))/count
            span = step-(.39 if floor == 5 else .48)
            arch = floor >= 4 and not stone
            assert span > .6 and h > (span+.22)/2
            for j in range(count):
                s = c+(j-(count-1)/2)*step
                pane = room_window("425465" if (i+j+floor)%3 else "596572", *wall.pt(s, z))
                if close:
                    if arch:
                        wall.arch(s, z-.09, span+.22, h+.21, frame, .097, 8)
                    else:
                        wall.panel(s, z-.09, span+.22, h+.21, frame, .097)
                if arch:
                    wall.arch(s, z, span, h, pane, .14, 8 if close else 3)
                else:
                    wall.panel(s, z, span, h, pane, .14)
                if close:
                    if span > 2:
                        wall.panel(s, z, .116, h, frame, .19)
                    wall.panel(s, z+h-(span/2 if arch else .9), span, .119, frame, .22)
                    if floor != 4:
                        wall.panel(s, z+1.19, span, .078, frame, .23)
                    if arch:
                        wall.panel(s, z+h-.13, .21, .33, edge, .24)
                if j and floor == 4 and not south:
                    wall.box(s-step/2, 12, .24, .29, 8.45, edge, .116)
        offset += w

    if south:
        s = length*.602
        wall.box(s, 3.51, 16.1, 3.3, .28, metal("393837"), 1.6)
        if close:
            wall.box(s, 3.76, 16.16, .17, .15, frame, 3.21)
            for j in range(-3, 4):
                t = s+j*2.51
                m.beam(wall.pt(t, 3.84, 3.2), wall.pt(t, 6.4), .045, iron)
    if east:
        wall.box(1.17, 7.41, .37, 1.24, 10.84, "a54139", .61)


def roof(m):
    # West machinery gallery, elevator cores and service rooms.
    for x, y, w, d, top in [(-32.53, -16, 3.3, 20.46, 29.4),
                            (-17.32, -15.45, 6.1, 12.55, 29),
                            (11.9, -21.73, 5.4, 9, 29.3),
                            (-11.44, 30.92, 6.32, 5.94, 27.8),
                            (22.13, 23.95, 5.34, 3.54, 27.6)]:
        m.box(x, y, 25.9, w, d, top-25.9, "ada79a", top="dad7cd")
        if m.detail:
            side = m.wall((x-w/2,y-d/2),(x+w/2,y-d/2))
            for k in range(4):
                side.panel(w/2,26.16+k*.2,w*.62,.1,slate)
    m.prism([(2.8,-20.9),(5.94,-20.9),(5.94,-26.22),(9.13,-26.22),
             (9.13,-15.3),(3.32,-15.3),(3.32,-17),(2.8,-17)],25.9,27.3,slate,zinc)
    m.box(19,-16.69,25.9,19.2,19,.07,slate)
    m.box(-1,-19.4,25.9,5.2,11.4,1.12,zinc)
    m.box(6.9,16.2,25.9,33,1.63,1.42,zinc)
    m.box(-9.25,21.3,25.9,1.74,8.7,1.39,zinc)
    for x, y in [(-11,19),(-11,24),(15,-15),(25,-10),(25,-14),(25,-18)]:
        m.box(x,y,25.9,3.1,3.5,1.57,"888986",top="cbc7ba")
        if m.detail:
            m.column(x,y,27.47,1,.16,slate,8)
    for a,b in [((14,-21),(20,-21)),((20,-21),(23,-17)),((23,-17),(21,-12)),
                ((21,-12),(15,-12)),((-13,12),(13,12)),((13,12),(17,8)),((17,8),(21,8))]:
        run = m.wall(a,b)
        run.box(run.length/2,25.89,run.length+.21,1,1.1,"d2d3ca")
    # Timber tank set above the 22nd Street service core.
    m.column(7.5,-23.6,27.3,1.4,2.15,slate,12)
    m.column(7.5,-23.6,29.45,1.4,3.4,"947052",12)
    m.column(7.5,-23.6,32.85,1.4,.83,"bd986e",12,upper=.06)
    if m.detail:
        for z in (29.47,30.36,31.45,32.66):
            m.column(7.5,-23.6,z,1.415,.087,iron,12)
        for i in range(6):
            for x in (-2.05,.05):
                m.column(x,-24+i*1.83,27.02,.76,.19,slate,8)


def build(m):
    sw, se, ne = (-34.21,-26.275),(28.748,-26.266),(28.734,25.76)
    corner, right, left = (10.202,25.881),(10.196,33.915),(-16.553,33.906)
    # A single recessed light court with two different floor elevations.
    main = [sw,se,ne,corner,right,left,(-16.545,12),(.84,12),(.84,-.96),(-34.204,-.96)]
    m.prism(main,0,25.9,"c4b49f","dfdcd2")
    m.prism([(-34.204,-.96),(-14.08,-.96),(-14.08,12),(-16.545,12),
             (-16.542,4.265),(-34.205,4.262)],0,5.7,"927960","888682")
    m.box(-6.62,5.52,0,14.92,12.96,17.2,brick("986f5c"),top=slate)
    m.box(-10,6,17.2,4.65,6.24,1.2,"c3c4bb",top=glass("87999d"))
    for a,b in zip(main[6:9], main[7:10]):
        wall = m.wall(a,b)
        for j in range(int(wall.length/2.6)):
            for z in (18.2,22):
                s = 1.31+j*2.6
                wall.panel(s,z,1.24,2.23,room_window("49535a",*wall.pt(s,z)))
    frontage(m,sw,se,22,[1]*9)
    frontage(m,se,ne,6,[1]*7)
    frontage(m,right,left,23,[1]*3+[.52]*4)
    roof(m)
