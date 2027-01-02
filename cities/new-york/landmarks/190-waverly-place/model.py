"""Waverly Place. Local X follows the street toward Charles."""
from art import brick, metal, glass, room_window

R = [(-11.343,-8.969), (-11.275,-1.648), (-9.626,-1.664),
     (-9.596,1.551), (-11.245,1.566), (-11.174,9.079),
     (11.347,8.868), (11.306,4.503), (11.281,1.798),
     (9.795,1.812), (9.766,-1.226), (11.253,-1.240),
     (11.233,-3.355), (11.180,-8.969)]
PLACE = dict(name="190 Waverly Place", group="building",
             at=[-74.00163955,40.73468497], angle=101.54126,
             view=[0,-4,10,20.26,50,-87], frame=370,
             replace=[[0,0,2,2]])

IRON = metal("423435")
STONE = "d3bfa8"
CAP = metal("858184")
ROOF = "555359"


def escape(m, x):
    # Four landings, two stringers between each pair and a drop ladder.
    def rod(s,y,z,t,v,h,r=.026):
        m.wire((x+s,y,z),(x+t,v,h),r,"433536")

    for k in range(4):
        z = 4.32 + k*3.42
        m.box(x,-9.52,z-.12,3.55,1.16,.12,IRON)
        for s in (-1.7,1.7):
            rod(s,-8.96,z-.83,s,-10.06,z-.06,.048)
            rod(s,-10.06,z,s,-10.06,z+.94,.045)
            rod(s,-10.06,z+.94,s,-8.96,z+.94,.038)
            if m.detail:
                for y in (-9.8,-9.55,-9.3,-9.05):
                    rod(s,y,z,s,y,z+.94,.016)
        rod(-1.7,-10.06,z+.94,1.7,-10.06,z+.94,.04)
        n = 18 if m.detail else 8
        for i in range(1,n):
            s = 3.4*i/n-1.7
            rod(s,-10.06,z,s,-10.06,z+.94,.018)
        if k < 3:
            for y in (-9.88,-9.23):
                rod(-1.25,y,z,1.25,y,z+3.34,.065)
            for i in range(1,14):
                rod(-1.25+2.5*i/14,-9.88,z+3.34*i/14,
                    -1.25+2.5*i/14,-9.23,z+3.34*i/14,.045)
    for s in (1.26,1.66):
        rod(s,-9.53,2.46,s,-9.53,4.25,.032)
    for i in range(6):
        rod(1.26,-9.53,2.51+i*.3,1.66,-9.53,2.51+i*.3)


def door(m,x):
    red = "b34d45"
    m.box(x,-9.29,0,2.76,.78,.13,brick("895d50"))
    m.box(x,-9.16,.13,2.52,.54,.13,brick("94695a"))
    m.box(x,-8.994,.26,1.94,.11,3.26,"793b36")
    m.box(x,-9.064,2.65,1.68,.05,.76,glass("8d7960"))
    for side in (-1,1):
        u = x+side*.47
        m.box(u,-9.07,.27,.91,.08,2.27,red)
        m.box(u,-9.12,1.15,.39,.04,.97,glass("384149"))
        m.box(x+side*1.09,-9.075,.26,.24,.26,3.26,STONE)
        if m.detail:
            m.box(u,-9.12,.6,.45,.04,.34,"934039")
            m.box(u,-9.12,.28,.89,.04,.2,CAP)
            m.box(x+side*.075,-9.135,1.18,.055,.085,.28,metal("cc9753"))
            m.box(x+side*1.16,-9.25,2.41,.15,.15,.23,IRON)
    for i in range(3):
        m.box(x,-9.06,3.52+i*.105,2.45+i*.095,.33+i*.07,.105,STONE)


def build(m):
    for i,a in enumerate(R):
        b = R[i-1]
        tint = "b6a38e" if i==0 else brick("c6a895" if i in (1,5) else "967566")
        m.quad((*a,0),(*b,0),(*b,18.2),(*a,18.2),tint)
        w = m.wall(a,b)
        w.box(w.length/2,18.2,w.length-.025,.17,.14,CAP,-.088)
    m.cap(R[::-1],18.2,ROOF)

    front = m.wall(R[0],R[13])
    def sash(w,s,k,street=False):
        z = 1.05+k*3.42
        pane = room_window(("48535c","535f66","414a51")[int(s+k)%3],*w.pt(s,z))
        w.panel(s,z,1.02,2.05,"51403a",.031)
        w.panel(s,z+.085,.85,1.88,pane,.06)
        w.panel(s,z+.99,.9,.079,IRON,.089)
        if m.detail:
            w.box(s,z-.055,1.09,.18,.09,"998777",.064)
            for dx in (-.147,.147):
                w.panel(s+dx,z+.085,.023,1.88,IRON,.091)
            if street:
                for dz in (.55,1.51):
                    w.panel(s,z+dz,.86,.026,IRON,.092)
                if (int(s*10)+13*k)%7==1 and (k==0 or int(s/1.877) not in (3,4,7,8)):
                    w.box(s,z+.1,.66,.45,.43,"d7d0c3",.28)
                    w.panel(s,z+.16,.55,.3,"77797a",.526)

    for k in range(5):
        for i in range(12):
            s = (i+.5)*front.length/12
            if i==7 and k==0:
                door(m,s+R[0][0])
            else:
                sash(front,s,k,True)
            sash(m.wall(R[6],R[5]),s,k)
        for i in (3,10):
            w = m.wall(R[i],R[i-1])
            for s in (.8,2.25):
                sash(w,s,k)
        if k>=3:
            for i in (2,4):
                sash(m.wall(R[i],R[i-1]),.82,k)
    if m.detail:
        for i in range(1,26):
            front.panel(front.length/2,i*.69,front.length,.018,"907e70",.014)
    for s in (4,8):
        escape(m,R[0][0]+s*front.length/12)

    # The three original houses still read as separate roof fields.
    for x in (-3.78,3.72):
        m.box(x,0,18.2,.17,17.52,.23,"9f958d")
    m.box(2.83,1.05,18.2,2.88,3.69,4.12,brick("876556"))
    m.box(2.83,1.05,22.32,3.05,3.86,.18,CAP,top="605e60")
    m.box(.12,-1.82,18.2,4.55,1.54,1.06,brick("876556"),top="716c68")
    for x in (-7.3,7.16):
        for y in (-6.15,4.75):
            m.box(x,y,18.2,2.23,1.66,.38,CAP)
            m.box(x,y,18.58,1.99,1.45,.18,glass("67737e"))
            if m.detail:
                for i in range(-2,3):
                    m.box(x+i*.38,y,18.76,.055,1.46,.054,CAP)
    if m.detail:
        for x,y in [(-8,1),(-5.5,6),(5.8,-2),(8,7),(-1,5)]:
            m.column(x,y,18.2,.13,.64,IRON,8)
            m.column(x,y,18.84,.19,.09,CAP,8)
