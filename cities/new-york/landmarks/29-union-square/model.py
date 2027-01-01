"""Union Square West at E 16th. X follows the long street wall toward the park."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="27 Union Square West", at=[-73.99120008, 40.73652616],
             angle=-28.665028, group="building", replace=[[0, 0, 3, 3]],
             view=[8, 1, 9, 19.65, 59, -91])

# Keep the footprint dimensions in the tile's surveyed party-wall frame.
W, S = -21.21, -10.735
E, N = W + 43.604, S + 20.018
al = metal("d5d5c9")
dark = metal("42494c")
tile = brick("e0d6bf")
teal = "118d94"


def office(m, wall, park):
    # Fifteen equal lights on the square. On 16th, a single light precedes
    # the repeated groups of four with a narrow enamel panel between groups.
    if park:
        start, span = .43, wall.length - .86
        step = span / 15
        bays = [start + (i+.5)*step for i in range(15)]
        wall.panel(wall.length/2, 4.06, span, 13.88, teal, .04)
        for i in range(16):
            s = start+i*step
            if m.detail:
                wall.box(s, 4.05, .095, .18, 13.9, al, .14)
            else:
                wall.panel(s, 4.05, .105, 13.9, al, .19)
        wall.box(wall.length/2, 17.94, wall.length, .32, .36, al, .05)
    else:
        start, step = 3.45, 1.12
        span = step * 32.5
        bays = [start+step*.5] + [start+step*(2+4.5*g+i)
                                   for g in range(7) for i in range(4)]
    mid = start+span/2
    shades = ("526471", "617783", "455967", "738691", "506270", "98a3a2")
    for floor in range(4):
        z = 4.9 + 3.33*floor
        wall.panel(mid, z-.065, span, 1.93, dark, .065)
        if not park:
            for g in range(7):
                wall.panel(start+step*(1.25+4.5*g), z, .52, 1.8, "417569", .09)
        for i,s in enumerate(bays):
            k = (i*13 + floor*7 + i*i*3 + i*floor) % 17
            pane = room_window(shades[k%6], *wall.pt(s, z))
            wall.panel(s, z, step-.085, 1.8, pane, .10)
            if m.detail:
                if pane.kind == 66 and k in (1, 4, 7, 9):
                    drop = .48 if k < 6 else 1.27
                    wall.panel(s, z+1.8-drop, step-.10, drop, "c5c0ac", .13)
                if (park and (i,floor) in ((0,0),(6,1))) or (not park and floor==1 and i in (8,9,16)):
                    wall.box(s, z+.09, .69, .55, .46, al, .32)
                    wall.panel(s, z+.15, .56, .31, dark, .62)
        for rise in (-.075, 1.8):
            wall.box(mid, z+rise, span, .17, .075, al if park else dark, .08)
        if m.detail:
            wall.panel(mid, z+.86, span, .055, al if park else dark, .156)


def shop(wall, a, b, count, sill, head, door=-1):
    pitch = (b-a)/count
    wall.panel((a+b)/2, sill, b-a, head-sill, al, .135)
    for i in range(count):
        s = a + (i+.5)*pitch
        paint = room_window("56717b", *wall.pt(s, sill))
        if i == door:
            wall.box(s, .03, pitch, .22, head, dark, .09)
            wall.panel(s, .13, pitch-.15, 2.24, window("a0a797"), .23)
            wall.panel(s, 2.48, pitch-.15, head-2.56, glass("465966"), .23)
            wall.box(s+.29, .85, .04, .1, .55, al, .28)
        else:
            wall.panel(s, sill+.06, pitch-.07, head-sill-.12, paint, .17)


def stores(m, front, side):
    # Twin portals in a polished stone surround, cafe and wraparound bank.
    front.box(3.48, 0, 6.85, .23, 4.23, "444547", .0)
    front.box(3.48, 4.23, 6.9, .36, .12, al, .09)
    shop(front, .42, 2.84, 2, .1, 3.26)
    shop(front, 3.54, 6.55, 2, .04, 3.26, 0)
    shop(front, 7.12, 12.91, 5, .19, 3.13, 0)
    for wall, width, count in ((front, 6.74, 4), (side, 16.1, 9)):
        a = wall.length-width if wall is front else 0
        wall.box(a+width/2, 0, width, .17, 4.03, metal("57585a"), .02)
        wall.box(a+width/2, 3.05, width, .33, .98, dark, .07)
        shop(wall, a+.41, a+width-.4, count, .88, 3.03, count-1 if a else 0)
        wall.box(a+width/2, 4.03, width, .31, .065, al, .08)
    front.box(19.74, 3.04, .59, .75, 4.5, dark, .43)
    side.panel(18.75, 0, 5.1, 2.85, "517470", .07)
    shop(side, 16.7, 18.2, 1, .1, 2.62, 0)
    for i in range(5):
        side.box(18.76, 2.21+.14*i, 4.95, .16, .07, dark, .1)
    for a,b in ((21.7,29.8),(30.4,39.8)):
        shop(side, a, b, 6, .32, 2.93, 2)
        side.box((a+b)/2, 2.75, b-a, 1.19, .17, "54585b", .5)
        side.box((a+b)/2, 2.54, b-a, .08, .23, "454b4e", 1.05)
    side.panel(41.51, 0, 1.68, 2.7, dark, .07)


def roof(m):
    # Dogleg in the surveyed bulkhead behind the south party line.
    shaft = [(.04,S),(11.59,S),(11.6,-7.27),(6.66,-7.34),
             (6.64,-6),(-.02,-6.08)]
    m.prism(shaft, 18.3, 21.8, brick("968575"), "696966")
    m.wall(shaft[4], shaft[5]).panel(3, 18.44, 1.3, 2.38, dark)
    for x,y,w,d in ((W+.12,S+10,.24,20),(E-.12,S+10,.24,20),
                    (.59,N-.12,43,.24),(-10.6,S+.12,21,.24),(17,S+.12,10.2,.24)):
        m.box(x,y,18.3,w,d,.4,"b6aea0",top=al)
    # Service run, clustered condensers, and diagonal corner rack.
    m.box(-11, 5.73, 18.31, 19.7, .59, .49, metal("999992"))
    for x,y in [(-15,-7.9),(-12.65,-7.9),(-8.3,-3),(-8.3,-.45),
                (-5.5,1.1),(-5.5,3.65),(14,-4.4),(17,-4.4)]:
        m.box(x,y,18.3,1.91,2.26,1.13,metal("989993"),top="c2c2b7")
        if m.detail:
            m.column(x,y,19.43,.68,.09,dark,10)
            m.column(x,y,19.52,.17,.05,al,8)
    for i in range(3):
        m.box(17.32+i*1.59,7.89-1.54*i,18.3,2,1.05,1.15,al,-.77)
    if m.detail:
        for x in (2,6,10,14,18):
            m.column(x,-1.8,18.3,.24,.58,dark,8,cap=al)
        for y in (4.8,5.18):
            m.box(-12,y,18.31,16,.15,.16,dark)


def build(m):
    ring = [(W,S),(E,S),(E,N),(W,N)]
    m.prism(ring, 0, 18.3, tile, "bbb9ae")
    front, side = m.wall(ring[1], ring[2]), m.wall(ring[2], ring[3])
    office(m, front, True)
    office(m, side, False)
    stores(m, front, side)
    roof(m)
