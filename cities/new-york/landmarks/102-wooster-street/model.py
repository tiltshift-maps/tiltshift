"""Wooster frontage runs left to right toward Spring. Depth is positive."""
from art import brick, ashlar, metal, glass, room_window

F = -15.7841
C = -.5345
PLACE = dict(name="102–106 Wooster Street", group="building",
             at=[-74.00053361, 40.72448683], angle=-122.425871,
             view=[C, -13, 13.8, 19.54, 42, 153], frame=395,
             replace=[[0, 0, 5, 5]])

buff = brick("cd9070")
stone = ashlar("efd1a7")
band = "dbc1ac"
wine = metal("733c3b")
iron = metal("482e30")
slate = "56545a"
back = brick("a3705c")
edge = "b4ac9f"


def court(m):
    # One low roof extends beneath the light court and both projecting arms.
    plan = [(-12.0294,F), (10.9604,F), (10.9536,9.2868), (10.951,19.017),
            (-.3846,19.0171), (-.3853,15.1154), (.973,15.1154),
            (.9722,10.7681), (-7.6153,10.7682), (-7.6145,14.6072),
            (-12.0233,14.6073), (-12.0235,13.8489), (-12.0267,-2.406)]
    m.prism(plan, 0, 8.8, back, cap="797778")
    upper = plan[:3] + [(10.952,14.45), (4.28,14.45), (4.28,5.39),
                        (-7.615,5.39)] + plan[8:]
    m.prism(upper, 8.8, 26.3, back, cap=slate)
    for wall in m.walls(upper)[3:8]:
        n = int(wall.length/2.15)
        for i in range(n):
            s = wall.length*(i+.5)/n
            for j in range(4):
                z = 9.36 + j*4.19
                wall.panel(s,z,1.34,2.77,room_window("50636b",*wall.pt(s,z)))
                if m.detail:
                    wall.box(s,z-.12,1.58,.24,.14,edge)
                    wall.panel(s,z+1.33,1.37,.09,edge,.068)
                    wall.panel(s,z,.065,2.77,iron,.081)
    # Court lights and narrow glazed cover on the projecting rear foot.
    for x,y,w,d,n in [(-1.8,7.25,10.6,2.74,10),(5.52,16.72,9.92,2.88,8)]:
        m.box(x,y,8.8,w,d,.36,edge,top=glass("769492"))
        for i in range(n+1):
            u=x+w*(i/n-.5)
            m.wire((u,y-d/2,9.17),(u,y+d/2,9.17),.044,"c7c5af")

    ph = [(-12.026,-7.23),(9.49,-7.23),(9.49,-1.65),
          (6.26,-1.65),(6.26,1.84),(-7.72,1.84),(-7.72,-1.65),
          (-12.026,-1.65)]
    m.prism(ph,26.3,31.3,"968d84",cap="4b4950")
    for i,w in enumerate(m.walls(ph)):
        m.wire(w.pt(0,31.3),w.pt(w.length,31.3),.094,"e7ddcd")
        if i in (0,4,2,6):
            n=int(w.length/1.95)
            for j in range(n):
                s=w.length*(j+.5)/n
                w.panel(s,26.74,w.length/n-.22,3.43,
                        room_window("536875",*w.pt(s,26.74)))
                if m.detail:
                    w.panel(s,29.53,w.length/n-.16,.095,edge,.075)
    m.box(-1,-11.505,26.3,3.15,8.55,2.8,back,top="77716d")
    m.box(-8.05,-11.42,26.3,7.76,8.28,.3,"b2a48e")
    # Terrace coping, pickets and the glazed doors either side of the divider.
    for left,right,z in [(-11.93,-2.59,26.6),(.59,10.82,26.3)]:
        mid=(left+right)/2
        m.box(mid,F+.17,26.3,right-left,.32,z-26.01,"ab8270",top=edge)
        y = F+.17
        m.wire((left,y,z+1),(right,y,z+1),.045,iron)
        for i in range(17):
            x=left+(right-left)*i/16
            m.wire((x,y,z+.29),(x,y,z+1),.026,iron)
    m.box(-1,-11.52,29.1,3.24,8.62,.13,edge)
    if m.detail:
        for i in range(18):
            x=-11.7+i*.42
            m.wire((x,-15.45,26.61),(x,-7.3,26.61),.016,"8b7867")
    for i in range(9):
        m.box(-6.69+1.27*i,3.56,26.3,1.22,1.79,.32,edge,top=glass("709398"))
    for x,y in [(-3,-4),(.18,-4),(-9.8,-3.9),(8.3,3.8)]:
        z=26.3 if x>8 else 31.3
        m.box(x,y,z,1.76,1.57,.72,"aaa8a1",top="d2cfc5")
        m.column(x,y,z+.72,.54,.09,iron,10 if m.detail else 6)
        m.column(x,y,z+.81,.18,.07,edge,8 if m.detail else 5)
    # Southern mechanical enclosure, open at the top.
    for x in (5.42,10.76):
        m.box(x,9.36,26.3,.32,7.95,3.4,"a59b91")
    for y in (5.55,13.17):
        m.box(8.09,y,26.3,5.02,.33,3.4,"a59b91")
    for y in (7.56,11.2):
        m.box(8.08,y,26.3,3.9,3.23,1.77,"85878a")
        m.column(8.08,y,28.07,1.43,.34,metal("515159"),12)
        if m.detail:
            for dx in (-1,1):
                m.wire((8.08+dx*2.67,y-1.83,29.7),(8.08-dx*2.67,y+1.83,29.7),.08,edge)


