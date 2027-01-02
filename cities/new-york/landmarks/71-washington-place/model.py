"""71 Washington Place. The street is at negative local Y."""
from art import brick, glass, metal, room_window

PLACE = dict(name="71 Washington Place", group="building",
             at=[-73.99947789, 40.73205129], angle=-32.842856,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, -11, 10.6, 20.06, 43, 43])

W, F = 3.264, -12.9
cream = brick("eee5d2")
side = brick("b49a84")
stone = "f7ead1"
iron = metal("29282b")
zinc = metal("817f79")


def sash(wall, s, z, width, height, fine, columns=3, rows=4, pane=None):
    assert width > .20 and height > .20
    if pane is None:
        pane = room_window("486074", *wall.pt(s, z))
    wall.panel(s, z, width, height, iron, .035)
    wall.panel(s, z+.075, width-.14, height-.15, pane, .063)
    if fine:
        for i in range(1, columns):
            wall.panel(s+width*(i/columns-.5), z+.06, .027, height-.12, iron, .084)
        for i in range(1, rows):
            wall.panel(s, z+height*i/rows-.02, width-.10,
                       .052 if i*2 == rows else .025, iron, .095)


def entrance(m, front):
    for sign in (-1, 1):
        s = W+sign*2.32
        sash(front, s, .28, .84, 1.64, m.detail, 2, 3, glass("343335"))
        front.arch(s, 2.61, .83, 2.1, "b59e82", .03)
        front.arch(s+.045, 2.62, .72, 1.98, "d5c1a5", .054)
        front.box(s, 2.52, 1.04, .23, .09, stone, .09)
        if m.detail:
            front.box(W+sign*3.06, 5.28, .07, .23, .44, iron, .1)
    # Canted vestibule, carried up into the studio window
    def bow(a, b, depth):
        return [(-a, F), (-b, F-depth), (b, F-depth), (a, F)]
    m.prism(bow(1.59, .98, .58), 0, 2.54, stone)
    door = m.wall((-.98, F-.58), (.98, F-.58))
    for i in (0, 1):
        s = .58+i*.8
        sash(door, s, .02, .8, 2.33, m.detail, 2, 3, glass("392f30"))
        if m.detail:
            door.box(.92+i*.12, .96, .045, .09, .26, metal("b68c41"), .117)
    rim = bow(1.59, .98, .58)
    m.prism(rim, 2.54, 5.59, iron)
    for z, a, b, d, h in [(5.59,1.64,1,.65,.13), (5.72,1.72,1.04,.72,.08)]:
        m.prism(bow(a,b,d), z, z+h, iron, bottom=True)
    for j in range(3):
        wall = m.wall(rim[j], rim[j+1])
        count = 2 if j == 1 else 1
        width = wall.length/count
        for i in range(count):
            s = width*(i+.5)
            sash(wall, s, 2.58, width, 2.99, m.detail, 1, 3, glass("394149"))
            if m.detail:
                # Clip leaded diamonds to the individual lights
                span = width-.15
                for slope in (-1.45, 1.45):
                    for n in range(-3, 12):
                        base = n*.346
                        lo, hi = sorted((-base/slope, (2.81-base)/slope))
                        lo, hi = max(0,lo), min(span,hi)
                        if hi-lo > .025:
                            def end(t):
                                return wall.pt(i*width+.075+t, 2.67+base+slope*t, .079)
                            m.beam(end(lo), end(hi), .011, "97948b", 4)


def balcony(m):
    m.box(0, F-.365, 9.19, 2.62, .79, .19, stone)
    for x in (-1.05, 1.05):
        m.box(x, F-.21, 8.94, .24, .44, .25, "ddceb5")
        m.box(x, F-.14, 8.78, .19, .29, .16, stone)
    for z in (9.47, 10.31):
        m.box(0, F-.7, z, 2.46, .052, .05, iron)
        for x in (-1.20, 1.20):
            m.box(x, F-.35, z, .05, .66, .05, iron)
    count = 18 if m.detail else 6
    for i in range(count+1):
        m.box(-1.20+2.40*i/count, F-.70, 9.37, .036, .036, .96, iron)
    for x in (-1.20, 1.20):
        for d in ([.14,.28,.42,.56] if m.detail else [.14]):
            m.box(x, F-d, 9.37, .034, .034, .96, iron)


