"""Devlin Building. Local +x runs up Broadway, +y along Grand."""
from math import cos, sin, pi
from art import room_window, glass, metal, ashlar

PLACE = dict(name="Devlin Building (459 Broadway)", group="building",
             at=[-74.00103468, 40.72089667], angle=57.08831,
             view=[1, -2, 12, 19.54, 45, -109], detail=50,
             replace=[[0, 0, 2, 2]])

PLAN = [(-7.232, -17.165), (7.224, -17.165),
        (7.232, 17.161), (-7.224, 17.164)]
STONE = "d8b996"
LIGHT = "edd2ad"
SHADE = "997861"
IRON = metal("303035")
SAGE = "93927b"
WOOD = "763f32"
ROOF = "494650"
SILLS = [0.16, 6.02, 11.22, 15.96, 20.31]
HEADS = [4.82, 10.47, 15.23, 19.60, 23.81]


def opening(m, w, s, i, shop_door, awning):
    z, head = SILLS[i], HEADS[i]
    r = .84 if i else .88
    spring = head-r
    paint = room_window(("344351", "445667", "50606b")[int(s*5+i)%3], *w.pt(s,z))
    assert spring > z+1 and s > r and s+r < w.length
    n = 8 if m.detail else 4
    w.arch(s,z,2*r,head-z,paint,.044,n)
    # Splayed archivolt around the semicircular fanlight.
    def arc(j, radius, depth):
        a = j*pi/n
        return w.pt(s+radius*cos(a), spring+radius*sin(a), depth)
    for j in range(n):
        m.quad(arc(j,r,.044), arc(j,1.02,.19), arc(j+1,1.02,.19),
               arc(j+1,r,.044), (SHADE if i else "605b4e"))
        if m.detail:
            m.quad(arc(j,1.02,.19),arc(j,1.07,.19),arc(j+1,1.07,.19),
                   arc(j+1,1.02,.19), LIGHT if i else "b6ad90")
    bar = z+(head-z)*.49 if i else spring-.08
    w.panel(s,bar,r*2,.095,IRON if i else WOOD,.078)
    if m.detail:
        for side in (-1,1):
            w.panel(s+side*(r+.045),z,.09,spring-z,SHADE if i else WOOD,.07)
        w.panel(s,z,.055,head-z-.025,IRON if i else WOOD,.09)
    if not i:
        w.panel(s,z,r*2,.24 if shop_door else .78,WOOD,.108)
        if m.detail:
            for side in (-1,1):
                w.panel(s+side*.75,z,.12,bar-z,WOOD,.12)
                if shop_door:
                    w.box(s+side*.13,1.06,.045,.105,.48,"d7ac6b",.14)
                else:
                    w.panel(s+side*.41,.33,.61,.44,"884f3b",.134)
            if awning:
                m.quad(w.pt(s-.83,bar-.36,.86),w.pt(s+.83,bar-.36,.86),
                       w.pt(s+.83,bar+.04,.08),w.pt(s-.83,bar+.04,.08),IRON)
                w.panel(s,bar-.51,1.66,.15,IRON,.86)


def elevation(m, w, grand):
    L = w.length
    groups = ([[1.68], [4.67+2.12*k for k in range(5)], [16.10,18.22],
               [21.17+2.12*k for k in range(5)], [L-1.68]]
              if grand else [[L/2+(k-2.5)*2.16 for k in range(6)]])
    piers = [.29]+[(a[-1]+b[0])/2 for a,b in zip(groups,groups[1:])]+[L-.29]
    w.panel(L/2,0,L,5.53,SAGE,.02)
    for i,z in enumerate(SILLS):
        color = LIGHT if i else SAGE
        spring = HEADS[i]-(.84 if i else .88)
        for row in groups:
            for s in row:
                opening(m,w,s,i, (15 < s < 17 or s > 31) if grand else s < 2, not grand)
            for a,b in zip(row,row[1:]):
                s = (a+b)/2
                if m.detail:
                    m.column(*w.xy(s,.115),z,.174,spring-z-.2,color,8,upper=.14)
                    w.box(s,spring-.22,.4,.33,.23,SHADE if i else "686b58",.13)
                    w.box(s,spring-.08,.46,.36,.09,color,.14)
                    w.box(s,z,.41,.35,.21 if i else .45,color,.14)
                else:
                    w.panel(s,z,.32,spring-z,color,.145)
        for s in piers:
            end = SILLS[i+1]-.31 if i<4 else 24.14
            w.box(s,z,.56,.26,end-z,STONE if i else SAGE,.115)
            if m.detail:
                if i<4:
                    for k in range(1,8):
                        w.panel(s,z+k*(end-z)/8,.56,.041,SHADE if i else "676857",.261)
                else:
                    for h in (20.63,22.66):
                        w.panel(s,h,.35,1.19,SHADE,.263)
                        w.panel(s,h+.06,.26,1.07,LIGHT,.28)
        if i:
            band(m,w,grand,z-.31,.17 if m.detail else .31,.31,SHADE)
            if m.detail:
                band(m,w,grand,z-.14,.14,.41,LIGHT)
                band(m,w,grand,z-.51,.075,.18,STONE)
    # A stepped entablature with console brackets and round bosses.
    band(m,w,grand,24.09,.13,.24,LIGHT)
    band(m,w,grand,25.03,.46,.44,SHADE)
    band(m,w,grand,25.49,.14 if m.detail else .37,.62,LIGHT)
    if m.detail:
        band(m,w,grand,25.63,.09,.68,SHADE)
        band(m,w,grand,25.72,.14,.62,LIGHT)
        for row in groups:
            for s in row:
                m.beam(w.pt(s,24.62,0),w.pt(s,24.62,.112),.25,LIGHT,10)
                m.beam(w.pt(s,24.62,.112),w.pt(s,24.62,.14),.165,STONE,10)
        for k in range(int(L/.32)):
            w.box(.16+k*.32,24.89,.15,.25,.17,LIGHT,.12)
    consoles = sorted(piers+[a+1.06 for row in groups for a in row[:-1]])
    for s in consoles:
        w.box(s,24.35,.27,.38,.69,STONE,.18)
        if m.detail:
            w.box(s,24.83,.36,.49,.25,LIGHT,.23)
            for z in SILLS[2:4]:
                w.box(s,z-.69,.26,.25,.34,STONE,.12)


