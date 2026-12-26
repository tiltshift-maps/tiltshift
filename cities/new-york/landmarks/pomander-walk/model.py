"""Pomander Walk, Manhattan. Local north follows the walk to West 95th."""
from math import cos, pi, sin
from art import ashlar, brick, glass, leaf, metal, pavers, shingle, warm

# Rectified NYC building footprints. Each run is in west-to-east or
# south-to-north order. Keep the narrow passages between the end houses.
WEST = [-24.2, -18.6, -12.4, -6.4, -.25, 5.85, 12.05, 17.95, 24]
EAST = [-24.2, -18.5, -12.4, -6.4, -.1, 5.85, 11.9, 18.1, 24.3]
# Address, left and right limits, rear wall, street wall, estimated grade, roof.
STREET = [
    (261, 8, 15, -24.3, -30.75, 1.2, 11.7),
    (263, .5, 8, -24.3, -30.75, 1, 11.2),
    (265, -8.45, -.75, -24.2, -30.75, .8, 11),
    (267, -15.5, -8.45, -24.2, -30.75, .5, 12.5),
    (260, 7.95, 14.6, 24.3, 30.7, -.5, 9.45),
    (262, .65, 7.95, 24.3, 30.7, -.75, 9.4),
    (264, -8.05, -1, 24, 30.7, -1, 8.8),
    (266, -15.5, -8.05, 24, 30.7, -1.25, 10.7),
    (270, -27.5, -18.4, 24.1, 30.7, -1.6, 8.5),
    (272, -37.35, -27.5, 24, 30.7, -2, 8.45),
    (274, -45.8, -37.35, 22.5, 30.65, -2.3, 7.85),
]
MASKS = [[(a+b)/2, (c+d)/2, b-a-.4, abs(d-c)-.4] for _, a,b,c,d,_,_ in STREET]
for side, edges in ((-1, WEST), (1, EAST)):
    for lo, hi in zip(edges, edges[1:]):
        MASKS.append([side*8.4, (lo+hi)/2, 10.5, hi-lo-.4])

PLACE = dict(name="Pomander Walk", at=[-73.97329843, 40.79400905], angle=-29,
             group="building", view=[0, -1, 4.2, 21.62, 70, 29], detail=68,
             anchor=[0, 0, 4], replace=MASKS)

CREAM = "f2e2c4"
RUSSET = brick("b46c50")
STONE = ashlar("9e998f")
IRON = metal("30393b")
SLATE = shingle("535760")
GLAZING = glass("3d5662")
TRIM = ["26584f", "984439", "336786", "493a36", "5a6752"]
WALK = 1.95


def sash(w, s, z, width, trim, key, h=1.52):
    if w.model.detail:
        w.panel(s, z-.11, width+.22, h+.22, trim, .09)
    w.panel(s, z, width, h, warm("ffd695") if key % 7 < 2 else GLAZING, .13)
    if w.model.detail:
        w.panel(s, z+.52*h, width, .075, "e2d2b3", .16)
        if width > 1.2:
            w.panel(s, z, .085, h, trim, .16)


def brace(w, a, b, low, high, trim):
    p = w.pt
    w.model.quad(p(a-.095, low, .065), p(a+.095, low, .065),
                 p(b+.095, high, .065), p(b-.095, high, .065), trim)


def timber(w, base, top, trim):
    width = w.length
    for z in (base, top-.16):
        w.panel(width/2, z, width, .16, trim, .045)
    for x in (.12, width/2, width-.12):
        w.panel(x, base, .16, top-base, trim, .05)
    if w.model.detail:
        for x in (.16, width-.16):
            brace(w, x, x+(.75 if x < 1 else -.75), base+.1, top-.1, trim)


def terrace(w, depth, z, gable):
    """Stop the high part of the wall at the back of the roof apron."""
    m, p, width = w.model, w.pt, w.length
    cut = 1.65 if gable else 1.45
    m.box(*w.xy(width/2,-depth/2), -3, width, depth, z+2, RUSSET,
          angle=w.angle,top=False,bottom=False)
    w.box(width/2, z-1, width, depth-cut, 1, RUSSET, -(depth+cut)/2, "898582")
    for s in (0, width):
        m.tri(p(s,z-1,0),p(s,z-1,-cut),p(s,z,-cut),RUSSET)


