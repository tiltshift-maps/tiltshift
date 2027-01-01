"""80 Irving Place. Local X follows East 19th toward Third Avenue."""
from math import cos, sin, tau
from art import brick, glass, metal, room_window, leaf

PLACE = dict(name="80 Irving Place", at=[-73.9862191, 40.737054],
             angle=-28.58, group="building", view=[-2,-1,8,20.2,46,81],
             detail=52, replace=[[0,0,2,2]])

iron = metal("25282b")
trim = "805142"
edge = "ad7760"
wood = "482d29"
red = brick("ac5942")
sash = "603a30"


def opening(w, x, z, width, height, pair=False, pane=None):
    pane = pane or room_window("53707a", *w.pt(x,z))
    w.panel(x,z-.08,width+.18,height+.16,wood,.045)
    w.panel(x,z,width,height,pane,.082)
    if pair:
        w.panel(x,z,.13,height,sash,.12)
    if w.model.detail:
        w.panel(x,z+height*.49,width,.075,sash,.12)
        w.box(x,z-.17,width+.34,.27,.13,trim,.095)
        w.box(x,z+height+.06,width+.25,.21,.18,trim,.07)
        if pair:
            w.box(x,z+height+.23,width+.55,.43,.12,edge,.15)
            for s in (-1,1):
                w.box(x+s*(width/2+.105),z+height-.17,.16,.32,.41,trim,.13)


def railing(w, x, z, length, out, balcony=False):
    w.box(x,z+.92,length,.09,.085,iron,out)
    w.box(x,z+.08,length,.08,.07,iron,out)
    n = round(length/(.28 if w.model.detail else .55))
    for i in range(n+1):
        t=x+length*(i/n-.5)
        w.box(t,z,.046,.055,.95,iron,out)
        if w.model.detail and balcony and i<n:
            path=[w.pt(t+length/n/2+.135*cos(j*tau/8),z+.49+.34*sin(j*tau/8),out+.05)
                  for j in range(8)]
            w.model.rail(path,.021,iron,4,True)


