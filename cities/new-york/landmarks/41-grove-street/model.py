"""The scalloped parapet house on Grove, local south facing the street."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="41 Grove Street", group="building", at=[-74.004436, 40.73295635],
             angle=23.78875, replace=[[0, 0, 1.6, 1.6]],
             frame=390, view=[0, -7.95, 9.35, 20.87, 55, 7])

X, Y = 3.869, 8.255
cream, stone, clay = "e4d7be", "c5ad93", "ae8064"
iron, sash = metal("39383a"), "534942"
levels = (3.32, 7.25, 11.02, 14.56)


def crown(m):
    # Low shoulders rise into three unequal lobes. A continuous coping
    # follows both valleys, with returns at the party walls.
    profile = [(-X, 18.50)]
    for x, r, rise in [(-2.4, .88, .39), (0, 1.17, .87), (2.4, .88, .39)]:
        for j in range(9):
            profile.append((x-r*cos(j*pi/8), 18.5+rise*sin(j*pi/8)))
    profile.append((X, 18.50))
    for (x,z), (u,h) in zip(profile, profile[1:]):
        for low, high, mat in [((18.14,18.14),(z,h),cream),
                               ((z,h),(z+.095,h+.095),clay)]:
            a,b = low
            c,d = high
            for y in [-Y, -Y+.27]:
                pts = [(x,y,a),(u,y,b),(u,y,d),(x,y,c)]
                m.quad(*(pts if y < -8.1 else pts[::-1]),mat)
        m.quad((x,-Y,z+.095),(u,-Y,h+.095),(u,-Y+.27,h+.095),(x,-Y+.27,z+.095),stone)
    for side in (-1,1):
        x = side*X
        m.quad((x,-Y,18.14),(x,-Y+.27,18.14),(x,-Y+.27,18.595),(x,-Y,18.595),stone)
        m.box(side*(X-.105),.27,18.14,.21,2*Y-.54,.36,stone,bottom=False)
    m.box(0,Y-.135,18.14,2*X-.42,.27,.36,stone,bottom=False)
    # Service enclosure, skylight and small flues.
    m.box(.22,1.55,18.14,2.04,2.72,1.72,"aca398",bottom=False)
    m.box(.22,1.55,19.86,2.17,2.85,.14,"66676a",bottom=False)
    m.box(.22,-.53,18.14,1.66,1.44,.41,"8d8980",bottom=False)
    m.box(.22,-.53,18.55,1.48,1.25,.13,glass("91a9ae"),bottom=False)
    if m.detail:
        for x in [-.15,.22,.59]:
            m.box(x,-.53,18.68,.05,1.25,.06,stone,bottom=False)
        m.box(.26,.18,18.14,.89,.08,1.49,iron,bottom=False)
    for x,y in [(-3.13,-5.6),(-3.13,3.3),(2.98,5.6),(2.98,-2.6)]:
        m.box(x,y,18.14,.62,.82,.78,brick("a06f59"),bottom=False)
        m.box(x,y,18.92,.74,.94,.12,stone,bottom=False)
        for dy in (-.19,.19):
            m.column(x,y+dy,19.04,.12,.29,iron,8)


def opening(m, wall, x, z, w, h, arch=False, entry=False, rear=False):
    s = X+x
    assert w > .32 and h > w/2+.42
    pane = glass("384348") if entry else room_window("4b626c", *wall.pt(s,z if rear else z+.33*h))
    def skin(width, height, base, tint, out):
        if arch:
            wall.arch(s,base,width,height,tint,out,12)
        else:
            wall.panel(s,base,width,height,tint,out)
    skin(w+.24,h+.12,z,clay if arch else stone,.025)
    skin(w,h,z,sash,.05)
    skin(w-.16,h-.18,z+.08,pane,.075)
    spring = z+h-(w/2 if arch else .10)
    wall.box(s,z-.09,w+.29,.22,.11,stone,.07)
    if entry:
        wall.box(s,z,w,.15,spring-z,"49352d",.045)
        for dx in [-.29,.29]:
            wall.panel(s+dx,z+.69,.47,1.03,glass("364650"),.14)
            wall.panel(s+dx,z+.14,.44,.39,"71513c",.14)
        wall.box(s,spring-.06,w+.13,.21,.11,stone,.08)
    elif not rear:
        wall.panel(s,(spring+z)/2-.035,w,.07,sash,.10)
    if not m.detail:
        return
    if arch:
        for i in range(13):
            t = pi*(i+.5)/13
            r = w/2
            m.wire(wall.pt(s+r*cos(t),spring+r*sin(t),.036),
                   wall.pt(s+(r+.12)*cos(t),spring+(r+.12)*sin(t),.036),.012,stone)
        wall.panel(s,spring-.04,w,.08,sash,.10)
    else:
        wall.box(s,z+h,w+.16,.14,.105,stone,.04)
    if not entry:
        for dx in (-w*.16,w*.16):
            wall.panel(s+dx,z+.06,.033,h-.21,sash,.115)
        for i in ([1,2,3] if rear else [1,3]):
            wall.panel(s,z+(spring-z)*i/4,w,.035,sash,.13)


def escape(m):
    y = -Y-1.11
    for i,z in enumerate(levels):
        m.box(0,y+.56,z-.11,3.88,1.14,.11,iron)
        for x in (-1.89,1.89):
            m.wire((x,y,z),(x,-Y,z-.72),.045,iron)
            m.wire((x,y,z+.93),(x,-Y,z+.93),.035,iron)
            for j in range(1,6):
                a = y+1.11*j/6
                m.wire((x,a,z),(x,a,z+.93),.018,iron)
        m.wire((-1.89,y,z+.93),(1.89,y,z+.93),.04,iron)
        count = 24 if m.detail else 10
        for j in range(count+1):
            x = -1.89+3.78*j/count
            m.wire((x,y,z),(x,y,z+.93),.022,iron)
        if i:
            lo = levels[i-1]
            for a in [y+.12,y+.72]:
                m.beam((1.45,a,lo),(-1.33,a,z),.059,iron,5)
            for j in range(1,15):
                t = j/15
                x,h = 1.45-2.78*t,lo+(z-lo)*t
                m.box(x,y+.42,h-.04,.215,.64,.06,iron)
                if j%3 == 0:
                    m.wire((x,y+.12,h),(x,y+.12,h+.8),.022,iron)
            for x,h in [(1.45,lo),(-1.33,z)]:
                m.wire((x,y+.12,h),(x,y+.12,h+.8),.028,iron)
            m.wire((1.45,y+.12,lo+.8),(-1.33,y+.12,z+.8),.035,iron)
    for x in (-.39,.39):
        m.wire((x,y+.09,.32),(x,y+.09,levels[0]),.037,iron)
    for j in range(11):
        z = .32+.27*j
        m.wire((-.39,y+.09,z),(.39,y+.09,z),.028,iron)


def build(m):
    m.box(0,0,0,2*X,2*Y,2.94,"b9a994",top=False,bottom=False)
    m.box(0,0,2.94,2*X,2*Y,15.20,cream,top="cdc9be",bottom=False)
    crown(m)
    front = m.wall((-X,-Y),(X,-Y))
    back = m.wall((X,Y),(-X,Y))
    for j,x in enumerate((-2.40,0,2.40)):
        opening(m,front,x,.18 if j==0 else .49,1.31,2.55 if j==0 else 2.24,True,j==0)
        opening(m,back,x,.56,1.26,1.89,rear=True)
        for i,(z,h) in enumerate(zip(levels,(2.90,2.45,2.26,2.77))):
            opening(m,front,x,z+.14,1.33 if i!=3 else 1.42,h,i==3)
            opening(m,back,x,z+.32,1.25,h-.42,rear=True)
    escape(m)
    m.box(-2.4,-Y-.32,0,1.78,.68,.15,stone,bottom=False)
    # Split areaway fence leaves the approach to the left door clear.
    for a,b in [(-3.79,-3.29),(-1.51,3.79)]:
        y = -Y-1.56
        m.box((a+b)/2,y,0,b-a,.19,.22,stone,bottom=False)
        n = max(2,round((b-a)/(.15 if m.detail else .35)))
        for j in range(n+1):
            x = a+(b-a)*j/n
            m.wire((x,y,.21),(x,y,1.13),.025,iron)
        for z in (.4,1.13):
            m.wire((a,y,z),(b,y,z),.035,iron)
        x = a if a < -3 else b
        m.wire((x,y,1.13),(x,-Y,1.13),.035,iron)
        for j in range(1,9):
            m.wire((x,y+j*.17,0),(x,y+j*.17,1.13),.022,iron)
