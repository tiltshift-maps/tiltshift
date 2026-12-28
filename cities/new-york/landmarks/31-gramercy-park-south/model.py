"""Detached studio brownstone. Park South is the positive Y end."""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="31 Gramercy Park South", at=[-73.98513674, 40.73702258],
             angle=-28.56764, group="building", replace=[[0, 0, 2, 2]],
             view=[1.3, 2.4, 9.8, 20.25, 39, -141])

W, D = 3.6934, 9.884
IRON = metal("292630")
TRIM = "996955"
LIP = "c0957c"
COPING = metal("89837f")


def build(m):
    # Brownstone veneer and exposed common brick on the courts.
    ring = [(-W, -D), (W, -D), (W, D), (-W, D)]
    m.prism(ring, 0, 17.63, brick("af8070"), cap="66646a")
    front = m.wall(ring[2], ring[3])
    rear = m.wall(ring[0], ring[1])
    front.panel(W, 0, 2*W, 17.63, ashlar("b68873"), .026)
    front.panel(W, 0, 2*W, 2.93, "a47763", .045)
    front.box(W, 2.92, 2*W, .15, .09, LIP, .06)

    def sash(wall, s, z, width, height, style):
        parlor = style == "parlor"
        studio = style == "studio"
        pane = room_window("52626d" if style == "court" else "617482", *wall.pt(s, z))
        wall.panel(s, z-.07, width+.18, height+.17, IRON, .084)
        wall.panel(s, z, width, height, pane, .112)
        if m.detail:
            if not studio:
                for f in ([.25, .5, .75] if parlor else [.5]):
                    wall.panel(s, z+height*f-.028, width, .056, IRON, .144)
            for f in ([0] if parlor else [-.26, .26] if studio else []):
                wall.panel(s+width*f, z, .065, height, IRON, .145)
            wall.box(s, z-.14, width+.38, .24, .10, LIP, .115)
        if style in ("middle", "parlor"):
            span = width + (.89 if parlor else .56)
            wall.box(s, z+height+.1, span-.27, .19, .16, TRIM, .10)
            wall.box(s, z+height+.26, span, .38, .095, LIP, .19)
            if m.detail:
                wall.box(s, z+height+.19, span-.1, .31, .07, "795445", .16)

    for i, s in enumerate([1.31, W, 2*W-1.31]):
        if i < 2:
            sash(front, s, .57, .92, 1.67, "garden")
            if m.detail:
                for n in range(7):
                    front.panel(s+(n-3)*.14, .5, .033, 1.85, IRON, .18)
                for z in (3.21, 3.72):
                    front.box(s, z, 1.23, .06, .055, IRON, .27)
                for n in range(10):
                    front.panel(s+(n-4.5)*.13, 3.2, .036, .54, IRON, .27)
        sash(front, s, 3.29, 1.03, 3.34, "parlor")
        sash(front, s, 8.25, 1.01, 2.01, "middle")
        sash(front, s, 11.77, .99, 1.73, "middle")
    for s in (1.86, 2*W-1.86):
        sash(front, s, 14.93, 2.06, 1.28, "studio")

    # Frieze, deep projecting crown and four heavier consoles.
    for z, depth, h, paint in [(16.57,.22,.09,LIP),(16.66,.14,.56,TRIM),
                               (17.22,.7,.13,"765447"),(17.35,.8,.13,LIP),
                               (17.48,.85,.15,"845e4c")]:
        front.box(W,z,2*W,depth,h,paint,depth/2)
    for i in range(10):
        s = .33+i*(2*W-.66)/9
        big = i % 3 == 0
        front.box(s, 16.76 if big else 16.9, .25 if big else .17,
                  .48, .46 if big else .32, TRIM, .26)
        if m.detail:
            front.box(s,17.09,.32 if big else .25,.59,.13,LIP,.31)

    # Entrance at the west bay. Segmental canvas hood with two street posts.
    x = -2.38
    front.panel(W-x,.12,1.58,2.42,IRON,.09)
    front.panel(W-x,.77,.86,1.52,glass("3b4545"),.13)
    m.box(x,D+.49,0,2.02,.98,.15,"b39f8b")
    for dx in (-.63,.63):
        front.panel(W-x+dx,.42,.16,1.91,glass("526264"),.13)
    green = "19554c"
    for dx in (-1.04,1.04):
        m.column(x+dx,D+2.28,0,.04,3.03,metal("ada599"),6)
        m.box(x+dx,D+1.28,2.82,.045,2.56,.24,green)
    def hood(t, y):
        return (x-1.06*cos(t), D+y, 3.06+.55*sin(t))
    for i in range(12):
        a,b = pi*i/12,pi*(i+1)/12
        m.quad(hood(a,0),hood(b,0),hood(b,2.56),hood(a,2.56),green)
        u,v = hood(a,2.56), hood(b,2.56)
        m.quad((v[0],v[1],2.82),(u[0],u[1],2.82),u,v,green)

    if m.detail:
        for left,right,y1,y2 in [(-1.18,W,D+2.3,D+2.3), (W,W,D,D+2.3),
                                  (-W,-W,D,D+2.3)]:
            fence = m.wall((left,y1),(right,y2))
            length = fence.length
            fence.box(length/2,0,length,.19,.32,"ab9581")
            for z in (.43,1.58,1.72):
                fence.box(length/2,z,length,.055,.045,IRON)
            n = round(length/.155)
            for i in range(n+1):
                fence.box(i*length/n,.32,.035,.035,1.48,IRON)

    for j,(z,h) in enumerate([( .7,1.42),(3.85,2.29),(8.2,1.93),(11.66,1.78),(14.94,1.42)]):
        for s in (1.38, W, 6.01):
            sash(rear,s,z,1.04,h,"court")
        for side in (-1,1):
            wall = m.wall((side*W,-side*D),(side*W,side*D))
            for y in (-5.55, .47, 3.02):
                if j == 4 or (j == 0 and y > 0) or (y == 3.02 and j != 2):
                    continue
                sash(wall,D+side*y,z+.21,.73,1.18 if j == 3 else 1.39,"court")

    # Low perimeter coping, raised front studio and rear roof lantern.
    for side in (-1,1):
        m.box(side*(W-.1),0,17.63,.2,2*D,.27,COPING)
        m.box(0,side*(D-.1),17.63,2*W-.4,.2,.27,COPING)
    m.box(.46,4.82,17.63,4.27,5.67,1.48,"796e69")
    m.box(.46,4.82,19.11,4.41,5.81,.12,"545259")
    m.box(-.4,-1.9,17.63,4.85,2.67,.58,COPING)
    for i in range(6):
        m.box(-2.38+i*.79,-1.9,18.21,.71,2.42,.06,glass("567481"))
    m.box(.54,-6.54,17.63,3.04,3.16,.32,"514f52")
    for y in (-7.52,.89,3.81):
        m.box(-2.98,y,17.63,.65,.89,.8,brick("976954"))
        m.box(-2.98,y,18.43,.76,1,.12,"c7baab")
        if m.detail:
            m.column(-2.98,y,18.55,.21,.27,COPING,8)
