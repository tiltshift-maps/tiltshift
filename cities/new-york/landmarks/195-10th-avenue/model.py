"""195 Tenth Avenue. Positive X faces the avenue, Y runs toward West 22nd."""
from art import brick, metal, glass, window, room_window

PLACE = dict(name="195 Tenth Avenue", at=[-74.00511033, 40.74693373],
             angle=-29.12, group="building", view=[10, 0, 9, 20.55, 68, -80],
             detail=52, replace=[[0, 0, 2, 2]])

F = 12.924
iron = metal("343034")
stone = "e6c9ac"
wood = "563a34"


def build(m):
    # Meet the custom school at the footprint, not its shifted CityGML eave.
    ring = [(-F, -3.94), (F, -3.94), (F, 4.04), (-10.77, 3.96), (-F, 3.948)]
    m.prism(ring, 0, 16.73, brick("aa5643"), cap="bcb7b0")
    for side in (-1, 1):
        x = F * side
        for floor in range(4):
            z = 4.55 + 3.06 * floor
            for bay in (-1, 0, 1):
                y = 2.6 * bay + .04
                pane = room_window("648092", x+side*.11, y, z)
                m.box(x+side*.04, y, z, .11, 1.18, 1.94, "644940")
                m.box(x+side*.11, y, z+.09, .055, 1, 1.75, pane)
                m.box(x+side*.09, y, z-.11, .27, 1.42, .13, stone)
                if side == 1:
                    m.box(x+.085, y, z+1.94, .23, 1.39, .2, stone)
                if m.detail:
                    for dy in (-.53, .53):
                        m.box(x+side*.15, y+dy, z+.04, .07, .065, 1.87, "eee2cc")
                    for h in (.08, .94, 1.81):
                        m.box(x+side*.16, y, z+h, .06, 1.04, .07, "ded3be")
                    if side == 1:
                        m.box(x+.13, y, z+2.12, .26, 1.52, .065, "f1d9bc")
                        if (floor,bay) in ((3,-1),(3,1),(1,-1)):
                            m.box(x+.32, y, z+.11, .39, .67, .39, "a19c92")
                            m.box(x+.53, y, z+.17, .04, .57, .26, iron)
    storefront(m)
    escape(m)
    # Shadowed sheet metal cornice with ornament between the main consoles.
    for z,d,h,c in [(15.98,.34,.13,iron),(16.11,.29,.54,"604438"),
                    (16.65,.77,.18,iron),(16.83,.87,.11,"bc926b"),
                    (16.94,.94,.1,iron)]:
        m.box(F+d/2-.06, .04, z, d, 7.94, h, c)
    for i in range(5):
        y = -3.68 + 1.86*i
        m.box(F+.32,y,16.04,.69,.26,.61,iron)
        if m.detail:
            m.box(F+.28,y,15.88,.37,.18,.18,"78543f")
            m.box(F+.66,y,16.38,.1,.32,.2,"a78060")
            if i < 4:
                for j in range(1,6):
                    m.box(F+.37,y+j*.31,16.42,.37,.15,.22,"b28b69")
                m.box(F+.25,y+.93,16.2,.09,1.3,.1,"d0a17a")
    roof(m)


