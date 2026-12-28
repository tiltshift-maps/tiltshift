"""St. Ann & the Holy Trinity, looking across Montague toward Clinton."""
from art import ashlar, metal, room_window, shingle
from math import pi

PLACE = dict(name="St. Ann & the Holy Trinity Church",
             at=[-73.99271354, 40.69457569], angle=-19.64, group="building",
             view=[3, -2, 15, 19.49, 49, -47], frame=410, detail=52,
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-19.226,-10.977), (-18.76,-10.973),
                           (-18.76,10.855), (-19.238,10.855)]])

stone = ashlar("956853")
pier = ashlar("a67860")
edge = "c19678"
shade = "563e39"
slate = shingle("555660")
copper = metal("72958a")
# East projection, including the polygonal corner shafts.
tower = [(15.7,-4.695),(16.312,-4.695),(16.824,-4.092),(22.348,-4.092),
         (22.888,-4.915),(23.538,-4.925),(24.254,-4.295),(24.475,-3.471),
         (23.691,-2.589),(23.689,2.449),(24.378,3.025),(24.378,3.908),
         (23.788,4.666),(22.865,4.666),(22.226,3.932),(17.115,3.932),
         (16.418,4.703),(15.611,4.703),(14.71,4.13),(14.71,3.07),
         (15.57,2.59),(15.57,-2.71),(14.77,-3.06),(14.77,-4.13)]


def lancet(m, w, s, z, width, height, belfry=False, door=False):
    # Nested pointed reveals, three lights under a small lozenge.
    r = width/2
    spring = z+height-1.52*r
    pane = ("304543" if belfry else "523429" if door else
            room_window("34495a", *w.pt(s,z)))

    def arch(radius, base, rise, paint, out):
        w.panel(s,base,2*radius,spring-base,paint,out)
        x, y = radius, spring
        for a,b in ([(.86,.39),(.53,.74),(0,1)] if m.detail else [(.73,.55),(0,1)]):
            u,v = radius*a,spring+rise*b
            pts = [w.pt(s-x,y,out),w.pt(s+x,y,out),w.pt(s+u,v,out)]
            if u:
                m.quad(*pts,w.pt(s-u,v,out),paint)
            else:
                m.tri(*pts,paint)
            x,y = u,v
    if m.detail:
        arch(r+.23,z-.11,1.52*r+.32,shade,.04)
        arch(r+.17,z-.05,1.52*r+.23,edge,.075)
        arch(r+.08,z,1.52*r+.12,"684c40",.11)
    arch(r,z+.08,1.52*r,pane,.15)
    if door:
        w.panel(s,z,.095,spring-z,edge,.2)
        for dx in (-.49,.49):
            w.panel(s+dx*r,z+.25,.78*r,spring-z-.45,"754633",.2)
    else:
        for dx in (-1,1):
            w.panel(s+dx*r/3,z,.085,spring-z+.22*r,"b38b71",.205)
        if belfry or m.detail:
            n = 10 if belfry else 4
            for i in range(1,n):
                w.panel(s,z+(spring-z)*i/n,width,.09 if belfry else .05,
                        "72827a" if belfry else "222e38",.18)
    if m.detail:
        w.box(s,z-.13,width+.46,.32,.15,edge,.11)
        for side in (-1,1):
            w.box(s+side*(r+.12),z,.09,.12,spring-z,pier,.12)
            def line(a,b,c,d):
                def p(x,y):
                    return w.pt(s+side*r*x,spring+r*y,.21)
                m.quad(p(a-.04,b),p(a+.04,b),p(c+.04,d),p(c-.04,d),edge)
            line(0,0,.34,.22)
            line(.34,.22,.68,.57)
            line(.68,.57,.92,.23)
            line(.34,.22,.41,.78)
            line(.41,.78,0,1.23)
            line(0,.64,.41,.78)


