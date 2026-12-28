"""The eastern half of Bernstein's pair on West Fourth."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="140 West 4th Street", at=[-74.0004197, 40.73119443],
             angle=-33.079575, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 10, 11.8, 20.35, 57, -157])

# From the rear west corner, clockwise on the street photograph's left is east.
PLAN = [(-5.1922,-14.8157),(4.84,-14.8157),(4.8392,-8.431),
        (3.2601,-7.2572),(3.2585,7.077),(4.8374,8.6241),
        (4.8367,14.7981),(-5.1955,14.7981),(-5.195,10.9168),
        (-3.7786,10.9169),(-3.7775,1.0736),(-2.6539,1.0737),
        (-2.6535,-3.4581),(-3.777,-3.4581),(-3.7762,-10.6997),
        (-5.1927,-10.6997)]
STONE, PALE, SHADE = "d4af82", "eed2a3", "a37859"
IRON, INK = "302e33", "392c2a"
LEVELS = [2.54, 6.05, 9.28, 12.4, 15.52, 18.84]


def escape(m, w, center, width, run):
    for i,z in enumerate(LEVELS):
        z -= .14
        w.box(center,z,width,1.09,.10,IRON,.57)
        w.box(center,z+.92,width,.055,.06,IRON,1.09)
        for side in (-1,1):
            x = center+side*(width/2-.04)
            if not m.detail:
                w.panel(x,z,.06,.96,IRON,1.08)
            else:
                w.box(x,z+.92,.06,1.08,.06,IRON,.56)
                w.box(x,z,.06,.06,.96,IRON,1.08)
                m.wire(w.pt(x,z-.48,.05),w.pt(x,z,1),.032,IRON)
        if m.detail:
            n = int(width/.15)
            for j in range(1,n):
                x = center+width*(j/n-.5)
                m.wire(w.pt(x,z+.09,1.08),w.pt(x,z+.93,1.08),.018,IRON)
            m.wire(w.pt(center-width/2,z+.37,1.08),
                   w.pt(center+width/2,z+.37,1.08),.024,IRON)
        if i:
            low = LEVELS[i-1]-.04
            for d in (.33,.92):
                m.beam(w.pt(center-run/2,low,d),w.pt(center+run/2,z+.09,d),.073,IRON,4)
            if m.detail:
                for j in range(1,13):
                    w.box(center+run*(j/13-.5),low+(z+.09-low)*j/13,
                          .19,.61,.045,IRON,.62)


def front(m):
    w = m.wall((-.1794,14.7981),(-1.1794,14.7981))
    def band(z,h,depth,paint,width=10.01):
        w.box(0,z,width,depth,h,paint,depth*.5)
    def arch(x,z,r,t,paint,out,flat=1):
        n = 14 if m.detail else 8
        def p(j,a):
            return w.pt(x+a*cos(pi*j/n),z+a*flat*sin(pi*j/n),out)
        for j in range(n):
            m.quad(p(j,r),p(j,r+t),p(j+1,r+t),p(j+1,r),
                   PALE if j%3==1 else paint)
    w.panel(0,0,10.03,21.85,brick("a65042"),.016)
    w.panel(0,0,10,2.25,"ac8368",.04)
    for z,h,d,c in [(5.35,.1,.1,STONE),(5.75,.16,.16,STONE),(5.92,.1,.24,PALE),
                    (7.94,.12,.09,STONE),(8.96,.18,.18,STONE),(9.15,.12,.27,PALE),
                    (18.44,.21,.16,STONE),(18.7,.12,.24,PALE),
                    (20.88,.14,.23,STONE),(21.04,.56,.24,"64463b"),
                    (21.58,.14,.49,"88634c"),(21.72,.14,.64,"473936")]:
        band(z,h,d,c)
    if m.detail:
        for j in range(-11,12):
            x = j*.43
            w.box(x,21.09,.15,.4,.5,"a27c59",.22)
            w.box(x,8.88,.14,.18,.15,PALE,.09)
            w.panel(x,5.44,.085,.31,STONE,.06)
        for j in range(5):
            w.panel(0,2.45+j*.53,10,.105,STONE,.05)
    for s in (-1,1):
        x = s*3.18
        # Basement restaurant openings and different awnings.
        w.panel(x,0,3.35,2.12,INK,.09)
        w.panel(x,.06,2.88,1.77,glass("435155"),.115)
        w.box(x,.02,.08,.14,1.91,IRON,.17)
        w.box(x,1.96,3.5,1.32,.34,IRON if s<0 else "487451",.69)
        if s>0:
            for j in range(15):
                w.panel(x+(j-7)*.23,1.88,.23,.41,
                        ("b73931","faf0d0","408357")[j%3],1.37)
        w.panel(x,2.43,2.46,2.58,STONE,.09)
        w.panel(x,2.49,2.18,2.45,INK,.115)
        for k in (-1,1):
            u=x+k*.53
            w.panel(u,2.58,.92,2.24,room_window("58707a",*w.pt(u,2.58)),.14)
        w.panel(x,3.52,2.13,.07,INK,.17)
        arch(x,4.95,1.15,.19,STONE,.17,.28)
    # Rusticated portal, glazed fanlight, double leaf doors.
    w.box(0,1.33,2.51,.19,4.17,STONE,.11)
    w.arch(0,1.36,1.84,3.82,INK,.225)
    w.arch(0,1.47,1.56,3.53,glass("534c42"),.254)
    arch(0,4.23,.94,.26,PALE,.27)
    w.panel(0,4.16,1.7,.11,INK,.29)
    w.panel(0,1.43,.1,2.76,INK,.29)
    for s in (-1,1):
        w.box(s*1.08,1.3,.32,.33,2.98,PALE,.17)
        w.box(s*1.08,4.13,.4,.4,.18,STONE,.2)
        w.panel(s*.43,1.49,.69,.36,INK,.29)
        if m.detail:
            for j in range(5):
                w.panel(s*.43,2+j*.42,.72,.039,INK,.29)
    band(5.46,.38,.35,SHADE,2.56)
    band(5.84,.16,.53,STONE,2.77)
    for j in range(-3,4):
        w.box(j*.34,5.5,.15,.23,.31,PALE,.33)
    for j in range(8):
        w.box(0,0,2.44+max(0,2-j)*.23,.3,(j+1)*.18,"90554a",2.35-j*.29)
    for s in (-1,1):
        m.beam(w.pt(s*1.17,1.02,2.29),w.pt(s*1.17,2.34,.26),.046,IRON)
        for j in range(8):
            w.box(s*1.17,.18*j,.085,.085,1.05,IRON,2.29-j*.29)
        m.column(*w.xy(s*1.17,2.29),0,.121,1.16,IRON,8)
    for k in range(-2,3):
        x = k*1.82
        for i,z in enumerate(LEVELS[1:],1):
            pane=room_window(("506575","647983","455464")[(k+i)%3],*w.pt(x,z))
            if i==4:
                w.arch(x,z,1.17,2.54,INK,.08)
                w.arch(x,z+.07,1,2.38,pane,.11)
                arch(x,z+1.95,.61,.22,STONE,.16)
            else:
                w.panel(x,z,1.12,2.02,INK,.08)
                w.panel(x,z+.07,.97,1.87,pane,.11)
            if i==1:
                arch(x,z+2,.58,.22,STONE,.14,.45)
                w.box(x,z+2.19,.19,.16,.47,PALE,.12)
            if m.detail:
                w.panel(x,z+.98,1.02,.067,INK,.13)
                w.box(x,z-.06,1.23,.18,.105,STONE,.12)
                if i in (2,3):
                    w.panel(x,z+2.29,1.04,.52,STONE,.078)
                    w.panel(x,z+2.37,.84,.36,"9c493a",.098)
                    w.panel(x,z+2.45,.24,.2,PALE,.12)
                if (k,i) in [(-1,1),(-1,2),(2,3),(-2,4)]:
                    w.box(x,z,.62,.45,.38,"b8b3a8",.29)
                    w.panel(x,z+.07,.52,.24,"726d67",.54)
    for j in range(6):
        x=(j-2.5)*1.82
        w.box(x,9.29,.29,.13,8.15,brick("ad5848"),.085)
        w.box(x,17.36,.45,.21,.19,STONE,.14)
        if m.detail:
            for z in (19.14,19.58,20.02,20.46):
                w.panel(x,z,.53,.1,STONE,.08)
    escape(m,w,-3.67,2.04,-1.48)
    escape(m,w,2.86,3.55,2.45)


def build(m):
    m.prism(PLAN,0,21.86,brick("865347"),cap="d4cfc4")
    front(m)
    for j in (0,3,9,11,13):
        w=m.wall(PLAN[j],PLAN[j+1])
        n={0:5,3:6,9:4,11:2,13:3}[j]
        for i,z in enumerate(LEVELS):
            for k in range(n):
                s=w.length*(k+.5)/n
                w.panel(s,z,1.04,1.86,INK)
                w.panel(s,z+.065,.89,1.72,room_window("52616a",*w.pt(s,z)),.065)
                if m.detail:
                    w.panel(s,z+.91,.93,.066,INK,.096)
                    w.box(s,z-.09,1.16,.17,.11,"b38b72",.085)
        if not j:
            escape(m,w,5,3.77,-2.68)
    for a,b in zip(PLAN,PLAN[1:]+PLAN[:1]):
        w=m.wall(a,b)
        w.box(w.length/2,21.86,w.length,.16,.34,"ae9985",-.08)
    # Flat panel banks flanking the roof access and skylights.
    for y,count in [(13.1,5),(7.65,3),(-8.42,3),(-13.12,5)]:
        for k in range(count):
            x=(k-(count-1)/2)*1.84-.16
            m.box(x,y,21.86,1.76,2.56,.25,metal("989898"))
            m.box(x,y,22.11,1.63,2.44,.05,"494c54")
            if m.detail:
                m.box(x,y,22.16,.045,2.42,.035,"828384")
                m.box(x,y,22.16,1.62,.04,.035,"828384")
    m.box(-.97,-1.12,21.86,2.66,3.88,2.14,"ad9e91")
    m.box(-.97,-1.12,24,2.87,4.05,.15,"e1dacc")
    for y in (10.22,-5.68):
        m.box(.28,y,21.86,2.49,1.46,.46,"968e83")
        m.box(.28,y,22.32,2.28,1.35,.16,metal("65808b"))
        m.box(.28,y,22.48,.09,1.35,.06,"dad6c9")
    for x,y in [(-3.33,5.43),(2.85,4.6),(-3.29,-6.67),(2.85,-5.1)]:
        m.box(x,y,21.86,.56,.86,1.14,brick("9b6552"))
        m.box(x,y,23,.66,.94,.11,"d1bba4")
