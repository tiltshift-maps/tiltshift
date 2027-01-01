"""Kent's former stable and garage, looking up from South Second."""
from math import radians
from art import brick, glass, metal, room_window

PLACE = dict(name="Former Vice Media Headquarters · 289 Kent Avenue",
             at=[-73.96623976, 40.71502067], angle=-18.74, group="building",
             view=[1, -8, 4, 18.96, 53, 23], detail=70, replace=[[0,0,4,4]])

iron = metal("313638")
stone = "bda88b"
edge = "805042"
roof = "dedbd0"
old = brick("985c48")
dark = brick("784939")


def sash(w, s, z, detail, width=1.16):
    w.panel(s, z-.09, width+.2, 2.25, iron, .055)
    w.panel(s, z, width, 2.05, room_window("47565c", *w.pt(s,z)), .09)
    if detail:
        w.box(s,z-.14,width+.31,.24,.14,stone,.08)
        w.box(s,z+2.13,width+.24,.18,.16,stone,.06)
        w.panel(s,z+1.24,width,.074,iron,.125)


def plant(m, x, y, base, count):
    length = count*1.58+.46
    m.box(x,y,base,3.65,length+.55,.32,"5c6060")
    m.box(x,y,base+.32,3,length,1.73,"b0b3ae",top="eeeade")
    for side in (-1,1):
        m.box(x+side*1.505,y,base+.69,.05,length-.48,1.05,iron)
    for i in range(count):
        for dx in (-.68,.68):
            m.column(x+dx,y+1.58*(i-(count-1)/2),base+2.05,.56,.09,"52585a",10 if m.detail else 6)
            if m.detail:
                m.column(x+dx,y+1.58*(i-(count-1)/2),base+2.14,.19,.07,"9c9c92",8)


