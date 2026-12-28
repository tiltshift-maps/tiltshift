from math import pi, sin, cos
from art import ashlar, brick, circle, glass, metal, room_window

PLACE = dict(name="Sohmer Piano Building", at=[-73.9904822921, 40.74091713],
             angle=-28.84, group="building", replace=[[0, 0, 3, 3]],
             view=[2, 0, 35.5, 19.01, 48, -122])

stone = ashlar("cfbfab")
trim = "efdfc6"
shade = "978573"
frame = "443e3a"
slate = metal("45505b")
cream = "fff1d8"


def build(m):
    # Building axes, with Fifth to the right and 22nd along the upper edge.
    east, west, back = 18.46, -16.02, -18.18
    low, high = -4.98, 3.62
    plan = [(back, low), (east, low), (east, high), (west, high),
            (west, .56), (back, .56)]
    m.prism(plan, 0, 46.6, brick("ab8974"), cap=False)
    south, fifth, street, _, _, rear = m.walls(plan)

    def gable(w, s, z, width, rise, out=.25):
        a, b = s-width/2, s+width/2
        m.tri(w.pt(a,z,out), w.pt(b,z,out), w.pt(s,z+rise,out), trim)
        if m.detail:
            m.tri(w.pt(a+.25,z+.06,out+.04), w.pt(b-.25,z+.06,out+.04),
                  w.pt(s,z+rise-.10,out+.04), shade)
            w.box(s,z-.11,width,.31,.13,trim,out-.10)

    def sash(w, s, z, width, height, arch=False, split=False, out=.12):
        pane = room_window("405366", *w.pt(s,z))
        draw = w.arch if arch else w.panel
        if m.detail:
            draw(s,z-.13,width+.38,height+.29,trim,out-.075)
            draw(s,z-.045,width+.16,height+.11,frame,out-.035)
        if arch and not m.detail:
            w.arch(s,z,width,height,pane,out,n=5)
        else:
            draw(s,z,width,height,pane,out)
        if m.detail:
            w.panel(s,z+height*.49,width,.09,frame,out+.05)
            if split:
                w.panel(s,z,.11,height,trim,out+.06)

    # Two matching pavilion fronts and the ten plainer bays to the west.
    pavilion = 9.46
    for w, start, length, count in [(fifth,0,8.6,3), (street,0,pavilion,3),
                                    (street,pavilion,25.02,10)]:
        formal = count == 3
        mid = start+length/2
        w.panel(mid,0,length,13.68,stone,.017)
        w.panel(mid,13.68,length,28.12,brick("c4ae97"),.017)
        w.panel(mid,41.8,length,4.8,stone,.017)
        for z, h, depth in [(8.98,.54,.42),(13.37,.31,.33),(17.44,.15,.19),
                            (25.52,.15,.19),(33.6,.15,.19),(41.52,.54,.64),
                            (46.08,.52,.52)]:
            w.box(mid,z,length,depth,h,trim,depth*.45)
            if m.detail and h>.25:
                w.box(mid,z-.12,length,depth*.77,.13,shade,depth*.34)
        # Shop and mezzanine share tall piers. Side entry at the transition.
        spans = 1 if formal else 5
        for j in range(spans):
            s = start+(j+.5)*length/spans
            span = length/spans-(2.45 if formal else .84)
            door = formal or j == 0
            w.panel(s,.23,span,4.14,glass("344955") if formal or j<2 else "8a8075",.11)
            w.panel(s,5,span,3.53,glass("819598"),.11)
            w.box(s,4.35,span,.26,.61,shade,.115)
            if door:
                w.panel(s,.05,1.92,3.47,glass("263441"),.19)
                w.box(s,3.56,2.64,1.04,.21,slate,.52)
                w.panel(s,.08,.12,3.4,trim,.26)
            if m.detail:
                for t in (-1,1):
                    w.box(s+t*span/(6 if formal else 2),.1,.18,.27,8.76,trim,.15)
                if not formal:
                    w.box(s+span/2+.42,0,.77,.38,9,stone,.15)
        for side in (-1,1):
            s = mid+side*(length/2-.56)
            w.box(s,0,1.12,.45,9,stone,.17)
            if m.detail:
                for k in range(12):
                    w.panel(s,.48+k*.72,1.1,.055,shade,.43)
                w.box(s,13.66,.68,.21,27.84,stone,.08)
        pitch = (length-1.35)/count
        for i in range(count):
            s = start+.675+(i+.5)*pitch
            for floor in range(3,11):
                z = 10.04+(floor-3)*4.04
                sash(w,s,z,1.28 if formal else 1.17,2.59)
                if floor in (5,7,9):
                    if formal:
                        gable(w,s,z+2.86,2.04,.52)
                    elif m.detail:
                        w.box(s,z+2.69,1.78,.28,.21,trim,.15)
            sash(w,s,42.42,1.61,3.08,True)
            if m.detail:
                w.box(s-pitch/2,42.08,.32,.38,3.88,trim,.19)
                for k in range(3):
                    w.box(s+(k-1)*pitch/3,41.13,.29,.53,.4,trim,.23)
            if formal:
                sash(w,s,47.06,1.39,2.71)
                gable(w,s,50,2.17,.54)
        if formal:
            w.box(mid,50.77,length+.36,.55,.43,trim,.2)

    # High southern party wall, short shuttered return and iron landings.
    south.panel(18.32,46.58,36.64,4.62,brick("ab8974"),.023)
    south.panel(14.68,51.2,25.02,3,brick("ab8974"),.023)
    for k in range(7):
        for s in (2.7,5.1,10,12.4,18.5,20.9,27,29.4,33.6):
            sash(south,s,22.2+k*4.04,1.03,2.15)
    for s in (5.1,10,12.4,18.5,20.9):
        sash(south,s,51.63,1.03,1.78)
    for k in range(10):
        z = 6+k*4.04
        for s in (1.4,4.1):
            rear.panel(s,z,1.2,2.5,slate)
        if m.detail:
            rear.box(2.76,z-.18,3.9,.72,.16,slate,.36)
            rear.panel(2.76,z+.76,3.9,.09,slate,.72)
            for s in (1,2.75,4.5):
                rear.panel(s,z,.08,.8,slate,.72)

    m.box(13.73,-.68,46.6,9.46,8.6,4.6,stone,top="b7ab97",bottom=False)
    m.box(-17.1,-2.21,46.6,2.16,5.54,5.3,brick("ab8974"),bottom=False)
    # Mansard, five paired dormers, inset glass roof and plant strip.
    m.prism([(west,low),(9,low),(9,high),(west,high)],46.6,54.2,slate,
            roof=[(west,low),(9,low),(9,1.52),(west,1.52)],cap="746e67")
    for i in range(5):
        x = 6.5-5*i
        m.box(x,2.49,46.6,3.04,2.24,3.42,stone)
        sash(street,east-x,46.88,2.37,2.76,split=True)
        gable(street,east-x,50.06,3.57,.77)
    m.box(-3.5,.23,54.2,23.96,2.16,.24,glass("567583"))
    if m.detail:
        for i in range(23):
            m.box(-15.3+i*1.07,.23,54.44,.084,2.18,.085,slate)
    m.box(2.12,-3.79,54.2,6.48,2.35,3,metal("918479"))
    for x in (-14,-6,-3,6,7.25,8.5):
        m.box(x,-3.33,54.2,1.02,1.97,1.19,"cdc6b9",top=slate)
    m.column(-9.55,-3,54.2,1.26,1.19,slate)
    m.column(-9.55,-3,55.39,1.39,3.04,"826249")
    m.column(-9.55,-3,58.43,1.49,.83,slate,upper=.09)

    # Two different octagonal drums, projecting capitals and a gilded cap.
    cx, cy = 12.61,-.42
    for r,z,h in [(3.94,51.2,5.6),(2.61,56.8,4.4)]:
        upper = z>56
        ring = circle(cx,cy,r,8,pi/8)
        m.prism(ring,z,z+h-.32,cream,cap=False)
        m.column(cx,cy,z+h-.32,r+.21,.32,trim,8,phase=pi/8)
        for i,w in enumerate(m.walls(ring)):
            sash(w,w.length/2,z+.44,1.25 if upper else 2.13,h-1.13,upper,not upper)
            if upper:
                m.column(*w.a,z,.2,h-.22,cream,6)
                m.box(*w.a,z+h-.57,.57,.57,.62,trim)
            elif i%2:
                gable(w,w.length/2,z+h-.28,3.3,.75)
    gold = metal("e8b54b")
    profile = [(2.58,61.2),(2.51,62.24),(2.15,63.3),(1.52,64.18),(.73,64.77),(.16,65)]
    for (r,z),(rr,zz) in zip(profile,profile[1:]):
        m.column(cx,cy,z,r,zz-z,gold,8,upper=rr,phase=pi/8,cap=False)
        if m.detail:
            for i in range(8):
                a = pi/8+i*pi/4
                m.beam((cx+r*cos(a),cy+r*sin(a),z),
                       (cx+rr*cos(a),cy+rr*sin(a),zz),.058,"ffe39a",4)
    m.column(cx,cy,64.9,.21,.55,gold,8)
    m.column(cx,cy,65.45,.092,5.35,metal("887450"),6,upper=.055)
