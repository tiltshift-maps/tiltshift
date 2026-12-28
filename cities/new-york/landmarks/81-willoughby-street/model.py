"""Rudolphe Daus's former telephone exchange at Lawrence and Willoughby."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="81 Willoughby Street", group="building",
             at=[-73.98597187, 40.69240455], angle=-1.603,
             replace=[[0, 0, 3, 3]], view=[-2, -2, 18, 19.17, 52, 22])

W, E, S, N = -16.174, 16.025, -15.348, 15.203
bend = [(W,-11.787),(-15.919,-12.362),(-15.604,-12.905),(-15.231,-13.41),
        (-14.806,-13.872),(-14.332,-14.284),(-14.057,-14.474),
        (-13.816,-14.641),(-13.264,-14.94),(-12.682,-15.176),(-12.078,S)]
stone, cream, shade = 'd6c2aa', 'f4e4cc', '9d8775'
frame, copper = metal('423738'), metal('72ac93')
red = 'bd3241'
roof = 'd4d2c9'


def build(m):
    fine = m.detail
    curve = bend if fine else bend[::2]
    front = [(W,N)] + curve + [(E,S)]
    # Steps of the northeastern court, from the low deck to the membrane.
    a, b, c, d = 2.58, 5.4, 9.23, 14.35
    cuts = [[(E,N)],
            [(E,-.87),(15.56,-.87),(15.56,2.29),(d,2.29),(d,7.46),
             (c,7.46),(c,1.60),(b,1.60),(b,4.58),(a,4.58),(a,N)],
            [(E,-.87),(15.56,-.87),(15.56,2.29),(d,2.29),(d,7.46),
             (c,7.46),(c,1.60),(b,1.60),(b,-.48),(a,-.48),(a,N)],
            [(E,-.87),(15.56,-.87),(15.56,2.29),(10.12,2.29),
             (10.12,1.60),(b,1.60),(b,-.48),(a,-.48),(a,N)],
            [(E,-.87),(15.56,-.87),(15.56,-4.38),(13.25,-4.38),
             (13.25,-5.68),(b,-5.68),(b,-.48),(a,-.48),(a,N)]]
    z = 0
    for i, top in enumerate([14.1,31,33.7,37,37.5]):
        ring = front + cuts[i]
        m.sides(ring,z,ring,top,brick('c6af95'))
        if i == 4:
            m.cap(ring,top,roof)
        else:
            # Only cap the exposed terraces.
            terraces = [[(E,-.87),(E,N)] + cuts[1][::-1][:-1],
                        [(a,-.48),(b,-.48),(b,4.58),(a,4.58)],
                        [(c,1.6),(10.12,1.6),(10.12,2.29),(d,2.29),(d,7.46),(c,7.46)],
                        [(b,-5.68),(13.25,-5.68),(13.25,-4.38),(15.56,-4.38),
                         (15.56,2.29),(10.12,2.29),(10.12,1.6),(b,1.6)]]
            m.cap(terraces[i],top,'a59e92')
        z = top

    def lip(dist):
        return [(W-dist,N)] + [(x-dist*cos(i*pi/(2*(len(curve)-1))),
                                y-dist*sin(i*pi/(2*(len(curve)-1))))
                               for i,(x,y) in enumerate(curve)] + [(E,S-dist)]

    def molding(z,h,r,paint):
        path = lip(r) + front[::-1]
        m.prism(path,z,z+h,paint,bottom=True)

    if fine:
        molding(.02,1.05,.11,shade)
    molding(1.07,4.49,.07,ashlar('cfbca6'))
    for z,h,r in [(17.74,.72,.53),(26.45,.52,.54),(32.76,.25,.27)]:
        molding(z,h,r,stone)
        if fine:
            molding(z+h,.12,r+.1,cream)
            molding(z-.15,.15,r*.7,shade)
    if fine:
        molding(36.15,.84,.48,copper)
    molding(36.99,.51,1.15,copper)
    if fine:
        molding(36.02,.13,.58,'568c7a')
        molding(37.28,.15,1.28,'98c6ae')

    # Break the first belt for the double-height portal.
    m.prism(lip(.34)[:-1]+[(4.6,S-.34),(4.6,S)]+front[-2::-1],5.56,5.91,stone,bottom=True)
    m.box(14.48,S,5.56,3.05,.68,.35,stone)

    def sash(w,x,z,width,h,depth=.13):
        pane = room_window('526172', *w.pt(x,z))
        if fine:
            w.panel(x,z-.1,width+.23,h+.2,frame,depth-.05)
        w.panel(x,z,width,h,pane,depth)
        if fine:
            w.panel(x,z+h*.46,width,.09,frame,depth+.05)
            if width>1.3:
                w.panel(x,z,.1,h,frame,depth+.05)

    def pediment(w,x,z,r):
        for width,base,tint,out in [(r,z,cream,.43),(.72*r,z+.09,shade,.48)]:
            m.tri(w.pt(x-width,base,out),w.pt(x+width,base,out),
                  w.pt(x,base+.42*width,out),tint)

    def order(w,x):
        if fine:
            m.column(*w.xy(x,.26),18.84,.27,7.1,cream,8,upper=.23)
            w.box(x,18.46,.68,.62,.38,stone,.26)
            w.box(x,25.94,.72,.68,.51,cream,.26)
        else:
            w.panel(x,18.46,.56,7.99,cream,.32)

    def portal(w,x,main):
        h = 7.8 if main else 4.65
        for width,off,color in [(6,.17,cream),(5.37,.23,shade),(4.84,.28,frame)]:
            w.arch(x,.22,width,h-(6-width)*.45,color,off)
        w.panel(x,.23,3.25,3.25,glass('30404a'),.34)
        w.panel(x,.23,.14,3.25,stone,.4)
        if main:
            w.box(x,8.02,7.24,.78,.46,cream,.31)
            pediment(w,x,3.58,1.97)
            for sign in [-1,1]:
                w.box(x+sign*3.15,.15,.76,.66,7.87,stone,.31)
                if fine:
                    m.column(*w.xy(x+sign*2.55,.48),.22,.23,4.55,cream,8)
                    w.box(x+sign*3.15,8.48,.71,.75,.83,cream,.27)
        if fine:
            for j in range(3):
                w.box(x,j*.14,3.75,1.2-.3*j,.14,stone,.5)

    for south,w in [(True,m.wall(bend[-1],(E,S))), (False,m.wall((W,N),bend[0]))]:
        pitch = (w.length-3.05)/3 if south else w.length/3
        if fine:
            for k in range(17):
                w.panel(w.length/2,6.1+k*.68,w.length,.045,shade,.035)
            for k in range(24):
                w.box((k+.5)*w.length/24,36.38,.32,.64,.61,copper,.77)
        for j in range(4):
            axis = min(j*pitch+.43,3*pitch-.43)
            for p in ([axis] if j in (0,3) else [axis-.35,axis+.35]):
                order(w,p)
            if fine:
                w.box(axis,17.3,1.04,.6,1.35,stone,.33)
                w.box(axis,17.58,.63,.21,.65,cream,.72)
                w.box(axis,27,.98,.64,.26,cream,.32)
        for j in range(3):
            x = (j+.5)*pitch
            gate = j==(2 if south else 1)
            if gate:
                portal(w,x,south)
            for k in [-1,0,1]:
                p = x+k*pitch*.263
                if not gate:
                    sash(w,p,1.48,1.57,3.26,.19)
                    w.box(p,3.13,1.96,.92,1.45,red,.46)
                    if fine:
                        w.box(p,4.58,1.98,.94,.19,'347b96',.46)
                for row,z in enumerate([6.62,10.56,14.5,19.06,23.19,33.35]):
                    if south and gate and row==0:
                        continue
                    sash(w,p,z,1.73,2.2 if row==5 else 2.64)
                    if fine and row<3:
                        w.panel(p,z+2.77,1.96,.41,stone,.09)
            if fine:
                for z in [6.28,10.23,14.17,18.77,22.88,33.13]:
                    if z!=6.28 or not (south and gate):
                        w.box(x,z,pitch*.8,.34,.2,stone,.11)
                pediment(w,x,22,1.38)
                for sign in [-1,1]:
                    w.panel(x+sign*pitch*.132,18.88,.28,7.44,stone,.22)
            # Seventh floor fan opening with three lights.
            for width,h,color,depth in [(7.58,5.33,cream,.13),(7.06,5.03,shade,.19),
                                         (6.53,4.76,frame,.24)]:
                if not fine and color==shade:
                    continue
                w.arch(x,27.12,width,h,color,depth,n=12 if fine else 7)
            for k in [-1,0,1]:
                sash(w,x+k*1.97,27.37,1.62,3.17 if not k else 2.11,.34)
            for sign in [-1,1]:
                w.panel(x+sign*.98,27.16,.29,4.36,stone,.42)
            if not fine:
                for k in [-1,0,1]:
                    p = x+k*1.97
                    w.panel(p,30.54-1.06*abs(k),1.62,.96,room_window("526172",*w.pt(p,27.37)),.34)
            if fine:
                # Curved heads above the three lights.
                for k in [-1,0,1]:
                    crown = room_window('526172', *w.pt(x+k*1.97,27.37))
                    for part in range(4):
                        def head(q,top):
                            u = k*1.97-.81+q*.405
                            height = 28.615+(3.19**2-u*u)**.5 if top else 30.54-1.06*abs(k)
                            return w.pt(x+u,height,.34)
                        m.quad(head(part,False),head(part+1,False),
                               head(part+1,True),head(part,True),crown)
                w.box(x,31.87,.64,.48,.87,cream,.27)
        if south:
            for z in [.33,6.62,10.56,14.5,19.06,23.19,28,33.35]:
                sash(w,w.length-1.47,z,1.13,2.23)
    for i,j in [(0,3),(3,7),(7,10)]:
        w = m.wall(bend[i],bend[j])
        x = w.length/2
        centre = i==3
        for z in [6.62,10.56,14.5,19.06,23.19]:
            sash(w,x,z,1.69 if centre else .94,2.57,.24)
        if not centre:
            order(w,w.length-.15 if i==0 else .15)
        w.panel(x,.32 if centre else 1.36,1.48,3.25,frame,.24)
        if centre and fine:
            for n in range(4):
                w.box(x,.15*n,2,1.65-.3*n,.15,stone,.71)
    for u,v in zip(curve,curve[1:]) if fine else []:
        w = m.wall(u,v)
        w.box(w.length/2,36.37,.25,.84,.62,copper,.66)
    hem = lip(1.32)[1:-1]+curve[::-1]
    m.prism(hem,3.34,4.73,red,cap=False,bottom=True)
    m.prism(hem,4.73,5.35,'cb3946',roof=lip(.52)[1:-1]+curve[::-1])
    w = m.wall(bend[3],bend[7])
    for radius,out,tint in [(1.69,.24,stone),(1.39,.31,cream),(1.03,.38,shade),(.84,.46,glass('344251'))]:
        if not fine and tint in (stone,shade):
            continue
        for k in range(16):
            def point(j):
                return w.pt(w.length/2+radius*cos(j*pi/8),29.95+radius*sin(j*pi/8),out)
            m.tri(w.pt(w.length/2,29.95,out),point(k),point(k+1),tint)
    if fine:
        for j in range(20):
            theta = j*pi/10
            w.box(w.length/2+1.18*cos(theta),29.85+1.18*sin(theta),
                  .16,.15,.2,cream,.43)
        for sign in [-1,1]:
            for j in range(3):
                w.box(w.length/2+sign*(1.52+.12*j),29.25+.45*j,
                      .42,.37,.51,stone,.25)
        w.box(w.length/2,31.35,.72,.48,.65,cream,.28)
        for k in [-1,0,1]:
            w.panel(w.length/2+k*1.15,33.36,.99,2.17,stone,.27)
            w.panel(w.length/2+k*1.15,33.55,.78,1.8,'b79e8a',.33)
    # Rear lights and mechanical roofs.
    rear = m.wall((a,4.58),(a,N))
    for z in [15,19.06,23.19,28,33.35]:
        for j in range(4):
            sash(rear,1.45+2.5*j,z,1.15,2.2)
    for i,y in enumerate([-12.1,-6.35,.8,8]):
        for x,width in [(-13.19,1.52),(-7.6,2.56),(-2,1.56)]:
            length = 2 if not i else 4.33
            if fine:
                m.box(x,y,37.5,width,length,.14,metal('46515a'),bottom=False)
            else:
                m.cap([(x+i*width/2,y+j*length/2) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],37.64,metal('46515a'))
            if fine and i:
                m.box(x,y,37.64,width,.07,.035,'939b9c',bottom=False)
    for x,y,z,width,depth in [(10,-10,37.5,6,3.2),(9,-2,37,3.7,1.7),
                              (12,5,33.7,2,3),(7,10,14.1,3,2)]:
        m.box(x,y,z,width,depth,.83,metal('afaead'),top='c1c4be',bottom=False)
        if fine:
            for j in range(4):
                m.box(x,y-depth/2-.025,z+.12+j*.16,width*.86,.07,.08,shade)
        for j in [-1,1]:
            m.column(x+j*width*.23,y,z+.83,.57,.09,metal('5e686c'),8)
