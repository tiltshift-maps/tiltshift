"""Charles Street faces local north. Positive x is left from across the street."""
from math import cos, sin, pi
from art import brick, glass, room_window, metal

PLACE = dict(name="6 Charles Street", group="building", at=[-74.00073936, 40.7350826],
             angle=10.974, view=[0, 7, 11.6, 20.05, 48, 142], frame=340,
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(5.57, 3.67), (5.692, 3.67), (5.692, 9.92), (5.57, 9.92)]])

F = 11.477
C = -.178
plan = [(-4.027,-13.486),(4.127,-13.486),(4.127,3.662),(5.693,3.662),
        (5.693,F),(-6.049,F),(-6.049,4.581),(-4.027,4.581)]
stone, cream, shadow = "ceb899", "f0dfbf", "a48b72"
iron, crown = "252631", metal("39353a")
sash = "473537"


def build(m):
    b = m.box
    fine = m.detail
    # The front and rear blocks have different axes of symmetry.
    m.prism(plan, 0, 20.885, brick("b3927b"), cap="aaa6a0")
    for (x,y),(u,v) in zip(plan, plan[1:]+plan[:1]):
        if y == F == v:
            continue
        b((x+u)/2,(y+v)/2,20.885,abs(u-x) or .17,abs(v-y) or .17,.715,"927668")
        if fine:
            b((x+u)/2,(y+v)/2,21.60,abs(u-x) or .21,abs(v-y) or .21,.062,stone)
    # Matched roof steps at the west edge of the stem.
    for y,d,h in [(.67,2.35,24.10),(3.21,2.73,26.40)]:
        b(-1.77,y,20.885,4.51,d,h-20.885,brick("906f5f"),top="615e60")
        b(-1.77,y,h-.16,4.59,d+.08,.16,"504e52")
        if fine:
            for x in (-2.85,-1.77,-.69):
                b(x,y-d/2-.035,h-1.27,.69,.08,.74,iron)
                for i in range(4):
                    b(x,y-d/2-.095,h-1.20+i*.17,.7,.06,.045,"807978")
    for x,y in [(2.68,9.15),(-2.8,-11.86)]:
        b(x,y,20.885,1.5,1.08,.32,"736e69")
        b(x,y,21.205,1.33,.9,.09,glass("546170"))
        if fine:
            b(x,y,21.295,.06,.91,.05,stone)
    if fine:
        for y in (-10,-8,-6,-4,-2,0,2,4,6,8,10):
            b(2.17 if y>=0 else .05,y,20.885,2.92 if y>=0 else 7.64,.038,.03,"888581")

    # Sash openings on the narrow light courts and back.
    for level in range(6):
        z = 1.18+3.29*level
        for side,x in ((1,4.127),(-1,-4.027)):
            for y in (-11.56,-9.7,-6.45,-4.56,-.98,1.36):
                pane = room_window("50606a",x,y,z)
                if fine:
                    b(x+side*.03,y,z-.08,.09,1.11,1.91,sash)
                    b(x+side*.09,y,z-.16,.23,1.29,.1,stone)
                    b(x+side*.132,y,z+.86,.055,1.02,.074,sash)
                b(x+side*.073,y,z,.082,.95,1.74,pane,top=None if fine else False,bottom=fine)
        for x in (-2.88,-1.17,1.27,2.98):
            b(x,-13.54,z,1.08,.13,1.84,room_window("43505a",x,-13.49,z))
            if fine:
                b(x,-13.62,z+.86,1.12,.06,.08,sash)
                b(x,-13.56,z-.12,1.32,.27,.12,stone)
                b(x,-13.53,z+1.84,1.3,.14,.17,shadow)

    def front(x,z,w,h,color,out,depth):
        b(C+x,F+out-depth/2,z,w,depth,h,color)

    # Paired two-storey stone frames over the fluted base.
    for s in (-1,1):
        a = s*3.87
        front(a,0,3.98,.88,brick("8f6354"),.09,.11)
        for z,h,o,col in [(.88,.23,.21,stone),(3.44,.39,.15,stone),
                          (3.83,.13,.24,cream),(4.16,.17,.33,cream),
                          (7.02,.76,.147,stone),(10.02,.21,.22,cream)]:
            front(a,z,3.96,h,col,o,o+.01)
        for dx in (-1.77,0,1.77):
            x = a+dx
            front(x,1.11,.24,2.33,cream,.215,.24)
            front(x,4.33,.21,5.69,cream,.193,.21)
            if fine:
                for z in (1.11,1.42,3.23,3.42,4.33,9.78):
                    front(x,z,.35,.15,stone,.29,.29)
                front(x,4.51,.085,5.21,stone,.225,.044)
                for k in range(13):
                    front(x,4.63+k*.41,.124,.12,cream,.257,.052)
        for dx in (-.88,.88):
            x = a+dx
            front(x,.14,.92,.51,iron,.126,.06)
            for level,z in enumerate((1.16,4.62,7.88,11.17,14.46,17.75)):
                width = 1.36 if not level else 1.16
                opening(m,C+x,z,width,2.20 if not level else 1.99)
                if level>=3:
                    front(x,z+1.99,1.47,.20,stone,.125,.14)
            if fine:
                for k in range(5):
                    front(x+(k-2)*.26,3.5,.106,.25,cream,.195,.06)
                    if s>0:
                        front(x+(k-2)*.254,1.16,.033,2.2,iron,.205,.045)
                for k in (0,1):
                    front(x,7.17+k*.07,.83-.21*k,.45-.14*k,
                          shadow if not k else cream,.186+.034*k,.05)
                # Shallow pediment above each pair of lower sashes.
                m.tri((C+x+.83,F+.18,10.23),(C+x-.83,F+.18,10.23),
                      (C+x,F+.18,10.72),cream)
        if fine:
            for k in range(7):
                front(a+(k-3)*.566,3.96,.204,.2,stone,.29,.3)

        for level in range(5):
            x,z = 1.02*s,4.62+3.29*level
            opening(m,C+x,z,1.22,1.99)
            if fine:
                u = C+x
                m.quad((u+.68,F+.15,z+1.99),(u-.68,F+.15,z+1.99),
                       (u-.89,F+.15,z+2.4),(u+.89,F+.15,z+2.4),stone)
                front(x,z+1.99,.29,.57,cream,.21,.23)
            else:
                front(x,z+1.99,1.53,.34,stone,.14,.16)

    for z,h,out in [(20.27,.18,.23),(20.45,.63,.16),(21.08,.16,.53),(21.24,.36,.67)]:
        front(0,z,11.74,h,crown,out,out+.15)
    for i in range(19):
        front((i-9)*.614,20.55,.19,.53,iron,.46,.32)
    portico(m,front)
    escape(m,front)


