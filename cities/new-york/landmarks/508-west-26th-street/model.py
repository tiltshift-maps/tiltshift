"""Wolff Bindery Annex. X runs along 26th toward the High Line."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Wolff Bindery Annex — 508 West 26th Street",
             at=[-74.00374359, 40.74976971], angle=-29.18, group="building",
             replace=[[0, 0, 3, 3]], view=[0, 0, 26, 18.95, 52, -129])

# Tile roof corners in the street frame. Retain the jog against the back lot.
BACK = [(-18.61,-13.19), (-18.33,-13.18), (-18.28,-14.30),
        (19.75,-14.32), (19.80,12.77), (12.91,12.79)]
STEP = [(13.02,9.77), (-11.70,9.42)]
WEST = [(-18.73,12.80), (-18.69,2.59), (-18.66,-1.69)]
STONE, TRIM, SHADE = "c9bba8", "e1d6c2", "a99886"
SASH = metal("494844")
ROOF = "ddd9cc"


def build(m):
    # The two ends step independently of the four central loft bays.
    # Allow the independent High Line model to pass the east stair.
    # Return to the footprint at grade and the full survey above the rail.
    base = BACK[:3] + [(19.21,-14.32), (19.23,12.77)] + BACK[5:]
    rail = BACK[:3] + [(19.19,-14.32), (18.68,12.77)] + BACK[5:]
    masonry = brick("b6a591")
    m.prism(base + WEST, 0, 6.8, masonry, False)
    m.cap(base[3:5] + rail[4:2:-1], 6.8, SHADE)
    m.prism(rail + WEST, 6.8, 10.55, masonry, False)
    m.quad((*rail[3],10.55), (*rail[4],10.55),
           (*BACK[4],10.55), (*BACK[3],10.55), SHADE)
    m.prism(BACK + WEST, 10.55, 37.4, masonry, "a69e92")
    m.prism(BACK + STEP + [(-11.71,12.78)] + WEST, 37.4, 41.6, STONE, ROOF)
    m.prism(BACK + STEP + [(-11.71,10.85), (-18.72,10.73)] + WEST[1:],
            41.6, 48.5, STONE, ROOF)
    m.prism([(-18.66,-7.21), (-13.46,-7.16), (-13.43,-1.06),
             (-14.58,-1.06), (-14.59,4.73), (-18.67,4.74)], 48.5, 51.2, SHADE, ROOF)
    m.prism([(-18.67,4.74), (-15.46,4.75), (-15.49,9.81), (-18.71,9.8)],
            48.5, 57.1, STONE, ROOF)

    def sash(w, s, z, width, height, cols, rows=4, tint="70828a", opened=False):
        paint = room_window(tint, *w.pt(s, z))
        w.panel(s, z, width, height, SASH, .065)
        if opened:
            w.panel(s, z+.08, width-.16, height-.16, "61534a", .11)
            if m.detail:
                w.panel(s+min(.32,width/2-.46), z+.1, .75, 1.72, "402f2b", .16)
                w.panel(s-min(.77,width/2-.15), z+.1, .22, height-.2, SHADE, .16)
            return
        w.panel(s, z+.09, width-.18, height-.18, paint, .12)
        if m.detail:
            for j in range(1, cols):
                w.panel(s+width*(j/cols-.5), z, .085 if j%3 == 0 else .045,
                        height, SASH, .17)
            for j in range(1, rows):
                w.panel(s, z+height*j/rows, width, .055, SASH, .18)

    # North wall, read left to right from the street. Recessed cement
    # panels distinguish the stair stacks from the brick infill.
    front = m.wall(BACK[4], WEST[0])
    upper = m.wall(*STEP)
    def bank(w, start, pitch, n, first, end, crest, tower=False, east=False):
        for i in (range(1, n) if w is front and not tower else range(n+1)):
            s = start+i*pitch
            if east and i == 0:
                # Short return over the deck, clear of its outside girder.
                w.box(1.47, first, .53, .35, 10.55-first, STONE, .18)
                w.box(s, 10.55, .53, .35, crest-10.55+.23, STONE, .18)
            else:
                w.box(s, first, .53 if tower else .68, .35, crest-first+.23, STONE, .18)
            w.box(s, crest-.28, .59, .44, .64, TRIM, .18)
            if m.detail:
                w.box(s, crest+.36, .33, .37, .29, STONE, .18)
                foot = 10.55 if east and i == 0 else first
                w.panel(s, foot+.12, .26, crest-foot-.24, "d5c9b7", .39)
        w.box(start+n*pitch/2, crest-.42, pitch*n, .33, .25, TRIM, .16)
        for i in range(n):
            s = start+(i+.5)*pitch
            for f in range(end):
                z = first+3.9*f
                if east and i == 0 and f < 2:
                    inset = s+.55
                    w.panel(inset,z,pitch-1.58,3.84,STONE,.035)
                    sash(w,inset,z+.18,1.32,2.72,2,opened=True)
                    continue
                width = pitch-(1.18 if tower else .86)
                if tower:
                    w.panel(s,z,pitch-.48,3.84,STONE,.035)
                sash(w,s,z+.18,width,2.72,4 if tower else 9,5,
                     ("65757b","7e8d90","76848a")[(f*3+i+f//2)%3],east and i==0)
                if m.detail:
                    w.box(s,z+.04,width+.17,.26,.13,TRIM,.16)
                    w.panel(s,z+3.03,width,.62,SHADE if tower else brick("b39e88"),.09)
                    if tower:
                        w.panel(s,z+3.10,width-.16,.46,STONE,.14)
                    if (f+2*i)%5==2:
                        w.box(s+.43,z+.36,.69,.56,.42,"b0ada4",.36)
                        w.panel(s+.43,z+.42,.53,.29,SASH,.66)
            if m.detail:
                for side in (-1,1):
                    m.beam(w.pt(s,crest,.24),w.pt(s+side*(pitch/2-.2),crest-.48,.24),.08,TRIM)
    bank(front,.37,3.26,2,5.6,11,48.5,True,True)
    bank(front,6.89,6.16,4,5.6,8,37.4)
    bank(front,31.53,3.30,2,5.6,9,41.6,True)
    bank(upper,.32,6.02,4,37.5,3,48.5)
    # Sloping lights above the setback terrace
    for i in range(4):
        s = 3.33+6.02*i
        def toe(x): return upper.pt(x,37.55,1.35)
        def head(x): return upper.pt(x,38.74,.25)
        m.quad(toe(s-2.52),toe(s+2.52),head(s+2.52),head(s-2.52),glass("869da1"))
        if m.detail:
            for j in range(7):
                x = s-2.52+j*.84
                m.beam(toe(x),head(x),.055,SASH)

    # Main portal, former loading shutters, glazed gallery and raised sill.
    front.box(19.55,0,37.90,.1,5.47,STONE,.005)
    for z,h,d in [(5.11,.24,.44),(5.39,.17,.62)]:
        front.box(19.55,z,37.89,d,h,TRIM,d/2)
    front.panel(3.55,.18,4.46,3.31,"64594e",.11)
    for side in (-1,1):
        x = 3.55+side*1.78
        front.box(x,.14,.84,.49,3.35,"ac9d89",.32)
        front.panel(3.55+side*.56,.24,1.04,2.56,TRIM,.17)
        front.panel(3.55+side*.56,.56,.82,1.99,glass("374148"),.23)
        if m.detail:
            m.beam(front.pt(3.55,3.32,.27),front.pt(3.55+side*1.32,3.02,.27),.08,TRIM)
    front.box(3.55,3.52,4.68,.57,.24,TRIM,.28)
    front.panel(3.55,4,4.08,.61,"b6a997",.13)
    for s,width in [(8.31,2.49),(22.29,4.97),(28.44,4.95),(34.81,4.85)]:
        sash(front,s,.69,width,3.64,3,2,"4a6266")
    for s,width in [(11.36,3.28),(16.05,5.32)]:
        front.panel(s,.43,width,3.95,SASH,.12)
        front.panel(s,.54,width-.23,3.71,metal("948e85"),.16)
        if m.detail:
            for j in range(15):
                front.panel(s,.73+j*.23,width-.25,.04,"736d64",.21)
    front.box(10,.01,17,1.42,.2,SHADE,.73)
    if m.detail:
        for s in (4.85,7,9.15,11.3,13.45,15.6,17.75):
            front.box(s,.21,.065,.07,.89,SASH,1.36)
        for z in (.69,1.08):
            front.box(11.3,z,13,.07,.065,SASH,1.36)

    east = m.wall(*BACK[3:5])
    rear = m.wall(*BACK[2:4])
    for f in range(11):
        z = 5.78+3.9*f
        for s,width in [(3.23,5.14),(9.23,5.14),(13.71,1.61),(16.45,1.61)]:
            if f >= 2:
                sash(east,s,z,width,2.58,6 if width>2 else 2)
            elif f == 1:
                sash(east,s,10.66,width,1.60,6 if width>2 else 2)
        for j in range(6):
            sash(rear,3.32+6.14*j,z,5.36,2.52,6,3,"63747a")
    if m.detail:
        for i in range(7):
            rear.box(.25+i*6.14,5.55,.44,.23,42.92,STONE,.12)
    for s in (1.8,5.1):
        for z in (42.2,46):
            sash(m.wall((-11.71,10.85),(-18.72,10.73)),s,z,2,2.21,3)
    for s in (2.6,8.4):
        m.wall(*base[3:5]).panel(s,.25,4.4,4.33,metal("615b54"),.07)

    # The survey groups both water tanks into one raised roof patch.
    for x in (-11.12,-6.53):
        m.box(x,-4,48.5,4.34,4.38,.43,SASH)
        for dx in (-1.24,1.24):
            for dy in (-1.24,1.24):
                m.box(x+dx,-4+dy,48.93,.28,.28,1.21,SASH)
        m.column(x,-4,50.14,2.08,4.02,"966c51",16)
        m.column(x,-4,54.16,2.22,.84,"b1886a",16,upper=.14)
        if m.detail:
            for z in (50.25,50.68,51.47,52.53,53.91):
                m.column(x,-4,z,2.12,.075,SASH,16,cap=False)
    m.box(16.6,7.38,48.5,4.21,5.46,2.63,STONE,top=ROOF)
    m.box(16.6,11,48.5,3.97,1.56,1.41,SHADE,top=ROOF)
    if m.detail:
        for x in (-10,-7.7,-5.4):
            m.box(x,1,48.5,1.84,2.28,.85,"aaa9a0")
            m.column(x,1,49.35,.65,.13,SASH)
        for x in (-18.38,19.48):
            m.box(x,-2.2,48.5,.21,23.8,.43,"b7ab98")
        m.box(.65,-13.96,48.5,37.32,.22,.43,"b7ab98")
