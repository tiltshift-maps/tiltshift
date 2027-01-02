"""Berlin Jones factory, from 27th Street through to 28th."""
from math import cos, sin, pi, atan2, hypot
from art import brick, metal, glass, room_window

PLACE = dict(name="Landmark Arts Building", at=[-74.00431931,40.75143296],
             angle=-29.04, group="building", replace=[[0,0,4,4]],
             view=[-1.2,-21,12,19.12,52,25], frame=410)

# Local X runs towards Tenth Avenue. Redundant points on straight walls omitted.
PLAN = [(-16.221,-27.541),(13.743,-27.536),(13.743,-9.056),
        (11.538,-9.057),(11.539,14.105),(13.911,14.105),
        (13.912,32.530),(-9.293,32.526),(-9.293,14.171),
        (-6.485,14.172),(-6.485,-.844),(-16.580,-.846),
        (-16.580,-19.600),(-19.674,-19.601),(-19.674,-25.073),
        (-16.221,-25.072)]
RED = brick("ae6046")
PIER = brick("bc7050")
IRON = metal("6d3730")
STONE = "d3b998"
TRIM = "9a503c"
SILLS = (4.85,8.28,11.71,15.14,18.67)


def escape(m,w,x):
    for i,z in enumerate(SILLS):
        w.box(x,z-.16,4.42,1.26,.14,IRON,.60)
        def line(a,b,r=.027):
            m.wire(w.pt(*a),w.pt(*b),r,"633832")
        for sign in (-1,1):
            u=x+sign*2.15
            line((u,z+.88,0),(u,z+.88,1.19))
            line((u,z-.75,0),(u,z-.15,1.15),.047)
            line((u,z-.1,0),(u,z+.88,0))
        line((x-2.15,z+.88,1.19),(x+2.15,z+.88,1.19),.039)
        n=18 if m.detail else 6
        for j in range(n+1):
            u=x-2.15+4.3*j/n
            line((u,z-.08,1.19),(u,z+.88,1.19))
        if i==4:
            continue
        for d in (.35,1.02):
            line((x-1.28,z-.05,d),(x+1.28,z+3.34,d),.08)
            line((x-1.28,z+.85,d),(x+1.28,z+4.24,d))
        if m.detail:
            for j in range(1,13):
                u=x-1.28+2.56*j/13
                v=z-.05+3.39*j/13
                line((u,v,.35),(u,v,1.02),.05)
                if j%3==0:
                    line((u,v,1.02),(u,v+.9,1.02))


def arch(m,w,x,z,r,rise,pane):
    steps=10 if m.detail else 5
    def edge(i,t):
        a=pi*i/steps
        return w.pt(x+(r+t)*cos(a),z+(rise+t)*sin(a),.06 if not t else .12)
    for i in range(steps):
        a,b=edge(i,0),edge(i+1,0)
        m.tri(w.pt(x,z,.06),a,b,pane)
        if m.detail:
            m.quad(a,edge(i,.24),edge(i+1,.24),b,PIER)


def shop(m,w,x,style):
    shutter=style=='gate'
    entry=style=='lobby'
    color=IRON if entry else "d2c4af"
    w.panel(x,.09,3.96,3.82,"53332c",.055)
    w.box(x,3.91,4.18,.32,.17,TRIM,.14)
    if shutter:
        w.panel(x,.12,3.68,3.38,metal("716974"),.10)
        if m.detail:
            for j in range(17):
                w.panel(x,.24+j*.19,3.68,.042,"504954",.145)
        return
    if style=='service':
        w.panel(x-.77,.15,1.97,3.65,TRIM,.13)
        x+=1.02
    width=1.49 if style=='service' else 3.67
    w.panel(x,.2,width,3.52,glass("374447"),.16)
    w.box(x,3.09,width+.12,.33,.66,color,.14)
    if entry:
        w.panel(x,3.16,width-.08,.52,glass("98a7a2"),.34)
        if m.detail:
            for s in (-1.25,0,1.25):
                u,v=w.xy(x+s,.53)
                m.column(u,v,3.8,.16,.24,"397d6b",8,.055)
                m.wire(w.pt(x+s,4.21,0),(u,v,4.03),.04,"46413c")
    cols=(10 if entry and m.detail else 4) if width>2 else 2
    for j in range(cols+1):
        w.panel(x+width*(j/cols-.5),.16,.075,2.92,color,.22)
    for j in ([.24,.7,1.16,1.62,2.08,2.54,3] if entry and m.detail else [.24,2.54]):
        w.panel(x,j,width,.075,color,.27)