def roof_front(w, z, trim, gable, tiles=SLATE):
    m, p, width = w.model, w.pt, w.length
    mid = width/2
    # A short pitched front conceals a flat roof with individual party caps.
    if gable:
        peak = p(mid, z+1.25, .20)
        m.tri(p(0,z-1,.20), p(width,z-1,.20), peak, CREAM)
        for a, b in ((0, mid), (mid, width)):
            za, zb = (z-1, z+1.25) if a == 0 else (z+1.25, z-1)
            m.quad(p(a,za,.23), p(b,zb,.23), p(b,zb,-1.65), p(a,za,-1.65), tiles)
            m.quad(p(a,za-.18,.25), p(b,zb-.18,.25), p(b,zb,.25), p(a,za,.25), trim)
        m.tri(p(0,z-1,-1.65), p(mid,z+1.25,-1.65), p(width,z-1,-1.65), RUSSET)
        w.panel(mid, z-1, .16, 2.2, trim, .24)
        if m.detail:
            for sign in (-1,1):
                m.quad(p(mid,z-.4,.24), p(mid,z-.17,.24),
                       p(mid+sign*1.02,z+.48,.24), p(mid+sign*1.02,z+.25,.24), trim)
            for s in (-1, 1):
                w.panel(mid+s*.95, z-1, .14, 1.45, trim, .24)
    else:
        m.quad(p(0,z-1,.25), p(width,z-1,.25), p(width,z+.12,-1.45), p(0,z+.12,-1.45), tiles)
        for s in (0, width):
            m.tri(p(s,z-1,.25), p(s,z+.12,-1.45), p(s,z-1,-1.45), tiles)
    w.panel(mid,z-1.14,width,.17,trim,.27)


def cottage(m, side, lo, hi, number):
    x, back = 2.9*side, 13.9*side
    y, width = (lo+hi)/2, hi-lo
    z = 9.5 if side == 1 else 9.65
    w = m.wall((x,hi),(x,lo)) if side == 1 else m.wall((x,lo),(x,hi))
    trim = TRIM[number % 5]
    mid = width/2
    gable = number in (4, 7, 9, 15, 17, 20)
    terrace(w, 11, z, gable)
    if number in (3, 6, 9, 15, 18, 20, 22):
        w.panel(mid, WALK, width, 3.36, "e8d9be", .02)
    w.panel(mid, WALK+3.36, width, z-1-WALK-3.36, CREAM, .025)
    timber(w, WALK+3.36, z-1, trim)
    roof_front(w, z, trim, gable)
    door = 1.22 if number % 2 else width-1.22
    for j, s in enumerate((width*.255, width*.745)):
        sash(w, s, WALK+4.11, 1.53, trim, number*3+j*4)
    s = mid + (.81 if door < mid else -.81)
    sash(w, s, WALK+1, 1.83, trim, number*5+3)
    if number in (6, 8, 18):
        w.arch(door, WALK+.26, 1.08, 2.36, trim, .11, 6)
    else:
        w.panel(door, WALK+.26, 1.08, 2.36, trim, .11)
    # Keep each home's path clear of the planting beside it.
    w.box(door, WALK, 1.32, .65, .27, "b9ad99", .33)
    w.box(s, WALK, 3.05, 1.55, .32, leaf("64834b"), .97)
    for j in (-1, 0, 1):
        size = (1.55,2.05,1.26)[j+1] + .24*((number+2*j)%4)
        m.tree(*w.xy(s+j*.97, 1.05+j*.17), WALK+.16, size, "dogwood" if j else "hornbeam")
    if not m.detail:
        return
    w.box(door, WALK, 1.46, .36, .13, "d0c3a9", .83)
    w.panel(door, WALK+1.6, .7, .72, GLAZING, .15)
    if number in (3, 5, 7, 10, 15, 16, 19, 20, 22):
        p = w.pt
        for a, b in ((door-.81,door), (door,door+.81)):
            za, zb = [WALK+2.74+(.42 if number == 20 and v == door else 0) for v in (a,b)]
            m.quad(p(a,za-.22,.84), p(b,zb-.22,.84), p(b,zb,.04), p(a,za,.04), SLATE)
    for dx in (-1.16, 1.16):
        w.panel(s+dx, WALK+.9, .34, 1.75, trim, .1)
    w.box(s, WALK+3.81, 2.16, .36, .25, trim, .19, leaf("65854a"))
    for dx in (-.7,.7):
        w.box(s+dx, WALK+3.53, .11, .29, .28, trim, .15)
    # Clumps of flowers on both the sill and the path side of the hedge.
    petal = ("f39298", "ffe39d", "c94c71", "f1c6da")[number%4]
    for j in range(5):
        u = s+(j-2)*.44
        h = .12+.06*((number+j)%3)
        m.column(*w.xy(u,1.55), WALK+.32, .22, h, leaf("407048"), 5, .14, cap=petal)
        m.column(*w.xy(u,.24), WALK+4.06, .15, h*.76, leaf("478147"), 5, .09, cap=petal)
    if number%3 != 0:
        post = door+(.67 if door<mid else -.67)
        w.box(post, WALK+1.84, .16, .21, .29, warm("ffdb93"), .17, IRON)
        m.light(*w.xy(post,.42), WALK+1.99, 3.6, "ffb369")
    if number%3 == 1:
        pot = door+(-.85 if door<mid else .85)
        m.column(*w.xy(pot,.68), WALK, .17, .43, "ad5d42", 7, .26, cap="53422f")
        m.tree(*w.xy(pot,.68), WALK+.4, 1.15, "boxwood")
    # Low cross parapet, paired roof lights, small vent stack.
    m.box(9.25*side, hi-.075, z, 9.3, .15, .27, "c2b5a0", bottom=False)
    for pos in (-.72,.72):
        m.box(7.65*side, y+pos, z, 1.13, .73, .23, "b3b1a7", top=GLAZING, bottom=False)
    m.box(11.6*side, hi-.52, z, .62, .69, .75, RUSSET, top="ded0b2", bottom=False)
    rear = m.wall((back,lo),(back,hi)) if side > 0 else m.wall((back,hi),(back,lo))
    for level in range(2):
        rear.row(3, WALK+.86+level*3.27, 1.47, 1, GLAZING, margin=.35)


