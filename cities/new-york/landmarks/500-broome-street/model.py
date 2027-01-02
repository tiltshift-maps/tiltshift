"""500 Broome at West Broadway. Local x follows the short iron front."""
from art import brick, glass, metal, room_window

PLACE = dict(name="500 Broome Street", at=[-74.00268485, 40.72342327],
             group="building", angle=-32.67657, replace=[[0, 0, 1.6, 1.6]],
             view=[-1.6, -1.45, 10.3, 19.85, 56, 91])

PLAN = [(-2.6833, -11.3755), (2.6885, -11.3755),
        (2.6835, 11.3749), (-2.6883, 11.3749)]
IRON = metal("858c80")
EDGE = metal("b7b9a7")
SHADE = "545e58"
STONE = "c7bdb1"
BLACK = metal("303036")
FLOORS = (5.42, 9.68, 13.71, 17.55, 21.12)


def sash(m, w, x, z, width, height, offset, cast):
    assert width > .24 and height > .35
    color = ("527188", "456075", "728492", "41596a")[int(x*7+z*4) % 4]
    pane = room_window(color, *w.pt(x, z))
    w.panel(x, z, width, height, SHADE if cast else "493d38", offset)
    w.panel(x, z+.09, width-.17, height-.18, pane, offset+.035)
    trim = EDGE if cast else "a59d91"
    w.panel(x, z+height*.49, width-.14, .067, trim, offset+.065)
    if m.detail:
        w.panel(x, z+.08, .033, height-.16, trim, offset+.085)
        for sign in (-1, 1):
            w.panel(x+sign*(width/2-.055), z, .055, height, trim, offset+.06)


def casting(m, w, start, end, count):
    span = end-start
    mid = (start+end)/2
    pitch = (span-.54)/count
    # The street corner is shared by the two returns of the projecting ironwork.
    w.panel(mid, 0, span, 21.15, IRON, .04)
    w.box(mid, 4.47, span, .32, .78, SHADE, .13)
    for k in range(count+1):
        x = start+.27+k*pitch
        outer = k in (0, count)
        if outer:
            w.box(x, 0, .52, .39, 4.48, SHADE, .16)
        else:
            m.column(*w.xy(x,.19), 0, .145, 4.49, IRON, 8)
        for j, (base, top) in enumerate(zip(FLOORS, FLOORS[1:])):
            h = top-base
            if outer:
                w.box(x, base, .47, .32, h-.22, IRON, .19)
                if m.detail:
                    for dz, length in ((.21, h*.36), (h*.45, .39), (h*.61, h*.22)):
                        w.panel(x, base+dz, .32, length, SHADE, .37)
                        w.panel(x, base+dz+.045, .255, length-.09, "92998d", .39)
                w.box(x, top-.43, .53, .46, .24, EDGE, .20)
                w.box(x, top-.2, .54, .61, .24, IRON, .28)
                if m.detail:
                    for dx in (-.16, 0, .16):
                        w.box(x+dx, top-.55, .08, .16, .29, EDGE, .41)
            else:
                m.column(*w.xy(x, .19), base, .139, h-.52, EDGE, 10 if m.detail else 6)
                w.box(x, top-.63, .35, .35, .15, IRON, .18)
                if m.detail:
                    for dz in (.08, h-.77):
                        m.column(*w.xy(x,.19), base+dz, .174, .115, IRON, 10)
            if k == count:
                continue
            s = x+pitch/2
            head = top-.77
            sash(m, w, s, base+.24, pitch-.38, head-base-.24, .102, True)
            # Broad radius shoulders on the lower two registers.
            if m.detail and j < 2:
                for sign in (-1,1):
                    pts = [(0,.12),(.36,.12),(.50,.075),(.60,-.025),(.66,-.19)]
                    for (a,b),(c,d) in zip(pts,pts[1:]):
                        m.quad(w.pt(s+sign*a,head+b,.235),w.pt(s+sign*c,head+d,.235),
                               w.pt(s+sign*c,head+d+.088,.235),w.pt(s+sign*a,head+b+.088,.235),EDGE)
        if k < count:
            shop(m, w, x+pitch/2, pitch-.30, count == 3 and k == 1, "292932", True)
    for z in FLOORS[:-1]:
        w.box(mid, z-.195, span, .42, .21, IRON, .19)
        if m.detail:
            w.box(mid, z+.022, span, .46, .075, EDGE, .213)
            w.box(mid, z-.31, span, .36, .09, SHADE, .16)


def shop(m, w, x, width, door, cloth, corner=False):
    assert width > .45
    sill = .12 if door else .72
    w.panel(x, .04, width, 4.38, "343837", .097)
    w.panel(x, sill, width-.18, 3.95-sill, room_window("354854", *w.pt(x,sill)), .145)
    if m.detail:
        w.panel(x, 3.18, width, .115, IRON, .18)
        w.panel(x, sill, .067, 3.79-sill, SHADE, .175)
        if door:
            w.box(x-.14, 1.04, .044, .1, .55, EDGE, .216)
        else:
            w.box(x, .59, width, .29, .13, IRON, .135)
    depth = .56 if corner else .89
    l, r = x-width/2, x+width/2
    m.quad(w.pt(l,3.66,depth), w.pt(r,3.66,depth), w.pt(r,4.29,.08), w.pt(l,4.29,.08), cloth)
    w.panel(x, 3.44, width, .22, cloth, depth)
    for a in (l,r):
        m.tri(w.pt(a,3.66,.08),w.pt(a,3.66,depth),w.pt(a,4.29,.08),cloth)