def front(m):
    def trim(x,z,w,h,d,color):
        m.box(x,F-d/2,z,w,d,h,color)

    def pane(x,z,w,h,color,out):
        y=F-out
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),color)

    pane(C,.02,22.98,26.25,buff,.015)
    for row in range(4):
        z=9.07+4.14*row
        for bay in range(-4,5):
            x=C+bay*2.51
            h=3.01 if row<3 else 2.8
            pane(x,z-.1,1.91,h+.2,wine,.054)
            pane(x,z,1.7,h,room_window(("536875","62777d","465768")[(row+bay)%3],x,F,z),.092)
            pane(x,z+h*.51,1.74,.094,iron,.137)
            trim(x,z+h+.1,2.02,.51,.27,stone)
            if m.detail:
                for dx in (-.86,-.29,.29,.86):
                    pane(x+dx,z,.058,h,wine,.126)
                for dx in (-1,1):
                    trim(x+dx*.967,z-.1,.093,h+.2,.18,"b77c60")
                trim(x,z-.23,2.06,.13,.31,stone)
                trim(x,z+h+.075,2.09,.08,.32,"a6694d")
                trim(x,z+h+.13,.34,.45,.325,"f6d9ae")
        if m.detail:
            for i in range(10):
                x=C+(i-4.5)*2.51
                for j in range(6):
                    trim(x,z+j*.5,.439,.45,.121,buff)
        trim(C,z-.39,22.96,.14,.32,stone)
    for z,h,d,col in [(7.74,.21,.48,wine),(8.03,.13,.39,stone),
                      (24.98,.2,.38,stone),(25.24,.44,.32,wine),
                      (25.68,.24,.6,iron),(25.92,.38,.79,wine)]:
        trim(C,z,22.98,h,d,col)
    if m.detail:
        for i in range(43):
            trim(C+(i-21)*.53,25.28,.22,.4,.53,"ad6950")
        for i in range(66):
            trim(C+(i-32.5)*.34,8.43,.185,.21,.23,"edc39d")

    # Four paired shops flank the single narrow lift entrance.
    for i in (-4,-2,-1,1,2,4):
        x=C+i*2.51
        w=.81 if abs(i)!=1 else .68
        x+= (1 if i>0 else -1)*{1:-1.25,2:1.255,4:.76}[abs(i)]
        trim(x,.92,w,6.82,.49,buff)
        trim(x,0,w+.09,.92,.56,"958881")
        trim(x,7.17,w+.19,.33,.59,stone)
        for j in range(6):
            pane(x,1.42+j*.99,w,.32,band,.51)
    for sign in (-1,1):
        x=C+sign*6.11
        m.box(x,F-.18,0,9.23,.36,.95,"494347")
        for step in range(5):
            m.box(x,F-.49-step*.26,0,9.23,.26,(5-step)*.19,"494347")
        for j in range(4):
            u=C+sign*2.51*(j+1)
            light=room_window("44545c",u,F,1.5)
            pane(u,.95,2.45,6.73,wine,.065)
            pane(u,1.49,2.06,3.02,light,.112)
            pane(u,4.99,2.06,2.36,light,.112)
            trim(u,4.59,2.38,.33,.26,wine)
            if j in (1,2):
                pane(u,1,.12,3.55,wine,.156)
                if m.detail:
                    for dx in (-.13,.13):
                        trim(u+dx,1.56,.055,.66,.21,"cfad65")
            if m.detail:
                for k in range(-3,4):
                    pane(u+k*.273,4.99,.049,2.36,wine,.15)
                    pane(u+k*.273,4.69,.09,.107,iron,.284)
                pane(u,6.11,2.09,.085,wine,.169)
                for k in (-1,1):
                    trim(u+k*1.079,.96,.096,6.71,.205,wine)
        for dx in (-4.42,0,4.42):
            u=x+dx
            for y,z in [(F-.48,.94),(F-1.56,.19)]:
                m.wire((u,y,z),(u,y,z+.92),.042,edge)
            m.wire((u,F-.48,1.86),(u,F-1.56,1.11),.045,edge)
    trim(C,0,1.84,4.07,.14,wine)
    pane(C,.06,1.48,3.68,metal("a39382"),.177)
    pane(C,.31,1.02,2.69,glass("433d3c"),.21)
    trim(C,4.07,2,.16,.32,wine)
    m.wall((C-1,F),(C+1,F)).arch(1,4.23,1.7,1.31,glass("493d3b"),.08)


