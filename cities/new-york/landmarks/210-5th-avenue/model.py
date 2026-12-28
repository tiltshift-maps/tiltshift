"""Cross Chambers, looking up the block from Madison Square."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Cross Chambers Building", at=[-73.98873563, 40.74336465],
             angle=-28.25444, group="building", view=[0,-1,25,19.13,41,-74],
             replace=[[0,0,3,3]])

# Tile 3/0_0 #203, rotated to put the through-lot axis along X.
nw, sw = (-20.896,3.691), (-17.695,-5.302)
se, ne = (19.412,-5.298), (19.568,3.655)
# Continue both street planes to the finished 212 Fifth wall. Keep the
# original endpoints above as the datums for the bays and room lights.
north_west, north_east = (-21.15548,4.420), (19.58133,4.420)
pent = [(-7.264,-5.302),(7.835,-5.276),(7.806,-4.298),(9.427,-4.279),
        (9.388,-.113),(7.877,-.074),(7.861,1.408),(-7.238,1.382)]
cream = ashlar("ecdfc5")
buff = brick("cebda2")
trim = "f6e7cc"
sand = "cbb08e"
iron = metal("493b37")
edge = metal("786153")
copper = metal("47776e")
shadow = "302c30"
roof = "938f86"


def front(m, w, fifth):
    c = w.length/2
    def band(z, width, depth, height, color, offset=0):
        w.box(c, z, width, depth, height, color, offset+depth/2-.025)

    def sash(face, x, z, width, h, pane, d=.06):
        face.panel(x,z,width,h,shadow,d)
        face.panel(x,z+.12,width-.2,h-.24,pane,d+.045)
        if m.detail:
            face.panel(x,z+h*.49,width,.105,iron,d+.09)

    # The double-height shop grid sits below a bracketed stone balcony.
    band(0,w.length,.12,10,cream)
    band(.12,7.8,.22,8.95,iron)
    for i in range(3):
        x = c+(i-1)*2.47
        for z,h in [(.22,4.43),(5.09,3.6)]:
            sash(w,x,z,2.34,h,room_window("54717b",*w.pt(x,z)),.27)
            w.panel(x,z, .105,h,iron,.41)
        if m.detail:
            w.box(x,4.64,2.32,.14,.39,edge,.26)
            w.panel(x,3.39,2.34,.15,iron,.42)
    w.box(c-2.47,3.51,2.62,1,.16,copper,.62)
    for sign in [-1,1]:
        x = c+sign*(c-.39)
        w.box(x,0,.72,.47,9.28,cream,.19)
        w.box(x,0,.83,.61,.66,sand,.24)
        w.box(x,8.56,.85,.67,.69,trim,.26)
    for z in (9.25,18.35):
        band(z,w.length,.56,.38,trim)
        band(z+.38,4.96,1.63,.22,sand)
        if m.detail:
            for i in range(-8,9):
                w.box(c+i*.49,z-.31,.235,.48,.31,sand,.28)
    band(9.82,8.2,.09,.11,iron,.44)
    band(10.62,8.2,.09,.12,iron,.44)
    if m.detail:
        for i in range(-15,16):
            w.panel(c+i*.27,9.91,.07,.74,iron,.53)

    # Paired little punched openings beside the rounded lower oriel.
    for s in [-1,1]:
        x = c+s*3.1
        for z in [10.22,14.59]:
            sash(w,x,z,1.19,2.95,room_window("56727f",*w.pt(x,z)))
            w.box(x,z-.18,1.62,.31,.18,sand,.12)
            w.box(x,z+2.95,1.52,.25,.17,trim,.09)
            w.box(x,z+3.07,.34,.34,.34,sand,.15)
        w.box(c+s*3.25,18.97,1.55,.14,19.56,buff,.018)
        for dx in (2.39,c-.24):
            x = c+s*dx
            w.box(x,18.95,.36,.3,19.62,cream,.11)
            if m.detail:
                for j in range(20):
                    w.box(x,19+j*.97,.53,.37,.43,trim,.13)

    # Splayed upper lights and rounded lower returns share a single room seed.
    for lower,z0,step,n in [(True,9.87,4.19,2),(False,18.95,3.92,5)]:
        path = [(-1.65,0),(-1.63,.87),(-1.4,1.26),(-1,1.44),
                (1,1.44),(1.4,1.26),(1.63,.87),(1.65,0)] if lower else [
                (-2.12,0),(-1.01,1.43),(1.01,1.43),(2.12,0)]
        ring = [w.xy(c+x,d) for x,d in path]
        m.prism(ring,z0,z0+n*step,iron)
        for j in range(n):
            z = z0+j*step
            pane = room_window("668494",*w.pt(c,z,.5 if fifth else 1.5))
            for a,b in zip(ring,ring[1:]):
                face = m.wall(a,b)
                length = face.length
                sash(face,length/2,z+.23,length,step-1.28,pane)
                if m.detail:
                    face.box(length/2,z+.06,length+.08,.19,.15,edge,.07)
                    face.box(length/2,z+step-.97,length+.08,.17,.13,shadow,.06)
                    if length>1:
                        face.panel(length/2,z+step-.73,length-.29,.52,edge,.04)
                        face.panel(length/2,z+step-.66,length-.44,.38,iron,.08)

    # Segmental ornamental hood, its keystone and the attic balcony.
    for i in range(13):
        t = (i-6)*.205
        x,z = c+2.18*sin(t),37.2+1.81*cos(t)
        w.box(x,z,.51,.56,.5,trim,1.5-abs(sin(t))*.88)
    band(38.55,1.02,1.94,.76,sand)
    band(38.25,3.36,1.26,1.07,cream)
    band(39.32,w.length,.75,.56,iron)
    band(39.88,4.76,1.67,.23,edge)
    for s in [-1,1]:
        for x in (2.75,3.63):
            w.box(c+s*x,38.56,.49,.73,.85,iron,.35)
        w.box(c+s*2.15,40.11,.48,.64,3.84,copper if fifth else cream,.39)
    for i in [-1,0,1]:
        x = c+i*1.29
        sash(w,x,40.31,1.21 if i else 1.33,3.09,room_window("526c79",*w.pt(x,40.31)),.27)
    band(43.61,w.length,.78,.37,copper)
    if m.detail:
        band(40.78,4.34,.1,.11,iron,1.47)
        for i in range(-9,10):
            w.panel(c+i*.23,40.11,.07,.68,iron,1.55)
            w.box(c+i*.445,43.31,.24,.49,.3,copper,.31)
    if fifth:
        band(44.28,5.45,1.49,.58,copper)
        for i in range(-7,8):
            z = 44.79+1.33*(1-(i/7)**2)
            w.box(c+i*.34,44.79,.342,.56,z-44.78,iron,1.09)
            w.box(c+i*.34,z,.38,.99,.29,copper,1.18)
    else:
        band(44.65,w.length,.67,.44,copper)


def build(m):
    # Two continuous party walls. The east projection is articulated by front().
    base = [north_west,sw,pent[0],pent[1],se,north_east]
    m.prism(base,0,45.1,brick("a45f4e"),cap=roof)
    for a,b in [(se,north_east),(north_west,sw)]:
        w = m.wall(a,b)
        # Square the veneer ends to the party wall even on oblique Broadway.
        facing = [w.xy(x,d) for x,d in [(0,.005),(w.length,.005),
                                         (w.length,-.085),(0,-.085)]]
        m.prism([(x,min(y,4.420)) for x,y in facing],0,45.1,cream)
    front(m,m.wall(se,ne),True)
    front(m,m.wall(nw,sw),False)
    # Exact surveyed step at the head of the Fifth Avenue oriel.
    m.prism([(19.405,-4.096),(20.941,-4.051),(20.891,1.457),
             (19.549,1.445)],44.86,45.1,"b4aba0")
    m.prism(pent,45.1,49.4,brick("997060"),cap="aaa69c")
    for a,b in [(sw,se),(north_east,north_west)]:
        w=m.wall(a,b)
        w.box(w.length/2,45.1,w.length,.19,.46,sand,-.11)
    side=m.wall(sw,se)
    for x in [2.3,8.55,15.35,21.5,27.74,34.8]:
        for z in [31,34.92,38.84,42.18]:
            side.panel(x,z,1.21,2.23,shadow,.06)
            side.panel(x,z+.13,1,1.97,room_window("596c79",*side.pt(x,z)),.11)
            if m.detail:
                side.box(x,z-.11,1.38,.23,.13,sand,.1)
    # Broadway tank, headhouse, condenser bank and Fifth Avenue terrace.
    m.box(-17,-1,45.1,4.6,6.6,2.24,"84776a")
    m.box(-17,-1,47.34,4.71,6.67,.19,"bcb6a7")
    m.column(-13.1,-1.45,45.1,1.54,1.12,iron,12)
    m.column(-13.1,-1.45,46.22,1.92,2.65,"916851",16)
    m.column(-13.1,-1.45,48.87,2.02,.64,"74635b",16,.09)
    if m.detail:
        for z in [46.3,47,47.76,48.65]:
            m.column(-13.1,-1.45,z,1.96,.088,iron,16)
    for x in [-10,-8.4,10.85,12.45]:
        m.box(x,.25,45.1,1.34,2.21,1.12,"c5c5b9")
        for y in [-.28,.76]:
            m.column(x,y,46.22,.44,.09,iron,8)
    for x in [-4.5,.05,4.6]:
        m.box(x,-1.9,49.4,3.83,4.6,.11,"bfbdb2")
    for i in range(5):
        x=-5.67+i*1.53
        m.box(x,2.43,45.1,1.35,1.38,1.4,"c2c4bc")
        m.column(x,2.43,46.5,.53,.12,iron,10)
    m.box(16,-.73,45.1,5.02,6.62,.14,"ac9277")
    for y in [-3.58,1.98]:
        m.box(16,y,45.24,4.71,.72,.5,"6d5b4c")
        m.box(16,y,45.74,4.57,.64,.47,"5c7245")