def street_house(m, num, a, b, rear, front, base, top):
    wide, depth = b-a, abs(front-rear)
    x, y = (a+b)/2, (rear+front)/2
    w = m.wall((a,front),(b,front)) if front<0 else m.wall((b,front),(a,front))
    corner = num >= 270
    trim = "3c4039" if num%4 else "493633"

    if corner:
        eave = base+6.55
        m.box(x,y,-3,wide,depth,eave+3,RUSSET,top=False,bottom=False)
        ridge = (front+rear)/2
        for end in (rear,front):
            m.quad((a,end,eave),(b,end,eave),(b,ridge,top),(a,ridge,top),SLATE)
        for end in (a,b):
            m.tri((end,rear,eave),(end,front,eave),(end,ridge,top),CREAM)
        levels = 2
    else:
        eave = top-1
        terrace(w,depth,top,num in (261,267,260,266))
        w.panel(wide/2, base-.5, wide, 3.6, STONE, .03)
        roof_front(w, top, trim, num in (261,267,260,266), shingle("745343"))
        levels = 3
    step = (eave-base)/levels
    w.panel(wide/2, eave-step, wide, step, CREAM, .035)
    timber(w, eave-step, eave, trim)
    if num in (260,262,264,266,270):
        w.panel(wide/2, base+(0 if corner else step), wide, step, "e4d4b8", .025)
    for floor in range(levels):
        for j in range(3):
            s = (j+.5)*wide/3
            if floor == 0 and j == 1:
                w.panel(s, base, 1.19, 2.38, trim, .11)
                if m.detail:
                    w.panel(s, base+1.25, .78, .88, GLAZING, .15)
                    w.box(s,base+2.42,1.72,.81,.15,SLATE,.36)
            else:
                sill = base+.75+floor*step
                sash(w,s,sill,1.17,trim,num*3+floor*2+j*4,1.48)
                if m.detail:
                    w.box(s,sill-.18,1.54,.24,.13,"c6b9a6",.14)
                    if floor == 0 and not corner:
                        for dx in (-.4,-.2,0,.2,.4):
                            m.wire(w.pt(s+dx,sill,.2),w.pt(s+dx,sill+1.48,.2),.022,IRON)
                    if corner and floor == 1 and j != 1:
                        for dx in (-.88,.88):
                            w.panel(s+dx,sill-.06,.35,1.61,trim,.09)
    if corner:
        end = m.wall((a,front),(a,rear))
        if num == 274:
            end.panel(depth/2, base+step, depth, step, CREAM, .04)
            timber(end,base+step,eave,trim)
            for k in range(2):
                for j in range(2):
                    sash(end,depth*(.27+.46*j),base+.9+k*step,1.4,trim,10*k+j)
        if m.detail:
            for j in (-1,1):
                w.box(wide/2+j*wide*.24,eave-.1,1.76,1.8,1.55,CREAM,-.92,SLATE)
                s = wide/2+j*wide*.24
                w.panel(s,eave+.06,1.24,1.15,GLAZING,.025)
                w.panel(s,eave+.06,.08,1.15,trim,.06)
                w.panel(s,eave+.61,1.24,.06,trim,.06)
    if m.detail:
        if not corner:
            m.box(x,y,top,1.42,.97,.28,"aea79d",top=GLAZING,bottom=False)
            m.box(a+.12,y-(.85 if front>0 else -.85),top,.2,depth-1.7,.24,"c5b59f",bottom=False)
        m.box(b-.62,y,top-.45,.71,.82,1.13,RUSSET,top="cebea3",bottom=False)
        inner = m.wall((a,rear),(b,rear)) if front>0 else m.wall((b,rear),(a,rear))
        if corner:
            for k in range(2):
                inner.row(3,base+.85+k*step,1.4,1.15,GLAZING,margin=.52)
        else:
            inner.row(3,top-2.15,1.26,1.11,GLAZING,margin=.52)
        if num in (262,263,264,265):
            # Inside the gate, the end houses turn rounded brick bays toward the gardens.
            sx = 1 if x > 0 else -1
            cy = rear + (.1 if front > 0 else -.1)
            m.column(sx*2.15,cy,-1.35,.81,top+1.35,RUSSET,12,cap=False)
            m.column(sx*2.15,cy,top,.89,.14,"b4a18a",12,cap="8c7e72")
            m.column(sx*2.15,cy,top-2.85,.84,.12,"b4a18a",12)
            return_wall = m.wall((a,front),(a,rear)) if x>0 else m.wall((b,rear),(b,front))
            if front<0:
                return_wall = m.wall(return_wall.b, return_wall.a)
            for k in range(2):
                return_wall.row(2,base+3.7+k*2.75,1.42,1.04,GLAZING,margin=.6)


