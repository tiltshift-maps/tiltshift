"""Livingston Street shop, office and two lofts. Local +Y faces Livingston."""
from art import brick, glass, metal, window

PLACE = dict(name="222 Livingston Street", at=[-73.98529138, 40.68924127],
             angle=-26.76, group="building", replace=[[0, 0, 2, 3]],
             view=[0, 8.5, 9.3, 20.97, 50, -177], frame=320, detail=65)

ink = metal("28282e")
zinc = metal("55535a")
slate = brick("48464c")
edge = metal("77767b")


def build(m):
    # Follow Hoyt & Horn to its return. Keep the common line with 224.
    ring = [(-3.56, -9.22), (-.54, -9.39), (3.294, -9.392),
            (3.279, 9.393), (-3.31, 9.39)]
    m.prism(ring, 0, 15.46, slate, cap="bcb6aa")
    front = m.wall(ring[3], ring[4])
    rear = m.wall(ring[1], ring[2])
    w = front.length

    def trim(left, right, bottom, top, paint, depth=.13):
        front.box((left+right)/2, bottom, right-left, depth, top-bottom, paint, depth/2-.01)

    def glazing(wall, start, widths, z, h, bars, occupied=(), out=.045):
        # One occupancy decision per vertical bay across all transom lights.
        span = sum(widths)
        wall.panel(start+span/2, z, span, h, ink, out)
        x = start
        for i, width in enumerate(widths):
            blue = ("617986", "79909a", "526c7a", "708892")[i % 4]
            pane = window(blue) if i in occupied else glass(blue)
            wall.panel(x+width/2, z+.08, width-.074, h-.16, pane, out+.033)
            if m.detail and i:
                wall.box(x, z, .063, .08, h, ink, out+.07)
            x += width
        for level in bars:
            wall.box(start+span/2, z+level, span, .09, .065, ink, out+.073)
        if m.detail:
            wall.box(start+span/2, z, span+.045, .18, .065, edge, out+.08)

    # Cast storefront posts and overhead girder, transomed shop and oak entry.
    trim(0, w, 3.53, 3.82, ink, .2)
    for x in (.22, w-.23):
        trim(x-.21, x+.21, 0, 3.53, ink, .21)
        for z, height in ((.06,.17), (.24,.06), (3.32,.08), (3.42,.11)):
            trim(x-.22, x+.22, z, z+height, zinc, .27)
    glazing(front, .47, [1.02, .42, 1.55, 1.13], .09, 3.42, [2.56], (2,))
    trim(4.63, 6.12, .06, 3.52, "8b5838", .09)
    trim(4.71, 6.01, .11, 3.4, "d49552", .125)
    front.panel(5.31, .43, .38, 2.62, ink, .15)
    front.panel(5.31, .49, .29, 2.49, glass("625953"), .18)
    if m.detail:
        for x in (1.34, 5.02):
            trim(x-.027, x+.027, .73, 2.13, ink, .235)
        trim(.47, 1.49, .05, .31, zinc)
        trim(4.63, 4.78, 1.07, 1.54, edge, .19)
        for x in (.16,.34,6.25,6.43):
            front.box(x, 3.64, .06, .05, .06, edge, .21)
        for j in range(4):
            front.panel(.23, .84+j*.09, .26, .045, edge, .235)

    glazing(front, .55, [1.06,1.34,1.32,1.23], 4.21, 2.99, [1.19])
    # Projecting folded-metal surround, interrupted at left by the stair ribbon.
    for x1, x2 in ((1.61,2.30),(5.29,w-.02)):
        trim(x1, x2, 7.23, 16.19, zinc, .285)
    for a,b in ((7.23,8.07),(14.74,16.19)):
        trim(2.30,5.29,a,b,zinc,.285)
    trim(2.3,5.29,10.82,11.49,ink,.20)
    trim(.51,1.61,7.23,8.07,edge,.11)
    trim(.51,1.61,10.82,11.49,edge,.11)
    trim(.51,1.61,14.74,15.46,edge,.11)
    for z,h,bars,lit in [(8.07,2.75,[1.0],(0,)), (11.49,3.25,[.91,2.15],())]:
        glazing(front,.51,[1.1],z,h,bars)
        glazing(front,2.30,[.99,1.01,.99],z,h,bars,lit)
        for x in (2.36,3.29,4.30,5.23):
            front.box(x,z,.04,.045,.92,ink,.264)
        for i in range(1, 8):
            if m.detail or i==7:
                front.box(3.795,z+.129*i,2.91,.044,.035 if i==7 else .019,ink,.29)
    if m.detail:
        for j in range(1,24):
            z = 7.23+j*.374
            for l,r in ([(1.61,w-.025)] if z<8.07 or z>14.74 else [(1.61,2.30),(5.29,w-.025)]):
                front.panel((l+r)/2,z,r-l,.022,ink,.30)
        trim(1.61,w-.02,7.19,7.25,ink,.32)

    # Rear lights restricted to the straight part clear of the podium return.
    for j,z in enumerate((4.38,8.24,11.81)):
        glazing(rear,.25,[1.1,1.13,1.09],z,2.38,[1.49],(1,) if j==2 else ())
    for a,b in zip(ring,ring[1:]+ring[:1]):
        wall = m.wall(a,b)
        if a==ring[3]:
            wall.box(.255,15.46,.51,.2,.73,slate,-.10)
            wall.box(1.06,15.46,1.1,.07,.72,glass("97b0b3"),-.07)
            wall.box(w/2,16.19,w,.32,.055,edge,-.01)
        else:
            wall.box(wall.length/2,15.46,wall.length-.04,.16,.73,"bbb8b2",-.09)
            wall.box(wall.length/2,16.19,wall.length-.04,.19,.055,edge,-.10)

    # Pale terrace with planter beds, access housing and rear service zone.
    m.box(0,3.65,15.46,5.95,10.8,.09,"d2c3ae")
    if m.detail:
        for i in range(1,12):
            m.box(0,-1.75+i*.9,15.55,5.94,.021,.013,"978c81")
    m.box(1.93,.08,15.55,1.87,3.55,2.23,zinc)
    m.box(1.93,.08,17.78,2,3.68,.12,edge)
    m.box(1.88,1.89,15.56,1.04,.08,2.01,ink)
    m.box(1.88,1.95,15.85,.87,.06,1.57,glass("698088"))
    for x,y,length in [(-2.47,6.91,3.25),(2.49,6.33,2.6),(-2.5,1.05,2.5)]:
        m.box(x,y,15.55,.78,length,.44,"877360")
        for j in range(5):
            m.column(x,y+length*(j-2)/5,15.99,.46,.34+.16*((j+int(y))%3),
                     ("69824c","526d41","859553")[j%3],7,.31)
    for x,y in [(-1.96,-3.58),(-1.96,-5.2),(1.48,-7.41)]:
        m.box(x,y,15.46,1.3,1.31,.78,"95999a")
        m.box(x,y,16.24,1.34,1.35,.085,"d3d3ca")
        m.column(x,y,16.325,.47,.05,ink,10)
        if m.detail:
            m.column(x,y,16.375,.14,.04,edge,8)
            for j in range(5):
                m.box(x,y-.66,15.58+.12*j,1.08,.04,.044,ink)
