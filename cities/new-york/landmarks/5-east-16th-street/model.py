"""Geraldine Building, looking north across East 16th Street."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="Geraldine Building (5–7 East 16th Street)",
             at=[-73.99184056, 40.7372226], angle=-28.907, group="building",
             view=[0, -7, 27, 18.67, 50, 17], detail=52, replace=[[0, 0, 2, 2]])

X, Y = 7.661, 12.318
stone, buff, ivory = "c39977", "dfc197", "f4dfb9"
red, rose, umber = "994f40", "c47c62", "703c35"
iron, sash = metal("503d39"), "433537"


def build(m):
    def front(x, z, w, h, color, out):
        assert min(w, h, out) > 0
        m.box(x, -Y-out/2+.01, z, w, out+.02, h, color)

    def pane(x, z, w, h, color, depth, back=False):
        assert min(w, h, depth) > 0
        y = (Y+depth) * (1 if back else -1)
        r = -w/2 if back else w/2
        m.quad((x-r,y,z), (x+r,y,z), (x+r,y,z+h), (x-r,y,z+h), color)

    def arch(x, z, radius, width, depth, color):
        n = 16 if m.detail else 8
        def pt(i, r, d):
            return (x+r*cos(pi*i/n), -Y-d, z+r*sin(pi*i/n))
        for i in range(n):
            for r, s, a, b in [(radius, radius+width, depth, depth),
                               (radius, radius, .01, depth),
                               (radius+width, radius+width, depth, .01)]:
                m.quad(pt(i,r,a), pt(i,s,b), pt(i+1,s,b), pt(i+1,r,a), color)

    def opening(x, z, h, r, color):
        pane(x,z,2*r,h,color,.09)
        n = 16 if m.detail else 8
        def pt(i):
            return x+r*cos(pi*i/n), -Y-.09, z+h+r*sin(pi*i/n)
        for i in range(n):
            m.tri((x,-Y-.09,z+h),pt(i),pt(i+1),color)

    # Continuous side walls, with a lighter street elevation.
    m.box(0,0,0,2*X,2*Y,54.1,brick("ad7762"),top="bcb5a7",bottom=False)
    pane(0,0,15.32,11,brick(red),.026)
    pane(0,11,15.32,42.99,brick("d8b48c"),.026)
    pane(0,0,15.32,54,"b3a091",.026,True)

    for side in (-1,1):
        x = side*5.62
        opening(x,0,3.31,1.04,glass("504345" if side<0 else "756150"))
        if side < 0:
            pane(x,0,2.07,3.1,umber,.12)
        front(x,0,.08,3.26,iron,.16)
        front(x,3.18,2.17,.14,iron,.17)
        for j in range(3):
            r = 1.04+j*.235
            col = (umber,red,rose)[j]
            arch(x,3.31,r,.235,.21+j*.105,col)
            for sign in (-1,1):
                q = x+sign*(r+.117)
                m.column(q,-Y-.135-j*.052,0,.166,3.31,col,8 if m.detail else 5)
                if m.detail:
                    for z in (0,3.03):
                        front(q,z,.23,.28,col,.34+j*.06)
        for q in (x-.595,x+.595):
            opening(q,5.68,2.89,.46,glass("3a4146"))
            arch(q,8.57,.46,.13,.25,rose)
            if m.detail:
                front(q,7.1,.94,.085,iron,.15)
        m.column(x,-Y-.12,5.59,.15,3.03,rose,8)
        front(x,5.38,3,.3,rose,.51)
        if m.detail:
            for j in range(11):
                front(x+(j-5)*.25,5.21,.14,.17,red,.43)
            for sign in (-1,1):
                front(x+sign*1.26,5.68,.35,.84,rose,.32)
                for j in range(9):
                    front(x+sign*1.66,5.76+j*.44,.53,.38,red,.14)
    front(0,.03,7.42,9.61,iron,.065)
    for j in range(4):
        x = (j-1.5)*1.8
        pane(x,.32,1.69,4.07,glass("496069"),.11)
        pane(x,5.54,1.62,3.76,umber if j==0 else glass("435360"),.11)
        if m.detail:
            front(x,3.58,1.72,.1,iron,.18)
            front(x,7.21,1.68,.09,iron,.17)
    front(0,4.45,7.45,.57,umber,.19)
    front(0,5.26,7.44,.16,iron,1.04)
    for y in (-Y-.12,-Y-1):
        m.wire((-3.66,y,6.49),(3.66,y,6.49),.045,iron)
        n = 36 if m.detail else 6
        for i in range(n+1):
            q = -3.66+7.32*i/n
            m.wire((q,y,5.4),(q,y,6.49),.024,iron)
    for q in (-3.66,3.66):
        m.wire((q,-Y-.12,6.49),(q,-Y-1,6.49),.04,iron)
    for q in (3.18,3.65):
        m.wire((q,-Y-1,3.9),(q,-Y-1,10.89),.04,iron)
        m.wire((q,-Y-1,10.89),(q,-Y,10.89),.04,iron)
    for j in range(15):
        z = 4+j*.45
        m.wire((3.18,-Y-1,z),(3.65,-Y-1,z),.029,iron)

    # Two-story iron frames, outer punched windows and alternating orders.
    for k in range(10):
        z = 11+k*4.23
        for x in (-5.62,-2.73,-.91,.91,2.73,5.62):
            outer = abs(x)>4
            w,h = (1.94,2.77) if outer else (1.59,3.21)
            b = z+(.73 if outer else .45)
            pane(x,b-.095,w+.16,h+.19,sash,.071)
            pane(x,b,w,h,room_window("465663" if outer else "607480",x,-Y,b),.116)
            if m.detail:
                front(x,b+h*.49,w+.05,.09,sash,.16)
                front(x,b-.18,w+.28,.16,stone if outer else ivory,.29)
                if not outer:
                    front(x,b+h+.07,w+.16,.13,ivory,.24)
        for j in range(6):
            x = (j-2.5)*2.38
            pane(x,z+.74,1.37,2.69,room_window("45545b",x,Y,z+.74),.07,True)
            if m.detail:
                pane(x,z+2,1.38,.095,sash,.11,True)
                m.box(x,Y+.07,z+.54,1.67,.27,.18,"dccbb6")
    for k in range(5):
        z = 11+k*8.46
        for x in (-3.64,-1.82,0,1.82,3.64):
            front(x,z,.21 if x else .32,8.07,ivory,.31)
        front(0,z+3.87,7.44,.69,buff,.2)
        for x in (-7.1,-4.08,4.08,7.1):
            front(x,z,.8,8.08,buff,.26)
            if k in (1,2):
                m.column(x,-Y-.26,z,.25,8.1,ivory,8)
                if m.detail:
                    for j in range(9):
                        m.column(x,-Y-.26,z+.39+j*.87,.32,.22,buff,8)
            elif k==0 and m.detail:
                for j in range(17):
                    front(x,z+.1+j*.46,.86,.394,"e0bb96",.38)
        if m.detail and k<3:
            for x in (-5.62,5.62):
                front(x,z+3.7,2.05,1,stone,.14)
                for q in (-.64,0,.64):
                    front(x+q,z+3.83,.52,.71,buff,.21)
                    front(x+q,z+3.98,.28,.41,stone,.27)

    for j in range(6):
        z = 11+j*8.46
        col = red if j==0 else buff
        front(0,z-.54,15.29,.4,col,.59 if j<4 else .35)
        front(0,z-.14,15.3,.14,rose if j==0 else ivory,.78 if j<4 else .47)
        if m.detail and j<4:
            for i in range(19):
                front((i-9)*.8,z-.92,.3,.59,col,.66)
            front(0,z-.98,15.28,.12,umber if j==0 else stone,.42)
    front(0,53.86,15.31,.24,ivory,.25)

    # Rear escape across the eastern pair of bays.
    for k in range(12):
        z = .46+5.5*min(k,2)+4.23*max(k-2,0)
        if k<2:
            for j in range(6):
                x = (j-2.5)*2.38
                pane(x,z,1.38,3.35,room_window("435461",x,Y,z),.07,True)
        m.box(4.72,Y+.54,z-.15,4.74,1.14,.15,iron)
        y = Y+1.06
        m.wire((2.4,y,z+1),(7.04,y,z+1),.045,iron)
        n = 16 if m.detail else 4
        for j in range(n+1):
            x = 2.4+4.64*j/n
            m.wire((x,y,z),(x,y,z+1),.029,iron)
        for x in (2.4,7.04):
            m.wire((x,Y,z+1),(x,y,z+1),.04,iron)
        if k:
            a,b = (2.6,6.84) if k%2 else (6.84,2.6)
            for d in (.18,.89):
                m.wire((a,Y+d,last),(b,Y+d,z),.088,iron)
            if m.detail:
                for j in range(1,14):
                    x,h = a+(b-a)*j/14,last+(z-last)*j/14
                    m.wire((x,Y+.18,h),(x,Y+.89,h),.073,iron)
        last = z

    # Two surveyed upstands. A short tank plinth bridges the north end
    # of the stepped east housing.
    roof = "d4c9b5"
    m.box(-6.1,-10.61,54.1,3.12,3.41,3.5,"ab8871",top=roof)
    ring = [(4.71,-7.55),(X,-7.55),(X,.35),(4.36,.35),(4.36,-4.82),(4.71,-4.82)]
    m.prism(ring,54.1,56.7,"b7967d",cap=roof)
    for x in (-7.54,7.54):
        m.box(x,6.23,54.1,.23,11.41,.37,stone)
    m.box(0,12.16,54.1,14.84,.27,.37,stone)
    m.box(5.58,2.25,54.1,3.55,3.79,2.6,brick("976853"))
    n = 24 if m.detail else 12
    m.column(5.58,2.25,56.7,1.73,3.77,"996844",n,cap=False)
    for z in (56.76,58.42,60.29):
        m.column(5.58,2.25,z,1.79,.12,iron,n)
    m.column(5.58,2.25,60.47,1.84,.65,"bf9372",n,.09)
    m.cap([(5.58+1.84*cos(i*2*pi/n),2.25+1.84*sin(i*2*pi/n)) for i in range(n)],60.47,iron)
    if m.detail:
        for j in range(2):
            y = -6.12+j*2.23
            m.box(6,y,56.7,1.74,2,.5,metal("958f85"),top="ede2cf")
            m.column(6,y,57.2,.66,.11,iron,12)
        for j in range(3):
            m.box(-4+j*.47,-6,54.1,.28,1.37,.46,metal("847a6d"))
