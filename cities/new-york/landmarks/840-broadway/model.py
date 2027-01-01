"""Maynicke's corner loft, looking southeast from the Broadway crossing."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="840 Broadway Building", at=[-73.99070479, 40.73373672],
             group="building", angle=0, replace=[[0, 0, 2, 2]],
             view=[-2, 1, 26, 19.16, 56, 144])

# Counterclockwise from the Broadway party line.
PLAN = [(-12.641, -3.096), (15.125, -8.059), (16.023, -3.033),
        (-8.367, 10.390), (-10.380, 9.553)]
cream = "ead7b9"
stone = ashlar("cdb596")
trim = "dfc9a8"
shade = "907560"
iron = metal("493e39")
bronze = metal("765744")
slate = metal("393539")
granite = "ae7e68"


def fenestration(m, w, x, z, width, height, arc=False, framed=True):
    pane = room_window(("62747a", "55646b", "788488")[round(x+z)%3], *w.pt(x, z))
    draw = w.panel
    if arc:
        def draw(*args):
            w.arch(*args, n=10 if m.detail else 6)
    if framed:
        draw(x, z-.12, width+.54, height+.42, trim, .058)
        draw(x, z-.06, width+.32, height+.24, shade, .095)
    draw(x, z, width+.16, height+.10, iron, .13)
    draw(x, z+.06, width, height-.06, pane, .17)
    if m.detail:
        w.panel(x, z+height*.52, width, .09, iron, .21)
        if framed:
            for sign in (-1, 1):
                w.panel(x+sign*(width/2+.22), z, .10,
                        height-(width/2 if arc else 0), cream, .205)
            if arc:
                w.box(x, z+height+.06, .34, .32, .48, cream, .135)
            else:
                w.panel(x, z+height+.2, width+.55, .12, cream, .185)


def shop(m, w, x, span, count):
    # Bowed ends represented by narrow bronze corner stiles.
    w.box(x, .38, span, .48, 4.52, iron, .13)
    for i in range(count):
        s = x+span*((i+.5)/count-.5)
        w.panel(s, .64, span/count-.12, 3.88, glass("415962"), .41)
        fenestration(m, w, s, 5.34, span/count-.24, 2.95, framed=False)
    w.box(x, 4.65, span+.14, .63, .43, bronze, .19)
    if m.detail:
        w.panel(x, 3.56, span, .14, iron, .47)
        w.box(x, 5.08, span, .46, .14, slate, .16)
        for i in range(count*4):
            w.panel(x+span*((i+.5)/(count*4)-.5), 4.7, .17, .28, "bd9977", .54)


def portal(m, w, x, width, lobby=False):
    w.panel(x, .05, width, 4.28, iron, .09)
    for side in (-1, 1):
        w.panel(x+side*width*.24, .36, width*.42, 2.72,
                glass("473d35" if lobby else "364753"), .15)
        w.box(x+side*(width/2+.09), .15, .19, .36, 4.29, trim, .13)
        if m.detail:
            w.box(x+side*width*.06, 1.12, .05, .13, .68, "dcac70", .23)
            w.box(x+side*width*.48, 3.86, .25, .56, .46, cream, .17)
    w.panel(x, 3.24, width-.22, .86, glass("342f30"), .18)
    w.box(x, 4.3, width+.57, .73, .22, cream, .24)
    if lobby:
        w.panel(x, .12, .11, 3.02, "ac5e32", .19)
        w.panel(x, .15, width-.13, .54, "965331", .21)
    fenestration(m, w, x, 5.35, min(width-.19, 1.66), 2.9, framed=False)


def street(m, w, n):
    L = w.length
    if n == 9:
        centers = [1.76]+[3.45+(L-3.8)*(i+.5)/8 for i in range(8)]
        portal(m, w, centers[0], 1.86)
        for i in range(1, 9, 2):
            shop(m, w, sum(centers[i:i+2])/2, 4.68, 2)
        posts = [3.35+i*(L-3.8)/4 for i in range(4)]
    elif n == 4:
        centers = [1.85, 4.6, 7.35, 10.93]
        shop(m, w, 4.6, 8.16, 3)
        portal(m, w, centers[-1], 2.02, True)
        posts = [9.15, L-.42]
    else:
        centers = [L/2]
        portal(m, w, L/2, 1.66)
        posts = []
    for x in posts:
        w.box(x, 1.48, .79, .22, 6.59, stone, .055)
        w.box(x, 8.07, .97, .39, .42, trim, .12)
        if m.detail:
            for dx in (-.31, 0, .31):
                w.panel(x+dx, 8.12, .14, .31, shade, .345)

    for i, x in enumerate(centers):
        width = 1.38 if n == 1 else 1.61
        fenestration(m, w, x, 9.94, width, 2.59, framed=False)
        for j in range(7):
            z = 13.99+j*3.74
            fenestration(m, w, x, z, width, 2.48, j == 6)
            if n != 4 or i >= 2:
                start = centers[0] if n == 4 and i == 2 else x
                if m.detail:
                    w.box((start+x)/2, z-.17, x-start+width+.61, .33, .16, trim, .13)
                else:
                    w.panel((start+x)/2, z-.17, x-start+width+.61, .16, shade, .16)
        fenestration(m, w, x, 40.72, width, 2.42)
        fenestration(m, w, x, 44.51, width, 2.85, True)
        w.panel(x, 43.49, width+.23, .68, stone, .17)
        if m.detail:
            for z in (43.84, 38.99):
                m.quad(w.pt(x-.31,z,.25), w.pt(x,z-.29,.25),
                       w.pt(x+.31,z,.25), w.pt(x,z+.29,.25), cream)
    # Banded piers alternating with round shafts in the upper arcade.
    for i, (a,b) in enumerate(zip(centers,centers[1:])):
        x = (a+b)/2
        if (n == 9 and i%2 == 0) or (n == 4 and i == 2):
            w.box(x, 40.1, .86, .41, 7.39, stone, .12)
            for k in range(7):
                w.box(x, 40.48+k, .96, .48, .17, cream, .16)
        else:
            m.column(*w.xy(x,.17), 40.1, .32, 6.45, trim, 8)
        w.box(x, 46.51, .94, .65, .38, cream, .19)
        if m.detail:
            for k in range(6):
                w.box(x, 40.6+k, .67, .63, .12, cream, .18)


def course(m, z, h, depth, paint):
    # Miter the three developed faces. End flush at the party walls.
    a,b,c,d,e = PLAN
    edge = [(x+depth*u,y+depth*v) for (x,y),(u,v) in zip(
        (c,d,e,a), ((.193,1.035),(.055,1.111),(-.89,.712),(-.985,.176)))]
    m.prism([c]+edge+[a,e,d], z, z+h, paint, bottom=True)


def build(m):
    south,east,north,corner,west = m.walls(PLAN)
    m.sides(PLAN, 0, PLAN, 1.48, granite)
    m.sides(PLAN, 1.48, PLAN, 13.29, stone)
    for w in (north,corner,west,south,east):
        w.panel(w.length/2, 13.29, w.length, 35.90,
                brick("925846" if w in (south,east) else "d1bfa6"), 0)
    m.cap(PLAN, 49.19, "a69e94")
    for w,n in ((north,9),(corner,1),(west,4)):
        street(m,w,n)
    for z,h,d,c in [(8.49,.69,.27,trim),(9.18,.24,.49,bronze),
                    (13.08,.31,.4,cream),(39.53,.55,.52,trim),
                    (47.94,.38,.45,cream),(48.32,.54,.74,slate),
                    (48.86,.33,1.03,iron)]:
        course(m,z,h,d,c)
    if m.detail:
        for z in (8.65, 12.99, 39.42, 48.53):
            course(m,z,.1,.82 if z>48 else .44,shade)
        for w in (north,corner,west):
            count = round(w.length/.49)
            for i in range(count):
                w.panel(w.length*(i+.5)/count, 8.91, .22, .22, shade, .296)
                w.panel(w.length*(i+.5)/count, 48.36, .23, .26, bronze, .775)
    for w,x,z in ((east,2.52,40.9),(south,8.3,32.9)):
        fenestration(m,w,x,z,1.02,1.98,framed=False)
    east.box(3.77,31.9,.21,.25,18.55,"c7b69c",.12)
    for w in (east,south):
        w.box(w.length/2,49.19,w.length-.22,.2,.41,shade,-.12)
    for x,length,depth,top in [(4.35,4.45,2.10,51.3),(25.64,4.66,2.22,51.7)]:
        south.box(x,49.19,length,depth,top-49.33,shade,-depth/2-.18)
        south.box(x,top-.14,length+.13,depth+.13,.14,"dad3c7",-depth/2-.18)
        south.panel(x,49.75,.86,1.13,glass("394044"),-.15)
    for s in (9.2,14.9,20.6):
        north.box(s,49.19,1.66,2.05,.23,trim,-3.3)
        north.box(s,49.42,1.37,1.72,.12,glass("809699"),-3.3)
        if m.detail:
            north.box(s,49.54,.08,1.75,.06,cream,-3.3)
    for s in (9.1,16.6,19.3):
        south.box(s,49.19,1.7,1.11,.75,metal("817f78"),-1.13)
        m.column(*south.xy(s,-1.13),49.94,.4,.13,slate,8)
    m.column(*south.xy(12.3,-.94),49.19,.67,2.16,bronze,12)
    m.column(*south.xy(12.3,-.94),51.35,.73,.23,shade,12,upper=.18)
