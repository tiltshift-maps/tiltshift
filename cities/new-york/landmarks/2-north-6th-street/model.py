"""LEVEL BK. Local negative X faces the river, positive Y faces the park."""
from art import glass, metal, rectangle, room_window, ashlar, turf, pavers

PLACE = dict(name="LEVEL BK", at=[-73.96334511, 40.72086975], angle=-39,
             group="building", view=[0, -7, 59, 17.91, 62, -113],
             detail=100, replace=[[0, 0, 4, 4]])

BASE = [(-30.311,-28.425), (28.049,-30.678), (29.354,30.904),
        (-17.642,31.05), (-17.614,22.394), (-30.954,21.640)]
LEDGE = [(-27,-28), (26,-29), (26,26), (6,26), (6,22),
         (-15,22), (-15,18), (-27,18)]
COURT = rectangle(-3,6,21,16)[::-1]
SHAFT = [(-26,-27), (26,-27), (26,-2.5), (12,-2.5), (12,-8),
         (6,-8), (6,-6), (-26,-6)]
CROWN = [(-21,-26), (25,-26), (25,-8), (6,-8), (6,-7), (-21,-7)]
STONE = ashlar("ecdec9")
RIM = metal("c4ced2")
BLUE = glass("6589a6")
RAIL = glass("244867")
ROOF = "aaa9a2"


