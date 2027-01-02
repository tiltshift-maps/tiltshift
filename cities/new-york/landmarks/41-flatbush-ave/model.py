"""Pioneer Building. Walk from the northwest corner down Flatbush."""
from math import cos, sin
from art import ashlar, brick, glass, metal, room_window, turf

PLAN = [(-29.67,12.11), (-7.20,-28.71), (21.12,-21.31), (16.21,24.10),
        (14.08,23.55), (13.18,31.34), (-2.13,27.34), (-.17,19.82)]
PLACE = dict(name="Pioneer Building", at=[-73.97949513,40.68754129], angle=0,
             group="building", view=[-5,-2,21,18.95,57,46], frame=320,
             replace=[[0,0,5,5]])

STONE = ashlar("e5d4b7")
EDGE = "f5e7cf"
SHADE = "aa9078"
IRON = metal("343539")
BUFF = brick("d8ad83")
RED = brick("97594b")


def opening(w, s, z, width, height, offset=0, blind=False):
    paint = brick("bf946c") if blind else room_window("395366", *w.pt(s,z))
    if w.model.detail:
        w.panel(s,z-.06,width+.15,height+.17,"513e34",offset+.05)
        w.box(s,z-.10,width+.23,.26,.105,STONE,offset+.055)
    w.panel(s,z,width,height,paint,offset+.11)


def avenue(m, w):
    L = w.length
    mid = L/2
    w.panel(mid,0,L,8.65,STONE,.04)
    # Four channelled piers continue into paired cornice consoles.
    pitch = (L-3.8)/18
    for i in range(19):
        s = 1.9+i*pitch
        pier = i in (0,5,9,15)
        if pier:
            w.box(s,8.65,2.5,.38,27.2,ashlar("d1a681"))
            if m.detail:
                for j in range(53):
                    w.panel(s,8.95+j*.5,2.49,.041,SHADE,.22)
            w.box(s,35.85,2.9,.8,.33,EDGE,.11)
            for side in (-.94,.94):
                w.box(s+side,37.45,.38,1,2.85,STONE,.27)
                if m.detail:
                    w.box(s+side,39.75,.52,1.33,.55,EDGE,.33)
                    w.box(s+side,38.10,.46,1.06,.23,SHADE,.33)
            # Simple tapered stone projection below the paired brackets.
            m.sides([w.xy(s-.14,.48),w.xy(s,.95),w.xy(s+.14,.48)],36.23,
                    [w.xy(s-.57,.4),w.xy(s,1.56),w.xy(s+.57,.4)],37.49,STONE)
            m.cap([w.xy(s-.57,.4),w.xy(s,1.56),w.xy(s+.57,.4)],37.49,EDGE)
        for j in range(7):
            opening(w,s,9.25+3.87*j, .89 if i<6 else 1.08,
                    2.22 if j==0 else 1.99, .20 if pier else 0,i==2)
        opening(w,s,38.03,1.04,1.75,.12)
    w.box(mid,37.5,L,.22,2.8,STONE)
    for z,h,depth,tint in [(8.32,.35,.8,EDGE),(35.85,.26,.73,STONE),
                           (36.11,1.39,.53,STONE),(37.5,.19,.81,EDGE),
                           (40.3,.29,1.06,SHADE),(40.59,.65,1.74,STONE),
                           (41.24,.29,2.12,EDGE),(41.53,1.27,.52,STONE)]:
        w.box(mid,z,L,depth,h,tint)
    if m.detail:
        for j in range(64):
            w.box((j+.5)*L/64,40.06,.27,1.55,.52,STONE)
        for z in (36.39,37.16,41.04,42.64):
            w.box(mid,z,L,1.87 if z==41.04 else .68,.10,EDGE)
    entrance(m,w)