def entrance(m, side, x, width, grade):
    y = side*30.6
    # Segmental stone arch over an open iron grille.
    def arc(j,r):
        t = pi*j/10
        return (x+cos(t)*(width/2+r),y,grade+2.65+(.41+r)*sin(t))

    for i in range(10):
        a,b,c,d = arc(i,0),arc(i,.36),arc(i+1,.36),arc(i+1,0)
        m.quad(a,b,c,d,STONE)
        back = [(u,y-side*.52,v) for u,_,v in (a,b,c,d)]
        m.quad(*back,STONE)
        m.quad(b,c,back[2],back[1],"baa98d")
        m.quad(a,d,back[3],back[0],STONE)
    for k in (-1,1):
        m.box(x+k*(width/2+.08),y,grade-.25,.21,.6,2.94,STONE,bottom=False)
        post = x+k*(width/2+.28)
        m.light(post,y+side*.48,grade+2.28,3.1,"ffbb72",True)
        if m.detail:
            m.box(post,y+side*.31,grade+2.13,.23,.27,.3,warm("ffdb93"),top=IRON)
    for i in range(11):
        s = x+width*(i/10-.5)
        m.wire((s,y,grade),(s,y,grade+2.58),.026,IRON)
    for h in (.2,1,2.45):
        m.wire((x-width/2,y,grade+h),(x+width/2,y,grade+h),.045,IRON)
    steps = 14 if side>0 else 6
    for j in range(steps):
        h = grade+(WALK-grade)*(j+1)/steps
        m.box(x,y-side*(j+.5)*6.5/steps,-1.45,width,6.5/steps,h+1.45,STONE,bottom=False)


def build(m):
    for args in STREET:
        street_house(m,*args)
    m.box(0,-.1,-1.5,5.8,48.2,WALK+1.5,STONE,top=pavers("cfbea6"),bottom=False)
    # Numbering order within the two runs is an interpretation.
    for side, edges, start in ((1,EAST,3),(-1,WEST,22)):
        for i, (a,b) in enumerate(zip(edges,edges[1:])):
            cottage(m,side,a,b,start+i*side)
    entrance(m,-1,-.125,1.25,.96)
    entrance(m,1,-.175,1.65,-.8)
    # A small sheltered sentry box beside the north stair.
    m.box(-1.88,22.98,WALK,1.22,1.1,2.18,"456154",bottom=False)
    m.box(-1.88,22.98,WALK+2.18,1.45,1.33,.16,SLATE)
    m.wall((-2.49,22.43),(-1.27,22.43)).panel(.61,WALK+1,.88,.94,GLAZING)
    for j in range(16):
        x = -18.4+(j+.5)*2.9/16
        m.wire((x,30.48,-1.65),(x,30.48,.73),.035,IRON)
    for z in (-1.22,.57):
        m.wire((-18.4,30.48,z),(-15.5,30.48,z),.05,IRON)
    for y in (-17.5,17.5):
        m.column(0,y,WALK,.17,.46,IRON,6,.09)
        m.column(0,y,WALK+.46,.055,2.37,IRON,6)
        m.column(0,y,WALK+2.83,.16,.39,warm("ffe4a5"),4,.24)
        m.column(0,y,WALK+3.22,.32,.24,IRON,4,.04)
        m.light(0,y,WALK+3,7.4,"ffbf77",True)