def build(m):
    def facade(ring, bottom, count, step, podium=False):
        for side, w in enumerate(m.walls(ring)):
            length = w.length
            bays = max(1, round(length / (4.5 if podium else 3.4)))
            pitch = length / bays
            # The broad park wall has two banks split by a vertical glass joint.
            for j in range(count):
                z = bottom + j*step
                if m.detail or length > 8:
                    w.panel(length/2, z+.04, length, .47 if podium else .28,
                            metal("51677b") if podium else RIM, .06)
            # Recess continuous overview glazing behind the floor edges (.06)
            # and occupied panes (.11). Keep every bay on its original axis.
            tints = ("789bb5","85a5bc","7093ae","7699b3")
            pane_width = pitch-(.59 if podium else .14)
            if not m.detail:
                for i in range(bays):
                    w.panel((i+.5)*pitch, bottom+.52, pane_width, count*step-.71,
                            glass(tints[(i+side*3)%4]), .03)
            for j in range(count):
                z = bottom + j*step
                for i in range(bays):
                    s = (i+.5)*pitch
                    tint = tints[(i+side*3)%4]
                    paint = room_window(tint, *w.pt(s,z+.51))
                    if m.detail or paint.kind == 67:
                        w.panel(s, z+.52, pane_width,
                                step-.71, paint, .11)
            if m.detail and not podium and length > 25:
                for j in range(count):
                    z = bottom+j*step
                    for i in range(1,bays,3):
                        s = (i+.5)*pitch
                        w.panel(s, z+.34, pitch*.52, .36, glass("263f55"), .17)
            for i in range(bays):
                s = (i+.5)*pitch
                if podium:
                    if m.detail:
                        w.box(i*pitch+.46,bottom,.92,.43,count*step,STONE,.18)
                    else:
                        w.panel(i*pitch+.46,bottom,.92,count*step,STONE,.19)
                else:
                    w.panel(i*pitch+.05,bottom,.1,count*step,RIM,.22)
                w.panel(s,bottom,.085,count*step,RIM,.22)
            if podium:
                w.panel(length/2,bottom+count*step-.9,length,.9,STONE,.42)
                if m.detail:
                    w.box(length/2,bottom+count*step-.16,length,.59,.2,STONE,.23)

    # A light well opens above the lobby slab and continues through both terraces.
    for ring, z, n in [(BASE,0,6), (LEDGE,19,2)]:
        top = z+(19 if z == 0 else 6)
        m.prism(ring,z,top,glass("536c7f"),False)
        m.cap(ring,top,pavers("bcb8ae"),holes=[COURT])
        facade(ring,z,n,(top-z)/n,True)
    m.sides(COURT,4,COURT,25,BLUE)
    m.cap(COURT[::-1],4,pavers("c5b49d"))
    if m.detail:
        for w in m.walls(COURT):
            for j in range(7):
                w.panel(w.length/2,4+3*j,w.length,.38,RIM)
        for x in (-11,5):
            m.box(x,6,4,2,13,.58,turf("54785d"))
        m.box(-3,6,4,6,9,.15,glass("48818c"))

    # Street lobby, thin projecting canopy and a separate garage portal.
    lobby = m.walls(BASE)[1]
    for s in (22,24,26,28):
        lobby.panel(s,.12,1.87,3.65,glass("254355"),.32)
        lobby.panel(s+.65,1,.09,1.25,RIM,.4)
    lobby.box(25,3.9,11,3.4,.33,metal("435260"),1.55)
    lobby.panel(45,.08,6.4,3.45,metal("475463"),.35)
    if m.detail:
        for j in range(8):
            lobby.panel(45,.37+j*.38,6.4,.075,RIM,.44)
        for s in (20.2,29.8):
            lobby.box(s,0,.26,.26,3.9,RIM,2.85)
            m.light(*lobby.pt(s,3.6,1.2),5,"ffcd94")

    # Pool house, skylights and service screen on opposite sides of the court.
    m.box(19,10,25,12,23,4.2,BLUE,top=ROOF)
    for w in m.walls(rectangle(19,10,12,23)):
        w.panel(w.length/2,28.55,w.length,.65,STONE,.14)
        n = round(w.length/2)
        for i in range(n):
            w.panel((i+.5)*w.length/n,25.15,w.length/n-.16,3.22,
                    glass("8cb7c4"),.07)
            w.panel(i*w.length/n+.08,25,.16,3.55,RIM,.12)
    m.box(18,10,29.2,5,18,.35,metal("e3ddd2"))
    for y in range(3,19,3):
        m.box(18,y,29.55,4.5,2.55,.12,glass("55819a"))
    m.box(13,21,25,11,5,5.4,STONE)
    m.box(13,23.56,26,8,.22,3,metal("454d59"))
    for x in (-10,-4,2):
        m.box(x,18,25,4,2,.6,turf("759260"))
    for w in m.walls(LEDGE):
        w.panel(w.length/2,25,w.length,.92,glass("87a6b1"),0)
    for y in range(-3,17,3):
        m.box(-21,y,25,2,1.2,.38,"efe2cc")

    def balcony(w, s, z, width):
        if m.detail:
            w.box(s,z,width,1.85,.21,metal("879599"),.87)
            for sign in (-1,1):
                end = s+sign*width/2
                a,b = (0,1.77) if sign == -1 else (1.77,0)
                m.quad(w.pt(end,z+.21,a),w.pt(end,z+.21,b),
                       w.pt(end,z+1.15,b),w.pt(end,z+1.15,a),RAIL)
            w.panel(s,z+1.14,width,.08,RIM,1.81)
        else:
            # Walk along the outside rail first so the floor normal points up.
            left, right = s-width/2, s+width/2
            m.quad(w.pt(left,z,1.78), w.pt(right,z,1.78),
                   w.pt(right,z), w.pt(left,z), metal("879599"))
        w.panel(s,z+.2 if m.detail else z,width,.95 if m.detail else 1.16,RAIL,1.78)

    # Three penthouse levels pull in, shifting the two park balcony stacks.
    for ring, first, floors in [(SHAFT,0,28),(CROWN,28,3)]:
        dz = 3.2
        z = 25+first*dz
        top = 124.05 if first else z+floors*dz
        m.prism(ring,z,top,BLUE,ROOF)
        facade(ring,z,floors,dz)
        walls = m.walls(ring)
        stacks = [(2,4.1 if first else 11,5), (-2,walls[-2].length-1.75,3.5),
                  (-1,4,8), (-1,walls[-1].length-4,8)]
        stacks += [(0,4,8),(1,4,7)]
        for side, center, width in stacks:
            for i in range(floors):
                balcony(walls[side],center,z+i*dz,width)
        for w in walls:
            w.panel(w.length/2,top-.32,w.length,.32,RIM,.25)
            w.panel(.13,z,.26,top-z,metal("425e72"),.28)

    # Planted west roof and paired cylindrical tanks behind the east screen.
    peak = 124.05
    m.box(-10,-16.5,peak,19,16,.2,turf("82906a"))
    m.box(-7,-16,peak+.2,9,5,.14,pavers("cfc9b9"))
    m.box(14,-20,peak,19,9,4.4,STONE,top="d2ccc0")
    m.box(8,-17,peak+4.4,7,7,2.8,STONE)
    m.box(17,-10,peak,14,1,5,metal("a9a49b"))
    for x in (14,20):
        m.column(x,-13,peak,2.36,4.7,metal("ad9172"),16,cap="d7b68a")
    if m.detail:
        for j in range(9):
            m.box(17,-9.42,peak+.38+j*.48,13.9,.2,.21,metal("626b70"))
        for w in m.walls(CROWN):
            w.box(w.length/2,peak,w.length,.24,.81,RIM)
        for x in (-16,-12,-8):
            m.box(x,-23,peak+.2,2,2,.75,metal("b9bfba"))
            m.column(x,-23,peak+.95,.75,.12,"57626a",10)