def storefront(m):
    m.box(F+.04,.04,0,.17,7.94,3.85,wood)
    m.box(F+.13,.04,3.77,.35,7.94,.16,"412f2d")
    for y,w in [(-2.68,2.05),(-.77,1.32),(1.14,2.05),(3.16,1.26)]:
        door = w < 2
        z = .18 if door else .74
        m.box(F+.15,y,z,.1,w,3.31-z,
              window("806550") if y == -.77 else glass("40505a"))
        m.box(F+.23,y,2.61,.13,w,.12,wood)
        if door:
            m.box(F+.26,y,0,.52,w,.15,"ada399")
            if m.detail:
                m.box(F+.23,y+.43,1,.09,.06,.58,"cbad75")
            continue
        m.box(F+.35,y,.52,.5,w,.31,"435967")
        m.box(F+.36,y,.83,.43,w,.17,"50704a")
        # Sloping ochre fabric with a short scallop-like striped valance.
        n = 13 if m.detail else 1
        for i in range(n):
            a = y-1.14+i*2.28/n
            b = a+2.28/n
            c = "be9658" if i%3 != 1 else "f6e5c4"
            m.quad((F+.18,a,3.66),(F+1.33,a,3.12),(F+1.33,b,3.12),(F+.18,b,3.66),c)
            m.quad((F+1.33,a,2.89),(F+1.33,b,2.89),(F+1.33,b,3.12),(F+1.33,a,3.12),c)
        if m.detail:
            for s in (-1,1):
                u = y+s*.96
                m.box(F+.24,u,.94,.09,.14,1.65,"d1b78f")
                m.beam((F+.22,u,2.49),(F+1.3,u,3.11),.035,iron)
            u = y+(.89 if y<0 else -.89)
            m.column(F+.8,u,2.13,.17,.24,"a35539",8,.27)
            m.column(F+.8,u,2.37,.35,.27,"527634",8,.16)
            m.column(F+.8,u,2.64,.022,.66,iron,5)


def escape(m):
    for i in range(4):
        z = 4.27+i*3.06
        m.box(F+.71,-.21,z,1.13,5.22,.11,iron)
        m.box(F+1.25,-.21,z+.95,.075,5.22,.07,iron)
        for y in (-2.79,2.37):
            m.box(F+.71,y,z+.95,1.14,.07,.07,iron)
        n = 26 if m.detail else 6
        for j in range(n+1):
            m.box(F+1.25,-2.79+5.16*j/n,z+.11,.045,.045,.84,iron)
        if m.detail:
            m.box(F+1.25,-.21,z+.37,.055,5.22,.055,iron)
            for y in (-2.79,-.21,2.37):
                m.beam((F+.12,y,z-.63),(F+1.17,y,z),.045,iron)
        if i:
            for x in (F+.4,F+1.06):
                m.beam((x,-2.05,z),(x,1.44,z-3.04),.086,iron,4)
            if m.detail:
                for j in range(1,14):
                    m.box(F+.73,-2.05+3.49*j/14,z-3.04*j/14,.71,.24,.052,iron)
    for y in (-.7,-.1):
        m.box(F+1.32,y,2.95,.06,.06,13.6,iron)
    if m.detail:
        for j in range(39):
            m.box(F+1.32,-.4,3+j*.35,.06,.6,.048,iron)


def roof(m):
    for y in (-3.81,3.83):
        m.box(0,y,16.73,25.84,.24,.33,"92847c",top="e1dacf")
    m.box(-12.8,.01,16.73,.24,7.38,.35,"a79585")
    m.box(-1.43,.48,16.73,3.18,2.49,1.49,"958e88")
    m.box(-1.43,.48,18.22,3.42,2.71,.15,"d5d0c8")
    m.box(2.39,-.43,16.73,1.74,1.16,.29,"766f69")
    m.box(2.39,-.43,17.02,1.56,1,.14,glass("839197"))
    for x,y in [(-4.68,2.96),(-3.8,2.96),(1.5,2.96),(4.8,2.96),(9.4,-3.32)]:
        m.column(x,y,16.73,.22,.83,metal("817e75"),8)
        m.column(x,y,17.56,.31,.15,"dbd6c9",8)
    if m.detail:
        for x in (-10,-8,-6,6,8,10):
            m.box(x,.01,16.75,.055,7.38,.034,"a8a39e")
        m.box(-3.71,.5,16.73,1.06,1.14,.74,"777571")
        m.column(-3.71,.5,17.47,.42,.08,iron,10)
        m.box(-1.4,-.81,16.73,.88,.1,1.37,"615954")
