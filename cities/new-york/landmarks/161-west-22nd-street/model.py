"""Chelsea loft, local x along West 22nd, y into the block."""
from art import brick, glass, metal, room_window

F = -14.6919
PLACE = dict(name="161 West 22nd Street", at=[-73.99541633, 40.7433821],
             angle=-28.98051, group="building", view=[0, -11, 7.6, 20.87, 34, 38],
             frame=320, detail=32, replace=[[0, 0, 3, 4]])


def build(m):
    coal, side = brick("414550"), brick("836556")
    iron, zinc = metal("242c38"), metal("969b9e")
    deck, sill = "d2cebf", "777b80"
    # Split the registered footprint at the two roof drops.
    m.prism([(-3.4055,F),(3.427,F),(3.428,6.96),(-3.4044,6.96)],
            0,13.96,side,cap=deck)
    m.prism([(-3.4044,6.96),(3.428,6.96),(3.4283,11.34),(-3.4042,11.34)],
            0,7.2,side,cap="aaa597")
    m.prism([(-3.4042,11.34),(3.4283,11.34),(3.4285,14.0045),(1.503,14.0046),
             (1.503,14.7186),(.3024,14.7185),(.3024,15.4807),(-2.6974,15.4807),
             (-2.6976,12.9219),(-3.4041,12.9219)],0,4.2,side,cap="989386")

    def front(x,z,w,h,paint,out,depth):
        assert min(w,h,depth) > 0
        m.box(x,F-out+depth/2,z,w,depth,h,paint)

    front(.01,0,6.83,14.51,coal,.045,.28)
    front(.01,14.51,6.83,.09,zinc,.085,.36)
    for y in (F-.05,F+.24):
        a,b,c=(-1.86,y,14.6),(1.86,y,14.6),(0,y,15.08)
        m.tri(a,b,c,coal) if y<F else m.tri(b,a,c,coal)
    for sign in (-1,1):
        a,b=(0,F-.05,15.08),(1.86*sign,F-.05,14.6)
        pts=[a,b,(b[0],F+.24,b[2]),(0,F+.24,15.08)]
        m.quad(*(pts if sign>0 else pts[::-1]),coal)
        m.beam((0,F+.09,15.08),(1.88*sign,F+.09,14.6),.18,zinc,8)

    # Three wide openings. Outer sash units flank the wider picture lights.
    for i,z in enumerate((4.26,7.48,10.70)):
        front(0,z-.1,6.13,.12,sill,.205,.19)
        front(0,z,6.02,2.25,iron,.093,.07)
        for j,x in enumerate((-2.24,-.75,.75,2.24)):
            paint=room_window(("556673","71808b","596977","475b68")[j],x,F,z+1.3)
            front(x,z+.08,1.385,2.08,paint,.119,.05)
            if m.detail:
                front(x,z+1.16,1.42,.062,iron,.167,.06)
                if j in (0,3):
                    front(x,z+.08,.052,2.08,iron,.18,.065)
        if m.detail:
            for x in (-2.99,-1.5,0,1.5,2.99):
                front(x,z,.087,2.26,metal("343a42"),.175,.10)
            for j in range(37):
                front((j-18)*.161,z+2.26,.145,.22,brick("484954"),.068,.05)
        if i:
            front(-2.23,z+.09,.77,.46,"c4c3b9",.51,.42)
            front(-2.23,z+.15,.63,.33,iron,.54,.06)
            if m.detail:
                for k in range(5):
                    front(-2.23,z+.18+k*.061,.62,.024,zinc,.566,.04)

    front(0,.025,6.02,3.64,iron,.102,.08)
    for j,(x,w) in enumerate([(-2.24,1.32),(-.98,.92),(.41,1.66),(2.13,1.59)]):
        front(x,.25,w,2.34,room_window("374957",x,F,.25),.13,.05)
        front(x,2.73,w,.80,glass("64737c"),.13,.05)
        if m.detail:
            if j<2:
                front(x+w*.33,1,.055,.54,zinc,.24,.13)
                front(x,.25,w,.23,metal("505660"),.165,.055)
            else:
                front(x,.25,w,.33,metal("313744"),.17,.06)
                for k in range(1,6):
                    front(x+w*(k/6-.5),2.73,.035,.8,iron,.174,.06)
    front(0,3.65,6.14,.145,metal("252934"),.31,.30)
    if m.detail:
        front(-2.24,2.605,.38,.104,"c5bfad",.17,.09)
        front(-2.83,3.74,.12,.21,zinc,.39,.40)

    for y,levels in [(6.96,[7.92,11.04]),(11.34,[4.89])]:
        for z in levels:
            for x in (-2.23,-.75,.75,2.23):
                m.box(x,y+.025,z,1.13,.10,1.89,iron)
                m.box(x,y+.08,z+.075,.98,.05,1.73,room_window("536775",x,y,z))
                if m.detail:
                    m.box(x,y+.11,z+.9,1,.06,.065,iron)
                    m.box(x,y+.07,z-.07,1.27,.19,.10,sill)

    for x in (-3.30,3.32):
        m.box(x,-3.79,13.94,.17,21.38,.30,side,top=zinc)
        m.box(x,9.15,7.17,.17,4.35,.24,side,top=zinc)
    m.box(0,6.85,13.93,6.4,.17,.26,side,top=zinc)
    # Long glazed curb and western service enclosure.
    m.box(.63,-5.23,13.94,1.57,3.36,.33,zinc)
    m.box(.63,-5.23,14.25,1.31,3.1,.12,glass("53616a"))
    m.box(-2.25,-7.6,13.93,1.73,3.97,1.06,"bfbab0")
    m.box(-2.25,-7.6,14.99,1.85,4.09,.10,deck)
    m.box(-2.25,-7.6,15.09,1.08,1.89,.12,iron)
    if m.detail:
        for k in range(1,6):
            m.box(.63,-6.78+k*.516,14.34,1.35,.06,.08,zinc)
        m.box(-1.36,-7.4,14,.07,1.18,.84,iron)
    for x,y in [(-2.8,-3.9),(-1.67,-3.22),(2.72,-4.1),(-2.85,3.6),
                (1.81,5.86),(-.71,-2.79)]:
        m.column(x,y,13.95,.17,.51,zinc,8)
        m.column(x,y,14.46,.24,.09,iron,8)
    for x,y,z in [(-2.28,-1.55,13.96),(1.93,8.36,7.2),(-1.22,13.4,4.2)]:
        m.box(x,y,z,.99,1.31,.72,"afa99d")
        m.column(x,y,z+.72,.36,.05,iron,10)
        if m.detail:
            for k in range(4):
                m.box(x,y-.67,z+.14+k*.12,.84,.05,.063,zinc)
