"""323–325 Bleecker, looking up the block from the west."""
from art import brick, glass, metal, room_window
from math import cos, sin, pi

PLACE = dict(name="323–325 Bleecker Street", at=[-74.00397529, 40.73328167],
             group="building", angle=0, replace=[[0, 0, 2, 2]],
             view=[-5.6, -2.6, 10.2, 20.19, 46, 81], frame=370)

# Start at the northern jamb. Preserve even the little split on the party line.
PLAN = [(-10.0674, 1.932), (-5.3129, -8.8304), (.0869, -6.5907),
        (.2636, -6.5174), (-.6089, -4.4135), (10.2665, .0972),
        (8.8473, 7.1013), (6.2293, 6.9793), (5.1103, 6.5152),
        (-3.6486, 2.8822), (-4.2544, 4.343)]
IRON = metal("32373b")
GREEN = metal("364b47")
STONE = "dfcdb4"
WOOD = "42383a"
LEVELS = [4.37, 7.79, 10.88, 13.97, 17.17]


def shops(m, f):
    mid = 5.48
    f.box(5.88, .01, 11.73, .20, 4.07, WOOD, .08)
    f.box(5.88, 3.48, 11.74, .34, .66, "392f33", .14)
    f.box(5.88, 4.14, 11.74, .42, .13, GREEN, .17)
    for start, end, door in [(.18, 4.63, 2.67), (6.33, 11.56, 8.98)]:
        for a, b in [(start, door-.57), (door+.57, end)]:
            width = b-a
            assert width > .4
            x = (a+b)/2
            f.box(x, .04, width, .24, 3.44, WOOD, .29)
            count = 2 if width > 1.6 else 1
            for k in range(count):
                s = a + width*(k+.5)/count
                w = width/count-.07
                assert w > .25
                f.panel(s, .64, w, 1.94, glass("698489"), .43)
                f.panel(s, 2.65, w, .78, glass("94acab"), .43)
                if m.detail:
                    f.panel(s, .15, w-.09, .35, "665353", .45)
                    f.panel(s, .19, w-.17, .27, WOOD, .47)
            if m.detail:
                f.box(x, .56, width, .15, .08, IRON, .42)
        f.panel(door, .22, .96, 2.34, glass("425457"), .21)
        f.panel(door, 2.65, 1.06, .78, glass("899c99"), .21)
        if m.detail:
            f.box(door+.38, .95, .04, .09, .55, "c1a079", .23)
            f.box(door, .01, 1.12, .48, .09, STONE, .35)
    f.panel(mid, .13, 1.04, 2.22, "292528", .205)
    for d in [-1, 1]:
        f.box(mid+d*.68, .04, .22, .26, 3.44, "504347", .28)
        f.panel(mid+d*.2, 1.17, .33, .92, glass("465761"), .24)
    if m.detail:
        f.box(mid, 2.48, 1.09, .13, .79, "5e5051", .23)
        f.panel(mid, 2.56, .94, .63, WOOD, .32)
        f.box(mid, 0, 1.12, .52, .135, STONE, .37)


def street(m, f):
    c = f.length/2
    f.box(c, 4.27, 11.75, .08, 12.17, brick("bca48e"), .02)
    f.box(c, 16.44, 11.75, .09, 3.89, "e6d6bc", .025)
    for z, h, depth, color in [(6.49,.24,.18,STONE), (7.45,.17,.24,STONE),
                                (16.32,.25,.32,GREEN), (19.63,.48,.39,GREEN),
                                (20.11,.22,.72,IRON), (20.33,.17,.84,GREEN)]:
        f.box(c, z, 11.76, depth, h, color, depth/2-.008)
    if m.detail:
        for s in [.23, 2.15, 9.61, 11.53]:
            for j in range(21):
                f.box(s, 7.64+j*.41, .39, .11, .32, brick("cfb69c"), .105)
        for j in range(5):
            f.box(c, 4.4+j*.42, 11.69, .07, .28, brick("c3ab93"), .085)
        for j in range(58):
            for z, col in [(7.29,STONE), (16.19,GREEN)]:
                f.box(.17+j*.2, z, .103, .16, .15, col, .13)
        for j in range(25):
            f.box(.36+j*.46, 19.79, .16, .39, .32, IRON, .48)
    for j in range(6):
        f.box(.23+j*2.26, 19.47, .26, .65, .64, GREEN, .36)
    for i,z in enumerate(LEVELS):
        for j,s in enumerate([1.17, 3.23, 5.02, 6.74, 8.53, 10.59]):
            pane = room_window(["617679","85918e","506469"][(i+j*2)%3], *f.pt(s,z))
            if i == 4:
                f.arch(s,z,1.14,2.15,GREEN,.16)
                f.arch(s,z+.07,.96,2,pane,.18)
                for k in range(8):
                    def point(u,r):
                        return f.pt(s+r*cos(u*pi/8),z+1.58+r*sin(u*pi/8),.2)
                    m.quad(point(k,.58),point(k,.73),point(k+1,.73),point(k+1,.58),STONE)
                f.box(s,z+2.14,.16,.19,.23,STONE,.15)
            else:
                f.panel(s,z,1.1,2.09,GREEN,.17)
                f.panel(s,z+.085,.93,1.91,pane,.195)
                if i:
                    f.box(s,z+2.09,1.28,.17,.29,STONE,.12)
                    if m.detail:
                        f.box(s,z+2.1,.17,.12,.33,"c5aa8d",.19)
            f.box(s,z-.105,1.19,.26,.105,STONE,.14)
            if m.detail:
                f.panel(s,z+1,.97,.058,GREEN,.225)
                if (i,j) in [(0,0),(0,5),(1,0),(2,5),(3,1),(4,5)]:
                    f.box(s,z,.61,.41,.34,"b6b3a8",.33)
                    f.panel(s,z+.055,.52,.23,"606664",.56)


