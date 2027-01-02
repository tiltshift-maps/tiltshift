"""The Kensington, looking into the corner of Fifth and East Fifteenth."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="The Kensington", group="building",
             at=[-73.99260829, 40.73667644], angle=-28.67,
             view=[-9, -5, 23, 19.12, 55, 96], detail=52,
             replace=[[0, 0, 2, 1.8]])

stone = ashlar("dfd5c4")
light = "f3e8d3"
buff = "c4af92"
iron = metal("3e4546")
copper = metal("42716c")
rear = brick("aa806a")
deck = "ada596"


def build(m):
    x, y, east = -21.62, -9.815, 14.455
    # Registered south face of 226, court to avenue. Keep the two free ends
    # of the wing on the footprint, including the full Fifth Avenue facade.
    seam = [(-3.391,2.01),(-3.3854,1.2675),(-11.3015,1.2842),
            (-19.0479,1.2512),(-19.9158,1.2753),(-19.9235,2.01)]
    ring = [(x,y),(east,y),(east,17.85),(6.70,17.85),(6.70,1.10),
            (2.03,1.10),(2.03,2.01),*seam,(x,2.01)]
    m.prism(ring, 0, 46.7, rear, cap=deck)
    m.prism([(6.70,17.85),(east,17.85),(east,20.865),(6.70,20.865)],
            0, 38.1, rear, cap=deck)
    # Registered survey bulkheads. The east one wraps around a small recess.
    m.prism([(3.61,y),(10.39,y),(10.39,-5.39),(11.73,-5.39),
             (11.73,.45),(3.61,.45)],46.7,49.9,"a49482",cap="d0c8b8")
    m.box(12.86,2.25,46.7,3.19,2.62,2.4,"867d73",top=deck)
    m.prism([(10.71,8.44),(12.35,8.44),(12.35,7.99),(east,7.99),
             (east,17.85),(10.71,17.85)],46.7,50.2,"948578",cap="c3bbaf")
    # Interpolate both ends on the same wall segments as the deck.
    def contact(u, a, b):
        return (u, a[1] + (b[1]-a[1])*(u-a[0])/(b[0]-a[0]))

    m.prism([(-18.305,-.63),(-8.255,-.63),contact(-8.255,seam[1],seam[2]),
             seam[2],contact(-18.305,seam[2],seam[3])],
            46.7,49.0,"988878",cap=deck)
    # Low perimeter coping, interrupted by the corner penthouse.
    m.box(-9.12,-9.68,46.7,25,.25,.39,"d6cbb8")
    m.box(-21.48,-3.78,46.7,.25,11.57,.39,"d6cbb8")
    m.box(12.42,-9.68,46.7,4.05,.25,.39,"d6cbb8")
    m.box(6.84,9.47,46.7,.27,16.73,.36,buff)
    for i in range(4):
        m.box(9.48,-8.55+i*1.72,49.9,.81,1.16,.15,iron,top=glass("788888"))
    for i in range(6):
        m.box(-16.7+i*2.7,-3.84,46.7,1.81,1.56,1.13,"898781",top="c7c5bb")
        if m.detail:
            for j in (-.43,.43):
                m.column(-16.7+i*2.7+j,-3.84,47.83,.34,.09,iron,8)
    m.box(-9,-2.45,46.7,18,.72,.68,metal("959998"))
    # Timber cistern and weather cap on a continuous masonry curb.
    m.column(8.74,13.91,46.7,1.94,1.36,"665c52",12)
    m.column(8.74,13.91,48.06,1.89,3.51,"987253",12)
    for z in (48.08,49.2,50.28,51.42):
        m.column(8.74,13.91,z,1.92,.11,iron,12)
    m.column(8.74,13.91,51.57,1.98,.83,metal("888e8b"),12,.11)
    m.column(8.74,13.91,51.49,1.98,.08,iron,12)
    if m.detail:
        for i in range(7):
            m.box(-16+i*2.52,-5.6,46.7,1.36,.65,.58,"75716d",top="bfc3ba")
        for i in range(3):
            m.box(-3+i*1.38,-.32,46.7,1.12,2.52,1.24,iron,top=glass("889795"))
        for i in range(4):
            m.box(4.47,-8+i*2,49.9,.37,.45,.19,"827668")

    for a,b,n,start in [((6.70,17.85),(6.70,1.1),6,1),
                         ((6.70,1.1),(2.03,1.1),2,1),
                         ((2.03,2.01),(-3.2,2.01),2,1),
                         ((east,6.8),(east,17.85),4,3)]:
        w=m.wall(a,b)
        for k in range(start,11):
            for i in range(n):
                sash(w,(i+.5)*w.length/n,3.1+3.94*k,1.17,2.23,False)

    def rail(w,s,z,width):
        w.box(s,z-.18,width+.17,1.56,.18,iron,.70)
        w.box(s,z+.98,width+.10,.10,.10,iron,1.37)
        count=round(width/(.31 if m.detail else 1.92))
        for j in range(count+1):
            w.box(s+width*(j/count-.5),z,.067,.075,.98,iron,1.37)
        for side in (-1,1):
            w.box(s+side*width/2,z+.98,.08,1.35,.10,iron,.025+1.35/2)
        if m.detail:
            w.box(s,z+.25,width,.06,.07,iron,1.37)

    def elevation(w,long):
        L=w.length
        mid=L/2
        pairs=[3.08,7.86,13.27,mid, L-13.27,L-7.86,L-3.08]
        slots=[c+t for c in pairs for t in (-.93,.93)] if long else [1.40,4.02,mid,L-4.02,L-1.40]
        arches=[(c,3.98) for c in pairs[:2]+pairs[-2:]] if long else [(mid,6.26)]
        w.panel(mid,0,L,46.7,stone,.025)
        # Two-storey iron and glass infill between rusticated piers.
        for c in pairs if long else [mid]:
            width=3.39 if long else 8.84
            w.panel(c,.1,width,9.18,iron,.065)
            for j in range(2 if long else 4):
                span=width/(2 if long else 4)
                u=c-width/2+(j+.5)*span
                for z,h in ((.36,3.53),(5.6,3.43)):
                    w.panel(u,z,span-.16,h,room_window("49616b",*w.pt(u,z)),.112)
            if m.detail:
                w.box(c,5.27,width+.08,.35,.19,"63564e",.16)
                w.panel(c,4.17,width-.3,.89,"68514a",.105)
                if not long or c<12:
                    m.quad(w.pt(c-width/2,3.53,1.04),w.pt(c+width/2,3.53,1.04),
                           w.pt(c+width/2,4.24,.09),w.pt(c-width/2,4.24,.09),copper)
                    w.box(c,3.31,width,.11,.23,copper,1.04)
        door=mid if long else 2.75
        w.box(door,0,2.44,.31,3.57,"433834",.14)
        for t in (-.53,.53):
            w.panel(door+t,.22,.93,3.03,glass("61757b"),.33)
        w.box(door,3.53,2.83,1.43,.2,iron,.69)
        edges=[.71,L-.71]+([(a+b)/2 for a,b in zip(pairs,pairs[1:])] if long else [])
        for u in edges:
            w.box(u,.02,1.17,.32,9.35,stone,.14)
            w.box(u,.03,1.29,.43,.74,"73665b",.19)
            if m.detail:
                for j in range(13):
                    w.panel(u,1.04+j*.62,1.16,.045,buff,.318)
                w.box(u,9,1.4,.58,.28,light,.23)
        for z,h,d,color in [(9.31,.32,.52,buff),(9.63,.60,.41,light),(10.23,.28,.66,light),
                            (14.05,.2,.42,light),(37.33,.47,.55,buff),(37.8,.27,.81,light),
                            (45.49,.37,.47,buff),(45.86,.53,.59,copper),(46.39,.31,1.17,copper)]:
            # Extend only the street corner, and butt the two returns.
            extension=d if long else 0
            w.box(mid-extension/2 if long else mid,z,L+extension,d,h,color,d/2)
        for c,width in arches:
            w.panel(c,14.26,width,18.55,"cbbb9f",.058)
            for side in (-1,1):
                u=c+side*width/2
                w.box(u,14.28,.27,.37,18.05,light,.15)
                w.box(u,38.08,.31,.43,7.38,light,.18)
                if m.detail:
                    w.box(u,30.85,.43,.49,1.71,buff,.18)
                    w.box(u,32.15,.64,.64,.54,light,.27)
            for j in range(10):
                def point(k,outer):
                    t=k/5-1
                    return w.pt(c+t*(width/2+.13*outer),32.06+.88*(1-t*t)+.31*outer,.35)
                m.quad(point(j,0),point(j+1,0),point(j+1,1),point(j,1),light if j%2 else buff)
            w.box(c,32.66,.45,.53,.77,light,.19)
            for z in (14.25,33.43):
                w.box(c,z,width+.87,.80,.24,light,.36)
            if m.detail:
                for j in (1,4):
                    w.box(c+width*(j/5-.5),13.62,.34,.61,.43,buff,.24)
                for k in range(4):
                    w.panel(c,17.63+k*3.78,width-.61,.55,buff,.081)
        for k in range(9):
            z=[10.91,14.91,18.69,22.47,26.25,30.03,34.08,38.53,42.26][k]
            row=slots if long or k else [1.59,4.44,L-4.44,L-1.59]
            for u in row:
                sash(w,u,z,1.39,2.42 if k!=5 else 2.04,m.detail)
            if long and k in (1,2,3,4,6,7):
                rail(w,mid,z-.4,8.04 if k in (4,7) else 4.03)
        if long:
            rail(w,mid,5.47,4.05)
            rail(w,mid,10.67,4.05)
        for u in (pairs if long else [mid-.95,mid+.95]):
            w.box(u,38.12,.31,.42,7.29,light,.19)
            if m.detail:
                w.box(u,44.92,.63,.54,.46,buff,.23)
                w.panel(u,38.55,.11,6.31,buff,.42)
        if m.detail:
            for z in (14.36,18.14,21.92,25.70,29.48,33.71,37.16):
                w.panel(mid,z,L,.11,"b9a78f",.106)
            for j in range(round(L/.91)):
                w.box((j+.5)*L/round(L/.91),45.93,.37,.63,.46,"719086",.77)
            for u in ([.56,5.46,10.29,L-10.29,L-5.46,L-.56] if long else [.52,L-.52]):
                w.box(u,42.16,.34,.39,2.38,buff,.16)
                w.box(u,43.95,.64,.51,.72,light,.22)
                for j in range(30):
                    w.panel(u,14.65+j*.60,.88,.045,"af9e89",.099)

    elevation(m.wall((x,y),(east,y)),True)
    elevation(m.wall((x,2.01),(x,y)),False)


def sash(w,u,z,width,h,detail):
    pane=room_window("465967",*w.pt(u,z))
    w.panel(u,z,width,h,pane,.139)
    if detail:
        w.panel(u,z+h*.48,width,.081,iron,.159)
        w.box(u,z-.125,width+.22,.31,.125,light,.13)
        w.panel(u,z+h,width+.13,.10,"917e69",.153)
