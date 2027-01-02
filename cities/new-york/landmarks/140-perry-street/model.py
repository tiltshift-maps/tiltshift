from art import ashlar, glass, metal, room_window

PLACE = dict(name="140 Perry Street", group="building",
             at=[-74.00791782, 40.73467287], angle=10.36,
             view=[-1, 3, 10.8, 20.15, 58, 142],
             replace=[[0, 0, 2, 2]])

stone = ashlar("dfd2ba")
light = "ecdec5"
shade = "ac9c85"
steel = metal("373638")
roof = "a29990"
rim = metal("746e65")


def build(m):
    # Command 50's four west faces, rounded inward on the 5 mm mesh grid.
    # Return to the original Perry line beyond the end of the adjoining wall.
    a = (-8.706,-14.256)
    b = (9.30,-14.256)
    c,d,e,f = (9.357,13.701),(-10.273,13.701),(-10.273,2.70),(-8.706,2.70)
    south = [b,(9.31,-6.55),(9.305,-5.62)]
    middle = [south[-1],(9.285,-.445),(9.275,3.685),(9.285,6.07)]
    north = [middle[-1],(9.31,11.875),(9.357,11.88),c]
    plan = [a,*south,*middle[1:],*north[1:],d,e,f]
    m.prism(plan, 0, 18.1, stone, cap=roof)
    front, west, court, rear = (m.wall(*edge) for edge in [(c,d),(d,e),(f,a),(a,b)])
    # Steel casements, with the room selected before the fine panes are added.
    def sash(w,s,z,width,h,n,rows=4,ledge=True):
        w.panel(s,z,width,h,steel,.045)
        pane = room_window("526673",*w.pt(s,z))
        w.panel(s,z+.105,width-.21,h-.21,pane,.082)
        if m.detail:
            for i in range(1,n):
                w.panel(s+width*(i/n-.5),z+.06,.046 if i%2 else .069,h-.12,steel,.119)
            for i in range(1,rows):
                w.panel(s,z+h*i/rows-.027,width-.1,.054,steel,.144)
            if ledge:
                w.box(s,z-.11,width+.19,.28,.11,shade,.085)

    # Four bays. Deeply coursed pilasters and three broken runs of modillions.
    for s in [.43,4.66,9.815,14.97,19.20]:
        front.box(s,0,.72,.19,16.74,light,.073)
        front.box(s,16.74,.91,.35,.29,shade,.125)
        front.box(s,17.03,1.02,.42,.18,light,.16)
        if m.detail:
            for i in range(1,27):
                front.panel(s,i*.62,.72,.035,shade,.198)
    for z,h,depth,col in [(4.94,.12,.32,shade),(5.06,.27,.39,light),
                          (5.33,.13,.51,shade),(5.46,.17,.59,light),
                          (16.73,.13,.23,shade),(17.22,.48,.24,shade),
                          (17.7,.16,.49,light),(17.86,.22,.62,rim),
                          (18.08,.32,.52,light)]:
        front.box(9.815,z,19.63,depth,h,col,depth/2-.04)
    for s in [2.54,7.24,12.39,17.09]:
        count=5 if s in (2.54,17.09) else 6
        for j in range(count):
            front.box(s+(j-(count-1)/2)*.68,17.10,.26,.49,.60,light,.195)
    for level,z in enumerate([6.26,10.02,13.85]):
        for s in [2.54,17.09]:
            sash(front,s,z,1.52,2.48,2)
        for s in [7.24,12.39]:
            sash(front,s,z,3.92,2.48,6)
            if level and m.detail:
                front.panel(s,z-.92,3.86,.73,shade,.038)
                front.panel(s,z-.86,3.73,.61,stone,.074)
    for s in [2.54,7.24,17.09]:
        sash(front,s,1.41,2.72 if s!=7.24 else 3.54,2.72,4)
        front.panel(s,.39,1.57,.38,rim)
        if m.detail:
            for i in range(4):
                front.panel(s,.43+i*.09,1.53,.033,steel,.08)
    sash(front,12.39,.04,2.03,4.06,2,3,False)
    for s in [11.23,13.55]:
        front.box(s,0,.28,.32,4.18,light,.116)
    front.box(12.39,4.18,2.67,.39,.21,shade,.15)
    if m.detail:
        for s in [12.29,12.49]:
            front.box(s,.99,.04,.125,.56,"b79861",.193)
    for w,centres in [(west,[3,8.45]),(court,[2.91,8.24,13.45])]:
        for i,s in enumerate(centres):
            for dx in [-.87,.87]:
                sash(w,s+dx,2.92,1.32,1.3,2,2,False)
            for j,z in enumerate([6.42,10.25,14.05]):
                slot = w is court and i and j<2
                wide = j==2 and (i==1 or (w is court and i==0))
                sash(w,s,z+(1.35 if slot else 0),2.88 if slot or wide else 1.35,
                     .72 if slot else 2.08,4 if slot or wide else 2,2 if slot else 3)
        if m.detail:
            for z in [5,9.36,13.13,16.9]:
                w.panel(w.length/2,z,w.length,.043,shade,.024)
    for z in [1.42,6.26,10.02,13.85]:
        for i in range(5):
            sash(rear,1.83+i*3.6,z,3.04,2.48,5)
    # Private roof terraces and the stepped fifth floor.
    ph = [(-6.65,-5.3),middle[0],middle[-1],(7.05,6.07),
          (7.05,7.28),(.92,7.28),(.92,3.8),(-.8,3.8),(-.8,6.9),
          (-6.27,6.9),(-6.27,13.701),(-10.273,13.701),(-10.273,4.18),(-6.65,4.18)]
    m.prism([ph[0],*middle,*ph[3:]],18.1,21.8,stone,cap="beb8ab")
    for i,n in [(0,4),(4,2),(8,2),(12,1),(13,2)]:
        # Retain the surveyed-layout glazing centres and their room seeds.
        w=m.wall(ph[0],(9.357,-5.62)) if i==0 else m.wall(ph[i],ph[(i+1)%len(ph)])
        step=w.length/n
        for j in range(n):
            sash(w,(j+.5)*step,18.42,step-.36,2.91,5)
    sash(m.wall(ph[11],ph[12]),2.86,18.93,1.48,2.27,2)
    def coping(edge,width,z,h,color):
        inside = [(x-width,y) for x,y in reversed(edge)]
        m.prism(edge+inside,z,z+h,color)

    coping(south,.24,18.1,.76,light)
    coping(north,.24,18.1,.76,light)
    coping(middle,.18,21.8,.21,rim)
    for p,q in [(a,b),(f,a)]:
        w=m.wall(p,q)
        w.box(w.length/2,18.1,w.length,.24,.76,light,-.12)
    for i in range(len(ph)):
        if i==1:
            continue  # east coping follows the tier boundaries above
        w=m.wall(ph[i],ph[(i+1)%len(ph)])
        # Stop the angled rear rim one mesh increment inside the east coping.
        length = w.length - (.005 if i==0 else 0)
        w.box(length/2,21.8,length,.18,.21,rim,-.09)
    # Roof monitors over the loft and a long bank of east-side services.
    for x,y,width,length in [(4.52,.21,2.28,8.35),(-2.15,-2,2.02,1.78)]:
        m.box(x,y,21.8,width,length,.37,rim)
        m.box(x,y,22.17,width-.19,length-.19,.25,glass("889da1"))
        if m.detail:
            for j in range(int(length)):
                m.box(x,y-length/2+.5+j,22.42,width,.08,.06,steel)
    for x,y,z in [(7.55,k,21.8) for k in (-4,-2,0,2,4)]+[(k,-12.7,18.1) for k in (-7,-5,-3,4,6,8)]:
        m.box(x,y,z,1.26,1.4,.68,"dad6c9")
        if m.detail:
            m.column(x,y,z+.68,.43,.06,rim,10)
    for x in [-8.25,7.1]:
        base=21.8 if x<0 else 18.1
        m.box(x,10.95,base,3,3,.2,rim)
        m.column(x,10.95,base+.2,1.93,.56,glass("91a1a1"),4,upper=.1,phase=.7854)
    for x in [-7.59,8.22]:
        m.box(x,-8.63,18.1,1.04,5.05,.52,"847767")
        m.box(x,-8.63,18.62,.89,4.92,.62,"65734c")