def build(m):
    # Stack the four survey terraces, including the lift-side dogleg.
    def slab(y, rear, z, top, paint, roof):
        m.prism([(-W,y),(W,y),(W,rear),(-W,rear)], z, top, paint, roof)
    slab(F,12.90,0,5,side,"908a7f")
    slab(F,5.20,5,13.7,side,"afa79a")
    m.prism([(-W,F),(W,F),(W,.90),(-1.30,.90),(-1.30,2.36),(-W,2.36)],
            13.7,19.35,side,"b3aba0")
    crown = [(-2.36,F),(2.36,F),(W,F+1.12),(W,-4.38),(-W,-4.38),(-W,F+1.12)]
    m.prism([*crown[:3],(W,.90),(-1.30,.90),(-1.30,2.36),(-W,2.36),crown[-1]],
            19.35,20.6,cream,"b3aba0")
    m.prism(crown,20.6,23.3,cream,"bbb8af")
    front = m.wall((-W,F),(W,F))
    front.panel(W,0,2*W,6.09,"e8d8be",.014)
    front.panel(W,6.09,2*W,13.26,cream,.014)
    entrance(m, front)
    for i, (z,h) in enumerate([(6.22,2.44),(9.37,2.16),(13.03,2.04)]):
        for x in (-2.09,0,2.09):
            sash(front,W+x,z,1.12,h,m.detail)
            if i==1 and x:
                front.box(W+x,z-.10,1.27,.20,.10,stone,.08)
    balcony(m)
    for z,d,h in [(2.38,.13,.15),(6.06,.20,.16),(12.94,.10,.09),
                  (15.56,.22,.14),(15.70,.42,.17),(15.87,.52,.09),(16.57,.17,.09)]:
        front.box(W,z,6.50,d,h,stone,d/2-.02)
    if m.detail:
        for i in range(37):
            front.box(W+(i-18)*.172,15.44,.09,.15,.12,"ede0ca",.07)
    for x,w in [(-2.21,1.45),(0,2.19),(2.21,1.45)]:
        sash(front,W+x,15.98,w,.56,m.detail,round(w*6),1,glass("36414a"))
    front.box(W,19.27,6.50,.16,.08,stone,.055)
    for j in [1,5]:
        corner = m.wall(crown[j],crown[(j+1)%6])
        sash(corner,corner.length/2,19.63,.9,2.52,m.detail,3,4)
    for i in range(3):
        sash(front,W+(i-1)*.89,19.63,.89,2.52,m.detail,3,4)
    front.box(W,19.52,2.86,.21,.11,stone,.08)
    front.box(W,23.15,4.72,.15,.15,stone,.03)
    # Garden and setback faces
    for y, levels, start, width, count in [
        (12.9,[.78],W,2*W,3),(5.2,[5.84,8.84,11.60],W,2*W,3),
        (.90,[14.55,17.89],W,4.564,2),(2.36,[14.55,17.89],-1.30,1.964,1),
        (-4.38,[21.05],W,2*W,3)]:
        wall = m.wall((start,y),(start-width,y))
        for z in levels:
            for i in range(count):
                s = (i+.5)*width/count
                sash(wall,s,z,1.18,1.66,m.detail,2,3)
                if m.detail:
                    wall.box(s,z-.09,1.32,.18,.09,"d9c7ae",.07)
    # Low curbs and mechanical housings
    for z,lo,hi in [(5,5.2,12.9),(13.7,2.36,5.2),(20.6,-4.38,.9),(23.3,-11.78,-4.38)]:
        for x in (-3.18,3.18):
            m.box(x,(lo+hi)/2,z,.15,hi-lo,.18,"d7c8b2")
        m.box(0,hi-.08,z,6.21,.16,.18,"d7c8b2")
    for x,y,z,w,d,h in [(-1.82,-5.93,23.3,1.72,2.2,.57),
                         (1.42,-7.35,23.3,1.24,1.8,.38),
                         (-2.12,-1.48,20.6,1.42,2.4,.86)]:
        m.box(x,y,z,w,d,h,zinc,top="dad5c9")
        if m.detail:
            for i in range(7):
                m.box(x,y+d*(i-3)*.114,z+h,w*.78,.075,.032,"605c56")
    m.column(3.06,-12.42,19.35,.118,4.57,zinc,10)
    m.column(3.06,-12.42,23.92,.166,.09,iron,10)
    for x in (-1.6,1.6):
        m.box(x,8.55,5,1.48,2.62,.18,iron,top=glass("708991"))
        if m.detail:
            for i in range(-2,3):
                m.box(x,8.55+i*.48,5.18,1.48,.055,.045,zinc)
