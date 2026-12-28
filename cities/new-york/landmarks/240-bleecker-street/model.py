from math import cos, sin, pi, tau
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="Our Lady of Pompeii Church and School",
             at=[-74.00290529, 40.73057502], angle=22.346, group="building",
             view=[3, -5, 18, 18.94, 59, -59], replace=[[0, 0, 2, 2]],
             buildingCut=[[(-15.41,-27.76),(-15.29,-27.76),(-15.29,-10.39),(-15.41,-10.39)]])

stone = ashlar("d9c9b2")
trim = "f2dfbf"
shade = "ae9983"
buff = brick("bf9778")
slate = "605e61"
iron = metal("413e3d")
bronze = metal("62655c")


def build(m):
    fine = m.detail

    def block(poly, h, paint=buff, roof=slate, base=-.4):
        m.prism(poly, base, h, paint, cap=roof)

    # Local +Y runs from Carmine to Leroy. Four edges of the open court.
    a, b, c, d = (-10.77,-12.2), (-7.73,-12.14), (-8.02,4.28), (-11.06,4.22)
    block([(-15.42,-27.77),(-11.63,-27.77),(-11.63,-26.4),(-7.3,-26.4),
           (-7.3,-12.14), b,a,(-15.42,-12.4)],22.2)
    block([(-15.42,-12.4),a,(-10.98,-.55),(-15.42,-.62)],12.1)
    block([(-15.42,-.62),(-10.98,-.55),d,c,(-8.12,9.8),(-15.41,9.8)],8.7)
    block([(-15.41,-20.75),(-12.1,-20.75),(-12.1,-17.5),(-15.41,-17.5)],24.5,base=22.2)
    # Church aisles and the high central roof
    block([(-7.3,-26.4),(15.52,-26.4),(15.52,10.45),(13.52,10.45),
           (8.42,10.27),(-2.22,10),(-8.12,9.8),c,b,(-7.3,-12.14)],18.5,stone)
    block([(-7.3,-26.4),(9.5,-26.4),(8.42,10.27),(-2.22,10),
           (-1.67,-20.71),(-7.3,-20.81)],22.2,buff,"524f53",18.5)
    # School steps back twice from Leroy
    block([(-15.41,9.8),(-8.12,9.8),(-2.22,10),(8.42,10.27),(13.52,10.45),
           (13.52,27.08),(-15.41,27.08)],22.3)
    block([(-15.41,9.8),(-8.12,9.8),(-2.22,10),(8.42,10.27),(13.52,10.45),
           (13.52,27.08),(-.74,27.08),(-.74,25.27),(-15.41,25.27)],26.2,base=22.3)
    block([(-15.41,9.8),(-8.12,9.8),(-2.22,10),(8.42,10.27),(13.52,10.45),
           (13.52,27.08),(3.32,27.08),(3.32,23.48),(-12.76,23.48),
           (-12.76,25.27),(-15.41,25.27)],28.8,buff,"948981",26.2)
    block([(-15.41,9.8),(-8.12,9.8),(-8.22,16.78),(-12.48,16.78),
           (-12.48,19.27),(-15.41,19.27)],31.9,base=28.8)

    def belt(w,z,h=.24,depth=.36,color=trim):
        w.box(w.length/2,z,w.length,depth,h,color)

    def peak(w,x,z,width,h,out):
        left, right = w.pt(x-width/2,z,out), w.pt(x+width/2,z,out)
        apex = w.pt(x,z+h,out)
        m.tri(left,right,apex,stone)
        w.box(x,z-.19,width,.32,.21,trim,out-.1)
        if fine:
            for end in (left,right):
                m.beam(end,apex,.13,trim,4)

    def portal(w,x,width,z,h):
        w.panel(x,z,width+.46,h+.22,shade,.11)
        w.panel(x,z,width,h,"714535",.14)
        w.panel(x,z+h-.59,width,.55,glass("3a3531"),.16)
        if fine:
            for s in (-1,1):
                w.box(x+s*(width/2+.14),z,.25,.32,h,trim,.2)
                w.panel(x+s*width*.25,z+.26,width*.39,h-.99,"89553b",.19)
            for j in range(3):
                w.box(x,z-.15*(j+1),width+.65+j*.3,.41,.16,shade,.27+.37*j)
        peak(w,x,z+h+.23,width+.86,.69,.35)

    def pier(w,x,z,h,width):
        w.box(x,z,width,.42,h,stone,.17)
        if fine:
            for y,k,t in [(z,1.33,.32),(z+h-.83,1.18,.54),(z+h-.29,1.48,.29)]:
                w.box(x,y,width*k,.61,t,trim,.21)

    def tracery(w,x,z,width,h,large=False):
        n = 10 if fine else 5
        pane = room_window("485059",*w.pt(x,z))
        w.arch(x,z,width,h,pane,.13,n)
        if not fine:
            w.panel(x,z,.12,h-.2,trim,.2)
            return
        w.arch(x,z-.14,width+.45,h+.45,trim,.08,n)
        w.arch(x,z-.05,width+.16,h+.17,shade,.1,n)
        sub = width*.44
        spring = z+h-width/2
        end = spring-(1.4 if large else .55)
        if large:
            w.panel(x,end+.1,width,.65,stone,.19)
            w.panel(x,spring,width,.16,trim,.2)
            w.box(x,z+h-.18,.44,.22,.62,trim,.18)
        for s in (-1,1):
            mid = x+s*width*.245
            w.arch(mid,z,sub+.13,end-z,trim,.21,7)
            w.arch(mid,z,sub-.06,end-z-.12,pane,.24,7)
            w.panel(mid,z,.052,end-z-.16,iron,.27)
        for k in (.15,.51):
            w.panel(x,z+k*(end-z),width,.075,shade,.29)
        w.panel(x,z,.13,end-z,trim,.3)
        r=width*.112
        for j in range(10):
            def pt(k,rad):
                return w.pt(x+rad*cos(k*tau/10),end+.12+rad*sin(k*tau/10),.32)
            m.quad(pt(j,r),pt(j+1,r),pt(j+1,r-.08),pt(j,r-.08),trim)
        w.box(x,z-.21,width+.32,.35,.19,trim,.18)
        for j in range(9):
            w.panel(x+width*(j-4)/9,z-1,.1,.78,shade,.12)

    front = m.wall((-7.3,-26.4),(15.52,-26.4))
    side = m.wall((15.52,-26.4),(15.52,10.45))
    for w in (front,side):
        for z,h,depth in [(0,.63,.28),(4.52,.4,.54),(15.1,.56,.52),(16.53,.43,.84),(18.17,.33,.49)]:
            belt(w,z,h,depth)
        if fine:
            for z in (4.34,5.83,15.83,16.34,17.94):
                belt(w,z,.13,.48,shade)
    for w,count,start in [(front,2,0),(front,3,7.89),(front,2,16.55),(side,2,0)]:
        for j in range(count):
            tracery(w,start+1.96+j*2.35,6.12,2.08,8.13)
    for x in (.47,5.98,16.84,22.35):
        pier(front,x,4.89,10.21,.77)
        front.box(x,0,1.25,.72,4.52,stone,.17)
    for x in (6.25,7.33,15.49,16.57):
        m.column(x-7.3,-26.98,4.91,.47,9.42,stone,10 if fine else 6,upper=.38)
        if fine:
            front.box(x,14.33,1.03,1.04,.75,trim,.55)
            front.box(x,4.75,1.08,1.06,.5,trim,.55)
    for x in (3.12,19.7):
        portal(front,x,1.86,.46,3.12)
    portal(side,3.1,1.88,.46,3.12)
    front.panel(11.41,.32,7.36,4.1,shade,.31)
    for i in range(3):
        x=9.08+2.33*i
        front.panel(x,.33,2.25,3.94,"794735",.35)
        front.panel(x,3.42,2.25,.85,glass("443932"),.4)
        if fine:
            front.panel(x,.33,.07,3.09,iron,.42)
    front.box(11.41,.01,8,1.35,.32,stone,.61)
    front.box(11.41,15.14,12.55,1.26,1.64,stone,.48)
    peak(front,11.41,16.91,13.32,2.84,1.17)
    front.box(11.41,18.48,10.1,.68,1.53,stone)
    for j in range(3):
        front.box(11.41,20+j*.73,8.4-2.42*j,.64,.75,stone)
    for j in range(7):
        x=.43+j*6
        pier(side,x,4.9,10.2,.76)
        side.box(x,.45,1.02,.54,4.07,stone,.1)
        if j and j<6:
            tracery(side,x+3,6.11,4.11,8.52,True)
            side.panel(x+3,.7,4.84,3.59,buff,.04)
            if fine:
                for k in range(10):
                    side.panel(x+.61+k*.53,17,.22,1.15,shade,.05)

    # Campanile, square lower loggia, clipped upper corners, open rotunda
    cx,cy=12.51,-23.34
    m.box(cx,cy,18.5,6.02,6.12,3.7,stone)
    for z,size,h,ch in [(22.2,5.72,6.77,.06),(28.97,5.08,6.22,.65)]:
        r=size/2
        ring=[]
        for i in range(4):
            for u in (-r+ch,r-ch):
                ring.append((cx+u*cos(i*pi/2)+r*sin(i*pi/2),cy+u*sin(i*pi/2)-r*cos(i*pi/2)))
        block(ring,z+h,stone,trim,z)
        for i in range(0,8,2):
            w=m.wall(ring[i],ring[i+1])
            x=w.length/2
            w.arch(x,z+.67,2.52,h-1.52,"342e2a",.09,10 if fine else 5)
            w.box(x,z+1.36,2.61,.21,.14,trim,.1)
            if fine:
                w.arch(x,z+.6,2.88,h-1.22,shade,.05)
                for k in range(7):
                    w.panel(x+(k-3)*.35,z+.67,.13,.69,trim,.16)
                for s in (-1,1):
                    pier(w,x+s*(x-.3),z+.51,h-1.01,.43)
        m.box(cx,cy,z+h-.49,size+.48,size+.48,.49,trim)
        if fine:
            m.box(cx,cy,z+h-.69,size+.21,size+.21,.2,shade)
    m.column(cx,cy,35.19,2.38,.53,stone,16)
    for j in range(12):
        t=tau*j/12
        m.column(cx+1.93*cos(t),cy+1.93*sin(t),35.72,.19,3.85,trim,8 if fine else 4)
    m.column(cx,cy,39.57,2.37,.55,stone,16)
    m.dome(cx,cy,40.12,2.23,2.32,bronze,20 if fine else 12,6 if fine else 3)
    m.box(cx,cy,42.4,.17,.17,1.7,bronze)
    m.box(cx,cy,43.45,1.25,.17,.15,bronze)

    def sash(w,x,z,count,width=.99,h=2.22):
        L=count*width
        mat=room_window("475767",*w.pt(x,z))
        w.panel(x,z,L,h,iron,.06)
        if fine:
            for j in range(count):
                w.panel(x+(j-(count-1)/2)*width,z+.09,width-.14,h-.18,mat,.11)
            w.panel(x,z+h*.61,L,.11,iron,.15)
            w.box(x,z-.12,L+.24,.29,.14,stone,.11)
        else:
            w.panel(x,z+.07,L-.16,h-.14,mat,.12)

    east=m.wall((13.52,10.45),(13.52,27.08))
    north=m.wall((13.52,27.08),(-15.41,27.08))
    for w in (east,north):
        for z in (2.45,19.42,22.04):
            belt(w,z,.27,.44,shade if z>15 else stone)
    for i,z in enumerate((2.8,7.18,11.47,15.76,20.25,25.41)):
        for x in (3.55,13.08):
            sash(east,x,z,3,1.18 if i<5 else 1.01,2.55)
        if 0<i<5:
            sash(east,8.32,z+1.6,2)
        for j,x in enumerate((3.94,11.41,18.89,24.94)):
            recess=0 if i<4 or j==0 else (3.6 if i==5 else 1.81 if j>=2 else 0)
            w=north if not recess else m.wall((13.52,27.08-recess),(-15.41,27.08-recess))
            sill = (22.53 if i==4 else 26.43) if recess else z
            sash(w,x,sill,2 if j==3 or (i==4 and j==1) else 4,1.03,1.93 if recess else 2.48)
        if i >= 3:
            sash(m.wall((-15.41,9.8),(-8.12,9.8)),3.7,z,3)
            for x in (3.4,11.7):
                sash(m.wall((-15.41,27.08),(-15.41,9.8)),x,z,2,.89)
        if i==5:
            sash(m.wall((-8.12,9.8),(-2.22,10)),2.9,z,3)
            for x in (2.7,8.1):
                sash(m.wall((-2.22,10),(8.42,10.27)),x,z,3)
        if i>=4:
            sash(m.wall((8.42,10.27),(13.52,10.45)),2.55,z,3)
    if fine:
        for start,end,z in [((13.52,27.08),(3.32,27.08),28.8),
                            ((3.32,23.48),(-12.76,23.48),28.8),
                            ((-.74,25.27),(-15.41,25.27),26.2),
                            ((13.52,10.45),(13.52,27.08),28.8),
                            ((-15.41,27.08),(-15.41,9.8),22.3),
                            ((-15.41,25.27),(-15.41,9.8),28.8),
                            ((-15.41,9.8),(-8.12,9.8),31.9),
                            ((-2.22,10),(8.42,10.27),28.8),
                            ((8.42,10.27),(13.52,10.45),28.8)]:
            belt(m.wall(start,end),z-.21,.24,.32,stone)
        east.box(8.32,28.8,5.12,.43,.51,buff)
        east.box(8.32,29.31,5.23,.52,.13,trim)
        east.box(8.32,29.44,.16,.16,1.04,stone)
        east.box(8.32,30.07,.74,.16,.15,stone)
        for offset in (-1,1):
            for k in range(4):
                front.box(11.41+offset*(2.2+k*.8),21.64-.39*k,.85,.75,.43,trim)
        for k in range(17):
            front.box(5.81+.7*k,16.51,.28,.35,.28,trim,1.07)
    for z in (16,19):
        sash(m.wall(a,(-15.42,-12.4)),2.3,z,2,.92)

    for x in (4,11.4,19):
        sash(north,x,.66,2,.81,1.04)
    portal(north,25.74,1.7,.35,2.93)
    portal(east,8.32,2.03,.36,3.49)
    for x in (6.97,9.67):
        pier(east,x,.31,3.96,.36)
    sash(east,8.32,5.15,2,.81,1.78)
    peak(east,8.32,7.23,2.66,.71,.28)
    for w in (m.wall((-15.42,-27.77),(-11.63,-27.77)),m.wall((-11.63,-26.4),(-7.3,-26.4))):
        for z in (2.69,6.86,10.95,15.04,19.12):
            sash(w,w.length/2,z,2,1.02,2.15)
        for z in (2.32,5.72,18.18,21.78):
            belt(w,z)
        w.panel(w.length/2,.2,1.75,1.96,iron,.09)
    m.wall((-11.63,-27.77),(-11.63,-26.4)).panel(.67,0,1.18,2.29,"473c37",.09)

    # Roof lights, vents and mechanical enclosures
    for x,y,z,w,l in [(-10,-24,22.2,1.9,2.3),(-4,-23.2,22.2,2.8,1.8),
                      (11,18.7,28.8,4,3.7),(6,20.1,28.8,1.5,2.5),
                      (0,18.6,28.8,1.46,1.76),(-4,18.6,28.8,1,1.66),
                      (12,7.4,18.5,1.7,3),(-5,2,18.5,1.55,2.63)]:
        m.box(x,y,z,w+.38,l+.38,.34,stone)
        m.box(x,y,z+.34,w,l,.92,metal("868385"),top="51585b")
        if fine:
            for j in range(4):
                m.box(x,y+(j-1.5)*l/4,z+1.26,w,.076,.08,trim)