def build(m):
    # Side aisles step inward at the broad western choir.
    south = [(-19.226,-10.977),(-9.595,-10.898),(15.703,-10.692),
             (15.7,-5.98),(-14.57,-5.98),(-14.57,-7.38),(-19.228,-7.38)]
    north = [(-19.236,7.69),(-14.34,7.69),(-14.34,6.24),(15.61,6.24),
             (15.608,10.858),(-14.375,10.855),(-19.238,10.855)]
    nave = [south[-1],south[-2],south[-3],south[-4],tower[0],
            tower[17],north[3],north[2],north[1],north[0]]
    m.prism(south,0,11.6,stone,slate)
    m.prism(north,0,12.4,stone,slate)
    m.prism(nave,0,18.7,stone,False)
    # Continuous slate ridge with wider returns over the west end.
    for ring in (nave[:4],list(reversed(nave[6:]))):
        sign = 1 if ring[0][1]<0 else -1
        for a,b in zip(ring,ring[1:]):
            pts = [(*a,18.7),(*b,18.7),(b[0],.1,22.6),(a[0],.1,22.6)]
            if abs(a[0]-b[0])<.01:
                m.tri(*pts[:3],pier)
            else:
                m.quad(*(pts if sign==1 else pts[::-1]),slate)
        for x,y in (ring[0],ring[-1]):
            m.tri((x,y,18.7),(x,.1,18.7),(x,.1,22.6),stone)
    m.box(-1.82,.1,22.54,34.8,.21,.15,copper)
    for i,ring in enumerate((south,north)):
        h = (11.6,12.4)[i]
        a,b = (south[0],south[2]) if not i else (north[4],north[-1])
        outer = m.wall(a,b)
        upper = m.wall(*((south[4],south[3]) if not i else (north[3],north[2])))
        for wall,top,count in ((outer,h,8),(upper,18.7,7)):
            step = (wall.length-.86)/count
            low = wall is outer
            wall.box(wall.length/2,top-.28,wall.length,.42,.29,pier)
            if low:
                wall.box(wall.length/2,0,wall.length,.42,1.36,ashlar("795445"))
                wall.box(wall.length/2,1.33,wall.length,.55,.2,edge)
            for j in range(count):
                s = .43+(j+.5)*step
                lancet(m,wall,s,2.08 if low else 13.33,2.56 if low else 2.33,
                       top-(2.96 if low else 14.13))
                if m.detail:
                    for k in range(5):
                        t = s+(k-2)*step/5
                        wall.box(t,top,.43,.34,.47,pier)
                        wall.box(t,top+.47,.49,.39,.09,edge)
            for j in range(count+1):
                s = .43+j*step
                end = j in (0,count)
                z = 0 if low else h
                wall.box(s,z,.72 if low else .51,.93,top-z+.5,pier,.21)
                if m.detail:
                    for level in ([5.24,9.25,top] if low else [15.1,top]):
                        wall.box(s,level,.86,.98,.2,edge,.23)
                        wall.box(s,level-.13,.81,.98,.12,shade,.21)
                if not low or end or j in (1,6):
                    x,y = wall.xy(s,.23)
                    r = .56 if end else .36
                    n = 8 if m.detail else 4
                    m.column(x,y,top,r,1.53,pier,n,phase=pi/8)
                    m.column(x,y,top+1.53,r+.05,2.16 if end else 1.38,
                             pier,n,upper=.045,phase=pi/8)
                    if m.detail:
                        m.column(x,y,top+1.4,r+.055,.15,edge,8)
                        if not low and not end:
                            m.column(x,y,top+2.88,.085,.35,copper,5)
        # Choir returns above the aisle roofs.
        choir = m.wall(*((south[-1],south[-2]) if not i else (north[1],north[0])))
        lancet(m,choir,choir.length/2,13.32,2.47,4.55)
        t = .52 if not i else choir.length-.52
        choir.box(t,h,.76,.76,7.32,pier)
        x,y = choir.xy(t)
        m.column(x,y,h+7.32,.53,2.39,pier,8,upper=.045)
        choir.box(choir.length/2,18.42,choir.length,.38,.28,pier)
        flank = m.wall(*((south[2],south[3]) if not i else (north[3],north[4])))
        lancet(m,flank,flank.length/2,2.1,2.53,h-3)
    west = m.wall(nave[-1],nave[0])
    lancet(m,west,west.length/2,14.45,4.6,5.7)

    m.prism(tower,0,34.73,stone,metal("465350"))
    for z in (24.05,34.73):
        rim = [(19.65+(x-19.65)*1.045,y*1.045) for x,y in tower]
        m.prism(rim,z,z+(.19 if z>30 else .27),shade,metal("515957") if z>30 else copper)
    # Shallow raised flashing around the belfry roof.
    for x,y,width,depth in [(19.65,-3.91,7.95,.13),(19.65,3.76,7.95,.13),
                            (15.78,-.08,.13,7.55),(23.48,-.08,.13,7.55)]:
        m.box(x,y,34.92,width,depth,.08,copper, bottom=False)
    for x,y in [(15.92,-3.58),(23.31,-3.76),(23.26,3.51),(15.92,3.45)]:
        if m.detail:
            m.column(x,y,0,1.03,24.32,pier,8,phase=pi/8)
            m.column(x,y,24.32,.79,10.55,pier,8,phase=pi/8)
        m.column(x,y,34.87,.91,.11,copper,8,phase=pi/8)
        if m.detail:
            for z in [6,13,20,29.6]:
                m.column(x,y,z,1.1 if z<24 else .86,.25,edge,8,phase=pi/8)
    for j in (2,8,14,20):
        wall = m.wall(tower[j],tower[j+1])
        s = wall.length/2
        lancet(m,wall,s,24.48,3.63,9.1,True)
        if j==20:
            continue
        lancet(m,wall,s,8.45,3.42,9.97)
        lancet(m,wall,s,.38,3.32,6.98,door=True)
        for width,z,height in [(.52,19.47,3.86),(2.78,21.68,.54)]:
            wall.panel(s,z-.1,width+.22,height+.2,edge,.08)
            wall.panel(s,z,width,height,"374948",.13)
        if m.detail:
            wall.box(s,19.21,.87,.59,.3,pier,.22)
            for k in range(3):
                wall.box(s,k*.13,4.32-.17*k,1.28-.32*k,.13,pier,.57-.16*k)
