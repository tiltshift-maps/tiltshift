"""Chelsea 540. The positive Y elevation faces West 26th."""
from art import metal, glass, clear_glass, room_window

PLACE = dict(name="Chelsea 540 — 540 West 26th Street", group="building",
             at=[-74.0049724, 40.7502743], angle=-28.906,
             view=[0, 10, 18, 18.65, 52, -139], frame=390,
             replace=[[0, 0, 3, 3]])

BAY = 60.6 / 14
EDGE = metal("83848a")
DARK = metal("33363e")
SHELL = metal("626369")
DECK = "ccc7ba"


def build(m):
    box = m.box
    # Retain the jog along 518's projected edge, including its front trim.
    back = [(-30.404, -14.745), (30.399, -14.745),
            (30.399, -13.41), (30.338, 4.575), (30.4, 4.575)]

    def tier(front, low, high):
        m.prism(back + [(30.4, front), (-30.4, front)], low, high, SHELL, DECK)

    # Follow command 40 only below its roof. Close the narrow underside
    # where the upper wall returns to the survey line.
    heel = (-30.4, -9.6)
    toe = (-30.3, 14.39)
    m.prism(back + [(30.4, 14.39), toe, heel], 0, 15.2, SHELL, cap=False)
    m.quad((*heel, 15.2), (*back[0], 15.2), (-30.4, 14.39, 15.2),
           (*toe, 15.2), SHELL)
    tier(14.39, 15.2, 27.5)
    tier(9.89, 27.5, 36.3)

    def face(x, y, z, w, h, paint):
        assert min(w, h) > 0
        a, b = x-w/2, x+w/2
        m.quad((b,y,z), (a,y,z), (a,y,z+h), (b,y,z+h), paint)

    def recess(x, y, z, w, h, paint, shop=False):
        assert min(w, h) > .58
        # Four splayed metal sheets converge on the dark inner gasket.
        def corners(inset, depth):
            a, b = x-w/2+inset, x+w/2-inset
            p, q = z+inset, z+h-inset
            return [(b,y+depth,p), (a,y+depth,p), (a,y+depth,q), (b,y+depth,q)]
        outer, inner = corners(0, .355), corners(.29, .04)
        for j in range(4):
            m.quad(outer[j-1], outer[j], inner[j], inner[j-1], EDGE)
        u, v = w-.58, h-.58
        m.quad((x-u/2,y,z+.29),(x+u/2,y,z+.29),
               (x+u/2,y+.04,z+.29),(x-u/2,y+.04,z+.29),DARK)
        face(x, y+.04, z+.29, u, v, paint)
        if m.detail or shop:
            bar = .14 if shop else .085
            for s in (-1, 1):
                box(x+s*u/6,y+.055,z+.28,bar,.095,v+.02,DARK)
            for f in ([.79] if shop else [1/3,2/3]):
                box(x,y+.046,z+.29+f*v-.04,u+.02,.068,.08,DARK)
            if m.detail:
                for s in (-1, 1):
                    box(x+s*(u/2-.04),y+.05,z+.29,.09,.08,v,DARK)

    # Double-width gallery fronts. Looking from the sidewalk, east is left.
    for i in range(7):
        x = (3-i)*2*BAY
        recess(x,14.39,0,2*BAY,6.5,glass("56707e"),True)
        if i in (0,3):
            box(x,15.93,4.46,8.8,3.34,.34,SHELL,top="d8d3ca")
            for s in (-1,1):
                box(x+s*2.77,14.53,.06,1.22,.21,4.4,"c5c8c2")
            box(x,14.55,.02,4.28,.28,3.18,DARK)
            for j in range(4):
                dx=x+(j-1.5)*1.03
                box(dx,14.69,.12,.94,.08,2.92,glass("8a8175"))
                if m.detail:
                    box(dx+.34,14.75,.88,.055,.13,1.12,EDGE)
        elif i in (2,6):
            box(x,14.58,0,2.65,.26,2.95,DARK)
            for s in (-1,1):
                box(x+s*.62,14.71,.11,1.15,.08,2.7,glass("414a50"))

    colors = ("617990","526779","637889","506478","708594")
    for row in range(7):
        y = 14.39 if row < 5 else 9.89
        z = 6.5+row*4.2 if row < 5 else 27.5+(row-5)*4.4
        h = 4.2 if row < 5 else 4.4
        for i in range(14):
            x = (i-6.5)*BAY
            tint = colors[(i*7+row*3+i*row)%5]
            recess(x,y,z,BAY,h,room_window(tint,x,y,z))
            if i not in (5,6,7,8):
                box(x,-14.77,z+.68,3.42,.11,2.93,
                    room_window("506270",x,-14.77,z))
                if m.detail:
                    box(x,-14.85,z+.68,.12,.09,2.93,DARK)
                    box(x,-14.84,z+2.6,3.42,.075,.1,DARK)
        if m.detail:
            inset = .02 if z <= 15.2 else 0
            box(inset/2,y+.19,z-.035,60.64-inset,.39,.07,EDGE)
            box(0,-14.8,z,60.65,.19,.24,EDGE)

    # Exposed west party elevation has a panelled skin above the low gallery.
    for z in (19.1,23.3,27.5,31.9,36.3):
        length = 29 if z<=27.5 else 24.5
        box(-30.41,length/2-14.7,z-.16,.12,length,.14,EDGE)
    for y,z in ((14.27,27.5),(9.79,36.3)):
        box(0,y,z,60.56,.095,1.08,clear_glass("bbd1db"))
        box(0,y,z+1.08,60.6,.105,.07,EDGE)
        for i in range(15):
            box((i-7)*BAY,y,z,.065,.13,1.08,EDGE)
    for s in (-1,1):
        box(30.15*s,12.03,27.5,.12,4.44,1.08,clear_glass("abc3cf"))
        box(30.12*s,-2.4,36.3,.23,24.45,.65,EDGE)
    box(0,-14.5,36.3,59.95,.24,.65,EDGE)

    # West amenity terrace, set back plant screen and two eastern fan drums.
    box(-23,-2,36.3,12,16,.13,"748575")
    for y in (-9,5):
        box(-23,y,36.43,10,.72,.47,"ada99c",top="546348")
    box(7,-6.4,36.3,42,13.8,.19,"676d70")
    box(4,-7.5,36.49,19,7.8,4.66,SHELL,top="b5b6b3")
    box(4,-2.6,36.49,17,2.1,3.58,EDGE)
    for x,w in ((-10,7),(21,14)):
        for y in (-12.9,.18):
            box(x,y,36.49,w,.21,3.9,"a1a3a1")
        for s in (-1,1):
            box(x+s*(w/2-.12),-6.36,36.49,.24,12.9,3.9,"a1a3a1")
    for x in (20,25):
        box(x,-9,36.49,4.65,5,2.94,EDGE)
        m.column(x,-9,39.43,1.96,.64,"b7bbb9",12,cap=DARK)
        m.column(x,-9,40.07,.45,.18,EDGE,8)
    for x,y in ((-10,-4),(-10,-9),(16.8,-4)):
        box(x,y,36.49,4.2,4,2.77,"9c9e9e",top="d6d5ca")
    if m.detail:
        for i in range(8):
            box(4,-1.52,36.8+i*.39,16.7,.15,.16,DARK)
        for i in range(5):
            for j in range(3):
                m.column(-27+i*2,-6+j*3.9,36.43,.48,.76,"cec3ae",8)
        for i in range(10):
            box((i-4.5)*5.75,13.45,27.5,2,.65,.53,"868582",top="536452")
