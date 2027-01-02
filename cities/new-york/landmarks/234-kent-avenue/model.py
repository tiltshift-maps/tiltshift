from art import glass, metal, room_window
from math import ceil

PLACE = dict(name="Green Desk at 240 Kent Avenue", at=[-73.96575711, 40.71690614],
             angle=53.130102, group="building", replace=[[0, 0, 4, 4]],
             view=[4, -3, 9, 19.05, 57, -104])

# Local s follows the block northeast, t points toward River Street.
a = (-28.4455, -12.2435)
b = (-5.3505, -12.1485)
c = (-5.3395, -14.2181)
d = (27.1015, -15.5098)
e = (25.0212, 14.352)
f = (-23.7731, 14.4614)
g = (-23.8058, 8.3839)
h = (-28.2476, 8.4249)


def along(p, q, x):
    return x, p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0])


def party(y):
    return a[0]+(h[0]-a[0])*(y-a[1])/(h[1]-a[1]), y


cement = "969891"
sash = metal("d7dcd6")
iron = metal("343b40")
coping = metal("656762")
slab = "c4bfb1"


def build(m):
    j, k, l = [along(c, d, x) for x in (2.06, 10.18, 14.67)]
    u, v = (1.98, -9.21), (-5.23, -9.38)
    p, q = (10.38, -9.70), (14.87, -9.85)
    r, s = (-5.49, -.82), along(f, e, -5.82)
    t, w = party(-1.35), party(2.84)
    y, z = (-23.22, -1.23), (-24.87, 2.84)
    x = (-23.85, 2.84)

    # Separate roof levels share their internal edges.
    m.prism([a,b,c,j,u,v,r,y,t], 0, 19.1, "898b86", "aaa597")
    m.prism([t,y,z,w], 0, 21.9, "838480", "b9b5a9")
    m.prism([w,z,x,g,h], 0, 6.1, "797d78", "777874")
    m.prism([x,z,y,r,s,f,g], 0, 9.1, "90928e", "817f78")
    m.prism([v,u,j,k,p,q,l,d,e,s,r], 0, 13.7, cement, "dfdacb")
    m.prism([k,l,q,p], 0, 16.6, "a1a29b", "978b81")
    shed = [(-21.38,5.69),(-13.6,5.83),(-13.68,8.74),(-5.98,8.94),
            (-6.02,11.35),(-13.6,11.14),(-13.6,12.7),(-21.58,12.5)]
    m.prism(shed, 9.1, 12.4, "767975", "a4a5a0")

    def rail(face, base, height, offset):
        n = ceil(face.length/2.45)
        for i in range(n+1):
            at = face.length*i/n
            m.wire(face.pt(at,base,offset),face.pt(at,base+height,offset),.046,"393d3b")
        for dz in ([height, height*.48] if m.detail else [height]):
            m.wire(face.pt(0,base+dz,offset),face.pt(face.length,base+dz,offset),.05,"393d3b")

    def loft(face, n, rows, top, retail=False, guard=False, rear=False):
        length = face.length
        step = (length-.56)/n
        width = step-(.52 if rear else .76)
        assert width > 1.8
        face.box(length/2,top-.16,length-.04,.28,.16,coping,-.045)
        if guard:
            rail(face,top,.39,-.13)
        if m.detail:
            face.box(length/2,.06,length-.05,.22,.16,"686b66",.025)
        for i in range(n):
            mid = .28+step*(i+.5)
            for row in range(rows):
                base = .27+4.13*row
                height = 3.55
                shop = retail and row == 0
                tint = ("537380","74929b","5e8089","88a0a4")[(i+row*3)%4]
                pane = room_window(tint,*face.pt(mid,base))
                face.panel(mid,base,width,height,pane,.075)
                face.box(mid,base+height,width+.06,.21,.48,iron,.025)
                if shop:
                    door = min(width*.45,1.86)
                    face.panel(mid,base,door,2.75,glass("304651"),.117)
                    face.box(mid,3.06,width,.49,.51,iron,.17)
                    if m.detail:
                        for pos in [-door/2,0,door/2]:
                            face.box(mid+pos,base,.076,.13,2.52,sash,.158)
                        for pos in [-.13,.13]:
                            face.box(mid+pos,1.05,.042,.075,.78,sash,.176)
                        face.box(mid,.14,door+.22,.54,.128,slab,.19)
                if not m.detail:
                    face.panel(mid,base,.095 if not shop else .062,height,sash,.152)
                    continue
                for sign in [-1,1]:
                    face.box(mid+sign*width/2,base,.094,.18,height,sash,.055)
                for frac in ([-.32,.32] if shop else [-.31,0,.31]):
                    face.panel(mid+frac*width,base,.073,height,sash,.143)
                for dz in ([.82,2.51] if not shop else [.85]):
                    face.panel(mid,base+dz,width,.073,sash,.18)
                face.box(mid,base-.05,width+.14,.29,.09,sash,.058)
                if not shop and (3*i+row)%5 == 2:
                    face.panel(mid+.15*width,base+1.36,.28*width,1.15,"bcb9a7",.098)

    # Kent's raised entry splits the storefronts. The corner shop is 234.
    loft(m.wall(c,j), 1, 3, 19.1, True)
    loft(m.wall(j,k), 2, 3, 13.7, True, True)
    loft(m.wall(l,d), 2, 3, 13.7, True, True)
    loft(m.wall(a,b), 4, 3, 19.1, True)
    loft(m.wall(d,e), 5, 3, 13.7, False, True)
    loft(m.wall(e,s), 6, 3, 13.7, False, True)
    loft(m.wall(s,f), 4, 2, 9.1, False, False, True)
    # The low return hides the first storey and most of the second.
    back = m.wall(g,x)
    back.panel(2.76,6.42,4.51,2.04,glass("597481"),.08)
    for at in [1.55,2.76,3.97]:
        back.panel(at,6.42,.09,2.04,sash,.13)
    entry = m.wall(k,l)
    mid = entry.length/2
    entry.box(mid,16.29,entry.length+.26,.52,.31,slab)
    entry.box(mid,15.91,entry.length+.12,.35,.21,coping)
    for side in [-1,1]:
        entry.box(mid+side*1.93,.1,.44,.44,15.8,"aaa99e")
    entry.panel(mid,.15,3.34,12.4,iron,.055)
    for row in range(3):
        base = .25+4.13*row
        entry.panel(mid,base,3.05,3.56,room_window("496570",*entry.pt(mid,base)),.09)
        for i in [-1,0,1]:
            entry.box(mid+1.48*i,base,.095,.15,3.56,sash,.119)
        entry.panel(mid,base+2.68,3.04,.09,sash,.21)
    entry.box(mid,3.35,3.53,1.55,.25,iron,.67)
    entry.box(mid,.015,3.36,.78,.19,slab,.31)
    if m.detail:
        for i in range(7):
            entry.box(mid,13.02+i*.29,2.69,.24,.125,coping,.041)

    # Glazed event room overlooking the terrace and the street.
    for start,end,n in [(a,b,4),(c,j,1),(u,v,1),(v,r,2),(r,y,3)]:
        face = m.wall(start,end)
        step = face.length/n
        for i in range(n):
            mid = step*(i+.5)
            face.panel(mid,14.02,step-.54,4.31,room_window("628491",*face.pt(mid,14.02)),.063)
            for frac in ([-.27,0,.27] if m.detail else [0]):
                face.panel(mid+step*frac,14.02,.079,4.31,sash,.105)
            face.panel(mid,17.49,step-.54,.09,sash,.138)
        face.box(face.length/2,18.72,face.length-.12,.45,.27,iron,.06)
        face.box(face.length/2,13.66,face.length-.11,.37,.32,slab,.06)

    # Rear chimney, terrace hatches, equipment on the long service roof.
    m.box(24.53,13.58,0,.96,1.14,17.8,"b5ad94")
    m.box(24.53,13.58,17.8,1.13,1.3,.24,coping)
    # Contrasting terrace finish. No extra storey inferred from tone.
    m.box(.66,-3.65,13.7,11.25,10.8,.09,"756961",top="af9384")
    if m.detail:
        for i in range(10):
            m.box(-4.22+i*1.08,-3.65,13.79,.039,10.64,.025,"967d6e")
        for at in [-8.9,1.6]:
            m.box(.66,at,13.79,11.25,.18,.125,coping)
    for xx,yy in [(19,9.8),(19,3.6),(20,-10.4)]:
        m.box(xx,yy,13.7,2.28,2.15,.17,"b8b5aa",top="cec9bc")
    for xx,yy,level in [(-19,-3.3,19.1),(-15,-3.3,19.1),(-9,-3.3,19.1),
                        (-20,7.6,12.4),(-16,7.6,12.4)]:
        m.box(xx,yy,level,2.45,1.78,.81,"b9bab2",top="deddd3")
        if m.detail:
            for shift in [-.59,.59]:
                m.column(xx+shift,yy,level+.81,.47,.1,iron,10)
            for shift in [-.28,0,.28]:
                m.box(xx+shift,yy-.9,level+.08,.13,.055,.58,coping)
    rail(m.wall(r,y),19.1,.85,-.34)
    rail(m.wall(s,f),9.1,.88,-.29)
    if m.detail:
        for i in range(12):
            m.box(-26.4+i*1.77,-8.4,19.1,.049,6.63,.052,"929083")
        for i in range(14):
            xx = 3+i*1.53
            start = 1.84 if xx < 6.4 else (-9.5 if 10 < xx < 15 else -12.63)
            m.box(xx,(13.37+start)/2,13.7,.031,13.37-start,.028,"bfbbae")
        for xx in [-21,-13,-7]:
            m.column(xx,-10.94,19.1,.18,.95,coping,8)
            m.column(xx,-10.94,20.05,.29,.13,iron,8)