def escape(m, w):
    def bar(x,z,y,u,h,v,r=.025):
        m.wire(w.pt(x,z,y),w.pt(u,h,v),r,BLACK)

    for i, base in enumerate(FLOORS[:-1]):
        z = base+.53
        for x in (5.10, 8.55):
            w.box(x, z-.095, 2.52, 1.07, .095, BLACK, .52)
            for dx in (-.98,.98):
                bar(x+dx,z-.55,0,x+dx,z-.08,.97,.042)
        for height in (.93, .12):
            bar(3.84,z+height,1.03,9.81,z+height,1.03,.035)
            for x in (3.84,9.81):
                bar(x,z+height,0,x,z+height,1.03)
        for k in range(11):
            x = 3.84+k*.597
            bar(x,z,1.03,x,z+.93,1.03)
        if m.detail:
            for k in range(5):
                x = 3.84+k*1.194
                for a,b in ((.12,.93),(.93,.12)):
                    bar(x,z+a,1.03,x+1.194,z+b,1.03,.017)
        x = 6.82 if i else 3.96
        low = FLOORS[i-1]+.53 if i else 3.82
        for dx in (-.235,.235):
            bar(x+dx,low,.80,x+dx,z+.93,.80,.033)
        for k in range(1, int((z-low)/.34)+1):
            t = low+k*.34
            bar(x-.235,t,.8,x+.235,t,.8)


def build(m):
    m.prism(PLAN, 0, 21.77, brick("b7624c"), cap="c6c4be")
    front = m.wall(PLAN[0], PLAN[1])
    west = m.wall(PLAN[3], PLAN[0])
    casting(m, front, 0, 5.36, 3)
    casting(m, west, 18.63, 22.75, 2)
    for j,(base,top) in enumerate(zip(FLOORS,FLOORS[1:])):
        for x in (1.68,5.10,8.55,12.08,15.62):
            sill = base+.55
            h = top-sill-.67
            sash(m,west,x,sill,1.39,h,.064,False)
            west.box(x,sill-.13,1.59,.24,.15,STONE,.10)
            west.box(x,sill+h,1.78,.22,.285,STONE,.09)
            if m.detail:
                for dx in (-.79,.79):
                    west.box(x+dx,sill+h-.28,.177,.185,.29,STONE,.078)
                    west.box(x+dx*.85,sill-.235,.13,.17,.11,"a69b8e",.075)
                if (j,x) in ((1,1.68),(1,8.55)):
                    west.box(x,sill+.02,.76,.48,.39,"b2ada3",.28)
                    west.panel(x,sill+.08,.61,.24,SHADE,.54)
    west.panel(9.28,0,18.55,5.02,"ae6554",.028)
    for x,cloth in ((4.3,"37344d"),(12.86,"262630")):
        west.box(x,4.36,6.15,.22,.34,STONE,.092)
        for k in (-1,0,1):
            shop(m,west,x+k*1.88,1.84,k==0,cloth)
    escape(m,west)

    # Stepped crown. Keep the deep lip on street sides only.
    for w,length,n in ((front,5.36,7),(west,22.75,31)):
        w.box(length/2,21.08,length,.35,.47,SHADE,.15)
        w.box(length/2,21.55,length,.59,.22,IRON,.27)
        w.box(length/2,20.98,length,.24,.10,EDGE,.10)
        if m.detail:
            w.box(length/2,21.73,length,.64,.06,EDGE,.306)
            for k in range(n):
                w.box((k+.5)*length/n,21.27,.23,.34,.28,IRON,.372)
    m.box(-2.86,-11.55,0,.36,.36,21.55,IRON)
    m.box(-2.96,-11.65,21.55,.56,.56,.22,IRON)
    for x in (-2.57,2.57):
        m.box(x,0,21.77,.2,22.69,.29,"adaaa3")
    for y in (-11.24,11.24):
        m.box(0,y,21.77,4.94,.2,.29,"adaaa3")
    for y in (-2.35,6.48):
        m.box(.96,y,21.77,.90,1.32,.23,"918e89")
        m.box(.96,y,22,.74,1.12,.11,glass("667783"))
    # Light guard visible above the long cornice.
    for y in (-2.6,-1.1,.4,1.9,3.4):
        m.wire((-2.13,y,21.77),(-2.13,y,22.85),.038,SHADE)
    for z in (22.18,22.85):
        m.wire((-2.13,-2.6,z),(-2.13,3.4,z),.037,SHADE)
    if m.detail:
        for k in range(20):
            y = -2.45+.3*k
            m.wire((-2.13,y,21.78),(-2.13,y,22.85),.015,SHADE)
