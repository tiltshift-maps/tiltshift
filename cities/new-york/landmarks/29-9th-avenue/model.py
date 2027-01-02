"""Ninth Avenue at West 13th. Local east faces the avenue."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window, clear_glass

PLACE = dict(name="Soho House New York", group="building",
             at=[-74.00603268, 40.74059432], angle=-29.08,
             replace=[[0, 0, 4, 4]], view=[2, -2, 13, 19.05, 48, -42])

X, Y = 14.62, 15.262
buff, reveal, jack = brick("d3ab80"), brick("ba9169"), brick("c79c70")
iron, stone, bronze = metal("303036"), "e5ccab", metal("74604e")
deck, trim = "d9b698", "a97b58"


def frontage(m, w, avenue):
    # Positions from the common corner, reversed on the cross street.
    L = w.length
    def along(t):
        return (t if avenue else 30.524-t)*L/30.524

    centers = [along(t) for t in (5.55, 11.05, 16.55, 22.05)]
    ends = [along(t) for t in (2.05, 26.35, 28.7)]
    fine = m.detail
    # Leave real reveals under the four tall archivolts.
    r = 1.89 if avenue else 1.81
    floor, spring = 9.24, 18.14
    w.panel(L/2, 0, L, floor, buff, 0)
    w.panel(L/2, spring+r, L, 24.5-spring-r, buff, 0)
    edge = 0
    for c in sorted(centers):
        w.panel((edge+c-r)/2, floor, c-r-edge, spring+r-floor, buff, 0)
        edge = c+r
        w.arch(c, floor, 2*r, spring+r-floor, reveal, -.27, 12)
        def arc(a, d=0, radius=r):
            return w.pt(c+radius*cos(a), spring+radius*sin(a), d)
        for j in range(12):
            a,b = j*pi/12, (j+1)*pi/12
            m.quad(arc(b), arc(a), w.pt(c+r*cos(a), spring+r),
                   w.pt(c+r*cos(b), spring+r), buff)
            m.quad(arc(a), arc(b), arc(b,-.27), arc(a,-.27), reveal)
            if fine:
                m.quad(arc(a,.023), arc(a,.023,r+.24),
                       arc(b,.023,r+.24), arc(b,.023), jack if j%2 else buff)
        for q in (-r,r):
            m.quad(w.pt(c+q,floor), w.pt(c+q,spring),
                   w.pt(c+q,spring,-.27), w.pt(c+q,floor,-.27), reveal)
        w.box(c, floor-.07, 2*r+.06, .42, .12, stone, -.08)
    w.panel((L+edge)/2, floor, L-edge, spring+r-floor, buff, 0)

    def sash(c, z, width, h, depth=0, bowed=False, shop=False):
        assert width > .3 and h > .5
        pane = room_window("466075" if not shop else "374550", *w.pt(c,z))
        def face(b, base, span, height, paint, off):
            w.panel(b, base, span, height, paint, depth+off)
            if bowed:
                for i in range(8):
                    def crown(k, low):
                        t = k/4-1
                        return w.pt(b+t*span/2, base+height+(0 if low else .43*(1-t*t)), depth+off)
                    m.quad(crown(i,1), crown(i+1,1), crown(i+1,0), crown(i,0), paint)
        face(c,z,width,h,iron,.024)
        face(c,z+.095,width-.19,h-.19,pane,.051)
        if fine:
            w.panel(c,z+h*(.74 if shop else .52),width-.1,.085,iron,depth+.08)
            if width>1.6:
                for dx in ((-.24,.24) if bowed or shop else (0,)):
                    w.panel(c+dx*width,z+.05,.105,h+(.24 if bowed else -.1),iron,depth+.09)
            w.box(c,z-.095,width+.22,.23,.11,stone,depth+.04)
            if not bowed:
                w.box(c,z+h+.02,width+.25,.18,.14,iron if width>1.6 else jack,depth+.05)
    for c in centers:
        sash(c,.18,3.5,4.02,shop=True)
        sash(c,5.64,3.42,1.98,bowed=True)
        for z in (9.38,13.03,16.68):
            sash(c,z,2.52,2.21,-.27)
        for dx in (-.73,.73):
            sash(c+dx,20.96,.99,2.04)
    for c in ends:
        sash(c,.19,1.38,4,shop=True)
        for z in (5.65,9.4,13.05,16.7,20.96):
            sash(c,z,.94,2.06)
    for z,d,h,color in ((23.54,.17,.13,stone),(23.77,.14,.49,jack),
                        (24.26,.42,.24,stone)):
        w.box(L/2,z,L,d,h,color,d/2)
    if fine:
        for i in range(57):
            w.box((i+.5)*L/57,23.8,.24,.19,.43,buff,.19)
    # Two different entrance shelters.
    center = along(27.55) if avenue else 4.48
    span = 5.18 if avenue else 8.6
    w.box(center,4.44,span,2.62,.16,iron,1.3)
    for i in range(3):
        s = center+span*(i-1)*.43
        m.beam(w.pt(s,5.55), w.pt(s,4.52,2.51), .048,bronze,4)
    if avenue:
        w.box(center,0,4.26,2.24,3.21,iron,1.11)
        w.panel(center, .81,3.7,2.11,glass("475058"),2.25)
        w.box(center,3.21,4.42,2.39,.35,metal("444145"),1.18)
        if fine:
            for i in range(6):
                w.box(center+(i-2.5)*.79,4.6,.08,2.59,.085,bronze,1.3)


def terrace(m):
    m.box(4.55,-7.14,24.5,19.9,16.12,.3,deck)
    m.box(3.16,-6.78,24.8,10.95,4.85,.14,"f4e4cd")
    m.box(3.16,-6.78,24.94,10.38,4.31,.042,"54ced6")
    for i in range(9):
        x = -4+i*2.05
        m.box(x,-13.21,24.8,1.02,2.35,.25,"f5e3c8")
        if m.detail:
            m.box(x,-12.42,25.05,.96,.64,.18,"e4b991")
            m.box(x,-13.66,25.05,1.04,.35,.05,"a96e57")
    for w in [m.wall((-5.4,-15.12),(14.48,-15.12)),
              m.wall((14.48,-15.12),(14.48,1.85))]:
        w.panel(w.length/2,24.78,w.length,1.46,clear_glass("93b1b9"),0)
        w.box(w.length/2,26.22,w.length,.09,.085,iron)
        for i in range(11):
            w.box(i*w.length/10,24.76,.075,.075,1.51,iron)
    for i in range(4):
        y = -8.7+i*2.68
        m.box(12.51,y,24.8,1.92,1.15,.37,trim)
        m.box(12.51,y,25.17,1.97,1.18,.14,"f5e3c8")
        if m.detail:
            m.column(10.81,y,24.8,.13,.58,bronze,6)
            m.column(10.81,y,25.38,.47,.09,stone,10)
    # Screen between the sun loungers and pool.
    for i in range(7):
        m.box(-5.1+i*2.82,-10.86,24.8,.13,.14,2.06,bronze)
    m.box(3.36,-10.86,26.86,17.1,.18,.16,bronze)


def build(m):
    sw,se,ne,nw = (-X,-Y),(X,-Y),(X,Y),(-X,Y)
    frontage(m,m.wall(sw,se),False)
    frontage(m,m.wall(se,ne),True)
    m.cap([sw,se,ne,nw],24.5,"756961")
    for w, start, count in [(m.wall(ne,nw),8.7,7),(m.wall(nw,sw),2.4,9)]:
        w.panel(w.length/2,0,w.length,24.5,brick("ae7959"),0)
        for i in range(count):
            c = start+i*3.06
            for z in (13.25,16.9,20.96):
                w.panel(c,z,1.24,1.99,room_window("495567",*w.pt(c,z)),.032)
                if m.detail:
                    w.panel(c,z+1,1.29,.095,iron,.058)
                    w.box(c,z-.13,1.49,.16,.14,stone,.04)
    terrace(m)
    # Roof contours in the registered footprint frame.
    def house(plan, h, color):
        m.prism(plan,24.5,h,color,cap="e2d8c9")
    house([(-.68,1.85),(X,1.85),(X,Y),(8.8,Y),(8.8,10.04),
           (5.55,10.04),(5.55,5.22),(-2.48,5.22),(-3.97,3.02),(-.68,3.02)],26.9,bronze)
    house([(3.81,10.93),(4.94,10.93),(4.94,10.04),(8.8,10.04),
           (8.8,Y),(3.81,Y)],32.6,metal("81776b"))
    house([(-1.49,12.64),(3.81,12.64),(3.81,Y),(-1.49,Y)],26.5,iron)
    house([(-X,-Y),(-5.46,-Y),(-5.46,-6.7),(-8.46,-6.7),
           (-8.46,-10.03),(-X,-10.03)],27.1,buff)
    house([(-X,-10.03),(-8.46,-10.03),(-8.46,-6.7),(-5.46,-6.7),
           (-5.46,0),(-X,9.31)],29,metal("86796b"))
    house([(-X,9.31),(-10.44,5.14),(-3.82,11.62),(-7.36,Y),(-X,Y)],27,bronze)
    m.prism([(-X,13.41),(-12.21,10.88),(-9.49,13.33),(-11.64,Y),(-X,Y)],27,29.8,iron,cap="ded4c8")
    for w in (m.wall((-.68,1.85),(X,1.85)),m.wall((X,1.85),ne)):
        for i in range(8):
            c = (i+.5)*w.length/8
            w.panel(c,24.91,w.length/8-.11,1.77,glass("62818c"))
    for x in (-.16,2.93):
        m.box(x,7.86,24.5,2.86,3.18,2.64,"a29c91")
        m.column(x,7.86,27.14,1.23,.16,iron,14)
        if m.detail:
            m.column(x,7.86,27.3,.28,.12,stone,8)
            for i in range(3):
                m.box(x,7.86,27.31,2.36,.1,.05,"aca79c",i*pi/3)
    if m.detail:
        for i in range(5):
            m.box(-12.8,-7.9+i*2.45,29,2,1.7,.69,"b6b0a7")
            m.column(-12.8,-7.9+i*2.45,29.69,.61,.1,iron,10)
        for i in range(6):
            m.box(6.86,10.0,28.24+i*.37,2.94,.13,.17,bronze)
            m.box(6.29,15.31,28.1+i*.37,3.96,.12,.18,iron)