def entrance(m,w):
    L = w.length
    c = .398*L
    for a,b in [(0,c-1.62),(c+1.62,L)]:
        w.box((a+b)/2,4.07,b-a,.96,.73,STONE)
        w.box((a+b)/2,4.8,b-a,1.28,.17,EDGE)
    # Storefront widths follow the irregular retail subdivisions.
    edges = [0,.14,.27,.358,.438,.518,.636,.744,.849,1]
    for a,b in zip(edges,edges[1:]):
        if a == .358:
            continue
        s = L*(a+b)/2
        width = L*(b-a)-.98
        w.panel(s,.10,width,3.94,IRON,.105)
        w.panel(s,.22,width-.24,3.02,room_window("304654",*w.pt(s,.22)),.17)
        w.box(a*L+.21,.01,.56,.62,4.06,STONE)
        if m.detail:
            for t in (-.28,0,.28):
                w.panel(s+t*width,.22,.09,3.02,IRON,.23)
            for j in range(4):
                w.panel(s,3.4+j*.15,width-.16,.046,"707478",.19)
    for f in (.05,.113,.177,.241,.322,.479,.551,.604,.657,.709,.762,.815,.868,.917,.965):
        s = L*f
        size = 1.58 if f in (.322,.479) else 2.17
        w.panel(s,5.11,1.98,size+.55,EDGE,.10)
        opening(w,s,5.39,1.45,size,.12)
    w.arch(c,.04,4.37,7.68,EDGE,.29,16)
    w.arch(c,.06,3.54,7.23,room_window("283946",*w.pt(c,.06)),.37,16)
    w.box(c,2.6,3.46,.56,.62,IRON,.21)
    for side in (-1,1):
        x,y = w.xy(c+side*1.91,.39)
        m.column(x,y,0,.39,4.06,STONE,12)
        if m.detail:
            for z in (.22,1.24,2.26,3.28,3.86):
                m.column(x,y,z,.444,.18,EDGE,12)
    for j in range(-2,3):
        w.panel(c+j*.62,.08,.084,7.1-.26*j*j,IRON,.46)
    for z in (4.15,5.44):
        w.panel(c,z,3.46,.13,IRON,.46)


def rockwell(m,w):
    L = w.length
    for j in range(9):
        s = (j+.5)*L/9
        width = 3.64
        w.arch(s,.16,width+.54,8.15,brick("b67558"),.07)
        w.arch(s,.25,width,7.83,room_window("374c55",*w.pt(s,.25)),.14)
        w.panel(s,4,width,.38,IRON,.2)
        if m.detail:
            for t in (-.88,0,.88):
                w.panel(s+t,.28,.09,7.35-t*t*.35,IRON,.24)
            w.box(s-2.28,.03,.42,.51,8.29,RED)
        for k in range(8):
            for t in (-1,1):
                opening(w,s+t*1.02,9.24+3.96*k,1.32,2.29)
    for z in (8.32,40.87,42.52):
        w.box(L/2,z,L,.65,.28,STONE)


def roof(m):
    # Register the three CityGML upper tiers to the street footprint.
    tiers = [
        (48.3,[(10.97,10.23),(9.22,16.91),(-.41,14.41),(1.34,7.73)]),
        (46.7,[(16.28,18.54),(15.59,21.16),(11.09,20.04),(11.78,17.35)]),
        (45.9,[(11.59,23.22),(9.72,30.40),(-.72,27.72),(1.16,20.54)])]
    for z,ring in tiers:
        m.prism(ring,41.95,z,metal("929390"),"c6c5bf")
        if m.detail:
            for w in m.walls(ring):
                for j in range(4):
                    w.panel(w.length/2,z-1.68+j*.29,w.length-.72,.17,IRON,.06)
    # Local axes parallel to the cross-lot party walls.
    a = .2555
    def unit(u,v,z,d,e,h,paint):
        m.box(u*cos(a)-v*sin(a),u*sin(a)+v*cos(a),z,d,e,h,paint,a,bottom=False)
    unit(-9,13,41.95,15,10,1.34,"c7c3b7")
    for u,v,z in [(-10,15,43.29),(-10,10,43.29),(-8,2,41.95),(-7,-10,41.95)]:
        unit(u,v,z,6,2.3,.45,"eee9db")
        unit(u,v,z+.45,5.62,1.97,.14,glass("879399"))
        if m.detail:
            for dx in (-2,-1,0,1,2):
                unit(u+dx,v,z+.59,.084,2,.084,EDGE)
    unit(-15,1,41.95,3,13,.14,turf("727e54"))
    unit(-19,13,41.95,3.6,10,.15,"977965")
    for i in range(3):
        unit(9+i*3.4,1.5,41.95,2.87,5,1.9,metal("a6a8a6"))
        if m.detail:
            for v in (.4,2.6):
                m.column((9+i*3.4)*cos(a)-v*sin(a),(9+i*3.4)*sin(a)+v*cos(a),
                         43.85,.93,.18,IRON,12)
    if m.detail:
        for j in range(5):
            unit(-19,9+j*1.8,42.1,2.8,1.25,.45,"c6b7a5")
        unit(14,10,41.95,1.46,10,1.12,metal("c0bfba"))
        unit(10,5.8,41.95,6.54,1.38,1.12,metal("c0bfba"))


def build(m):
    walls = list(m.walls(PLAN))
    for i,w in enumerate(walls):
        w.panel(w.length/2,0,w.length,41.95,BUFF if i==0 else RED,0)
        if i:
            w.box(w.length/2,41.95,w.length,.30,.85,RED,-.15)
    m.cap(PLAN,41.95,"d3d0c6")
    avenue(m,walls[0])
    rockwell(m,walls[2])
    roof(m)
