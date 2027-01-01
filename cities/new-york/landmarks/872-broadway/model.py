"""Hawes Building. Street walls run counterclockwise from the Broadway corner."""
from math import pi, cos, sin
from art import brick, glass, metal, room_window

PLACE = dict(name="Hawes Building", group="building", at=[-73.98992468, 40.73759506],
             angle=0, replace=[[0, 0, 2, 2]], view=[-1, 0, 8.1, 20.22, 49, 161])

corner = (-8.275, 8.709)
south = (-10.208, -2.195)
heel = (13.941, -6.142)
tip = (15.137, -4.279)
plan = [corner, south, heel, tip, (-7.745, 8.415)]
red = brick("963f39")
stone, cream, chalk = "d5c6ad", "ecdcc1", "f5efe1"
iron, bronze, rim = "392d33", "60454a", "86665d"
slate = metal("343338")


def shell(m, wall, x):
    # Alternating ridges and hollows fan out from a single hinge.
    root = wall.pt(x, 13.67, .36)
    def flute(i):
        a = pi*i/22
        return wall.pt(x+.62*cos(a), 13.69+.48*sin(a), .39 if i%2 else .25)
    for i in range(22):
        m.tri(root, flute(i), flute(i+1), cream if i%2 else "a4937b")
    wall.box(x, 13.59, .24, .19, .15, stone, .33)


def show_bay(m, w, x):
    w.panel(x, 4.35, 3.86, 9.36, iron, .067)
    for i, z in enumerate((4.49, 7.78, 11.07)):
        pane = room_window(("557180", "718995", "627988")[i], *w.pt(x, z))
        w.panel(x, z, 3.52, 2.43, pane, .10)
        for d in (-.69, .69):
            w.panel(x+d, z, .105, 2.43, iron, .14)
        w.panel(x, z+1.72, 3.54, .115, iron, .17)
        if i < 2:
            w.panel(x, z+2.57, 3.42, .57, bronze, .12)
            if m.detail:
                for dz in (2.55, 3.13):
                    w.box(x, z+dz, 3.56, .09, .055, rim, .16)
    for side in (-1, 1):
        u = x+side*2.05
        w.box(u, 4.34, .42, .2, 9.62, stone, .09)
        if m.detail:
            w.box(x+side*1.86, 4.34, .08, .11, 9.32, cream, .19)
            for j in range(21):
                w.panel(u, 4.45+.45*j, .36, .032, "897865", .217)
    w.box(x, 13.61, 3.8, .24, .35, cream, .09)
    if m.detail:
        for j in (-4,-3,-2,2,3,4):
            w.panel(x+.4*j, 13.64, .035, .32, "92826f", .245)
        shell(m, w, x)


def escape(m, w, x):
    for level in range(3):
        z = 4.65+3.29*level
        w.box(x, z, 3.55, 1.08, .12, slate, .54)
        for h in (.48, 1.03):
            w.box(x, z+h, 3.55, .064, .065, slate, 1.05)
        for i in range(13 if m.detail else 5):
            w.box(x-1.74+i*(.29 if m.detail else .87), z+.12, .048, .055, .93, slate, 1.05)
        for d in (-1.73, 1.73):
            w.box(x+d, z+1.03, .068, 1, .07, slate, .54)
            if m.detail:
                m.beam(w.pt(x+d,z-.82), w.pt(x+d,z,1), .054, slate, 4)
        if level < 2:
            for depth in (.26, .84):
                m.beam(w.pt(x-1.53,z+.12,depth), w.pt(x+1.53,z+3.3,depth), .075, slate, 4)
            if m.detail:
                for i in range(1,14):
                    w.box(x-1.53+i*.219,z+.23*i,.245,.61,.055,slate,.55)


def side_street(m, w):
    end = w.length
    show_bay(m, w, end-2.84)
    for i, z in enumerate((4.89, 8.18, 11.47)):
        for j, t in enumerate((6.68, 9.13, 11.66, 13.82, 16.04, 18.56, 21.08, 23.55, 25.52)):
            if i == 2 and j in (0, 2, 5, 7):
                continue
            x = end-t
            width = 1.39 if j == 5 else 1.04
            w.panel(x,z,width+.21,2.06,iron)
            w.panel(x,z+.1,width,1.86,room_window("536471", *w.pt(x,z)),.072)
            w.box(x,z-.09,width+.32,.19,.11,"733632",.068)
            if m.detail:
                w.panel(x,z+.99,width,.08,iron,.108)
                w.box(x,z+2.06,width+.28,.13,.13,"ab5545",.053)
    escape(m, w, end-18.56)
    # Smaller shop and service entrances on the long facade.
    w.panel(12.17,.23,9.64,3.28,iron)
    for j in range(5):
        x = 8.47+j*1.85
        w.panel(x,.42,1.68,2.88,room_window("50616a",*w.pt(x,.42)),.075)
        w.panel(x,2.6,1.69,.1,bronze,.115)
    w.box(12.17,3.38,9.82,.52,.32,"c5bdac",.22)
    for x in (1.48, 5.82, 18.62):
        w.panel(x,.14,1.78,3.13,iron)
        w.panel(x,.28,1.49,2.82,bronze,.075)
        w.panel(x,1.07,1.18,1.77,glass("394750"),.11)
        w.box(x,3.26,1.94,.24,.15,"733632",.065)
        if m.detail:
            w.box(x,.04,1.85,.43,.18,"978575",.18)
    w.panel(20.1,2.2,.85,.91,iron)
    if m.detail:
        for i in range(6):
            w.panel(20.1,2.26+i*.14,.78,.045,rim,.087)