def opening(m,x,z,w,h):
    b = m.box
    pane = room_window("465565",x,F,z)
    b(x,F+.039,z-.06,w+.15,.104,h+.12,sash)
    b(x,F+.109,z,w,.056,h,pane)
    b(x,F+.082,z-.17,w+.27,.266,.11,stone)
    if m.detail:
        b(x,F+.149,z+h*.49,w+.05,.054,.076,sash)
        b(x,F+.12,z+h-.06,w,.054,.057,"866b58")


def portico(m,f):
    # The arch runs back to the door. Lay the spandrels to a flat head.
    for i in range(4):
        f(0,i*.165,2.33,.165,"837873",2.37-i*.31,2.38-i*.31)
    f(0,.66,1.64,2.41,"62392c",.113,.13)
    for s in (-1,1):
        f(s*.368,.91,.60,1.91,glass("44383a"),.153,.055)
        f(s*.368,.68,.68,.2,"c5a16a",.16,.056)
        f(s*1.05,.66,.52,.24,cream,1.18,1.19)
        m.column(C+s*1.05,F+.91,.9,.176,1.89,"c9aaa0",12)
        f(s*1.05,2.79,.48,.28,stone,1.15,.49)
        f(s*1.05,3.07,.46,1.09,cream,1.14,1.16)
        if m.detail:
            for z in (.9,2.70):
                m.column(C+s*1.05,F+.91,z,.215,.09,cream)
            f(s*1.29,0,.24,.66,stone,2.37,2.38)
            m.column(C+s*1.29,F+2.19,.66,.055,1.36,iron,8)
            m.column(C+s*1.29,F+2.19,2.02,.104,.35,"cab598",6,upper=.17)
            m.column(C+s*1.29,F+2.19,2.37,.19,.15,iron,6,upper=.01)
            for i in range(12):
                f(s*(1.48+i*.39),0,.043,.97,iron,1.22,.05)
            for z in (.15,.95):
                f(s*3.625,z,4.36,.056,iron,1.236,.071)
    n = 16 if m.detail else 8
    for i in range(n):
        def arc(k,y,r=.82):
            t = pi*k/n
            return (C+r*cos(t),F+y,3.07+r*sin(t))
        p,q = arc(i,1.14),arc(i+1,1.14)
        m.quad(p,q,(q[0],q[1],4.16),(p[0],p[1],4.16),cream)
        m.quad(q,p,arc(i,0),arc(i+1,0),stone)
        m.tri((C,F+.16,3.07),arc(i+1,.16,.765),arc(i,.16,.765),glass("433439"))
    f(0,2.82,1.54,.25,glass("433439"),.16,.056)
    f(0,.9,.091,2.91,"603829",.19,.068)
    f(0,4.16,2.84,.2,cream,1.34,1.35)
    if m.detail:
        f(0,3.83,.24,.33,stone,1.211,.11)
        for i in range(6):
            f((i-2.5)*.466,4.0,.17,.16,stone,1.295,.18)


def escape(m,f):
    def rod(x,y,z,u,v,h,r=.025):
        m.wire((C+x,F+y,z),(C+u,F+v,h),r,iron)
    for i in range(5):
        z = 4.36+i*3.29
        f(0,z,3.77,.104,iron,1.21,1.22)
        posts = 18 if m.detail else 6
        for j in range(posts+1):
            x = -1.83+3.66*j/posts
            rod(x,1.16,z+.06,x,1.16,z+1.08)
        f(0,z+1.04,3.73,.065,iron,1.2,.08)
        for s in (-1,1):
            rod(s*1.83,0,z+1.07,s*1.83,1.16,z+1.07,.035)
            rod(s*1.72,0,z-.63,s*1.72,1.11,z,.048)
            if m.detail:
                rod(s*1.83,.56,z,s*1.83,.56,z+1.07)
        if i<4:
            for y in (.31,.93):
                rod(.88,y,z+.09,-1.03,y,z+3.33,.064)
                rod(.88,y,z+1.07,-1.03,y,z+4.31,.029)
                for t in (0,.5,1):
                    rod(.88-1.91*t,y,z+.09+3.24*t,.88-1.91*t,y,z+1.07+3.24*t)
            if m.detail:
                for k in range(1,16):
                    f(.88-1.91*k/16,z+.065+3.24*k/16,.16,.045,iron,.95,.66)
    for x in (-.79,-.22):
        rod(x,1.38,3.22,x,1.38,5.37)
        rod(x,1.38,5.37,x,1.16,5.37)
    for k in range(8):
        rod(-.79,1.38,3.22+.3*k,-.22,1.38,3.22+.3*k)
