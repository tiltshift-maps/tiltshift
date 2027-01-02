"""The former Lipton warehouse. Local +Y faces Franklin."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

E = 9.9426
F = 9.7268
W = -8.0841
A = (-13.2137, -1.7727)
B = (-5.4337, -5.2456)
C = (-.0833, -7.6341)
D = (.1767, -7.0512)
G = (8.718, -10.8641)
H = (9.9439, -8.116)
MAIN = [A, B, C, D, G, H, (9.9429, 5.876), (E, F), (W, F)]
WING = [B, (-7.5087, -9.8972), (-.6667, -12.9515), (1.4083, -8.2998), C]

PLACE = dict(name="149–151 Franklin Street", at=[-74.00775886, 40.71903283],
             angle=-7.05004, group="building", view=[1.25, 6.5, 16.5, 20.03, 44, 155], frame=420,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[A, (-12.63, -2.03), (-7.79, 8.85), (-8.474, 8.85)]])

sand = brick("d29974")
buff = ashlar("b2917e")
stone = ashlar("97857c")
iron = metal("88464a")
rim = metal("5a3936")
rail = metal("984f4b")
shadow = "392e30"
slate = "524d4b"


def facade(m, w):
    # Single opening over the vestibule, then two triple bays.
    groups = [(2.17, 2.02, 1), (7.10, 4.98, 3), (13.97, 5.62, 3)]
    piers = [(0, 1.16), (3.18, 4.61), (9.59, 11.16), (16.78, w.length)]
    for lo, hi in piers:
        x = (lo+hi)/2
        for z, top, paint in [(0, 1.97, stone), (1.97, 5.38, sand),
                              (5.38, 5.81, buff), (6.35, 7, stone),
                              (7, 14.03, sand), (14.03, 14.46, buff),
                              (15.4, 16, stone), (16, 22.04, sand),
                              (22.04, 22.41, buff), (23.18, 25.7, sand)]:
            w.box(x, z, hi-lo, .44, top-z, paint, .19)
        w.box(x, 23.25, (hi-lo)*.36, .18, 2.21, buff, .45)
    # Raised dock with two breaks for steps.
    for lo, hi in [(0, 1.23), (3.1, 6.03), (7.55, 17.99)]:
        w.box((lo+hi)/2, 0, hi-lo, 1.42, .69, shadow, .69)
        w.box((lo+hi)/2, .69, hi-lo, 1.52, .1, stone, .73)
    for x, width in [(2.165, 1.87), (6.79, 1.52)]:
        for i in range(4):
            depth = 1.45-i*.29
            w.box(x, i*.1975, width, depth, .1975, slate, depth/2)
    # Rounded portal, wood double leaf and fanlight.
    w.box(2.17, .79, 2.92, .55, 4.67, stone, .26)
    w.arch(2.17, .79, 2.26, 3.88, "642d26", .56, 16)
    for x in [1.64, 2.70]:
        w.panel(x, 1.47, .78, 1.97, glass("41383a"), .59)
        w.panel(x, .95, .78, .36, "903f29", .59)
    w.box(2.17, .79, .095, .15, 3.85, "a45339", .575)
    w.box(2.17, 3.46, 2.27, .17, .12, rim, .57)
    for r, t, color in [(1.13, .14, "715b50"), (1.27, .19, "c1a896")]:
        for i in range(16):
            def arc(k, radius):
                return w.pt(2.17+radius*cos(pi*k/16), 3.54+radius*sin(pi*k/16), .625)
            m.quad(arc(i,r), arc(i,r+t), arc(i+1,r+t), arc(i+1,r), color)
        for sign in (-1, 1):
            w.box(2.17+sign*(r+t/2), .79, t, .13, 2.75, color, .56)
    w.box(2.17, 5.05, 3.31, .28, .36, buff, .49)
    # Rolled stringcourses and bracketed crown.
    for z, h, depth, paint in [(5.46,.89,.53,iron), (14.46,.94,.46,sand),
                               (22.41,.77,.46,sand), (25.7,.76,.6,rim)]:
        w.box(9, z, 18, depth+.04, h, paint, depth/2-.02)
        w.box(9, z+h-.14, 18.02, depth+.28, .14, slate, depth/2+.05)
        if m.detail:
            w.box(9, z+.04, 18, depth+.16, .09, rim, depth/2+.03)
            for i in range(42):
                w.box(.26+i*.426, z+h-.36, .16, .18, .22, rim, depth+.075)
    for g, (x, width, count) in enumerate(groups):
        pitch = width/count
        if g:
            w.box(x, .79, width, .18, 4.67, shadow, .065)
        for level, (z, top) in enumerate([(.86,5.32),(6.35,9.98),(10.96,14.03),
                                          (15.4,18.51),(19.43,22.04),(23.18,25.7)]):
            if not level and not g:
                continue
            if level:
                w.box(x, z, width, .15, top-z, shadow, .05)
            for j in range(count):
                s = x+(j-1)*pitch if g else x
                pane = room_window(["455059","38424a","52606a"][(j+level+g)%3], *w.pt(s,z))
                w.panel(s, z+.08, pitch-.14, top-z-.16, pane, .17)
                if j:
                    w.box(s-pitch/2, z, .18, .36, top-z, iron, .16)
                # Divided sash has a heavy meeting rail and fine central bar.
                w.box(s, z+.56*(top-z), pitch-.12, .15, .085, rim, .18)
                if m.detail:
                    w.box(s, z+.04, .043, .147, top-z-.08, shadow, .17)
                    for sign in (-1,1):
                        w.box(s+sign*(pitch/2-.095), z, .052, .16, top-z, iron, .199)
            if level in (1,3):
                height = .98 if level == 1 else .92
                w.box(x, top, width, .35, height, iron, .14)
                for j in range(count):
                    s = x+(j-1)*pitch if g else x
                    w.panel(s, top+.13, pitch-.19, height-.26, rim, .33)
                    if m.detail:
                        w.box(s, top+.085, pitch-.11, .09, .07, buff, .315)
                        for sign in (-1,1):
                            for k in range(4):
                                def diamond(i):
                                    return w.pt(s+sign*.33+.3*cos(i*pi/2), top+height/2+.26*sin(i*pi/2), .36)
                                m.wire(diamond(k), diamond(k+1), .033, "b07361")
                w.box(x, top+height-.1, width, .46, .1, rim, .19)


def escape(m, w):
    levels = [6.37, 10.97, 15.41, 19.44, 23.2]
    def bar(a,b,r=.032):
        m.wire(w.pt(*a), w.pt(*b), r, "934649")
    for i,z in enumerate(levels):
        w.box(14.5,z-.125,4.14,1.47,.125,rim,.735)
        for y in [z+.98,z+.17]:
            bar((12.45,y,1.44),(16.55,y,1.44),.046)
            for s in [12.45,16.55]:
                bar((s,y,.14),(s,y,1.44))
        n = 24 if m.detail else 10
        for j in range(n+1):
            s = 12.45+4.1*j/n
            bar((s,z,1.44),(s,z+.98,1.44))
        for s in [12.5,16.5]:
            bar((s,z-.11,1.43),(s,z-.84,.12),.048)
        if i:
            base = levels[i-1]
            for y in [.64,1.28]:
                bar((13,base,y),(15.65,z,y),.06)
            for k in range(1,13):
                f=k/13
                bar((13+2.65*f,base+(z-base)*f,.64),(13+2.65*f,base+(z-base)*f,1.28),.044)
    for s in [12.55,13.08]:
        bar((s,23.2,.84),(s,27,.84))
        bar((s,27,.84),(s,26.4,.13))
    for i in range(12):
        bar((12.55,23.43+i*.3,.84),(13.08,23.43+i*.3,.84))


def build(m):
    masonry = brick("956859")
    # Omit the shared wall below the rear extension roof.
    for i, wall in enumerate(m.walls(MAIN)):
        low = 14.6 if i == 1 else 0
        wall.panel(wall.length/2, low, wall.length, 25.8-low, sand if i==7 else masonry, 0)
    m.cap(MAIN,25.8,"616654")
    for a,b in zip(WING,WING[1:]):
        w = m.wall(a,b)
        w.panel(w.length/2,0,w.length,14.6,masonry,0)
    m.cap(WING,14.6,slate)
    front = m.wall((E,F),(W,F))
    facade(m,front)
    escape(m,front)
    for a,b,n in [(A,C,7),(D,G,4),(WING[1],WING[2],3)]:
        wall = m.wall(a,b)
        for row,z in enumerate([2.1,6.95,11.52,16,20,23.55]):
            if (n==3 and row>2):
                continue
            for j in range(n):
                if n==7 and j>=4 and row<3:
                    continue
                s = wall.length*(j+.5)/n
                h = 2.17 if row<5 else 1.65
                wall.box(s,z,1.34,.13,h,shadow,.04)
                wall.panel(s,z+.11,1.13,h-.21,room_window("41505a",*wall.pt(s,z)),.122)
                if m.detail:
                    wall.box(s,z-.08,1.53,.23,.12,stone,.09)
                    wall.box(s,z+h*.55,1.23,.12,.08,rim,.104)
    # Roof curb, two east housings and skew central lantern.
    for wall in m.walls(MAIN):
        wall.box(wall.length/2,25.8,wall.length,.24,.58,slate,-.12)
    m.box(8.31,4.73,25.8,3.18,3.6,4.5,buff,top="e3d7bf")
    m.box(8.69,-.03,25.8,2.43,5.87,2.4,stone,top="d6cabc")
    m.box(8.65,.14,28.2,1.49,4.56,.23,slate)
    for y in [-1.08,.24,1.5]:
        m.box(8.6,y,28.43,1.14,1.09,.66,metal("aba499"))
        m.column(8.6,y,29.09,.38,.06,slate,10)
    light = m.wall((-6.81,-2.66),(0,-5.72))
    light.box(3.73,25.8,7.46,4.5,1.44,stone,-2.25)
    light.box(3.73,27.24,7.25,4.3,.36,glass("777777"),-2.25)
    if m.detail:
        for i in range(7):
            light.box(.31+i*1.14,27.24,.09,4.39,.44,slate,-2.25)
        for j in range(11):
            for d in [5.05, 5.69]:
                light.box(.52+j*.64,25.8,.49,.47,.055,"ae9f90",-d)
        for wall in [m.wall(A,B),m.wall(D,G),m.wall((W,F),A)]:
            for j in range(int(wall.length)-2):
                for d in [.74,1.36]:
                    wall.box(j+1.5,25.8,.52,.48,.055,"ae9f90",-d)
