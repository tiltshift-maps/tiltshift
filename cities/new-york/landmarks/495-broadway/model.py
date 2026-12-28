"""New Era Building. Local -Y faces Broadway, +Y faces Mercer."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="New Era Building", at=[-74.00006434, 40.72225574],
             angle=56.5057, group="building", replace=[[0, 0, 3, 3]],
             view=[0, -29, 18, 19.42, 52, -61])

F, R = -30.641, 30.642
plan = [(-7.477, F), (7.463, F), (7.477, R), (-7.463, R)]
limestone = ashlar("d8c2a4")
cream, carved, recess = "f4e4ca", "e7d3b6", "a58970"
copper, edge, oxide = metal("68aa98"), metal("9ccdb1"), metal("357469")
iron, bronze = metal("373337"), metal("65534a")
party = brick("89594c")


def build(m):
    m.prism(plan, 0, 27.65, party, cap=False)
    # The copper apron leans back above the arcade.
    upper = [(-7.477, F+2.18), (7.463, F+2.18), *plan[2:]]
    m.prism(plan, 27.65, 36.15, party, roof=upper, cap="c6c4bd")
    broadway(m)
    mansard(m)
    mercer(m)
    roof(m)


def broadway(m):
    wall = m.wall((-7.47, F), (7.47, F))
    def panel(x, z, w, h, color, depth):
        wall.panel(x+7.47, z, w, h, color, depth)

    def band(z, h, d, color):
        m.box(0, F-d/2, z, 14.93, d, h, color)

    panel(0, 0, 14.93, 5.8, "ae9984", .04)
    panel(0, 5.8, 14.93, 21.85, limestone, .04)
    band(5.51, .23, .48, bronze)
    band(5.74, .28, .67, cream)
    band(26.95, .42, .47, carved)
    band(27.37, .28, .74, cream)
    for x in (-6.81, -2.27, 2.27, 6.81):
        m.column(x, F+.015, 0, .64, 3.12, "978579", 12, upper=.57)
        m.column(x, F, 3.12, .64, .23, bronze, 12)
        m.box(x, F-.16, 6.02, 1.01, .43, 16.84, limestone)
        m.box(x, F-.12, 22.86, .69, .63, 4.09, carved)
        m.box(x, F-.29, 26.28, .87, .52, .41, cream)
        if m.detail:
            m.column(x, F, .03, .67, .23, bronze, 12)
            for s in (-.45, .45):
                panel(x+s, 6.22, .08, 16.47, cream, .41)
                for j in range(21):
                    panel(x+s, 6.5+j*.78, .16, .25, recess, .45)
            for j in range(6):
                panel(x, 23.02+j*.51, .25, .29, recess, .47)
            m.box(x, F-.37, 26.69, 1.06, .51, .26, cream)

    for i, x in enumerate((-4.54, 0, 4.54)):
        # Segmental shop heads, a separate lobby on the left and retail at right.
        wall.arch(x+7.47, .16, 3.42, 4.32, iron, .09)
        panel(x, .25, 3.32, 3.04, room_window("48555b", x, F, .25), .13)
        door = i != 1
        panel(x, 0, 3.31, .13 if door else .65, bronze, .18)
        for dx in (-.94, 0, .94):
            panel(x+dx, .15, .095, 3.13, iron, .19)
        m.box(x, F-.29, 3.14, 3.48, .64, .23, iron)
        if m.detail:
            for dx in (-.55, .55):
                panel(x+dx, 3.37, .08, .77, bronze, .17)
            if door:
                for dx in (-.13, .13):
                    panel(x+dx, 1, .05, .72, cream, .23)
        for j,z in enumerate((6.08, 10.42, 14.57, 18.72, 22.87)):
            h = (3.51, 3.32, 3.32, 3.32, 3.09)[j]
            pane = room_window("465661" if (i+j)%3 else "586976", x, F, z)
            if j == 4:
                wall.arch(x+7.47, z, 3.41, h, pane, .13, 14)
                # Radiating wedge stones surrounding the semicircular heads.
                def point(a, r):
                    return (x+r*cos(a), F-.245, z+h-1.705+r*sin(a))
                count = 17 if m.detail else 8
                for k in range(count):
                    a, b = k*pi/count, (k+1)*pi/count
                    m.quad(point(a,1.71), point(a,2.22), point(b,2.22),
                           point(b,1.71), cream if k%2 else carved)
                    if m.detail:
                        m.quad(point(a+.033,1.85), point(a+.05,2.11),
                               point(b-.05,2.11), point(b-.033,1.85), recess)
            else:
                panel(x, z, 3.46, h, pane, .13)
                m.box(x, F-.18, z+h, 3.53, .45, .82, carved)
                if m.detail:
                    for k in range(-1,2):
                        panel(x+k*1.08, z+h+.1, .91, .53, recess, .43)
                        panel(x+k*1.08, z+h+.16, .78, .42, cream, .46)
            m.box(x, F-.21, z-.14, 3.66, .63, .16, cream)
            panel(x, z, .14, h, iron, .18)
            panel(x, z+(1.38 if j==4 else h-.73), 3.42, .14, iron, .2)
            if m.detail:
                for s in (-1,1):
                    m.box(x+s*1.68,F-.19,z,.12,.24,h-(1.7 if j==4 else 0),bronze)
                    panel(x+s*1.86,z,.13,h-(1.7 if j==4 else 0),cream,.23)
    if m.detail:
        for k in range(-19,20):
            m.box(k*.37,F-.5,27.16,.21,.22,.21,cream)


def mansard(m):
    def face(x,z):
        return (x, F-.06+(z-27.65)*2.18/8.5, z)
    m.quad(face(-7.46,27.65),face(7.46,27.65),face(7.46,36.15),face(-7.46,36.15),copper)
    if m.detail:
        for k in range(-10,11):
            m.beam(face(k*.69,27.65),face(k*.69,36.15),.042,edge,4)
    for s in (-1,1):
        m.beam(face(s*6.43,27.65),face(s*5.18,35.73),.17,edge,8)
    for row,z in enumerate((27.7,31.31)):
        for k in (-1,0,1):
            x = k*(3.94 if not row else 3.65)
            w = (4.14 if not k else 2.53) if not row else (3.91 if not k else 1.38)
            h = (2.57 if k else 3.25) if not row else (2.15 if k else 2.4)
            y = F+(.73 if row else -.22)
            m.box(x,y+.67,z,w+.27,1.34,h,oxide)
            win = m.wall((x-w/2,y),(x+w/2,y))
            win.panel(w/2,z+.08,w,h-.23,room_window("34474f",x,y,z),.053)
            for s in (-1,1):
                m.box(x+s*w/2,y-.05,z,.15,.24,h,edge)
            if w>2:
                for j in range(1,3 if k else 4):
                    win.panel(w*j/(3 if k else 4),z+.08,.12,h-.2,iron,.11)
                win.panel(w/2,z+h-.79,w,.14,iron,.13)
            m.box(x,y+.49,z+h,w+.52,1.67,.2,edge)
            if m.detail and not k:
                for j in range(-7,8):
                    m.box(x+j*.26,y-.23,z+h-.23,.13,.21,.23,edge)
    for sign in (-1,1):
        peak = (0,F+.32,35.34)
        foot = (sign*2.47,F+.32,33.9)
        m.tri(foot,peak,(0,F+.32,33.9),oxide)
        m.beam(foot,peak,.118,edge,6)
        m.beam((sign*2.26,F-.38,30.97),(sign*5.45,F-.38,30.39),.11,edge,5)
    m.box(0,F+.31,34.4,.69,.42,.91,edge)
    m.box(0,F+1.57,35.4,11.06,1.02,.57,oxide)
    m.box(0,F+1.51,35.97,11.46,1.42,.36,edge)
    if m.detail:
        for j in range(-16,17):
            m.box(j*.33,F+1.04,35.51,.155,.43,.45,copper)
        for j in range(-6,7):
            m.column(j*.89,F+1.19,36.33,.18,.22,edge,8)


def mercer(m):
    wall = m.wall((7.47,R),(-7.47,R))
    wall.panel(7.47,0,14.92,36.14,brick("a36b55"),.05)
    for k in range(3):
        x = 7.47+4.62*(k-1)
        wall.panel(x,.22,4.01,4.66,glass("425359"),.14)
        for j in (-1,0,1):
            wall.panel(x+1.02*j,.22,.14,4.66,iron,.2)
        wall.box(x,4.87,4.43,.52,.35,bronze,.22)
        for j in range(7):
            z = 6.04+j*4.17
            for s in (-1,1):
                a = x+s*.96
                wall.panel(a,z,1.59,2.93,room_window("52616a",*wall.pt(a,z)),.12)
                wall.panel(a,z+1.83,1.6,.13,iron,.19)
                if m.detail:
                    wall.panel(a,z,.08,2.93,iron,.22)
                    wall.box(a,z+2.93,1.76,.22,.25,recess,.13)
            wall.box(x,z-.16,3.93,.41,.18,carved,.15)
    for k in range(4):
        wall.box(7.47+(k-1.5)*4.62,0,.52,.41,34.98,brick("895240"),.16)
    wall.box(7.47,34.97,14.93,.97,.41,bronze,.25)
    wall.box(7.47,35.38,14.93,.65,.77,recess,.16)


def roof(m):
    for x in (-7.35,7.35):
        m.box(x,1.09,36.15,.21,59.08,.25,"ccc4b9")
    m.box(0,30.52,36.15,14.46,.23,.25,"ccc4b9")
    pent = [(-7.47,-22.82),(-4.03,-22.82),(-4.03,-15.17),
            (-4.58,-15.17),(-4.58,-10.68),(-7.47,-10.68)]
    m.prism(pent,36.15,40,party,cap="bbb8ab")
    m.box(5.59,29.26,36.15,3.74,2.75,3.65,brick("916556"),top="e1dacf")
    # Cylindrical tank toward Mercer, with an open steel trestle.
    x,y = .72,18.7
    for i in (-1,1):
        for j in (-1,1):
            m.box(x+1.1*i,y+1.1*j,36.15,.22,.22,2.36,iron)
            if m.detail:
                m.beam((x+1.1*i,y+1.1*j,36.16),(x-1.1*i,y+1.1*j,38.5),.075,iron,4)
    m.column(x,y,38.47,1.87,.21,iron,16)
    m.column(x,y,38.68,1.77,3.42,"996e50",16)
    m.column(x,y,42.1,1.98,.83,metal("b39674"),16,upper=.05)
    if m.detail:
        for k in range(5):
            m.column(x,y,39+k*.69,1.8,.08,bronze,16,cap=False)
        for k in range(4):
            m.box(-5.7,-21+k*2.37,40,1.09,1.42,.2,"887e73")
        for k in range(3):
            m.box(-4.3,2+k*3,36.15,1.15,1.9,.49,"938e84",top="b7b6ae")
