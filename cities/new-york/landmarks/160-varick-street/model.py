"""The printing loft between Charlton and Vandam. Local +Y follows Varick."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="160 Varick Street", at=[-74.00521302, 40.72674162],
             angle=-6.5833, group="building", view=[-3, 2, 25, 18.75, 57, 121],
             frame=420, detail=75, replace=[[0, 0, 5, 5]])

W, E, S, N = -17.687, 22.531, -27.849, 32.54
A = 11.784
# Keep the slot between the projections on the inner court.
court = [(E, 2), (19.653, 2), (19.653, -3.895), (18.058, -3.895),
         (18.058, 2.213), (9.961, 2.213), (9.961, 6.927), (A, 6.927)]
plan = [(W, S), (E, S)] + court + [(A, N), (W, N)]
loft = brick("99806e")
pier = brick("aa907a")
base = ashlar("d9caba")
trim = "ead9bd"
shade = "796451"
sash = metal("354449")
roof = "beb6a5"


def street(m, a, b, count, peaks, side):
    wall = m.wall(a, b)
    pitch = wall.length / count
    mid = wall.length / 2
    width = pitch - 1.22
    for z, h, projection, paint in [(6.05, .32, .23, trim), (14.05, .74, .24, base),
                                    (14.79, .18, .39, trim)]:
        wall.box(mid, z, wall.length, projection * 2, h, paint)
    if m.detail:
        for j in range(1, 10):
            wall.panel(mid, j*.60, wall.length, .035, "a39380", .041)
        wall.box(mid, 14, wall.length, .58, .1, shade)
    for j in range(count+1):
        x = j*pitch
        if j in (0, count):
            x += .32 if not j else -.32
        if m.detail:
            wall.box(x, 6.37, .68, .42, 7.63, base)
            wall.box(x, 13.53, .92, .56, .43, trim)
            wall.box(x, 6.4, .79, .5, .29, trim)
            for d in (-.18, 0, .18):
                wall.panel(x+d, 6.75, .055, 6.72, "af9b83", .25)
            wall.box(x, 15, .61, .29, 30.95, pier)
            wall.panel(x, 14.21, .43, .43, shade, .28)
            wall.panel(x, 14.27, .32, .32, trim, .32)
        else:
            wall.panel(x, 15, .65, 30.95, pier, .055)

    for i in range(count):
        x = (i+.5)*pitch
        high = i in peaks
        entry = side == "west" and 4 <= i <= 6
        loading = side == "south" and i >= 3
        h = 5.25 if entry or loading else 3.82
        w = pitch-.73 if entry else width-.14
        wall.panel(x, .08, w+.27, h+.23, shade, .09)
        wall.panel(x, .16, w, h, "575652" if loading else glass("354751"), .14)
        if entry:
            wall.box(x, 5.52, pitch-.02, 2.15, .22, metal("62584e"), .89)
            wall.panel(x, .23, 2.62, 2.96, glass("617378"), .18)
            wall.box(x-w/2+.04, 3.18, .18, .42, 1.68, warm("ffc382"), .15)
        if m.detail:
            if loading:
                for k in range(13):
                    wall.panel(x, .43+k*.37, w, .07, "383c3e", .19)
            else:
                for k in (-1, 0, 1):
                    wall.panel(x+k*w/4, .16, .094, h, "928777", .22)
                wall.panel(x, h-.67, w, .11, sash, .26)
                wall.panel(x, .14, w, .29, sash, .26)
            if h < 4 and side != "north":
                wall.panel(x, 4.63, 1.25, .72, sash, .09)
                for k in range(3):
                    wall.panel(x, 4.77+k*.2, 1.25, .06, "968978", .135)
            wall.panel(x, 9.72, width, .92, "9e8873", .065)
            for k in range(12):
                wall.panel(x+(k-5.5)*width/12, 9.8, .17, .75, trim, .13)
            wall.box(x, 10.56, width+.13, .38, .16, trim)

        inset = 0 if high else dict(north=1.25, south=1.79, west=.79)[side]
        if high:
            # Twin roundels over a triplet of arches under a shallow gable.
            wall.box(x, 49.8, pitch, .61, 1.27, loft, -.305)
            for out, paint in [(0, loft), (-.61, pier)]:
                m.tri(wall.pt(x-pitch/2, 51.07, out), wall.pt(x+pitch/2, 51.07, out),
                      wall.pt(x, 52.34, out), paint)
            for sign in (-1, 1):
                edge = x+sign*pitch/2
                m.quad(wall.pt(edge, 51.07), wall.pt(x, 52.34),
                       wall.pt(x, 52.34, -.61), wall.pt(edge, 51.07, -.61), trim)
                if m.detail:
                    wall.box(edge-sign*.3, 45.95, .48, .46, 5.18, pier)
                    c = x+sign*.74
                    for k in range(8):
                        def rim(t):
                            return wall.pt(c+.32*cos(t*pi/4), 50.61+.32*sin(t*pi/4), .06)
                        m.tri(wall.pt(c, 50.61, .06), rim(k), rim(k+1), trim)
        elif m.detail:
            wall.box(x, 46.57, pitch-.02, .45, .13, trim)
            wall.box(x, 49.54, pitch-.06, .36, .22, trim, -inset)

        for level in range(2, 13):
            z = 6.62+(level-2)*4.03
            if level == 3:
                z = 10.78
            h = 2.96 if level <= 3 else 2.7
            if level == 12 and not high:
                h = 2.28
            back = inset if level == 12 else 0
            color = ("506573", "627b87", "506573", "445966")[(level*3+i*7+i//3)%4]
            paint = room_window(color, *wall.pt(x, z))
            vent = (side == "north" and i == 2 and level in (4,5,6,11)
                    or side == "south" and i == 3 and level in (3,4,5,6))
            if high and level >= 11:
                for k in (-1, 0, 1):
                    c = x+k*width/3
                    if level == 12:
                        wall.arch(c, z, width*.25, h+.34, paint, .084, 6 if m.detail else 3)
                    else:
                        wall.panel(c, z, width*.25, h, paint, .084)
                    if m.detail:
                        wall.panel(c, z+1.25, width*.25, .1, sash, .13)
                continue
            if m.detail:
                wall.panel(x, z-.11, width+.22, h+.22, "443a36", .044-back)
            wall.panel(x, z, width, h, sash if vent else paint, .09-back)
            if m.detail:
                for k in (-1, 0, 1):
                    wall.panel(x+k*width/4, z, .105, h, sash, .14-back)
                for k in range(1, 9 if vent else 3):
                    wall.panel(x, z+h*k/(9 if vent else 3), width, .075,
                               "868b84" if vent else sash, .18-back)
                if 4 <= level <= 10:
                    wall.panel(x, z-.32, width+.11, .13, pier, .05)


def build(m):
    m.prism(plan, 0, 14.97, base, cap=False)
    m.prism(plan, 14.97, 46.7, loft, cap=roof)
    # Top floor recessed between the raised bays.
    p, q, r = 60.389/10, 40.218/7, 29.471/5
    crown = [(W,S),(W+q,S),(W+q,S+1.79),(E-q,S+1.79),(E-q,S),(E,S)]
    crown += court + [(A,N),(A-r,N),(A-r,N-1.25),(W+r,N-1.25),(W+r,N),(W,N)]
    for j,k in [(1,4),(5,9)]:
        crown.extend([(W,N-j*p),(W+.79,N-j*p),(W+.79,N-k*p),(W,N-k*p)])
    m.prism(crown, 46.7, 49.8, loft, cap=roof)
    street(m, (W,N), (W,S), 10, (0,4,9), "west")
    street(m, (W,S), (E,S), 7, (0,6), "south")
    street(m, (A,N), (W,N), 5, (0,4), "north")

    for x,y,length in [(E,S,29.849), (A,6.927,25.613)]:
        wall = m.wall((x,y),(x,y+length))
        for i in range(5):
            d = (i+.5)*length/5
            for j in range(12):
                if j < (5 if x == A else 4) and (x == A or i < 2):
                    continue
                z = 2.59+4.03*j
                if m.detail:
                    wall.panel(d, z-.1, 3.61, 2.62, shade, .04)
                wall.panel(d, z, 3.4, 2.4, room_window("52636a", *wall.pt(d,z)), .09)
                if m.detail:
                    for t in (-.57,.57):
                        wall.panel(d+t,z,.1,2.4,sash,.15)
                    wall.panel(d,z+1.43,3.4,.09,sash,.19)

    plant(m)


def plant(m):
    core = [(-12.73,-15.83),(-.55,-15.83),(-.55,-3.44),(-2.53,-3.44),
            (-2.53,2.5),(-.26,2.5),(-.26,14.38),(-5.63,14.38),
            (-5.63,8.64),(-10.62,8.64),(-10.62,1.91),(-5.65,1.91),
            (-5.65,-3.41),(-12.73,-3.41)]
    m.prism(core,49.8,53.6,pier,cap=roof)
    m.box(-8.12,11.5,49.8,4.98,5.72,8.5,loft,top=roof)
    m.prism([(.82,2.24),(5.74,2.24),(5.74,-3.89),(18.058,-3.89),
             (18.058,2.213),(9.961,2.213),(9.961,9.16),(.82,9.16)],
            49.8,53.9,pier,cap=roof)
    m.box(21.092,-.95,49.8,2.876,5.9,3.2,loft,top=roof)
    iron = metal("514943")
    for x in (8.08,13.77):
        y = -12.68
        for u in (-1.56,1.56):
            for v in (-1.56,1.56):
                m.box(x+u,y+v,49.8,.36,.36,1.39,iron)
        m.box(x,y,51.19,5.49,5.52,.36,iron)
        n = 16 if m.detail else 8
        m.column(x,y,51.55,2.36,3.45,"987356",n,cap=False)
        m.column(x,y,54.91,2.55,.09,iron,n,cap=False)
        m.cap([(x+2.55*cos(k*2*pi/n), y+2.55*sin(k*2*pi/n)) for k in range(n)],54.91,iron)
        m.column(x,y,55,2.55,1.32,metal("716457"),n,.16)
        if m.detail:
            for i in range(4):
                m.column(x,y,51.78+i*.91,2.4,.095,iron,n,cap=False)
    # Pale dish beside the high lift room and vented plant housings.
    m.column(-4.1,11.2,53.6,.23,1.84,iron,8)
    m.column(-4.1,11.2,55.44,.36,.57,"ded9c9",12,1.72,cap="faf5e8")
    if m.detail:
        for sign in (-1,1):
            m.box(-6.64,-9.5+sign*5.88,53.52,12,.21,.21,"817363")
        for k in range(3):
            m.box(-9.65+1.55*k,8.59,54.45,1.12,.18,2.46,iron)
        for x in (-3.6,-6.2):
            m.box(x,5.64,53.6,1.82,2.61,.61,"958b7a")
            m.column(x,5.64,54.21,.73,.15,iron,10)
        for k in range(5):
            m.box(6.1+k*2.5,-3.93,50.72,1.85,.18,2.16,iron)
    for x in (-8.5,5.2):
        m.box(x,24,49.8,9.18,4.1,3.65,metal("8b8982"),top="dfdcd2")
        if m.detail:
            for i in range(6):
                m.box(x-3.75+i*1.5,24,53.45,.085,4,.12,iron)
            for i in range(5):
                m.box(x,21.92,50.35+i*.54,8.7,.12,.26,iron)
    for x in (4.65,7.5):
        m.box(x,17.31,49.8,2.44,7.2,2.62,metal("747b78"))
        for y in (15.25,17.31,19.37):
            m.column(x,y,52.42,.9,.21,iron,10)
    if m.detail:
        for x in (5.8,6.58):
            m.box(x,9.98,53.86,.35,21.56,.34,"dedbd1")
            m.box(x,13.54,49.8,.43,.48,4.25,iron)
            m.box(x,18.9,52.42,.4,.4,1.61,iron)
            m.box(x+3.52,-.61+(x-5.8),53.86,7.25,.33,.35,"dedbd1")
