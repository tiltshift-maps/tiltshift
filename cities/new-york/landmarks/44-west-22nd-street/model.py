"""44 West 22nd. Local +Y faces the street, east is viewer's left."""
from art import brick, glass, metal, room_window

PLACE = dict(name="44 West 22nd Street", group="building",
             at=[-73.99241821, 40.74163389], angle=-28.853,
             replace=[[0, 0, 2, 2]], view=[0, 13.87, 8.9, 20.82, 25, -152],
             frame=320)

F = 13.85
cream, light, shade = "dfcda6", "f4e3bd", "b19a79"
bronze, oak = metal("544235"), "885232"
slate, coping = "696766", metal("a29f94")
party = brick("997566")


def build(m):
    # Fit the five projecting strips of the custom eastern wall.
    east = [(3.73, -F)]
    for lo, hi in [(-11.2,-9.82), (-8.8,-7.41), (-1.2,.18),
                   (2.50,3.89), (10.70,12.09)]:
        east.extend([(3.73,lo),(3.59,lo),(3.59,hi),(3.73,hi)])
    east.append((3.73,F))
    for a,b,h in [(-F,-6.7,7.5),(-6.7,7.9,21.2),(7.9,F,18.2)]:
        ring = [(-3.766,a),(3.73,a)] + [p for p in east if a<p[1]<b]
        ring.extend([(3.73,b),(-3.766,b)])
        m.prism(ring,0,h,party,cap=slate)

    def front(x,z,w,h,d,c,back=-.025):
        assert min(w,h,d)>0
        m.box(x,F+back+d/2,z,w,d,h,c)

    def opening(x,z,w,h,frame,split=.51):
        assert w>.24 and h>.35
        front(x,z,w,h,.10,frame,0)
        tint = room_window("52616a",x,F+.145,z)
        front(x,z+.085,w-.15,h-.17,.045,tint,.10)
        if m.detail:
            front(x,z+h*split,w-.15,.065,.055,frame,.145)
            for s in [-1,1]:
                front(x+s*(w/2+.05),z-.05,.1,h+.1,.235,light)
            front(x,z-.09,w+.22,.1,.29,light)
            front(x,z+h,w+.22,.12,.25,shade)

    # Pressed metal facing, exposed wood shopfront and glazed lobby pair.
    front(0,0,7.41,18.2,.055,cream)
    for x in [-3.42,1.13,3.42]:
        front(x,0,.31,7.18,.27,light)
        for z in [.05,3.33,6.94]:
            front(x,z,.38,.21,.34,cream)
    for x,w in [(2.27,1.87),(-1.15,4.17)]:
        front(x,0,w,3.24,.135,oak)
    for x,w in [(1.835,.72),(2.705,.72),(-2.39,1.18),(-.32,2.17)]:
        sill = .68 if w>2 else .33
        front(x,sill,w,2.6-sill,.055,glass("435155"),.11)
        front(x,2.73,w,.39,.055,glass("645546"),.11)
        if m.detail:
            front(x,sill-.11,w+.09,.1,.24,oak)
            if w<2:
                front(x+w*.34,.96,.055,.46,.1,metal("d6a75e"),.16)
    front(0,3.22,7.43,.22,.37,light)
    for x,w in [(2.27,1.86),(.30,1.32),(-1.13,1.33),(-2.56,1.33)]:
        opening(x,3.67,w,3.15,cream,.78)

    # Rusticated flanks, central pair and the shallow balustraded balcony.
    for x in [-3.44,3.44]:
        if m.detail:
            for i in range(17):
                front(x,7.73+i*.39,.49,.355,.27,cream)
        else:
            front(x,7.73,.49,6.6,.27,cream)
    for row,z in enumerate([8.02,11.67,15.14]):
        for x in [-2.33,-.69,.69,2.33]:
            mid = abs(x)<1
            drop = .38 if row==1 and mid else 0
            opening(x,z-drop,1.24 if mid else 1.34,
                    [2.66,2.44,2.16][row]+drop,shade,.54)
        for x in [-1.49,1.49]:
            if row<2:
                front(x,z-.14,.19,2.81,.28,light)
                front(x,z+2.42,.32,.23,.36,cream)
    for x in [-1.36,1.36]:
        front(x,10.38,.26,.52,.45,shade)
        front(x,10.75,.31,.31,.68,light)
    front(0,11.02,3.54,.23,.87,light)
    for i in range(11 if m.detail else 6):
        x=-1.55+3.1*i/(10 if m.detail else 5)
        m.column(x,F+.71,11.25,.077,.66,cream,8)
        if m.detail:
            m.column(x,F+.71,11.30,.115,.24,light,8,upper=.07)
    front(0,11.91,3.37,.13,.21,light,.60)
    for x in [-1.55,1.55]:
        front(x,11.91,.16,.13,.64,light,0)

    # Fifth-floor engaged shafts and projecting console cornice.
    for x in [-3.39,-1.49,1.49,3.39]:
        m.column(x,F+.16,14.96,.172,2.32,light,12,upper=.145)
        for z in [14.78,17.24]:
            front(x,z,.42,.23,.45,cream)
        if m.detail:
            for z in [15.03,17.1]:
                m.column(x,F+.16,z,.2,.09,shade,12)
            for s in [-1,1]:
                front(x+s*.16,17.31,.15,.15,.51,light)
    for z,h,d,c in [(7.08,.33,.32,shade),(7.4,.19,.48,cream),
                    (7.59,.13,.58,light),(10.95,.16,.36,cream),
                    (14.35,.32,.3,shade),(14.67,.17,.49,light),
                    (17.47,.59,.35,shade),(18.06,.19,.69,cream),
                    (18.25,.14,.8,light)]:
        front(0,z,7.44,h,d,c)
    for i in range(11):
        x=(i-5)*.68
        front(x,17.51,.18,.55,.57,cream)
        if m.detail:
            front(x,17.88,.24,.16,.65,light)
            if i<10:
                m.ellipsoid(x+.34,F+.33,17.77,.155,.075,.155,light,8,4)
            for dx in [-.12,0,.12]:
                front(x+dx,14.37,.07,.27,.37,light)
    if m.detail:
        for i in range(33):
            for z,d in [(7.26,.41),(18.14,.735)]:
                front((i-16)*.22,z,.113,.11,d,light)

    # Rear extension and recessed sixth floor, dark metal terrace frames.
    for y,sign,levels in [(-F,-1,[.91,4.38]),(-6.7,-1,[8,11.6,15,18.58]),
                          (7.9,1,[18.58])]:
        for z in levels:
            for x in [-2.35,0,2.35]:
                w = 2.08 if z>18 else 1.43
                m.box(x,y+sign*.04,z,w,.12,2.18,bronze)
                m.box(x,y+sign*.12,z+.09,w-.18,.05,1.99,
                      room_window("596873",x,y,z))
                if m.detail:
                    m.box(x,y+sign*.15,z+1.18,w,.07,.075,coping)
                    if w>2:
                        m.box(x,y+sign*.17,z,.07,.09,2.18,bronze)
    for y,z,length in [(10.875,18.2,5.95),(-10.275,7.5,7.15),(0.6,21.2,14.6)]:
        for x in [-3.65,3.47]:
            m.box(x,y,z,.19,length,.31,coping)
    m.box(0,-13.73,7.5,7,.19,.33,coping)
    for i in range(8):
        m.box(i-3.5,13.51,18.2,.055,.055,.97,bronze)
    m.box(0,13.51,19.17,7.06,.065,.07,bronze)
    if m.detail:
        m.box(0,13.51,18.73,7.06,.06,.05,bronze)
        for i in range(9):
            m.box(0,8.37+i*.56,18.2,6.66,.53,.05,"998475")
    # Low roof plant, small vents and rear rooflights.
    for x,y,w,d,h in [(2.27,.36,1.76,4.65,1.02),(-2.34,4,1.41,1.9,.64),
                      (-1.9,-10,1.81,2,.32),(1.48,-10,1.81,2,.32)]:
        z=7.5 if y<-7 else 21.2
        m.box(x,y,z,w,d,h,"898781",top=glass("485559") if z<10 else coping)
        for i in ([-1,0,1] if m.detail else [0]):
            m.box(x,y+i*d*.24,z+h,w,.07,.07,slate)
    for x in [-1.7,-.58,.54]:
        for y in [-1.1,.18]:
            m.column(x,y,21.2,.21,.42,coping,8)
            if m.detail:
                m.column(x,y,21.62,.15,.05,slate,8)
