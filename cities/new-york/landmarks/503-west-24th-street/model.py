"""The Getty. Local axes follow 24th Street and Tenth Avenue."""
from art import clear_glass, glass, metal, room_window, water

W, E, S, N = -11.875, 9.74, -10.415, 13.59
outline = [(W,S),(E,S),(E,N),(-.402,N),(-.447,7.13),
           (-8.556,6.988),(-8.555,4.294),(W,4.268)]
PLACE = dict(name="The Getty", at=[-74.00382997,40.74862594], angle=-28.86,
             group="building", frame=380, view=[0,0,21,19.23,56,-40],
             replace=[[0,0,4,4]])

iron = metal("252631")
edge = metal("363843")
silver = metal("b4b6b4")
panes = ("708999","94aab1","607a8d","809bac","aec0c2","536e84","7894a5")
levels = [0,4.1,7.55,11.35,15.3,19.1,22.85,26.6,30.35,34,37.8,41.76]


def build(m):
    # The open southwest corner alternates deep and shallow loggias.
    def guard(a,b,z,n):
        wall = m.wall(a,b)
        L = wall.length
        wall.panel(L/2,z,L,1.02,clear_glass("9bbdc5"),0)
        wall.box(L/2,z+1,L,.105,.09,iron)
        for i in range(n+1):
            wall.box(.07+(L-.14)*i/n,z,.085,.085,1,iron)

    def lights(w,f,a,b,top,pattern,offset=0):
        # Each entry is a window's right jamb and the following opaque pier.
        start = a
        for j,(end,pier) in enumerate(pattern):
            end = min(end,b)
            if end-start > .24:
                s = (end+start)/2
                width = end-start
                z = levels[f]+.12
                h = top-z-.31
                tint = panes[(j*3+f*5+offset)%len(panes)]
                mat = room_window(tint,*w.pt(s,z))
                w.panel(s,z,width,h,mat,.045)
                if m.detail:
                    if width>2.55:
                        w.box(s,z,.095,.14,h,iron,.045)
                    if h>5:
                        for t in (.59,h-.65):
                            w.panel(s,z+t,width,.105,edge,.145)
                    elif (j+f+offset)%4==1:
                        w.panel(s,z+h-.48,width,.43,glass("b3bdbe"),.075)
                    if end+pier<b and pier>.52:
                        w.box(end+pier/2,z,pier-.08,.17,h,edge,.045)
            start=end+pier
            if start>=b: break

    def belt(w,a,b,z):
        if m.detail and b>a:
            w.box((a+b)/2,z-.265,b-a,.22,.335,iron,.07)

    street=m.wall((W,S),(E,S))
    ave=m.wall((E,S),(E,N))
    m.prism(outline,0,15.3,iron,cap=False)
    # Stone return, clerestory and two entrances on West 24th.
    for w,ends in [(street,[.3,2.6,5.7,7.55,10,12.75,15,17,19,21.56]),
                   (ave,[.08,2.2,5.6,8.4,11.5,14,16,18,20,23.45])]:
        for j,(a,b) in enumerate(zip(ends,ends[1:])):
            door=(w is ave and j==6) or (w is street and j in (2,4))
            stone=(w is street and j>=5)
            s=(a+b)/2
            w.panel(s,3.05,b-a-.08,.66,glass("9eaeb0"),.055)
            if stone:
                w.box(s,0,b-a-.024,.18,3,"b5afa7",.04)
            else:
                w.panel(s,.06,b-a-.115,2.88,glass("acb8ba" if door else "475666"),.05)
            if door:
                w.box(s,0,.095,.16,3,iron,.04)
                if m.detail:
                    for shift in (-.19,.19):
                        w.box(s+shift,.8,.05,.22,1.1,silver,.09)
        belt(w,0,w.length,4.1)
    street.box(6.6,3.17,3.45,2.2,.23,edge,1)
    for s in (5,8.2):
        street.box(s,0,.09,.09,3.17,iron,2)
    # Long lights at the foundation and penthouse turn the street corner.
    for f in range(1,11):
        z,t=levels[f:f+2]
        recess={4:5.8,5:5.8,6:3.45,7:3.45,8:3.45,9:2.7,10:2.7}.get(f,0)
        if recess:
            x=W+recess
            y=S+4.4
            ring=[(x,S),*outline[1:],(W,y),(x,y)]
            m.prism(ring,z,t,iron,cap=False)
            side=m.wall((x,y),(x,S))
            back=m.wall((W,y),(x,y))
            lights(side,f,.12,4.29,t,[(2,.16),(4.3,0)],1)
            lights(back,f,.12,recess-.1,t,[(recess*.6,.23),(recess,0)],3)
            if f in (6,9):
                old=W+(5.8 if f==6 else 3.45)
                m.quad((x,S,z),(x,y,z),(old,y,z),(old,S,z),iron)
            if f!=10:
                m.box(W+recess/2,S+2.2,z-.26,recess,4.4,.26,iron,top="998574")
                guard((W+.06,S+.09),(x,S+.09),z,2)
                guard((W+.09,y),(W+.09,S+.12),z,2)
        double=f in (2,9)
        skip=f in (3,10)
        for w,corner,limit,seed in [(street,10.45,21.56,0),(ave,5.25,23.55,2)]:
            a=recess+.12 if w is street else .055
            if w is street:
                first=[(4.4,.77),(6.3,.52),(9.78,.67)] if f<6 else [(5,.68),(9.55,.9)]
                second=[(13.82,.13),(14.98,1.08),(19.72,.12),(21.56,0)]
                if f in (4,6,8):
                    second=[(12,.18),(15.26,.97),(18.44,.14),(21.56,0)]
                spans=[(a,9.84,first),(corner,limit,second)]
            else:
                spans=[(a,4.76,[(1.35,.12),(4.76,0)]),
                       (corner,limit,[(6.4,.77),(10.56,.16),(12.11,.89),
                                      (16+(f%3)*.42,.72),(19.85,.18),(21.1,.8),(23.55,0)])]
            for k,(lo,hi,bays) in enumerate(spans):
                tall=k==(1 if w is street else 0)
                if skip and tall: continue
                head=levels[f+2] if tall and double else t
                lights(w,f,lo,hi,head,bays,seed)
                belt(w,lo,hi,head)
        if f>=2:
            west=m.wall((W,4.268),(W,S+4.4 if recess else S))
            lights(west,f,3.23,west.length-.18,t,[(3,.74),(5,.15),(8.8,.72),
                   (10.3,.12),(14.5,0)],5)
            belt(west,3.18,west.length-.12,t)
            court=m.wall(outline[4],outline[5])
            lights(court,f,.5,7.7,t,[(2.5,.35),(5.1,.84),(7.7,0)],4)
    # Green terrace over the penthouse, lap pool and louvered plant enclosure.
    roof=levels[-1]
    m.prism(outline,roof,roof+.12,iron,"68846a",bottom=True)
    for a,b,n in [(outline[0],outline[1],7),(outline[1],outline[2],8),
                  (outline[-1],outline[0],5)]:
        guard(a,b,roof+.12,n)
    m.box(1,-7.45,41.88,10,2.55,.24,"d0c8b4")
    m.box(1,-7.45,42.12,9.55,2.14,.06,water("489fa7"))
    m.box(4.6,8.1,41.88,8.8,9.4,.09,"b9aea0")
    m.box(1.8,.02,41.88,10,7.6,3.64,edge,top="939594")
    for x in (-3.07,6.67):
        m.box(x,.02,45.52,.26,7.6,.55,silver)
    for y in (-3.65,3.69):
        m.box(1.8,y,45.52,9.48,.26,.55,silver)
    for x in (-.35,2.45,4.95):
        m.box(x,0,45.52,2.13,4.65,.73,"c2c4bf")
        for y in (-1.12,1.12):
            m.column(x,y,46.25,.83,.14,iron,12 if m.detail else 6)
            m.column(x,y,46.39,.23,.06,silver,8 if m.detail else 4)
    if m.detail:
        for i in range(32):
            m.box(-3+i*.31,-3.8,41.95,.09,.14,3.49,iron)
