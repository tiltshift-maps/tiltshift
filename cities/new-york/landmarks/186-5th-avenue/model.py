"""Hardenbergh's uptown telegraph office. X runs down 23rd toward Fifth."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Western Union Building, 186 Fifth Avenue",
             at=[-73.99001234, 40.7415295], angle=-29.01, group="building",
             replace=[[0, 0, 2, 2]], buildingCut=[[-15, 0, .54, 8.66]],
             view=[1, 1, 15, 19.68, 48, -101])

red = brick("b55640")
deep = brick("973f33")
clay = "cf7754"
stone = "bd9480"
shadow = "794942"
iron = metal("37343a")
slate = "514b53"
lead = metal("908989")
west, east, north = -15.275, 15.28, 4.344


def opening(m, wall, s, z, width, height, rise=0, divided=False, out=0):
    # Low segmental heads with a separate dressed surround.
    pane = room_window("435565", *wall.pt(s, z))
    def fill(w, bottom, spring, lift, color, depth):
        wall.panel(s, bottom, w, spring-bottom, color, depth)
        if lift:
            count = 8 if m.detail else 4
            def point(i):
                t = 1-2*i/count
                return wall.pt(s+t*w/2, spring+lift*(1-t*t), depth)
            for i in range(1, count):
                m.tri(point(0), point(i), point(i+1), color)

    spring = z+height-rise
    fill(width+.34, z-.1, spring+.16, rise, stone, out+.045)
    if m.detail:
        fill(width+.12, z-.05, spring+.06, rise, iron, out+.08)
    fill(width, z, spring, rise, pane, out+.12)
    if divided:
        wall.panel(s, z, .12, height, iron, out+.16)
    if m.detail:
        wall.panel(s, z+height*.43, width, .085, iron, out+.18)
        if rise > .35:
            wall.panel(s, spring-.08, width, .12, iron, out+.18)
        wall.box(s, z-.16, width+.38, .31, .13, shadow, out+.055)


def shop(m, wall, start, end, count, doors=False):
    c, w = (start+end)/2, end-start
    wall.box(c, 0, w, .28, 4.8, iron, .02)
    wall.box(c, 4.72, w+.18, .54, .16, iron, .065)
    step = w/count
    for j in range(count):
        s = start+(j+.5)*step
        door = doors and j == count-2
        wall.panel(s, .08 if door else .46, step-.09, 2.94 if door else 2.56,
                   glass("39464d" if door else "66838b"), .19)
        wall.panel(s, 3.13, step-.11, 1, glass("94a1a3"), .2)
        if m.detail:
            wall.box(s-step/2, .08, .075, .1, 4.12, iron, .215)
            if door:
                wall.panel(s, 0, .07, 3, iron, .25)
                for dx in (-.14, .14):
                    wall.box(s+dx, .85, .036, .07, 1.1, lead, .27)
            else:
                wall.panel(s, .12, step-.22, .22, slate, .2)
    if m.detail:
        for z in (.38, 3.04, 4.15):
            wall.box(c, z, w, .14, .085, iron, .23)


def courses(m, wall, length):
    for z, h, d, color in [(9.91,.21,.38,shadow), (22.38,.2,.34,shadow),
                            (26.48,.24,.48,shadow), (26.72,.29,.78,iron),
                            (27.01,.12,.87,lead)]:
        wall.box(length/2, z, length+.24, d, h, color, .08)
    if m.detail:
        for i in range(round(length/.48)):
            wall.box(.23+.48*i, 26.18, .2, .31, .32, clay, .085)


def street(m, w):
    shop(m, w, 0, 24.9, 12)
    courses(m, w, 25.9)
    for i in range(6):
        s = 2.26+4.22*i
        opening(m, w, s, 5, 2.76, 3.94, .7, True)
        opening(m, w, s, 22.83, 2.13, 2.68, .45, True)
        for dx in (-.79,.79):
            for z,h in [(10.39,3.13), (14.86,2.75), (18.87,2.68)]:
                opening(m, w, s+dx, z, 1.02, h, .2 if z < 12 else 0)
        w.panel(s, 9.24, 3.24, .62, clay, .07)
        if m.detail:
            for j in range(8):
                x = s+(j-3.5)*.38
                w.panel(x, 9.36, .24, .36, deep, .12)
                w.panel(x, 9.44, .14, .2, clay, .16)
            for z in (14,18.11,22):
                w.box(s, z, .19, .18, .22, iron, .065)
        if i < 5:
            p = s+2.11
            w.box(p, 4.88, 1.03, .24, 8.94, red, .075)
            w.box(p, 8.37, 1.2, .46, .19, stone, .1)
            for z in (11.1,23.08):
                w.panel(p, z, .93, 1.86, stone, .24)
                if m.detail:
                    w.box(p, z+1.86, 1.05, .38, .14, shadow, .13)
                    for j in range(4):
                        w.panel(p, z+.15+j*.41, .62 if j%2 else .38, .27, shadow, .28)
                        w.panel(p, z+.2+j*.41, .24, .15, clay, .32)

    # Narrow service bay and recessed-looking apartment portal.
    w.panel(26.93, 0, 3.32, 4.9, stone, .06)
    w.panel(26.93, 0, 2.56, 4.36, iron, .11)
    w.panel(26.93, .15, 2.13, 3.08, glass("485159"), .15)
    w.box(26.93, 4.68, 3.55, .54, .24, shadow, .15)
    w.box(26.93, 0, 2.63, .52, .14, stone, .18)
    for z,h in [(6.72,1.52),(10.39,3.13),(14.86,2.75),(18.87,2.68),(22.83,2.23)]:
        opening(m, w, 26.93, z, 1.93 if z<8 else 1.1, h, .16 if z==10.39 else 0, z<8)
    for z in (9.91,17.95,21.93,25.81):
        w.box(27, z, 2.88, .34, .18, shadow, .09)


def avenue(m, w):
    shop(m, w, 2.76, 9.434, 4, True)
    courses(m, w, 9.43)
    opening(m, w, 6.1, 5, 4.39, 3.95, 1.28, True)
    w.panel(6.1, 9.24, 6.53, .61, clay, .06)
    for z,h in [(5.02,3.25),(10.39,3.13),(14.86,2.75),(18.87,2.68),(22.83,2.68)]:
        opening(m, w, 1.68, z, 1.23, h, .23)
        if z>10:
            for s in (4.26,6.11,7.96):
                opening(m, w, s, z, 1.22, h, .23 if z<11 or z>22 else 0)
    for s in (4.17,6.09):
        opening(m, w, s, 27.27, 1.51, 1.94)

    # Stacked iron landings, stair flights and the attic return.
    for i,z in enumerate([4.88,10.16,14.53,18.56,22.56,27.15]):
        width = 6.34 if i==5 else 3.01
        w.box(width/2, z, width, 1.16, .12, iron, .61)
        w.box(width/2, z+1, width, .075, .075, iron, 1.17)
        for x in (.04,width-.04):
            w.box(x, z, .07, .08, 1, iron, 1.17)
        if m.detail:
            for j in range(1,round(width/.23)):
                w.panel(j*.23, z+.11, .037, .9, iron, 1.18)
        if i:
            for out in (.34, .98):
                m.beam(w.pt(.25, prev, out), w.pt(2.7, z, out), .061, iron, 4)
            if m.detail:
                for j in range(1,14):
                    w.box(.25+2.45*j/14, prev+(z-prev)*j/14, .21, .69, .05, iron, .66)
        prev = z


def roof(m):
    ridge = .34
    x0 = -10.57
    m.quad((east,north,27), (x0,north,27), (x0,ridge,31.6), (east,ridge,31.6), slate)
    m.quad((x0,-5.09,27), (east,-5.09,27), (east,ridge,31.6), (x0,ridge,31.6), slate)
    for x in (east,x0):
        ends = [(x,-5.09,27), (x,north,27)]
        m.tri(*(ends if x==east else ends[::-1]), (x,ridge,31.6), red)
        for y in (-5.09,north):
            m.beam((x,y,27), (x,ridge,31.6), .145, lead, 4)
    m.box(.14,-2.58,27,21.42,5,4.12,deep,top="c6bfb2")
    m.box(-12.92,-.37,26.9,4.71,9.44,4.5,deep,top="81797a")
    # Tall return, flue and plant at west end.
    m.box(-13.36,1.47,31.4,1.88,3.2,2.18,red,top=lead)
    m.box(-14.27,4.32,0,1.46,.43,31.48,red)
    for z in (4.8,26.2,31.48):
        m.box(-14.27,4.39,z,1.62,.52,.17,shadow)
    m.column(-14.27,3.77,0,1,33.45,red,8,phase=.3927)
    m.column(-14.27,3.77,33.45,1,.44,deep,8,phase=.3927)
    m.column(-14.27,3.77,33.89,.68,.11,iron,8)
    for x,y,z in [(-14,-3.68,31.4),(-12,-3.68,31.4),(-11.9,-1.48,31.4),
                  (-5.77,-2.5,31.12),(4.76,-2.5,31.12)]:
        m.box(x,y,z,1.52,1.64,.75,lead,top="aaa8a2")
        m.column(x,y,z+.75,.55,.09,iron,8)
        if m.detail:
            for dy in (-.25,0,.25):
                m.box(x,y+dy,z+.85,.9,.055,.055,lead)

    for i in range(6):
        x = east-2.26-i*4.22
        m.box(x,2.57,27.06,2.16,2.9,2.83,red)
        w = m.wall((x+1.08,4.02),(x-1.08,4.02))
        opening(m,w,1.08,27.39,1.13,2.11)
        m.tri((x+1.08,4.02,29.89),(x-1.08,4.02,29.89),(x,4.02,30.98),clay)
        for side in (-1,1):
            a = x+side*1.18
            panel = [(a,4.13,29.85),(a,.98,29.85),(x,.98,31.05),(x,4.13,31.05)]
            m.quad(*(panel if side<0 else panel[::-1]),lead)
            if m.detail:
                m.beam((a,4.13,29.85),(x,4.13,31.05),.072,iron,4)
                for j in range(7):
                    w.panel(1.08+side*.91,28+j*.26,.16,.125,shadow,.08)
        w.box(1.08,29.79,2.35,.29,.13,deep,.07)


def build(m):
    ring = [(west,-5.08),(-10.75,-5.11),(1.39,-5.09),(7.82,-5.10),
            (east,-5.09),(east,north),(west,north)]
    m.prism(ring,0,27,red)
    street(m,m.wall(ring[5],ring[6]))
    avenue(m,m.wall(ring[4],ring[5]))
    roof(m)