def street(m,w,south):
    bays=['gate','service','studio','studio','lobby'] if south else ['studio','gate','service','gate']
    pitch=w.length/len(bays)
    mid=w.length/2
    for z,h,out,tint in [(0,.32,.08,"81766a"),(4.46,.21,.21,TRIM),(4.67,.18,.32,STONE),
                         (18.34,.16,.18,TRIM),(18.5,.17,.29,STONE),(20.95,.33,.19,STONE),
                         (22.05,.65,.26,TRIM),(22.7,.18,.39,"884532"),(22.88,.12,.43,"65534a")]:
        w.box(mid,z,w.length,.1+out,h,tint,out/2)
    if m.detail:
        for j in range(12*len(bays)):
            w.box((j+.5)*pitch/12,21.76,.24,.33,.29,TRIM,.14)
    for j in range(len(bays)+1):
        pw=(pitch-3.94)*(.5 if j in (0,len(bays)) else 1)
        x=min(w.length-pw/2,max(pw/2,j*pitch))
        w.box(x,4.86,pw,.21,11.49,PIER,.075)
        for z,h in [(1.16,.12),(2.28,.12),(3.61,.25),(4.87,.4),(15.99,.36)]:
            w.panel(x,z,pw,h,STONE,.23)
        if 0<j<len(bays):
            w.panel(x,9.47,.11,1.92,"37896f",.24)
            w.panel(x,10.38,1.18,.12,"37896f",.28)
            if m.detail:
                for k in range(10):
                    a,b=k*pi/5,(k+1)*pi/5
                    m.wire(w.pt(x+.37*cos(a),10.44+.37*sin(a),.27),
                           w.pt(x+.37*cos(b),10.44+.37*sin(b),.27),.049,"37896f")
    for j,style in enumerate(bays):
        x=(j+.5)*pitch
        shop(m,w,x,style)
        for i,z in enumerate(SILLS):
            pane=room_window(("48545a","667779","39484e","798483")[(j+3*i)%4],*w.pt(x,z))
            if i==4:
                for k in (-1,0,1):
                    u=x+1.48*k
                    w.panel(u,z,.89,2.28,pane,.06)
                    if m.detail:
                        w.panel(u,z+1.1,.89,.09,IRON,.12)
                        w.panel(u,z,.05,2.28,IRON,.17)
                continue
            h=1.19 if i==3 else 2.22
            w.panel(x,z,3.8,h,pane,.06)
            if i==3:
                arch(m,w,x,z+h,1.9,1.14,pane)
            else:
                w.box(x,z+h,3.91,.25,.19,TRIM,.09)
            if i:
                w.box(x,z-.13,3.91,.29,.13,"b19a80",.12)
            for s in (-.63,.63):
                w.panel(x+s,z,.15,2.21,TRIM,.135)
            if m.detail:
                w.panel(x,z+1.08,3.8,.092,IRON,.19)
                for s in (-1.26,0,1.26):
                    w.panel(x+s,z,.045,1.93 if i==3 else h,IRON,.11)
                if (i+3*j)%7==1:
                    w.box(x-1.39,z+1.62,.73,.58,.46,"b6afa1",.24)
                    w.panel(x-1.39,z+1.69,.61,.32,"514d47",.55)
    escape(m,w, pitch*(2.5 if south else 1.5))


def build(m):
    # Keep the west spur over both adjoining roofs. Close its stepped soffits.
    notch=[(-17.54,-19.60),(-17.54,-20.39),(-19.10,-20.39)]
    low=PLAN[:13]+notch+[(-19.10,-25.073)]+PLAN[15:]
    mid=PLAN[:13]+notch+[(-19.10,-20.68),(-19.674,-20.68)]+PLAN[14:]
    m.sides(low,0,low,7.92,RED)
    m.sides(mid,7.92,mid,20.42,RED)
    m.prism(PLAN,20.42,22.6,RED,"eee9db")
    for x,u,y,v,z in [(-19.674,-19.10,-25.073,-20.68,7.92),
                      (-19.674,-19.10,-20.68,-19.601,20.42),
                      (-19.10,-17.54,-20.39,-19.601,20.42)]:
        m.quad((x,y,z),(x,v,z),(u,v,z),(u,y,z),RED)
    street(m,m.wall(*PLAN[:2]),True)
    street(m,m.wall(*PLAN[6:8]),False)
    w=m.wall(*PLAN[3:5])
    for j in range(8):
        x=(j+.5)*w.length/8
        for z in SILLS:
            pane=room_window("4f5858",*w.pt(x,z))
            w.panel(x,z,1.48,1.82,pane,.06)
            if m.detail:
                arch(m,w,x,z+1.82,.74,.24,pane)
                w.panel(x,z+.87,1.48,.085,IRON,.12)
                w.panel(x,z-.15,1.65,.15,STONE,.12)
    for i in (1,3,5,7,9,11,13):
        w=m.wall(PLAN[i],PLAN[i+1])
        w.box(w.length/2,22.6,w.length,.24,.33,"a2755e",-.12)
    # Stair head aligned to the west edge of the central neck.
    m.box(-3.95,3.83,22.6,5.07,11.06,4.8,brick("996047"),top="ede8db")
    for x,y in [(1,-13.1),(6.4,-16.6),(5,7.4)]:
        m.box(x,y,22.6,2.94,1.62,.29,"b6aca0")
        m.box(x,y,22.89,2.61,1.29,.18,glass("728283"))
        if m.detail:
            for j in (-.85,0,.85):
                m.box(x+j,y,23.07,.08,1.29,.06,"cec6b5")
    for x,y in [(-13,-8),(11,26),(-7,29)]:
        m.box(x,y,22.6,1.7,1.48,.87,metal("afa9a0"))
        m.column(x,y,23.47,.5,.12,"635e57",10)
    path=[(10,-24),(7,-8),(3,1),(3,8),(9,16),(12,25)]
    for (x,y),(u,v) in zip(path,path[1:]):
        m.box((x+u)/2,(y+v)/2,22.6,hypot(v-y,u-x)-.17,.67,.055,"bc8973",atan2(v-y,u-x))
    # Western tank on a closed masonry seat and four braced uprights.
    x,y=-13.65,-3.64
    m.box(x,y,22.6,4.32,4.32,.45,"92766a")
    for dx in (-1.24,1.24):
        for dy in (-1.24,1.24):
            m.box(x+dx,y+dy,23.05,.26,.26,1.09,IRON)
            m.wire((x+dx,y+dy,23.05),(x-dx,y+dy,24.14),.06,"523e35")
    m.box(x,y,24.14,3.98,3.98,.24,"594942")
    m.column(x,y,24.38,1.91,2.38,"8c7260",16,cap=False)
    m.column(x,y,26.76,1.98,.64,metal("655c54"),16,.09)
    if m.detail:
        for z in (24.46,25.12,25.79,26.55):
            m.column(x,y,z,1.96,.08,"554a42",16,cap=False)
