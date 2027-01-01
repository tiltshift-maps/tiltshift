"""Washington Street, west face of lot 37. Coordinates in city metres."""
from art import ashlar, brick, glass, metal, window

NW = (-6.8067, 3.85637)
SW = (-7.29753, -3.72930)
SE = (6.89964, -3.79884)
NE = (7.26699, 3.69022)
PLAN = [NW, SW, (6.43713, -3.79658), SE, NE]

PLACE = dict(name="831 Washington Street", at=[-74.00779007, 40.73995505],
             angle=0, group="building", frame=370, view=[-5, 0, 4.3, 21.05, 65, 60],
             replace=[[0, 0, 1.2, 1.2]],
             # South edge of the displaced 833 survey roof, inside our lot.
             buildingCut=[[(-6.76, 2.94), (7.22, 2.77),
                           (7.266, 3.69), (-6.806, 3.856)]])

IRON = metal("33353b")
SASH = metal("26232a")
TRIM = "b97055"


def frontage(m, w):
    mid = w.length / 2
    # Build the west plane in courses around six recessed openings.
    for z, h, width, stride, wall in (
        (.04, 3.05, 1.88, 2.36, "aa5839"),
        (4.86, 1.98, 1.13, 2.52, ashlar("cd805e")),
    ):
        upper = z > 4
        last = 0
        for i in range(3):
            c = mid + (i-1)*stride
            a, b = c-width/2, c+width/2
            w.panel((last+a)/2, z, a-last, h, wall, 0)
            last = b
            for s, t in ((a, b), (b, a)):
                k = z if s == a else z+h
                m.quad(w.pt(s,k), w.pt(t,k), w.pt(t,k,-.17), w.pt(s,k,-.17), TRIM)
                other = z+h if s == a else z
                m.quad(w.pt(s,other), w.pt(s,k), w.pt(s,k,-.17),
                       w.pt(s,other,-.17), "824331")
            w.panel(c,z,width,h,SASH,-.17)
            # One occupied upper room and one independent shop display.
            tint = "78909e" if upper else "455965"
            pane = window(tint) if i == (0 if upper else 1) else glass(tint)
            base = .08 if upper else .21
            w.panel(c,z+base,width-.15,h-base-.08,pane,-.144)
            rail = z + (.97 if upper else 2.32)
            w.box(c,rail,width-.06,.085,.082,IRON,-.095)
            if upper:
                w.box(c,z-.105,width+.18,.29,.105,TRIM,-.034)
                if m.detail:
                    for dz in (.52,1.45):
                        w.panel(c,z+dz,width-.15,.033,IRON,-.115)
            elif i != 1:
                w.box(c,z,.074,.08,2.32,SASH,-.075)
                if m.detail:
                    w.panel(c,1.18,width-.13,.025,"baa99c",-.016)
                    for side in (-1,1):
                        u = c+side*.105
                        w.box(u,.98,.026,.033,.36,metal("d1bc9c"),.014)
                        for v in (.98,1.31):
                            w.box(u,v,.026,.15,.03,IRON,-.05)
        w.panel((last+w.length)/2,z,w.length-last,h,wall,0)
    for z,h,color in ((0,.04,IRON),(3.09,1.23,"aa5839"),
                      (4.32,.54,ashlar("cd805e")),(6.84,1.01,ashlar("cd805e"))):
        w.panel(mid,z,w.length,h,color,0)
    w.box(mid,7.67,w.length,.13,.13,TRIM,.03)


def shed(m,w):
    mid = w.length/2
    reach = 3.08
    joist_base = 3.96
    w.box(mid,4.23,w.length,reach,.085,metal("a0afa9"),reach/2)
    w.box(mid,3.97,w.length,.14,.27,IRON,reach-.065)
    w.box(mid,4.01,w.length,.14,.22,IRON,.08)
    for j in range(5):
        s = .14+j*(w.length-.28)/4
        w.box(s,joist_base,.095,reach-.16,.24,IRON,reach/2)
        if j%2==0:
            m.beam(w.pt(s,7.38,.03),w.pt(s,4.31,reach-.09),.029,IRON,6)
            w.box(s,7.28,.16,.09,.19,IRON,.045)
        if m.detail:
            w.box(s,3.945,.175,reach-.16,.045,IRON,reach/2)
            for d in (-.09,.09):
                m.beam(w.pt(s+d,4.1,reach),w.pt(s+d,4.1,reach+.04),.034,IRON,6)
    blade_top = 3.79
    w.box(mid,3.16,.115,1.48,blade_top-3.16,SASH,1.64)
    for d in (1.09,2.19):
        w.box(mid,blade_top,.04,.04,joist_base-blade_top,IRON,d)
    if m.detail:
        for j in range(1,12):
            w.box(mid,4.315,w.length,.026,.025,metal("879999"),j*.25)
        for j in range(13):
            s = mid+(j-6)*.57
            w.box(s,3.68,.025,.025,4.23-3.68,IRON,2.82)
            m.column(*w.xy(s,2.82),3.60,.046,.08,"ffe3ae",6)


def build(m):
    front = m.wall(NW,SW)
    for a,b in zip(PLAN[1:],PLAN[2:]+[NW]):
        wall = m.wall(a,b)
        wall.panel(wall.length/2,0,wall.length,7.85,brick("a86249"),0)
    frontage(m,front)
    shed(m,front)
    m.cap(PLAN,7.85,"dfdcd0")
    # Low coping and two cross seams on the lighter front section.
    for edge in m.walls(PLAN):
        edge.box(edge.length/2,7.85,edge.length,.14,.19,"c4b8a9",-.07,
                 top=metal("e4ded3"))
    front.box(front.length/2,7.85,front.length-.28,.12,.11,"b0a89a",-3.17)
    for s in (.91,4.25):
        front.box(s,7.85,.092,2.96,.078,"a1988a",-1.65)
    rear = m.wall(SE,NE)
    for s in (1.55,5.74):
        x,y = rear.xy(s,-.83)
        m.box(x,y,7.85,.62,.72,.36,metal("aaa99e"))
        m.column(x,y,8.21,.19,.22,metal("84817b"),8)
        m.column(x,y,8.43,.245,.065,metal("c9c8bd"),8)
    if m.detail:
        for i in range(1,6):
            front.box(i*1.15+.28,7.85,.025,10.66,.015,"cbc8bb",-8.55)
