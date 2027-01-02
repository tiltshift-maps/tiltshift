"""The Irving, looking into the block from East 17th Street."""
from math import pi, sin, cos
from art import brick, metal, glass, room_window

PLACE = dict(name="The Irving", at=[-73.98790183, 40.73590413], angle=150.93,
             group="building", replace=[[0, 0, 2, 2]],
             view=[0, -10.7, 7.6, 20.48, 35, -119], frame=320)

F = -10.918
stone, edge, shade = "a57964", "bf947b", "714d43"
iron, sash = metal("312d30"), "483735"


def build(m):
    ring = [(-3.004, F), (3.017, F), (2.987, 10.917), (-3.005, 10.917)]
    m.prism(ring, 0, 16.68, brick("896253"), cap="777577")
    front = m.wall((0, F), (3, F))
    rear = m.wall((0, 10.917), (-3, 10.917))
    front.panel(0, 0, 6.01, 5.04, stone, .018)
    front.panel(0, 5.04, 6.01, 11.58, brick("b45c47"), .018)

    def band(z, height, depth, paint):
        front.box(0, z, 5.99, depth+.04, height, paint, depth/2-.02)

    def pane(wall, x, z, width, height, arch=False):
        assert width > .18 and height > width/2+.18
        tint = room_window("425567", *wall.pt(x, z))
        draw = wall.arch if arch else wall.panel
        draw(x, z, width, height, sash, .055)
        draw(x, z+.07, width-.14, height-.14, tint, .085)
        wall.panel(x, z+height*.48, width-.07, .06, sash, .115)
        if m.detail:
            for side in (-1, 1):
                wall.box(x+side*(width/2-.03), z, .06, .12,
                         height-(width/2 if arch else 0), sash, .055)

    # Five stories above a partly exposed basement.
    for level, z in enumerate((5.42, 8.53, 11.32, 14.03)):
        for x in (-1.86, 0, 1.86):
            pane(front, x, z, .99, (2.1, 1.94, 1.84, 1.96)[level], level == 3)
            if level == 0:
                for side in (-1, 1):
                    front.box(x+side*.59, z-.04, .17, .19, 2.22, edge, .07)
                front.box(x, 7.6, 1.35, .22, .23, stone, .08)
                front.box(x, 7.83, 1.65, .31, .12, edge, .1)
            elif level < 3:
                top = z+(1.94 if level == 1 else 1.84)
                m.quad(*[front.pt(x+dx, top+dz, .072) for dx, dz in
                         ((-.49, 0), (.49, 0), (.65, .35), (-.65, .35))], stone)
                front.box(x, top-.035, .2, .24, .47, edge, .06)
                if level == 2:
                    front.box(x, z-.1, 1.22, .28, .1, shade, .1)
                    if m.detail:
                        for dx in (-.4, .4):
                            front.box(x+dx, z-.23, .09, .17, .13, edge, .06)
            else:
                spring = z+1.96-.495
                for i in range(12):
                    m.quad(*[front.pt(x+r*cos(t*pi/12), spring+r*sin(t*pi/12), .108)
                             for r, t in ((.51,i),(.71,i),(.71,i+1),(.51,i+1))], edge)
                front.box(x, 15.96, .18, .22, .32, stone, .09)
    for x in (-2.67, -.93, .93, 2.67):
        for z in (14.34, 14.83, 15.32):
            front.box(x, z, .62 if abs(x)>2 else .81, .18, .085, edge, .07)
        if m.detail:
            m.beam(front.pt(x, 16, .01), front.pt(x, 16, .13), .14, stone, 10)
    for s in (-1, 1):
        for i in range(17):
            front.panel(s*2.8, 8.55+i*.3, .35 if i%2 else .24, .258, stone, .09)
    for z, h, d, c in ((5.03,.2,.27,shade),(5.23,.19,.32,edge),
                       (8.13,.27,.15,stone),(8.4,.13,.24,edge),
                       (13.68,.16,.18,shade),(13.84,.19,.29,edge),
                       (16.29,.29,.24,shade),(16.58,.16,.51,stone),
                       (16.74,.14,.6,shade)):
        band(z,h,d,c)
    for i in range(9):
        front.box((i-4)*.68, 16.18, .19, .46, .4, stone, .22)
    if m.detail:
        for i in range(32):
            front.box((i-15.5)*.18, 13.75, .095, .21, .09, stone, .115)

    # Faceted bow with two angled lights and a stone balustrade.
    curve = [(-.66,F-.04),(-.38,F-.4),(1.11,F-.65),(2.60,F-.4),(2.91,F-.04)]
    bow = curve+[(2.91,F+.08),(-.66,F+.08)]
    m.prism(bow, 0, 5.02, stone)
    for a,b in zip(curve, curve[1:]):
        w = m.wall(a,b)
        mid = w.length/2
        for z,h,d,c in ((1.77,.13,.15,shade),(4.74,.28,.14,stone),
                        (5.02,.17,.24,shade),(5.19,.24,.33,edge),(5.93,.11,.25,stone)):
            w.box(mid,z,w.length+.035,d,h,c,.035)
        if w.length > 1:
            pane(w, mid, 1.94, 1.01, 2.37)
            w.panel(mid, .22, 1.09, .95, iron)
            for side in (-1, 1):
                w.box(mid+side*.59, 1.91, .14, .16, 2.51, edge, .05)
            w.box(mid,4.42,1.32,.18,.13,edge,.06)
            for i in range(0,6,1 if m.detail else 2):
                x,y = w.xy((i+1)*w.length/7)
                m.column(x,y,5.43,.054,.5,edge,6)
                if m.detail:
                    m.column(x,y,5.53,.085,.18,stone,6,upper=.057)
            if m.detail:
                for i in range(8):
                    w.box(.28+i*.135,.22,.032,.095,.96,metal("595051"),.065)
    for x,y in curve:
        m.box(x,y,5.41,.24,.24,.52,stone)
    m.cap(bow,5.4,"83665b")
    # Paired doors and raised stoop at the east end.
    door = -1.84
    front.panel(door,1.38,1.53,3.02,iron,.075)
    for dx in (-.32,.32):
        front.panel(door+dx,1.69,.48,1.84,glass("554643"),.109)
        if m.detail:
            front.box(door+dx*.36,2.28,.036,.09,.48,metal("cfaa70"),.13)
    front.panel(door,3.77,1.26,.44,glass("926c4d"),.111)
    for side in (-1,1):
        x = door+side*.91
        for z,h,width,d,c in ((1.36,.52,.41,.35,shade),(1.88,2.12,.29,.28,edge),
                              (4,.29,.39,.37,stone),(4.29,.48,.28,.35,edge)):
            front.box(x,z,width,d,h,c,.12)
        if m.detail:
            front.panel(x,2.04,.12,1.81,stone,.277)
    front.box(door,4.35,1.46,.31,.39,stone,.1)
    front.box(door,4.77,2.28,.44,.26,edge,.16)
    front.box(door,0,1.63,.72,1.4,stone,.34)
    for i in range(7):
        front.box(door,0,1.63,.29,1.225-.175*i,stone,.845+i*.29)
    for x in (door-.936,door+.936):
        last = None
        for i in range(10):
            y = .14+i*.273
            h = 1.83-max(0,i-2)*.17
            front.box(x,0,.24,.273,h,shade,y)
            p = front.pt(x,h+.56,y)
            m.beam(front.pt(x,h-.03,y),p,.028,iron,4)
            if last:
                m.beam(last,p,.037,iron,5)
            last = p
    front.box(1.06,.88,3.79,.08,.07,iron,2.06)
    for i in range(0,22,1 if m.detail else 3):
        front.box(-.58+i*.166,0,.045,.055,1.01,iron,2.06)

    for z in (1.45,5.45,8.55,11.36,14.03):
        for x in (-1.74,0,1.74):
            pane(rear,x,z,.91,1.79)
            if m.detail:
                rear.box(x,z-.1,1.1,.2,.1,stone,.06)

    for x in (-2.88,2.88):
        m.box(x,0,16.68,.2,21.82,.32,shade,top=edge)
    for y in (-10.77,10.77):
        m.box(0,y,16.68,5.56,.23,.32,shade,top=edge)
    m.box(1.39,2.17,16.68,2.41,4.12,1.78,"8e7568")
    m.box(1.39,2.17,18.46,2.59,4.29,.14,"999899")
    for y in (-5.3,7.37):
        m.box(1.59,y,16.68,1.65,2.74,.23,"504f53")
        m.box(1.59,y,16.91,1.46,2.55,.17,glass("889ea6"))
        if m.detail:
            for i in range(5):
                m.box(1.59,y+i*.53-1.06,17.08,1.49,.055,.05,iron)
    for y in (-8.3,-2.8,5.62):
        m.column(-2.47,y,16.68,.145,.73,metal("71645f"),8)
        m.column(-2.47,y,17.41,.2,.11,metal("a6a2a0"),8)