def shop(m, wall, count):
    length = wall.length
    wall.panel(length/2,0,length,3.4,slate)
    span = length/count
    for j in range(count):
        x = (j+.5)*span
        wall.panel(x,.34,span-.14,2.94,room_window("829ca1",*wall.pt(x,.34)),.075)
        wall.panel(x,2.59,span,.1,chalk,.114)
        wall.box(x-span/2,0,.14,.21,3.4,chalk,.052)
        if m.detail:
            wall.box(x,3.15,span-.16,.28,.15,slate,.15)
            for s in (-1,1):
                m.beam(wall.pt(x+s*(span/2-.17),2.48),wall.pt(x+s*(span/2-.17),3.15,.43),.033,slate,4)
    wall.box(length-.07,0,.14,.21,3.4,chalk,.052)


def roof(m, front, side):
    # Pale membrane, low coping and a cluster of services near the party wall.
    for a,b in ((south,heel),(heel,tip)):
        w = m.wall(a,b)
        w.box(w.length/2,15.26,w.length,.21,.31,"a89483",-.112)
    for w in (front,side):
        w.box(w.length/2,15.26,w.length,.24,.31,"d8ccba",-.12)
    back = m.wall(south,heel)
    back.box(2.56,15.26,3.42,2.21,1.94,"785347",-1.46)
    back.box(2.56,17.2,3.58,2.36,.16,"555152",-1.46)
    for s,d in ((7.6,5.65),(7.4,1.26)):
        back.box(s,15.26,1.18,1.58,.23,"78716b",-d)
        back.box(s,15.49,1,1.42,.08,glass("6c777a"),-d)
    for i in range(4):
        x,y = back.xy(9.25+i*1.12,-.94-i*.51)
        m.box(x,y,15.26,1.02,.94,.86,"958f82",.26,top="dbd5c8")
        if m.detail:
            m.column(x,y,16.12,.35,.06,slate,10)
    for i in range(5):
        back.box(15+i*1.49,15.26,1.25,.62,.43,"b6afa1",-.78)
    if m.detail:
        back.box(17.8,15.7,7.35,.21,.18,"ded9ca",-.76)


def build(m):
    front = m.wall(corner,south)
    side = m.wall(tip,corner)
    a,b = front.xy(2.13),side.xy(side.length-2.13)
    m.prism([a,south,heel,tip,b],0,3.4,red,cap=False)
    m.prism(plan,3.4,15.26,red,cap="c9c2b3",bottom=True)
    front.panel(front.length/2,4.22,front.length,10.55,stone,.028)
    for x in (2.82,8.25):
        show_bay(m,front,x)
    side_street(m,side)
    shop(m,m.wall(a,south),3)
    shop(m,m.wall(side.xy(side.length-5.38),b),1)
    door = m.wall(b,a)
    shop(m,door,2)
    for f in (.25,.75):
        door.panel(door.length*f,.09,door.length*.5-.18,2.46,glass("435966"),.14)
        if m.detail:
            door.box(door.length*(.46 if f<.5 else .54),.92,.05,.095,.58,bronze,.21)
    m.column(*front.xy(.14,-.13),0,.139,3.4,chalk,10)
    m.column(*front.xy(.14,-.13),0,.237,.21,stone,10)
    # Miter the two projecting orders at the acute corner.
    for w,sign in ((front,1),(side,-1)):
        start = 0 if sign==1 else w.length
        w.box(start+sign*.21,4.31,.41,.18,10.08,cream,.075)
        if m.detail:
            for j in range(22):
                w.panel(start+sign*.21,4.46+j*.45,.4,.035,"968271",.19)
    def course(z,h,d,tint,run):
        nose = (corner[0]-.74*d,corner[1]+1.555*d)
        outline = [nose,front.xy(front.length,d),south,corner,side.xy(side.length-run),side.xy(side.length-run,d)]
        m.prism(outline,z,z+h,tint,bottom=True)
    for z,h,d,c in ((3.4,.72,.17,chalk),(4.12,.14,.28,stone),(4.26,.13,.42,chalk)):
        course(z,h,d,c,5.47)
    for z,h,d,c in ((14.37,.16,.22,bronze),(14.53,.49,.15,bronze),
                    (15.02,.26,.47,iron),(15.28,.16,.62,bronze),(15.44,.13,.7,iron)):
        course(z,h,d,c,side.length)
    if m.detail:
        course(14.87,.064,.24,rim,side.length)
        course(3.59,.063,.21,stone,5.47)
        for w,n in ((front,16),(side,39)):
            for j in range(n):
                w.box((j+.5)*w.length/n,14.89,.21,.36,.31,bronze,.32)
    roof(m,front,side)
