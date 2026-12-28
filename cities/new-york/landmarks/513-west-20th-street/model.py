"""Former Baker and Williams warehouse, east building."""
from art import brick, glass, metal, room_window

F = -14.078
W = 15.114
PLACE = dict(name="513–519 West 20th Street", at=[-74.00626485, 40.74637381],
             group="building", angle=-28.89, view=[0, -7, 14, 19.66, 50, -5],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-15.11,-14.07),(-14.52,-14.07),(-14.52,13.33),(-15.11,13.33)]])

clay = brick("965f49")
iron = metal("38373a")
ledge = "ae9984"
zinc = metal("a7b6b8")


def build(m):
    ring = [(-W,F),(W,F),(W,13.334),(-W,13.354)]
    m.cap(ring, 24.8, "56545a")
    for i in (0,2,3):
        a,b = ring[i],ring[(i+1)%4]
        m.quad((*a,0),(*b,0),(*b,24.8),(*a,24.8),clay)
    wall = m.wall((0,F),(1,F))
    east = m.wall((W,F),(W,13.334))
    # Keep the pale east finish inside the shared footprint.
    east.panel(east.length/2, 0, east.length, 24.8, "b6b3a6", 0)
    # The decoder clips triangles without capping them. Close only the
    # exposed cut plane above our roof, preserving the three survey steps.
    for start,end,top in [(-14.07,-9.77,37.8),(-9.77,.78,40.6),(.78,13.33,35.2)]:
        m.quad((-15.11,start,24.8),(-15.11,end,24.8),
               (-15.11,end,top),(-15.11,start,top),"aea99f")
    wall.panel(0, 0, 6.8, 5.1, brick("a36d56"))
    for side in (-1,1):
        for floor in range(6):
            sill = 5.34 + 3.18*floor
            for bay in range(5):
                x = side*(4.47+bay*2.29)
                width = 1.10 if bay == 0 else 1.27
                height = 1.94
                pane = room_window(("485863","647580","576269")[(floor+bay*side)%3],x,F,sill)
                wall.panel(x,sill,width+.20,height+.18,"412f2a",.04)
                wall.panel(x,sill+.08,width,height,pane,.082)
                if not m.detail:
                    continue
                wall.box(x,sill-.08,width+.25,.27,.13,ledge,.09)
                wall.panel(x,sill+1,width,.075,"bcb8a8",.122)
                for s in (-1,1):
                    wall.panel(x+s*width/2,sill+.06,.06,height+.02,"988e82",.121)
                # Shallow segmental brick heads alternate with square lintels.
                z = sill+height+.18
                if bay in (0,2):
                    def span(i, rise):
                        t = i/2-1
                        return (x+t*(width/2+.1), F-.058, z+rise+.15*(1-t*t))
                    for i in range(4):
                        m.quad(span(i,0),span(i+1,0),span(i+1,.26),span(i,.26),brick("aa7556"))
                        if i < 3:
                            m.tri(span(0,0),span(i+2,0),span(i+1,0),"392c28")
                else:
                    wall.panel(x,z,width+.35,.16,brick("964f39"),.065)
    storefront(m,wall)
    roof(m)