def build(m):
    # Keep street faces on the footprint. Only the contact edges follow
    # the neighbouring quantized roof planes.
    A,B=(-11.618,-4.173),(5.634,-4.169)
    C,D=(5.634,-3.534),(12.533,-3.532)
    E,F=(12.512,-1.089),(12.554,3.276)
    G,H=(3.017,4.009),(3.017,3.276)
    I,J=(-11.079,3.284),(-11.62,3.284)
    back=(5.634,4.01)
    m.prism([A,B,back,G,H,I,J],0,15.65,red,cap="827672")
    m.prism([C,D,E,F,(12.554,4.011),back],0,5.9,red,cap="998575")
    m.prism([(5.634,-1.63),(12.517,-1.63),E,F,(12.554,4.011),back],
            5.9,15.65,brick("97513e"),cap="807875")
    front=m.wall(J,A)
    side=m.wall(A,B)
    garage=m.wall(C,D)
    upper=m.wall((5.634,-1.63),(12.517,-1.63))
    end=m.wall(B,back)
    # Rustication, arched basement window and paired entrance leaves.
    front.box(3.73,0,7.46,.06,15.18,"965f4d")
    front.box(3.73,0,7.46,.18,4.04,"a86e55")
    if m.detail:
        for j in range(1,8):
            front.panel(3.73,j*.49,7.45,.039,trim,.11)
    front.arch(5.49,.62,2.16,2.99,trim,.14)
    front.arch(5.49,.71,1.91,2.75,glass("394854"),.17)
    front.panel(5.49,.71,.1,2.75,wood,.21)
    front.panel(5.49,2.39,1.91,.09,wood,.21)
    front.box(1.87,.46,2.52,.34,3.04,trim,.07)
    front.panel(1.87,.5,2.03,2.88,wood,.27)
    front.box(1.87,3.51,2.98,.74,.22,edge,.31)
    for s in (-1,1):
        front.box(1.87+1.21*s,3.04,.32,.61,.48,trim,.29)
        if m.detail:
            for z,h in ((.74,.67),(1.62,1.48)):
                front.panel(1.87+.49*s,z,.76,h,"6b4034",.31)
    for j in range(3):
        front.box(1.87,0,2.7,.36,(j+1)*.17,edge,1.13-j*.36)
    for w in (side,front):
        w.box(w.length/2,3.82,w.length,.33,.28,trim,.108)
        w.box(w.length/2,14.91,w.length,.35,.24,trim,.11)
        w.box(w.length/2,15.35,w.length+.44,.67,.29,wood,.29)
        w.box(w.length/2,15.64,w.length+.57,.81,.135,edge,.32)
        if m.detail:
            n=round(w.length/.57)
            for j in range(n):
                w.box((j+.5)*w.length/n,15.15,.16,.42,.2,trim,.24)
    for z,h in [(4.34,3.09),(8.63,2.33),(12.31,1.87)]:
        for x in (1.88,5.53):
            opening(front,x,z,1.89,h,True)
        for x in (1.73,8.1,10.58,13.41,16.05):
            if z<5 and x in (8.1,10.58):
                continue
            opening(side,x,z,.78 if x==10.58 else 1.19,h*.94)
        for x in (1.46,4.98):
            opening(upper,x,z if z>6 else 6.35,1.36,h if z>6 else 1.2)
        opening(end,1.25,z,1.04,h*.87)
    for x in (1.88,5.53):
        front.box(x,4.08,2.83,.95,.18,iron,.47)
        railing(front,x,4.26,2.8,.91,True)
        for sign in (-1,1):
            front.box(x+sign*1.38,5.16,.06,.84,.1,iron,.48)
            if m.detail:
                m.column(*front.xy(x+sign*.99,.48),4.26,.21,.31,trim,8)
                m.ellipsoid(*front.xy(x+sign*.99,.48),4.91,.24,.24,.49,leaf("405937"),7,4)
    railing(front,6.02,.07,4.92,1.3)
    railing(side,7.97,.07,18.54,1.02)
    if m.detail:
        # Bare Boston ivy runners in the open brick field, with short forks.
        for t,base,spread in [(3.48,.35,.53),(5.04,4.23,.84),(6.27,1.15,.36),
                              (11.96,4.2,.43),(14.76,.8,.22)]:
            last=None
            for j in range(24):
                z=base+(14.87-base)*j/23
                x=t+spread*(.58*sin(j*.83+t)+.38*cos(j*1.7))
                pt=side.pt(x,z,.041)
                if last:
                    m.beam(last,pt,.048-j*.0012,"754534",4)
                if j%3==1:
                    dx=(-1)**j*spread
                    mid=side.pt(x+dx,z+.25,.046)
                    m.beam(pt,mid,.026,"734536",4)
                    m.beam(mid,side.pt(x+dx*1.6,z+.56,.046),.018,"734536",4)
                last=pt
    for x in (1.73,8.74,13.41,16.05):
        opening(side,x,.74,1.19,2.69)
        if m.detail:
            for j in range(-2,3):
                side.panel(x+.21*j,.74,.04,2.69,iron,.15)
    side.panel(11.08,.09,1.42,3.25,wood,.1)
    for j in range(16):
        def eye(i,r):
            return side.pt(6.22+r*cos(tau*i/16),2+r*sin(tau*i/16),.1)
        m.tri(eye(0,0),eye(j,.49),eye(j+1,.49),glass("303d46"))
        m.quad(eye(j,.49),eye(j,.59),eye(j+1,.59),eye(j+1,.49),trim)
    # Canted parlor oriel on the long elevation.
    bay=[side.xy(x,d) for x,d in ((7.36,0),(8.04,.88),(10.38,.88),(11.06,0))]
    for z,h,c in [(3.57,.37,wood),(3.94,.21,edge),(4.15,3.42,trim),(7.57,.24,wood)]:
        m.prism(bay,z,z+h,c,bottom=z==3.57,cap=None if z==7.57 else False)
    for i in range(3):
        w=m.wall(bay[i],bay[i+1])
        opening(w,w.length/2,4.45,w.length-.36,2.65,i==1,room_window("53707a",*side.pt(9.21,4.45)))
    garage.panel(3.44,.09,5.83,3.47,wood,.07)
    garage.box(3.44,3.56,6.33,.29,.25,trim,.09)
    if m.detail:
        for i in range(8):
            garage.panel(.95+i*.71,.29,.6,2.91,sash,.12)
    railing(garage,3.44,5.9,6.84,-.1)
    # Roof terrace, set-in dark volume, paired stacks and service roof.
    m.box(-7.75,-.3,15.65,5.84,5.54,2.53,"604e46")
    m.box(-7.75,-.3,18.18,6.03,5.73,.22,metal("524f51"))
    roofwall=m.wall((-4.83,-3.07),(-4.83,2.47))
    for j in range(3):
        opening(roofwall,1.02+j*1.74,15.91,1.44,1.91)
    m.box(-1.97,-.39,15.65,5.58,7.32,.11,"c39c78")
    for x in (-7.03,-1.08):
        m.box(x,-3.61,15.65,1.29,.71,1.37,red)
        m.box(x,-3.61,17.02,1.5,.85,.15,trim)
        m.box(x,-3.61,17.17,1.16,.55,.32,iron)
    for x,y in [(2.1,2.1),(6.76,.08),(9.85,2.3)]:
        m.box(x,y,15.65,1.53,1.24,.86,metal("aaa39a"))
        m.column(x,y,16.51,.49,.09,iron,10)
    for w in (side,front,upper):
        w.box(w.length/2,15.65,w.length,.23,.34,trim,-.12)
    m.box(7.81,3.88,15.65,9.47,.21,.39,trim)
    m.box(12.4,1.2,15.65,.22,5.49,.39,trim)
    if m.detail:
        for j in range(11):
            m.box(-4.51+j*.49,-.39,15.76,.035,7.31,.023,"97735b")