def escape(m, f):
    for i, sill in enumerate(LEVELS):
        z = sill-.19
        f.box(5.88,z,3.28,1.24,.095,IRON,.71)
        f.box(5.88,z+1,3.28,.07,.075,IRON,1.29)
        for s in [4.28,7.48]:
            f.box(s,z+1,.07,1.2,.075,IRON,.66)
            f.box(s,z,.07,.07,1.02,IRON,.22)
        for j in range(9):
            f.box(4.28+.4*j,z+.08,.05,.05,.94,IRON,1.29)
        if m.detail:
            for j in range(16):
                s = 4.38+.2*j
                path = [f.pt(s,z+h,d) for h,d in [(.07,1.29),(.36,1.43),(.72,1.29),(1.03,1.29)]]
                for a,b in zip(path,path[1:]):
                    m.wire(a,b,.016,"303035")
            for s in [4.55,7.21]:
                m.beam(f.pt(s,z-.57,.02),f.pt(s,z+.02,1.16),.034,IRON,4)
        if i:
            low = LEVELS[i-1]-.1
            for d in [.54,1.13]:
                m.beam(f.pt(5.16,low-.05,d),f.pt(6.6,z+.06,d),.055,IRON,4)
            for j in range(1,11 if m.detail else 6):
                u = j/(11 if m.detail else 6)
                f.box(5.16+1.44*u,low+(z-low)*u,.18,.63,.045,IRON,.835)
    for s in [4.63,5.17]:
        f.box(s,2.66,.045,.045,2.6,IRON,1.33)
    for j in range(9):
        f.box(4.9,2.75+j*.29,.55,.05,.035,IRON,1.33)


def build(m):
    m.prism(PLAN,0,20.33,brick("9f6050"),cap="aea59a")
    walls = list(m.walls(PLAN))
    f = walls[0]
    shops(m,f)
    street(m,f)
    escape(m,f)
    for index, count in [(4,6),(5,4),(8,5)]:
        w = walls[index]
        for i,z in enumerate([.82]+LEVELS):
            for j in range(count):
                s = w.length*(j+.5)/count
                color = room_window("596e70",*w.pt(s,z))
                w.panel(s,z,.98,1.86,"473e39",.035)
                w.panel(s,z+.08,.83,1.69,color,.065)
                if m.detail:
                    w.panel(s,z+.92,.87,.065,"493c37",.08)
                    w.box(s,z-.09,1.08,.18,.09,"c8b39d",.045)
    for w in walls[1:]:
        if w.length > .15:
            w.box(w.length/2,20.33,w.length,.14,.31,brick("995947"),-.075)
    # Low framed roof opening and service cluster along the back edge.
    for x,y,width,depth,h in [(-6.5,-1.6,1.54,1.08,.31),(.1,2,2.27,2.26,1.19),(6.7,2.55,1.22,1.21,.44)]:
        m.box(x,y,20.33,width,depth,h,brick("986151"),pi/8)
        m.box(x,y,20.33+h,width-.26,depth-.26,.12,metal("625957"),pi/8)
        m.box(x,y,20.45+h,width-.57,depth-.57,.09,"e2d9c4",pi/8)
    for x,y in [(8.65,1.2),(8,2.3),(8.4,3.48),(-4.41,-3.25)]:
        m.column(x,y,20.33,.27,.58,metal("736f69"),8)
        m.column(x,y,20.91,.36,.16,metal("d4ccc0"),8,upper=.22)
