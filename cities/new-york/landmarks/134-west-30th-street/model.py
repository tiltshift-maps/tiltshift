"""Former Tenderloin precinct, looking toward +Y from the lot."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window, standing_seam

PLACE = dict(name="Tenderloin Station House (Former 23rd Precinct)",
             at=[-73.99144653, 40.74781281], angle=-28.98129,
             group="building", replace=[[0, 0, 2, 2]],
             frame=340, view=[0, 4, 10.5, 20.28, 36, -154])

# Local survey, starting at the southwest corner.
PLAN = [(-12.755,-13.988), (12.690,-13.988), (12.693,11.174),
        (13.310,11.174), (13.311,13.928), (-12.752,13.928)]
stone = ashlar("aaa6a0")
trim = "dbd4c5"
shade = "807972"
buff = brick("c49d81")
side = brick("955c4c")
iron = metal("464548")
roof = standing_seam("b6b3aa")


def build(m):
    def block(x,y,z,w,d,h,c):
        m.box(x,y,z,w,d,h,c,bottom=False)

    # The survey generalizes the bowed street line. Keep its full sill,
    # setting the upper wall behind the terrace.
    m.prism(PLAN,0,.12,stone)
    m.prism([*PLAN[:3],(-12.752,11.174)],.12,9.6,side,"88847e")
    block(0,4.33,9.6,25.38,13.68,14.04,side)
    block(0,4.33,23.64,25.38,13.68,.23,roof)
    for x in (-12.54,12.54):
        block(x,4.24,23.87,.29,13.48,.39,buff)
    block(0,-2.38,23.87,25.38,.26,.38,side)

    # Service block straddling the back edge of the high roof.
    block(0,-3.32,9.6,6.4,6.6,14.82,side)
    block(0,-3.32,24.42,6.64,6.84,.2,roof)
    block(2.15,-2.7,24.62,1.1,1.6,.35,metal("95918a"))
    for x in (-9,9):
        block(x,-8.15,9.6,5.6,3.25,.32,shade)
        block(x,-8.15,9.92,5.29,2.95,.21,glass("819090"))
        if m.detail:
            for j in range(-2,3):
                block(x+j,-8.15,10.13,.07,3,.07,iron)
    for y in (-13.81,-3):
        block(0,y,9.6,25.3,.22,.36,side)
    for x in (-12.55,12.55):
        block(x,-8.25,9.6,.24,11.47,.36,side)

    def window(w,s,z,width,h,base=False):
        paint = room_window("47464a" if base else "49535b",*w.pt(s,z))
        if base:
            w.panel(s,z-.12,width+.31,h+.26,trim,.045)
        w.panel(s,z,width,h,"3b3130",.071)
        w.panel(s,z+.1,width-.16,h-.2,paint,.11)
        if m.detail:
            w.panel(s,z+h*.52,width,.072,iron,.15)
            if not base:
                w.box(s,z+h-.65,width+.08,.19,.115,trim,.11)
                w.box(s,z-.095,width+.17,.24,.11,trim,.1)

    # Street faces run east to west.
    front = m.wall((12.69,11.17),(-12.69,11.17))
    front.panel(12.69,9.6,25.38,13.4,buff,.019)
    for j,z in enumerate((10.78,15.08,19.34)):
        for sign in (-1,1):
            for x in (3.6,6.62,8.08,9.54):
                window(front,12.69+sign*x,z,1.15,2.94)
            if j:
                window(front,12.69+sign*.76,z,1.17,2.94)
            else:
                front.arch(12.69+sign*11.48,z,.96,2.34,iron)
    # Segmental stone hood and dark loggia with paired doors.
    def arch(w,s,z,r,rise,depth,band,color):
        n=14 if m.detail else 8
        def point(i,k):
            a=i*pi/n
            return w.pt(s+(r+k)*cos(a),z+(rise+k)*sin(a),depth)
        for i in range(n):
            m.quad(point(i,0),point(i,band),point(i+1,band),point(i+1,0),color)
    front.panel(12.69,10.22,5.36,3.43,"4a3630",.055)
    for i in range(12):
        def arcpoint(j):
            a=j*pi/12
            return front.pt(12.69+2.68*cos(a),13.65+.52*sin(a),.055)
        m.tri(front.pt(12.69,13.65,.055),arcpoint(i),arcpoint(i+1),"4a3630")
    arch(front,12.69,13.65,2.68,.52,.28,.33,trim)
    for s in (-1,1):
        front.arch(12.69+s*1.25,10.49,1.22,2.68,glass("2c3033"),.13)
    # Roof machicolations, alternating brick teeth and pale coping.
    for z,d,h,c in ((22.55,.47,.31,shade),(22.86,.89,.54,trim),
                    (23.4,1.04,.16,"eee4d3"),(23.56,.49,.79,buff)):
        block(0,11.18,z,25.48,d,h,c)
    for i in range(16):
        x=(i-7.5)*1.61
        block(x,11.18,24.35,1.01,.48,.55,buff)
        block(x,11.18,24.9,1.11,.56,.114,trim)
    if m.detail:
        for i in range(32):
            x=(i-15.5)*.79
            block(x,11.34,22.29,.31,.44,.58,stone)
            block(x,11.43,22.66,.37,.48,.27,trim)
        for x in (-12.28,12.28):
            for j in range(4):
                block(x,11.27,21.52+j*.24,.36+j*.15,.25+j*.09,.24,trim)

    # Deep portal between the two projecting banks of granite.
    block(0,11.55,.12,21.7,.76,9.27,stone)
    gate=m.wall((2,11.93),(-2,11.93))
    gate.arch(2,.13,3.62,4.8,"291f20")
    for s in (1.24,2.76):
        gate.panel(s,.16,1.43,3.07,"554239",.1)
        gate.panel(s,1.29,1.16,1.78,glass("252d33"),.14)
    block(0,12.48,3.17,4,1.1,5.7,stone)
    center=m.wall((2,13.03),(-2,13.03))
    center.panel(2,3.17,4,2.53,"503c34")
    center.arch(2,3.16,3.14,1.64,"241e20",.081)
    arch(center,2,3.17,1.57,1.57,.17,.29,trim)
    arch(center,2,3.17,1.86,1.86,.22,.12,stone)
    for s in (.92,2,3.08):
        window(center,s,5.99,.86,1.92,True)
    block(0,12.59,8.41,4.5,1.34,.62,trim)
    block(0,12.48,9.03,4.55,1,.85,buff)
    block(0,13,9.12,1.69,.31,1.43,stone)
    m.beam((0,13.14,10.42),(0,15.3,14.88),.047,iron)

    for sign in (-1,1):
        block(sign*1.72,12.49,.12,.3,1.08,3.05,trim)
        block(sign*1.74,13.09,2.53,.14,.19,.42,metal("43765a"))
        x=sign*6.94
        block(x,12.39,.12,5.15,1,8.32,stone)
        w=m.wall((x+2.5,12.89),(x-2.5,12.89))
        rows=((1.34,2.22),(3.77,1.94),(5.93,2.03)) if sign>0 else ((1.34,3.07),(5.93,2.03))
        for z,h in rows:
            for s in (1.31,2.5,3.69):
                window(w,s,z,1,h,True)
        block(x,12.33,8.44,5.4,1.66,.58,trim)
        block(x,12.28,9.02,5.4,1.28,.79,buff)
        block(x,12.28,9.81,5.4,1.33,.11,trim)
        if m.detail:
            for j in range(6):
                block(x+(j-2.5)*.67,12.98,8.03,.27,.32,.46,shade)
        # One-storey gates at either end.
        edge=13.31 if sign>0 else 12.752
        a=sign*(edge-1)
        block(a,12.55,.12,2,2.756,3.36,stone)
        g=m.wall((a+1,13.928),(a-1,13.928))
        g.arch(1,.13,1.21,2.7,iron)
        for dx in (-.72,.72):
            block(a+dx,13.63,3.48,.56,.59,.43,stone)
        if m.detail and sign<0:
            for i in range(6):
                g.panel(.51+i*.195,.14,.048,2.4,"777470",.09)

        for outer in (False,True):
            x=sign*(10.08 if outer else 3.8)
            y=12.1
            n=16
            for z,r,h,c in ((.12,1.82,8.3,stone),(8.42,2.04,.6,trim),
                            (9.02,1.95,.78,buff),(9.8,1.98,.1,trim)):
                m.column(x,y,z,r,h,c,n,phase=pi/n)
            m.column(x,y,9.9,1.5,.045,"90857a",n,phase=pi/n)
            for i in range(-3,4):
                a=i*pi/8
                u,v=sin(a),cos(a)
                def radial(r,z,width,d,h,c):
                    m.box(x+r*u,y+r*v,z,width,d,h,c,-a,bottom=False)
                if i%2==0:
                    radial(1.75,9.9,.76,.43,.45,buff)
                    if m.detail:
                        radial(1.75,10.35,.82,.49,.09,trim)
                if m.detail:
                    radial(1.88,8,.29,.32,.48,shade)
                    radial(1.91,8.27,.34,.36,.2,trim)
                if abs(i)<=2 and i%2==0:
                    w=m.wall((x+1.79*u+.5*v,y+1.79*v-.5*u),
                             (x+1.79*u-.5*v,y+1.79*v+.5*u))
                    for z,h in rows if outer else ((1.34,3.07),(5.93,2.03)):
                        window(w,.5,z,.61 if outer else .86,h,True)

    # Red brick returns, rear sash, and west escape.
    for sign in (-1,1):
        end=sign*12.69
        w=m.wall((end,4.33-sign*6.84),(end,4.33+sign*6.84))
        for z in (10.78,15.08,19.34):
            for i in range(5):
                window(w,1.9+i*2.42,z,1.14,2.65)
        if sign<0:
            for z in (1,5.5,10.42,14.72,18.98):
                block(-13.26,4.94,z,1.19,3.7,.14,iron)
                if m.detail:
                    block(-13.81,4.94,z+1.04,.09,3.69,.09,iron)
                    for i in range(9):
                        block(-13.81,3.16+i*.445,z,.054,.054,1.04,iron)
                    m.beam((-13.42,3.27,z),(-13.42,6.53,z+4.3),.095,iron)
    for y,rows in ((-2.51,(10.78,15.08,19.34)),(-13.988,(1.34,5.93))):
        w=m.wall((-12.69,y),(12.69,y))
        for z in rows:
            for i in range(12):
                if y < -10 or i not in range(4,8):
                    window(w,1.69+i*2,z,1.14,2.47)