def escape(m):
    ys = F-1.72
    landings = [4.83,8.79,12.93,17.07,21.21]
    for i,z in enumerate(landings):
        r = 4.71 if i==0 else 4.07
        path = [(C-r,F),(C-r,ys+.34),(C-r+.34,ys),(C+r-.34,ys),
                (C+r,ys+.34),(C+r,F)]
        m.prism(path,z-.135,z,iron,bottom=True)
        for a,b in zip(path,path[1:]):
            m.wire((*a,z+.99),(*b,z+.99),.048,iron)
            m.wire((*a,z+.22),(*b,z+.22),.026,wine)
            n=max(1,round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/(.19 if m.detail else .72)))
            for k in range(n):
                x,y=[p+(q-p)*k/n for p,q in zip(a,b)]
                m.wire((x,y,z),(x,y,z+.99),.027,iron)
        for dx in (-3.27,-1.12,1.12,3.27):
            m.wire((C+dx,F,z-.99),(C+dx,ys+.15,z-.1),.063,iron)
        if not i:
            continue
        low=landings[i-1]
        for y in (ys+.19,ys+.98):
            for rise in (0,.85):
                m.wire((C+1.57,y,low+rise),(C-.92,y,z+rise),.041 if rise else .085,iron)
            for j in (0,.5,1):
                x=C+1.57-2.49*j
                h=low+(z-low)*j
                m.wire((x,y,h),(x,y,h+.85),.034,iron)
        for j in range(1,16):
            x=C+1.57-2.49*j/16
            h=low+(z-low)*j/16
            if m.detail:
                m.box(x,ys+.585,h-.04,.206,.81,.065,iron)
            else:
                m.wire((x,ys+.19,h),(x,ys+.98,h),.057,iron)


def build(m):
    court(m)
    front(m)
    escape(m)
