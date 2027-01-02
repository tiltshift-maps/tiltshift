from art import brick, metal, room_window

PLACE = dict(name="+Art", at=[-74.00385153, 40.75146418], angle=-29.482,
             group="building", replace=[[0, 0, 3, 3]],
             view=[0, 5, 19, 19.28, 31, -145], frame=320)

clay = brick("b96a4d")
rim = "de9165"
iron = metal("39383c")
zinc = metal("505460")
deck = "b6a597"
roof = "868382"


def build(m):
    # Grid coordinates, positive y toward 28th. Keep both rear jogs.
    back = [(-18.82,-9.83), (-10.84,-9.83), (-10.83,-10.24),
            (11.64,-10.23), (11.64,-9.04), (19.05,-9.05)]
    west = [(-11.77,6.04), (-11.77,9.92), (-18.82,9.92)]
    m.prism(back + [(19.05,9.92), (-18.82,9.92)], 0, 28.5, clay, deck)
    m.prism(back + [(19.05,9.92), (11.84,9.92), (11.84,6.04)] + west,
            28.5, 34.2, clay, deck)
    m.prism(back + [(19.05,6.04)] + west, 34.2, 41.1, clay, roof)
    street = m.wall((0,9.92), (-1,9.92))
    loft = m.wall((0,6.04), (-1,6.04))
    loft.panel(-3.64,28.5,30.8,12.6,zinc,.035)

    def opening(w, s, bottom, width, height, style, split):
        inset = .09 if style == 'loft' else .05
        assert width > .65 and height > .8
        pane = room_window("466474", *w.pt(s,bottom))
        w.panel(s,bottom,width,height,iron,inset)
        w.panel(s,bottom+.095,width-.19,height-.19,pane,inset+.04)
        if not m.detail:
            return
        w.panel(s+split*width,bottom+.1,.065,height-.2,iron,inset+.08)
        w.panel(s,bottom+height*.34,width-.18,.075,iron,inset+.11)
        if style == 'clay':
            # Splayed ceramic reveal and lighter bullnose lip.
            def loop(gap, depth):
                a, b = s-width/2-gap, s+width/2+gap
                u, v = bottom-gap, bottom+height+gap
                return [w.pt(x,z,depth) for x,z in ((a,u),(b,u),(b,v),(a,v))]
            inner = loop(0,.042)
            for gap,depth,color in ((.07,.215,"a45a3d"),(.145,.205,rim),(.175,0,"bf724e")):
                outer = loop(gap,depth)
                for i in range(4):
                    m.quad(outer[i-1],outer[i],inner[i],inner[i-1],color)
                inner = outer

    bays = [17.05,14.25,10.45,7.85,5.25,2.65,.05,-2.55,-5.15,-7.75,-10.35,-14,-16.85]
    for floor in range(13):
        z = 0 if not floor else 4.55+(floor-1)*2.97
        for i,x in enumerate(bays):
            upper = floor >= 9 and 2 <= i <= 10 or floor >= 11 and i < 2
            if upper:
                continue
            opening(street,-x,z+.19 if not floor else z+.32,
                    2.02 if 2 <= i <= 10 else 2.18,
                    4.02 if not floor else 2.27,'clay',0 if not floor else (-.16 if i%2 else .16))
            if not floor:
                street.panel(-x,3.47,2,.7,iron,.2)
            if i in (2,5,8) or (not floor and i in (3,4,6,7,9)):
                mid = -(x+bays[i+1])/2
                street.panel(mid,z+.39,.53,2.13 if floor else 3.6,iron,.06)
                if m.detail:
                    street.panel(mid,z+.5,.39,1.91 if floor else 3.38,metal("70635d"),.1)
        if floor >= 9:
            for i,x in enumerate([-9.7,-6.55,-3.6,-.65,2.15,5.9,9.7,14.25,17.05]):
                if i>=7 and floor<11:
                    continue
                opening(loft,-x,z+.23,2.4 if i!=5 else 3.25,2.55,'loft',.14)
            opening(m.wall((-11.77,6.04),(-11.77,9.92)),1.92,z+.32,2.22,2.27,'clay',-.16)
        if floor:
            for left,right,y,count in [(-18.82,-10.84,-9.83,3),(-10.83,11.64,-10.235,8),
                                       (11.64,19.05,-9.045,3)]:
                wall = m.wall((left,y),(right,y))
                for i in range(count):
                    opening(wall,(i+.5)*wall.length/count,z+.35,1.94,2.22,'rear',.14)
    # Canopy, storefront stiles and paired tub planters
    m.box(-7.75,10.64,3.28,3.43,1.58,.55,iron)
    street.panel(7.75,2.55,2,.69,iron,.205)
    for x in (-9.12,-6.38):
        m.box(x,10.43,0,.67,.69,.68,"514543")
        m.column(x,10.43,.68,.39,1.03,"627049",7,upper=.18)
    if m.detail:
        for x in (-7.85,-7.65):
            m.box(x,10.14,.78,.045,.12,1.34,"c7ac88")
        for x in (-12.35,12.02):
            for j in range(9):
                street.panel(-x,2.4+j*2.97,.26,.07,iron,.08)
                street.panel(-x,2.3+j*2.97,.07,.26,iron,.12)
    # Copings, planted terrace edges and mechanical roof.
    for x,y,z,length in [(0,9.88,28.5,23.54),(15.45,9.88,34.2,7.2),
                         (-15.29,9.88,41.1,7.05),(3.64,6,41.1,30.8)]:
        m.box(x,y,z,length,.23,.2,iron)
        if z<40:
            m.box(x,y-.21,z,length-.15,.25,.85,clay)
            m.box(x,y-.21,z+.85,length-.15,.29,.09,iron)
    for x in (-8,0,8):
        m.box(x,8.91,28.5,4.2,.81,.75,"796659")
        m.box(x,8.91,29.25,4,.74,.59,"6b794c")
    for x,y,d in [(-18.66,0,19.5),(18.89,-1.53,15)]:
        m.box(x,y,41.1,.21,d,.47,clay)
    for x,y,length in [(-14.85,-9.7,7.86),(.4,-10.1,22.4),(15.35,-8.92,7.3)]:
        m.box(x,y,41.1,length,.19,.45,clay)
    m.box(-8.46,-.78,41.1,5.74,5.36,4.7,zinc,top="aea79d")
    for x in (6.41,13.49):
        m.box(x,-1.32,41.1,.34,5.46,3.5,zinc)
    for y in (-3.88,1.24):
        m.box(9.95,y,41.1,6.74,.34,3.5,zinc)
    for x,y,r,h in [(9.95,-1.32,1.73,3.1),(-14.7,-4,.85,1.37),(16.2,-4,.78,1.16)]:
        m.column(x,y,41.1,r,h,"a9acaa",12)
        m.column(x,y,41.1+h,r*.79,.12,iron,12)
        if m.detail:
            m.column(x,y,41.22+h,r*.24,.08,"ada79c",8)
            for a in range(4):
                m.box(x,y,41.22+h,r*1.54,.09,.045,"c3bfad",a*.7854)
    for x in (-3.7,-1.7,.3,2.3,4.3):
        m.box(x,-2,41.1,1.68,2.95,1.52,metal("bab9b3"))
        if m.detail:
            for y in (-2.65,-1.35):
                m.column(x,y,42.62,.51,.11,iron,10)
    m.box(-1,3.86,41.1,12,3.77,.14,deck)
    for x in (-5.6,3.6):
        for y in (2.4,5.24):
            m.box(x,y,41.24,.16,.16,2.3,"916c50")
        m.box(x,3.82,43.54,.19,3.22,.18,"ae805e")
    for i in range(10 if m.detail else 5):
        m.box(-1,2.45+i*(.31 if m.detail else .7),43.72,9.64,.16,.14,"ce9865")