def storefront(m,w):
    for x in (-8.45,8.45):
        w.box(x,4.12,10.45,.33,.84,zinc,.08)
        for z in (4.11,4.91):
            w.box(x,z,10.6,.48,.09,"d6d1c5",.13)
        if m.detail:
            for k in range(-4,5):
                w.box(x+k*1.12,4.2,.095,.16,.71,zinc,.29)
    # Roll-up freight door, deep jamb and glass block screen.
    w.panel(-10.73,.12,5.76,3.98,iron)
    w.panel(-10.73,.72,5.44,3.15,metal("777674"),.09)
    w.panel(-5.39,.68,3.38,3.43,glass("91a49d"))
    w.box(-7.41,.52,.54,.51,3.6,zinc,.18)
    if m.detail:
        for j in range(16):
            w.panel(-10.73,.8+j*.19,5.39,.032,"48494a",.13)
        for j in range(12):
            w.panel(-5.39,.75+j*.28,3.38,.03,"ccccba",.08)
            w.panel(-6.96+j*.28,.69,.03,3.4,"ccccba",.08)
    # Lobby, then the gallery with timber door leaves.
    for x,width,color,frame in [(5.41,4.03,"37424a",iron),(10.76,5.44,"786652","d59a5b")]:
        w.panel(x,.84,width,3.27,glass(color),.065)
        for s in (-.5,-.16,.16,.5):
            w.box(x+s*width,.84,.105,.16,3.27,frame,.13)
        for z in (.84,4.0):
            w.box(x,z,width,.14,.11,frame,.14)
        if x<6:
            w.panel(x,3.49,width,.07,"999d99",.24)
    # Narrow pull bars on the paired gallery doors and lobby transom.
    if m.detail:
        for x in (11.46,11.76):
            w.box(x,1.69,.044,.11,.65,"efd29d",.27)
        for x in (-11.4,-5.4,4.56,9.75):
            w.box(x,4.24,.21,.64,.51,zinc,.36)
            for z in (4.23,4.69):
                w.box(x,z,.47,.66,.075,zinc,.36)
    w.box(7.74,.76,.43,.46,3.36,zinc,.18)
    w.box(5.42,4.09,4.23,1.35,.11,zinc,.61)
    w.box(0,.02,27.4,1.48,.74,brick("86533e"),.74)
    w.box(0,.76,27.52,1.55,.09,"c1ad99",.77)
    if m.detail:
        for j in range(4):
            w.box(13.88+j*.33,0,.33,1.49,.68-.17*j,clay,.75,top=ledge)
            w.box(5.3,0,1.6,.30,.68-.17*j,ledge,1.69+j*.30)
        for a,b,n in [(-3.5,4.5,6),(6.1,13.7,6)]:
            for i in range(n+1):
                w.box(a+(b-a)*i/n,.84,.05,.05,1.04,iron,1.47)
            for z in (1.32,1.87):
                w.box((a+b)/2,z,b-a,.06,.055,iron,1.47)
        for x in (4.5,6.1,13.7):
            p=w.pt(x,1.89,1.47)
            q=w.pt(x+1.35,1.08,1.47) if x>7 else w.pt(x,1.08,2.85)
            m.beam(p,q,.04,iron)
        w.box(14.55,1.4,.14,.17,22.5,iron,.12)


def roof(m):
    # Stepped fire wall, with a short crenellated return.
    for s in (-1,1):
        for j in range(5):
            h = .54+.27*j
            m.box(s*(5.20+j*2.2),F+.18,24.8,2.2,.36,h,clay,top=ledge)
        for j in range(6):
            m.box(s*14.94,F+1.14+j*1.56,24.8,.34,1.56,1.84-.26*j,
                  "aba597",top=ledge)
    m.box(0,13.09,24.8,30.22,.43,.36,"938477")
    m.box(-13.48,-.38,24.8,2.72,26.51,.07,"bab6a9")
    m.box(13.34,-7.59,24.8,2.54,11.95,.09,"bdb9aa")
    if m.detail:
        for k in range(-10,11):
            m.box(1.12*k,1.99,24.8,.045,21.89,.026,"777479")
    hood=[(-4.71,F),(4.17,F),(4.17,-10.16),(2.72,-10.16),(2.72,-8.10),(-4.71,-8.10)]
    m.prism(hood,24.8,28.4,clay,cap="484548")
    m.box(-.63,-10.95,28.4,.21,5.66,.32,ledge)
    for x in (-3.4,-2.04,1.58):
        m.column(x,-11.48,28.4,.36,.41,metal("8e958b"),10)
    for x,y,w,d in [(-4.85,-.25,3.9,2.6),(-3.18,-4.85,1.64,2.6),(-2.1,7.7,.93,9.6)]:
        m.box(x,y,24.81,w,d,.86,"929598",top="c3c3b9")
    m.column(-5.35,-.25,25.67,1,.09,iron,12)
    # Steel water tank grillage and conical cover.
    for y in (-1.61,1.61):
        m.box(1.51,y,27.56,6.81,.18,.27,iron)
        for x in (-1.46,4.48):
            m.box(x,y,24.8,.2,.2,2.76,iron)
            if m.detail:
                m.beam((x,y,24.91),(x,-y,27.56),.065,iron)
                m.beam((x,y,24.91),(3.02-x,y,27.56),.064,iron)
    for x in (.31,1.51,2.71):
        m.box(x,0,27.82,.22,3.45,.18,iron)
    m.column(1.51,0,28.0,1.73,3.60,"986d4b",16)
    m.column(1.51,0,31.60,1.88,.95,"c5a380",16,upper=.09)
    for i in range(6 if m.detail else 2):
        m.column(1.51,0,28.05+i*(.66 if m.detail else 3.3),1.76,.065,iron,16,cap=False)