def build(m):
    # Axes parallel to South 2nd and Kent. Survey corners in metres.
    a,b,c,d,e,f = (-23.356,-35.30),(28.265,-35.307),(28.264,8.372),(
        14.711,8.375),(14.71,39.972),(-23.358,41.632)
    p,q,r,t = (-23.356,-22.85),(28.265,-22.85),(18.88,-22.85),(18.88,-35.306)
    m.prism([p,q,c,d,e,f],0,5.2,old,roof)
    m.prism([a,t,r,p],0,10.6,brick("99634f"),roof)
    m.prism([t,b,q,r],0,14.4,brick("8b5846"),roof)

    # Former garage, blind lower wall and grouped high lights.
    south=m.wall(a,t)
    south.box(21.1,0,42.2,.16,.66,"73625a")
    for s in (0.36,10.65,21.18,31.7,41.9):
        south.box(s,.5,.49,.31,9.98,dark,.045)
    for k in range(4):
        for i in range(4):
            s=1.67+10.49*k+2.38*i
            sash(south,s,4.52,m.detail,1.02)
            if m.detail:
                south.box(s,3.52,.49,.22,.39,iron,.14)
        south.panel(5.4+k*10.49,.72,8.84,2.38,brick("8a5647"),.055)
    south.box(21.1,10.48,42.2,.49,.21,"745041")
    if m.detail:
        south.box(21.1,4.14,42.2,.18,.088,"a19480",.085)

    # High industrial portal and recessed glazing behind the entrance surround.
    gate=m.wall(t,b)
    mid=gate.length/2
    gate.box(mid,0,6.88,.52,7.91,dark,.14)
    gate.panel(mid,.03,5.56,6.04,iron,.425)
    for i in range(8):
        s=mid+(i-3.5)*.67
        gate.panel(s,.15,.59,5.79,glass("38474b"),.47)
    for i in range(1,6):
        gate.panel(mid,i,5.45,.09,iron,.51)
    for s in (mid-.65,mid+.65):
        gate.box(s,.03,1.32,.15,2.66,iron,.55)
        gate.panel(s,.3,1.12,2.22,glass("657779"),.66)
        if m.detail:
            gate.box(s,1.1,.8,.08,.07,stone,.73)
    gate.box(mid,6.05,5.78,.6,.54,"d3c6b1",.26)
    for z in (7.94,13.86,14.21):
        gate.box(mid,z,9.37,.55,.2,stone if z==7.94 else edge,.13)
    for s in (2.02,mid,7.36):
        sash(gate,s,9.01,m.detail,1.24)
    if m.detail:
        for i in range(17):
            gate.box(mid+(i-8)*.38,7.04,.19,.18,.64,edge,.45)
        for i in range(9):
            gate.box(mid+(i-4)*.59,6.31,.075,.07,.075,iron,.59)
    back=m.wall(q,r)
    for s in (1.95,4.7,7.45):
        sash(back,s,9.4,m.detail)
    rear=m.wall(r,p)
    for k in range(4):
        rear.panel(5.32+10.5*k,6.47,7.51,2.52,iron)
        for i in range(5):
            s=2.4+10.5*k+1.46*i
            rear.panel(s,6.69,1.28,2.06,room_window("536565",*rear.pt(s,6.69)),.08)

    # Unlettered advertising grounds, shutter and service openings.
    high=m.wall(p,a)
    high.panel(6.22,1.2,10.87,8.19,"51484a",.08)
    high.box(6.22,10.47,12.42,.47,.22,edge)
    for wall,fields,doors in (
            (m.wall(f,p),[(13,17),(34,15),(53,13)],[(2.4,3.6),(24,1.6),(44,3.6),(62,1.6)]),
            (m.wall(e,f),[(11,16),(27,13)],[(1.6,1.65),(35.94,3.55)])):
        wall.box(wall.length/2,0,wall.length,.21,.42,"70625a")
        wall.box(wall.length/2,5.13,wall.length,.48,.37,edge)
        for j,(s,width) in enumerate(fields):
            wall.panel(s,.89,width,3.57,("654a41","564647","94604e")[j],.06)
            if m.detail:
                for x in (-1,1):
                    wall.box(s+x*width/2,.81,.23,.19,4.27,dark,.07)
                wall.box(s,4.54,width,.17,.09,iron,.13)
        for s,width in doors:
            wall.box(s,0,width+.24,.26,3.88,iron,.08)
            if width>2:
                wall.panel(s,.08,width,3.42,metal("747371"),.25)
                if m.detail:
                    for i in range(15):
                        wall.panel(s,.2+i*.22,width,.045,"4a4d4d",.29)
            else:
                wall.panel(s,2.45,width-.17,.86,glass("5d7474"),.26)
                wall.panel(s,.13,width-.19,2.15,"514b45",.26)

    # Planted low roof with diagonal paths, skylights and a service spine.
    m.prism([(-23.1,-22.84),(4,-22.84),(4,40.2),(-23.1,41.35)],5.2,5.29,"787647")
    for ring,col in [
        ([(-22.9,-22.6),(-9,-22.6),(-22.9,7)],"716045"),
        ([(-22.8,9),(-11,2),(3.7,17),(-18,25)],"88734e"),
        ([(-22.9,10),(-19,26),(-22.9,36)],"635d42"),
        ([(-13,25),(3.6,19),(3.6,39)],"958762")]:
        m.prism(ring,5.29,5.33,col)
    for u,v in [((-23,9),(3,-12)),((-12,.12),(-19,-22)),((-12,.12),(4,18)),((-23,39),(-12,.12))]:
        w=m.wall(u,v)
        w.box(w.length/2,5.29,w.length,.46,.10,"a59879")
    m.box(-15,32,5.29,8.8,8,.23,"895f49",radians(39))
    # Planted border and low tufts among the divided roof beds.
    for i in range(4):
        w=m.wall([(-21,32),(-15,26),(-9,32),(-15,38)][i],
                 [(-15,26),(-9,32),(-15,38),(-21,32)][i])
        w.box(4.25,5.29,8.53,.55,.56,"495333")
        if m.detail:
            for j in range(9):
                m.dome(*w.xy(.52+.92*j),5.83,.44,.34+.11*(j%3),"627347",6,2)
    if m.detail:
        for j in range(146):
            x=-22+(j*7.31)%25
            y=-21+(j*13.17)%59
            if (x<-8 and y>24) or (y<0 and x>-13) or (x<-15 and y<5):
                continue
            m.dome(x,y,5.29,.39+.15*(j%4),.18+.07*(j%3),
                   ("6c703c","867846","595f39","99925b")[j%4],6,2)
        m.box(-14,31,5.52,3,1,.65,"d8d2bd",radians(39))
        for x in (-21,-16):
            m.box(x,38.9,5.29,3.02,1.27,1.29,"b3b3a7")
    for x,y,length,angle in [(-11,-16,10,0),(-1,-16,10,0),(-6,-7,5,1.57),(-17,2,3,0)]:
        m.box(x,y,5.29,2.11,length,.39,iron,angle)
        m.box(x,y,5.68,1.87,length-.2,.13,glass("68808d"),angle)
        if m.detail and angle==0:
            for i in range(1,int(length)):
                m.box(x,y-length/2+i,5.81,2,.075,.06,iron)
    m.box(7.61,12,5.2,7.1,55,.09,"aaa496")
    for y,n in [(34,3),(27,1),(15,3),(5,3)]:
        plant(m,7.48,y,5.29,n)
    for y in (-17,-6):
        plant(m,15.3,y,5.2,3)
        m.box(20.4,y,5.2,6.95,1.31,.93,"bcbab2")
    for x in (-18,-4,4):
        plant(m,x,-28.4,10.6,2)
        m.box(x+2.69,-28.4,10.6,1.84,1.17,1.23,"aba99e")
    for x in (-22.99,19.07,27.95):
        z=14.4 if x>18 else 10.6
        m.box(x,-29.08,z,.33,12.44,.26,edge)
    if m.detail:
        for i in range(7):
            m.box(12.11,10+3*i,5.2,1.57,2.53,.75,"d0cec3")
            for j in (-.56,.56):
                m.column(12.11,10+3*i+j,5.95,.43,.07,iron,10)
        for x in (-19,-15,-11):
            m.box(x,-30,10.6,.27,7,.31,"a9a399")
