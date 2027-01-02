"""Franklin Street loft, before the proposed seventh floor."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass

PLACE = dict(name="143–147 Franklin Street", group="building",
             at=[-74.00751826, 40.71898438], angle=-7.03,
             replace=[[0, 0, 4, 4]],
             view=[-.45, 11, 13.6, 19.98, 43, 149], frame=410)

PLAN = [(-10.88, -9.29), (-5.72, -11.51), (-5.72, -9.90),
        (9.97, -16.25), (9.975, 12.57), (-10.88, 12.57)]
IRON = metal("323239")
STONE = "ce9376"
EDGE = "e1b397"
ROOF = "57575d"


def build(m):
    m.prism(PLAN, 0, 23.55, brick("985f50"), cap=ROOF)
    f = m.wall(PLAN[4], PLAN[5])
    mid = f.length / 2
    # Projecting terminal pairs and the recessed central attic cornice.
    for i, (s, width) in enumerate(((mid-7.69, 5.42), (mid, 9.96), (mid+7.69, 5.42))):
        wing = i != 1
        d = .145 if wing else .045
        top = 23.38 if wing else 23.53
        f.box(s, 5.6, width, d+.18, top-5.6, brick("cb8664" if wing else "bf7657"), (d-.18)/2)
        for z in (9.12, 19.53):
            f.box(s, z, width, .27, .14, EDGE, d+.075)
            if m.detail:
                f.box(s, z-.14, width, .15, .14, "9c6352", d+.04)
        if wing:
            f.box(s, 23.38, width, .38, 1.1, "a17464", -.05)
            f.box(s, 24.48, width, .47, .09, STONE, -.05)
        else:
            f.box(s, 23.53, width, .55, .33, "6a5551", .09)
            f.box(s, 23.86, width, .7, .12, "8e7870", .1)
            if m.detail:
                for j in range(24):
                    f.box(s-4.72+j*.41, 23.49, .15, .23, .31, STONE, .30)
        if m.detail:
            for bottom, count in ((5.96, 6), (9.67, 17), (20, 6)):
                if wing or bottom < 6:
                    for j in range(count):
                        f.panel(s, bottom+j*.56, width-.04, .095, "aa6853", d+.022)

    floors = (5.84, 9.42, 12.95, 16.36, 19.86)
    for j, offset in enumerate((-8.75, -6.47, -3.65, -1.22, 1.22, 3.65, 6.47, 8.75)):
        s = mid+offset
        d = .145 if abs(offset)>5 else .045
        for k,z in enumerate(floors):
            arched = k in (0, 3)
            tint = room_window(("54606a", "64747b", "465561")[(j+2*k)%3], *f.pt(s,z))
            if arched:
                f.arch(s,z,1.46,2.37,IRON,d+.05,8)
                f.arch(s,z+.065,1.29,2.22,tint,d+.083,8)
                # Radial arch stones with a raised keystone.
                n = 13 if m.detail else 7
                def point(t,r,depth):
                    return f.pt(s+r*cos(t),z+1.64+r*sin(t),d+depth)
                for h in range(n):
                    a,b = pi*h/n, pi*(h+1)/n
                    key = h==n//2
                    r = 1.42 if key else 1.13
                    color = EDGE if key or (m.detail and h%2) else STONE
                    m.quad(point(a,.73,.11),point(a,r,.11),point(b,r,.11),point(b,.73,.11),color)
                    if m.detail:
                        m.quad(point(a,r,.11),point(a,r,0),point(b,r,0),point(b,r,.11),EDGE)
                if m.detail:
                    for side in (-1,1):
                        f.box(s+side*1.04,z+1.46,.2,.18,.22,"a9644e",d+.065)
            else:
                f.panel(s,z,1.39,2.1,IRON,d+.05)
                f.panel(s,z+.08,1.22,1.93,tint,d+.083)
                n = 5 if m.detail else 1
                for h in range(n):
                    a,b = h/n-.5,(h+1)/n-.5
                    m.quad(f.pt(s+a*1.39,z+2.1,d+.12),f.pt(s+b*1.39,z+2.1,d+.12),
                           f.pt(s+b*1.86,z+2.76,d+.12),f.pt(s+a*1.86,z+2.76,d+.12),
                           STONE if h%2 else EDGE)
            f.panel(s,z+1.05,1.31,.085,IRON,d+.115)
            if m.detail:
                f.box(s,z-.09,1.55,.245,.105,STONE,d+.08)
                if k==0:
                    f.panel(s,z+.07,.045,2.2,IRON,d+.14)
                    f.panel(s,z+1.67,1.3,.045,IRON,d+.14)
                for dx in (-.695,.695):
                    f.box(s+dx,z,.07,.145,1.64 if arched else 2.1,"704d43",d+.04)
    storefront(m,f,mid)
    escape(m,f,mid,floors)

    # Both oblique back elevations terminate at the small return.
    for edge,count in ((0,2),(2,7)):
        wall=m.wall(PLAN[edge],PLAN[edge+1])
        wall.box(wall.length/2,23.55,wall.length,.22,.38,"946556",-.11)
        for k,z in enumerate(floors):
            for j in range(count):
                s=wall.length*(j+.5)/count
                wall.panel(s,z,1.32,2.12,IRON,.032)
                wall.panel(s,z+.08,1.16,1.94,room_window("59656a",*wall.pt(s,z)),.065)
                if m.detail:
                    wall.box(s,z-.1,1.52,.18,.13,"b58971",.04)
                    wall.panel(s,z+1.13,1.19,.08,IRON,.09)
                    wall.panel(s,z+.08,.05,1.94,IRON,.12)
    m.box(-10.74,1.69,23.55,.24,21.55,.43,"946556")
    m.box(-8.2,5.2,23.55,4.4,13.7,.045,"494950")
    m.box(-9,11.04,23.55,2.55,2.56,1.07,"786661")
    m.box(-9,11.04,24.62,2.74,2.72,.13,"94867c")
    for x,y in ((-9,-7),(-7.6,-7.6),(4,-11.9),(7,-10)):
        m.column(x,y,23.55,.23,.71,"96928b",8)
        if m.detail:
            m.column(x,y,24.26,.31,.08,"c5bfb4",8)
    m.box(-4.45,-9.58,23.55,2.95,.47,.36,"aca9a1",-.38)


def storefront(m,f,c):
    paint = metal("494342")
    f.box(c,0,20.68,.25,5.58,paint,.085)
    f.box(c,4.52,20.77,.48,.88,"514944",.23)
    f.box(c,5.4,20.79,.74,.27,IRON,.32)
    if m.detail:
        for z in (4.53,5.27,5.52):
            f.box(c,z,20.78,.26,.07,"77665a",.46 if z<5.4 else .63)
    for x in (-10,-7,-4,2.9,10):
        f.box(c+x,.79,.43,.39,3.73,IRON,.31)
        if m.detail:
            f.box(c+x,4.1,.59,.48,.32,"655953",.31)
            for dx in (-.11,0,.11):
                f.panel(c+x+dx,1.2,.042,2.8,"756a5c",.53)
    for j,(x,w) in enumerate(((-8.49,2.27),(-5.46,2.3),(-2.18,2.68),(1.03,2.89),(4.72,2.92),(8.15,2.94))):
        s=c+x
        f.panel(s,3.48,w,.86,glass("675e56"),.25)
        if j:
            f.panel(s,1.47,w,1.79,glass("857764" if j in (3,4) else "625e58"),.25)
        if m.detail:
            f.box(s,3.31,w+.12,.15,.13,IRON,.26)
            f.panel(s,3.48,.085,.86,IRON,.29)
            if j not in (3,4):
                f.box(s,.83,.115,.135,2.47,IRON,.27)
            for dx in (-w/4,w/4):
                f.panel(s+dx,1,w*.43,.32,"383637",.26)
    f.box(c,0,20.64,1.37,.82,"514641",.86)
    for x in (-3.46,8.22):
        for k in range(4):
            f.box(c+x,0,3,.28,.205*(4-k),"756054",1.685+k*.28)
        for side in (-1,1):
            s=c+x+side*1.46
            for out,h in ((1.34,.82),(2.51,.2)):
                f.box(s,h,.065,.065,1,IRON,out)
            m.beam(f.pt(s,1.82,1.34),f.pt(s,1.2,2.51),.047,IRON,4)
    if m.detail:
        for x in (-9.1,-7.4,-5.7,-1.4,.1,1.6,3.1,4.6,6.1):
            f.box(c+x,.38,.86,.21,.27,IRON,1.58)
        for x in (-3.1,.9,4.9,8.9):
            m.beam(f.pt(c+x,5.08,.44),f.pt(c+x,4.94,.89),.037,IRON,5)
            m.column(*f.xy(c+x,.89),4.78,.2,.18,"dfc5a3",8,upper=.05)


def escape(m,f,c,floors):
    for k,z in enumerate(floors):
        f.box(c,z-.18,4.48,1.26,.14,IRON,.65)
        f.box(c,z+.94,4.48,.075,.075,IRON,1.24)
        for x in (-2.19,-.76,.76,2.19):
            f.box(c+x,z-.04,.063,.067,.99,IRON,1.24)
        for side in (-1,1):
            s=c+side*2.19
            f.box(s,z+.93,.067,1.26,.065,IRON,.65)
            if m.detail:
                m.beam(f.pt(s,z-.81,.03),f.pt(s,z-.16,1.14),.045,IRON,4)
                for j in range(5):
                    y=.19+j*.21
                    m.wire(f.pt(s,z-.04,y),f.pt(s,z+.95,y),.018,IRON)
        if m.detail:
            f.box(c,z+.28,4.46,.06,.055,IRON,1.24)
            for j in range(1,24):
                x=c-2.2+j*4.4/24
                m.wire(f.pt(x,z-.04,1.24),f.pt(x,z+.95,1.24),.017,IRON)
        if k:
            lo=floors[k-1]
            for y in (.42,1.02):
                m.beam(f.pt(c+.62,lo-.04,y),f.pt(c-.62,z-.05,y),.065,IRON,4)
            for j in range(1,11):
                t=j/11
                f.box(c+.62-1.24*t,lo+(z-lo)*t-.07,.21,.74,.07,IRON,.72)
    if m.detail:
        for x in (-2.07,-1.55):
            f.box(c+x,2.86,.055,.055,3.85,IRON,1.32)
        for j in range(12):
            f.box(c-1.81,2.94+.32*j,.55,.045,.045,IRON,1.32)