def band(m,w,grand,z,h,d,c):
    # The Broadway course owns the square corner return.
    length = w.length+(0 if grand else d)
    w.box(length/2,z,length,d,h,c,d/2)


def escape(m,w):
    def rail(s,z,d,t,h,e,r=.036):
        m.wire(w.pt(s,z,d),w.pt(t,h,e),r,"282630")
    for i,z in enumerate(SILLS[1:]):
        w.box(17.16,z-.02,4.56,1.38,.12,IRON,.69)
        for s in (14.94,19.38):
            rail(s,z+1.08,0,s,z+1.08,1.34)
            rail(s,z-.75,0,s,z,1.22,.055)
        count = 18 if m.detail else 4
        for k in range(count+1):
            s = 14.94+4.44*k/count
            rail(s,z+.08,1.34,s,z+1.08,1.34,.024)
        for h in (.55,1.08):
            rail(14.94,z+h,1.34,19.38,z+h,1.34)
        if i==3:
            break
        top = SILLS[i+2]
        for d in (.52,1.22):
            rail(18.68,z+.09,d,15.64,top,d,.085)
            rail(18.68,z+1,d,15.64,top+1,d)
            for f in (0,.5,1):
                s,h = 18.68-3.04*f,z+(top-z)*f
                rail(s,h,d,s,h+1,d)
        for k in range(1,15):
            s,h = 18.68-3.04*k/15,z+(top-z)*k/15
            rail(s,h,.52,s,h,1.22,.066)


def build(m):
    m.prism(PLAN,0,25.3,ashlar(STONE),cap=ROOF)
    front,side = m.wall(*PLAN[:2]),m.wall(*PLAN[1:3])
    elevation(m,front,False)
    elevation(m,side,True)
    escape(m,side)
    for w in (front,side):
        w.box(w.length/2,25.3,w.length,.25,.56,"847365",-.125)
    m.box(-7.09,0,25.3,.25,34.31,.38,"81756c")
    m.box(0,17,25.3,14,.25,.38,"81756c")
    m.box(4.55,15.04,25.3,3.04,3.88,2.72,"958379")
    m.box(4.55,15.04,28.02,3.2,4.04,.18,ROOF)
    for x,y in [(1.6,5.4),(1.6,-6.6),(-4,-6.6)]:
        m.box(x,y,25.3,1.62,2.1,.28,"827975")
        m.box(x,y,25.58,1.4,1.88,.12,glass("99a5ac"))
        if m.detail:
            m.box(x,y,25.7,.07,1.88,.07,"484953")
            m.box(x,y,25.7,1.4,.08,.06,"484953")
    for x,y in [(1.82,15),(.14,15),(-1.55,15),(-5.86,-14)]:
        m.box(x,y,25.3,1.43,1.7,.85,"a19b90")
        if m.detail:
            m.column(x,y,26.15,.54,.12,IRON,10)
            m.column(x,y,26.27,.22,.06,"838581",8)
    for x,y in [(4,-13),(-3,11),(-2,8),(-5,1),(3,9),(2,-11),(-5,9)]:
        m.column(x,y,25.3,.15,.52,"c3bbb2",6)
