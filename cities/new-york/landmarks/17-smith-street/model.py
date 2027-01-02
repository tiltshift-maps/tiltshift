"""The four street fronts of the former Metropolitan, in block coordinates."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="The Brooklyn Tabernacle", group="building",
             at=[-73.98715379, 40.69070192], angle=-27.66,
             replace=[[0, 0, 3, 3]], view=[-36.7, .56, 12.4, 20.16, 44, 118], frame=420)

rose = brick("c18770")
red = brick("995949")
cream = "e6d9bf"
stone = "d4caba"
bronze = metal("524440")
slate = metal("536460")
tar = "625f62"


def build(m):
    fine = m.detail
    # The small doglegs at the southwest corner and Smith are party wall fits.
    smith = [(-38.2, 8.70), (-35.29, -7.57), (-25.01, -7.56),
             (-25.01, -5.96), (-12.96, -5.95), (-12.96, 9.52),
             (-22.08, 9.52), (-22.08, 8.71)]
    fulton = [(-15.16, 55.0), (-15.15, 24.33), (-13.01, 24.33),
              (-13, 24.15), (-6.91, 24.15), (-6.92, 54.97)]
    south = [(-5.54, -37.87), (22.74, -37.87), (22.74, -17.15),
             (20.65, -17.15), (20.65, -23.1), (15.37, -23.1),
             (15.37, -28.55), (-5.57, -28.55)]
    hall = [(-13, 9.52), (-12.96, 9.52), (-12.96, -5.95),
            (-12.96, -6.68), (-12.4, -6.68), (-12.41, -8.94), (-8.7, -15.89),
            (-5.04, -15.87), (-5.05, -24.35), (-5.57, -24.35),
            (-5.57, -28.55), (15.37, -28.55), (15.37, -23.1),
            (20.65, -23.1), (20.65, -17.15), (22.74, -17.15),
            (22.72, 24.15), (-13, 24.15)]
    for ring, base, height in [(smith, 6.45, 23.1), (fulton, 9.4, 22.8),
                               (south, 8, 20.5)]:
        m.prism(ring, 0, base, stone, False)
        m.prism(ring, base, height, rose, tar)
    m.prism(hall, 0, 24.25, red, "d7d5cd")
    # Shallow sanctuary ridge with clipped back corner.
    for edge in (-5.57, 22.72):
        m.quad((edge,-19,24.25),(8.5,-19,25.4),
               (8.5,23,25.4),(edge,23,24.25),"e6e3dc")
    for y in (-19,23):
        m.tri((-5.57,y,24.25),(22.72,y,24.25),(8.5,y,25.4),"dbd7cc")
    for x in (-10,-5,11,18):
        m.column(x,21,24.25,1,1.55,stone,10 if fine else 4,upper=.82)
        if fine:
            m.column(x,21,25.8,.89,.14,"ada99f")
    for x,y,w,d,z,h in [(-23.55,.93,18,8.25,23.1,3.5),
                        (-9.25,38.4,4.4,27,22.8,1.5),
                        (-13.34,44.9,3.45,5.9,22.8,3.4),
                        (18.33,-26.02,5.9,5.84,20.5,7.4),
                        (4,-26,18,3.6,24.25,2.45)]:
        m.box(x,y,z,w,d,h,"a99b8b",top="c3bcb0",bottom=False)
    for x,y,z,w,d in [(-24,1,26.6,12,2.7),(-9,32,24.3,2.2,10),
                      (-9,46,24.3,2.2,8),(4,-31,20.5,13,2.8),
                      (5,-35,20.5,7,2.2),(18,-26,27.9,4,3)]:
        m.box(x,y,z,w,d,1,"aaa696",top="dcd5bc",bottom=False)
        if fine:
            for i in (-1,1):
                m.column(x+i*w*.29,y+i*d*.29,z+1,.73,.13,bronze)
                m.column(x+i*w*.29,y+i*d*.29,z+1.13,.48,.05,"878887")

    def curve(w,s,z,r,paint,full=False):
        n = (12 if fine else 4)*(2 if full else 1)
        def p(i,radius,out):
            a = i*pi*(2 if full else 1)/n
            return w.pt(s+radius*cos(a),z+radius*sin(a),out)
        for i in range(n):
            m.tri(w.pt(s,z,.07),p(i,r,.07),p(i+1,r,.07),paint)
            m.quad(p(i,r,.13),p(i,r+.13,.13),p(i+1,r+.13,.13),p(i+1,r,.13),cream)

    def light(w,s,z,b,h,arch=False,eye=False):
        paint = room_window("496073",*w.pt(s,z))
        top = z+h-(b/2 if arch else 0)
        if eye:
            curve(w,s,z+h/2,b/2,paint,True)
            z, h = z+(h-b)/2, b
            top = z+h/2
        else:
            w.panel(s,z,b,top-z,paint,.07)
            if arch:
                curve(w,s,top,b/2,paint)
            else:
                w.panel(s,z-.12,b+.22,.12,cream,.12)
        if fine:
            w.panel(s,z,.06,h,bronze,.16)
            w.panel(s,top-(.05 if arch or eye else .52),b,.07,bronze,.17)
            if not eye:
                for side in (-1,1):
                    w.box(s+side*(b/2+.04),z,.08,.2,top-z,bronze,.07)
                w.box(s,z-.15,b+.18,.29,.1,stone,.07)

    def portal(w,n,pitch,h):
        mid = w.length/2
        width = n*pitch
        for i in range(n):
            s = mid+(i-(n-1)/2)*pitch
            w.panel(s,.02,pitch-.18,3.12,"502e29",.075)
            light(w,s,3.4,pitch*.78,h-4.24,True)
            if fine:
                for side in (-1,1):
                    for j in range(3):
                        w.panel(s+side*pitch*.22,.2+j*.96,pitch*.36,.81,"673e33",.12)
                    w.panel(s+side*.09,1,.035,.62,"eac58b",.16)
        for j in range(1,n):
            m.column(*w.xy(mid-width/2+j*pitch,.2),0,.18,3.18,"928578",8 if fine else 4)
        w.box(mid,3.15,width+.62,1.66,.23,"ba9e78",.78)
        if fine:
            for j in range(2*n):
                w.box(mid+(j-n+.5)*pitch/2,3.1,pitch*.43,1.37,.05,"efdbad",.85)

    def belt(w,base,h):
        for z,d,t in [(base,.36,.23),(h-.63,.24,.45),(h-.18,.46,.18)]:
            w.box(w.length/2,z,w.length,d,t,cream,.08)
        if fine:
            for j in range(1,int(base)):
                w.panel(w.length/2,j-.24,w.length,.09,"b2a592",.035)

    for north,ring,base,h,count in [(False,smith,6.45,23.1,4),(True,fulton,9.4,22.8,3)]:
        w = m.wall(ring[-1],ring[0]) if north else m.wall(*ring[:2])
        mid = w.length/2
        pitch = 2.2 if north else 2.15
        portal(w,count,pitch,base)
        belt(w,base,h)
        span = count*pitch/2
        for j in range(count+1):
            s = mid-span+j*pitch
            if j in (0,count):
                w.box(s,base+.23,.2,.21,h-base-.86,rose,.07)
            else:
                m.column(*w.xy(s,.16),h-4.1,.11,2.05,cream,8 if fine else 4)
                w.box(s,h-2.1,.38,.33,.19,stone,.15)
        w.panel(mid,h-4.27,w.length,.14,cream,.12)
        for j in range(count+(0 if north else 2)):
            outer = j>=count
            s = mid+((j-count)*2-1)*6.35 if outer else mid+(j-(count-1)/2)*pitch
            if outer:
                w.panel(s,.03,1.7,2.82,"43312b",.08)
            for row in range(2 if north else 3):
                light(w,s,base+.51+row*(4.02 if north else 3.97),1.35,2.43)
            light(w,s,h-4.08,1.39,2.82,True,outer)
        a,b,c = w.pt(mid-span,h,.2), w.pt(mid+span,h,.2), w.pt(mid,h+.74,.2)
        m.tri(a,b,c,rose)
        if fine:
            back = w.pt(mid,h+.74,-.16)
            m.tri(w.pt(mid+span,h,-.16),w.pt(mid-span,h,-.16),back,rose)
            for s in (mid-span,mid+span):
                m.quad(w.pt(s,h,.2),c,back,w.pt(s,h,-.16),cream)
        for p in (a,b):
            m.beam(p,c,.145,cream,5 if fine else 3)

    # Livingston offices and the freestanding arcades above the corner.
    front = m.wall(south[0],south[1])
    belt(front,8,20.5)
    for j in range(4):
        s = 3.35+j*5.4
        front.panel(s,.1,3.85,6.77,glass("394749"),.08)
        front.panel(s,2.68,3.85,1.16,bronze,.12)
        if fine:
            for k in (-1,0,1):
                front.panel(s+k*.96,.1,.07,6.77,bronze,.15)
            front.box(s,6.88,4.14,.33,.24,cream,.09)
        if fine:
            front.box(s+2.58,8.24,.49,.29,11.61,rose,.07)
        else:
            front.panel(s+2.58,8.24,.49,11.61,"cc9073",.08)
        for side in (-1,1):
            for z in (8.79,12.55,16.31):
                light(front,s+side*1.08,z,1.38,2.3)
    tower = [(17.24,-37.87),(22.74,-37.87),(22.74,-32.37),(17.24,-32.37)]
    for j,w in enumerate(m.walls(tower)):
        if j<2:
            portal(w,2,2,8)
            if j:
                belt(w,8,20.5)
            for s in (1.63,3.87):
                for z in (8.79,12.55,16.31):
                    light(w,s,z,1.46,2.32)
        x,y = tower[j]
        m.box(x+(.37 if x<20 else -.37),y+(.37 if y<-35 else -.37),20.5,.74,.74,5,rose)
        m.column(*w.xy(2.75,-.32),20.5,.2,3.12,cream,8 if fine else 4)
        for s in (1.75,3.75):
            n = 10 if fine else 3
            for k in range(n):
                def at(i):
                    return s+cos(pi*i/n),23.52+sin(pi*i/n)
                (u,z),(v,t) = at(k),at(k+1)
                m.quad(w.pt(u,z),w.pt(u,25.5),w.pt(v,25.5),w.pt(v,t),rose)
                m.quad(w.pt(u,z,.04),w.pt(u,z+.15,.04),w.pt(v,t+.15,.04),w.pt(v,t,.04),cream)
                m.quad(w.pt(u,z),w.pt(v,t),w.pt(v,t,-.58),w.pt(u,z,-.58),stone)
    m.box(19.99,-35.12,25.5,5.84,5.84,.56,cream)
    m.prism(tower,26.06,30.97,slate,roof=[(19.99+(x-19.99)*.04,-35.12+(y+35.12)*.04) for x,y in tower])
    m.column(19.99,-35.12,30.97,.095,1.13,bronze,6)
    side = m.wall((22.74,-32.37),(22.72,24.15))
    for j in range(6):
        s = 4+j*9
        side.panel(s,.12,2.44,3.18,"643f35",.06)
        if fine:
            side.box(s,3.3,2.7,.24,.2,"b68a74",.08)
            side.panel(s,5,1.4,1.17,bronze,.07)
    if fine:
        side.box((side.length+15.22)/2,23.91,side.length-15.22,.34,.34,"b77b64",.04)

    if fine:
        for ring, height in ((smith,23.1),(south,20.5),(fulton,22.8)):
            for w in m.walls(ring):
                if w.length > 1:
                    w.box(w.length/2,height,w.length,.15,.2,"bca891",-.1)
        for x,y,w,d,z in [(-23.55,.93,18,8.25,26.6),(-9.25,38.4,4.4,27,24.3)]:
            for sign in (-1,1):
                m.box(x,y+sign*(d/2-.1),z,w,.18,.15,stone)
                m.box(x+sign*(w/2-.1),y,z,.18,d-.4,.15,stone)
        for x in (-29.1,-27.8,-26.5,-25.2,-23.9,-22.6,-21.3,-20,-18.7):
            m.box(x,.93,27.6,.08,2.68,.055,"948c7f")
