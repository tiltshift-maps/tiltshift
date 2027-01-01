"""79 Madison. Local x follows East 28th and y follows Madison uptown."""
from art import brick, metal, glass, room_window

PLACE = dict(name="79 Madison Avenue", group="building",
             at=[-73.985202601693, 40.744056845816], angle=-28.5890345,
             view=[0, 0, 32, 18.42, 46, 105], replace=[[-.71, -.43, 5, 5]])

# Exterior edges of the six matched roof faces in the pack's metre frame.
BACK = [(23.33, 7.69), (15.67, 7.64), (15.69, 14.13),
        (11.86, 14.11), (1.63, 14.08), (-.02, 14.11), (-10.85, 14.12)]
BASE = [(-22.27, -15.60), (23.34, -15.58), (23.29, -14.68),
        (23.34, -12.31), (23.34, -10.74), (23.34, 5.99)] + BACK + [
        (-18.96, 14.11), (-21.59, 14.10), (-22.23, 14.11)]
STEP = [(-21.63, -14.68)] + BASE[2:-1]
CROWN = [(-19, -12.32)] + BASE[3:-2]
STONE = "e4cfab"
CREAM = "fae7c5"
BUFF = brick("ac8563")
IRON = metal("453e3b")
ROOF = "d5cec0"


def storefront(m, w, count):
    pitch = w.length / count
    mid = w.length / 2
    w.panel(mid, 0, w.length, 13.75, STONE, .04)
    for z, h, depth, color in [(9.55,.28,.32,CREAM),(12.6,.92,.22,"c7aa86"),
                               (13.52,.32,.46,CREAM)]:
        w.box(mid, z, w.length, depth, h, color, depth/2)
    for i in range(count):
        lobby = count == 5 and i == 0
        freight = count == 8 and i == 6
        s = (i+.5)*pitch
        width = pitch*.76
        w.panel(s, .08, width, 8.15, IRON, .09)
        w.panel(s, .18, width-.22, 5.12, glass("384e59"), .14)
        w.panel(s, 5.48, width-.15, 1.04, "815d50", .14)
        # Shallow segmental heads above bronze spandrels.
        pane = room_window("54717e", *w.pt(s,6.7))
        w.panel(s, 6.7, width, 1.75, pane, .16)
        for j in range(6):
            a, b = j/3-1, (j+1)/3-1
            x, y = s+a*width/2, s+b*width/2
            m.quad(w.pt(x,8.45,.16), w.pt(y,8.45,.16),
                   w.pt(y,9.02-.54*b*b,.16), w.pt(x,9.02-.54*a*a,.16), pane)
        w.panel(s,9.96,width,2.54,room_window("536772",*w.pt(s,10)),.12)
        if lobby or freight:
            w.box(s,4.98,width+.14,1.02,.26,metal("886b46"),.48)
            w.panel(s,.2,width-.4,3.0,glass("64584b"),.19)
            for k in (-1,1):
                w.box(s+k*width*.54,2.5,.24,.32,.82,"d6a153",.22)
        else:
            w.panel(s,3.05,width,.62,IRON,.2)
        if m.detail:
            for k in (-1,1):
                w.panel(s+k*width*.29,6.7,.1,1.98,IRON,.22)
                w.panel(s+k*width*.29,9.94,.11,2.58,IRON,.22)
                w.panel(s+k*width*.18,.1,.13,5.26,IRON,.24)
            w.panel(s,3.12,width,.15,IRON,.26)
            for k in range(2):
                t = s + (k-.5)*pitch/2
                m.quad(w.pt(t-.46,13.06,.27), w.pt(t,12.66,.27),
                       w.pt(t+.46,13.06,.27), w.pt(t,13.46,.27), CREAM)
            if i:
                for z in (10.3,11.28,12.13):
                    w.box(i*pitch,z,pitch*.23,.17,.18,CREAM,.12)


def street(m, w, count, start, rows, pitch):
    bay = w.length/count
    mid = w.length/2
    if start < 20:
        storefront(m,w,count)
        w.panel(mid,43.54,w.length,4.13,STONE,.045)
        for z in (43.44,47.34):
            w.box(mid,z,w.length,.49,.33,CREAM,.15)
    else:
        w.box(mid,60.65,w.length,.42,.45,STONE,.12)
    for i in range(count):
        s = (i+.5)*bay
        if m.detail:
            for k in (-1,1):
                w.box(s+k*.143*bay,start,.21,.22,(29.5 if start < 20 else 10.2),BUFF,.09)
            if i:
                w.box(i*bay,start,.91,.18,(29.5 if start < 20 else 10.2),BUFF,.05)
                if start < 20:
                    w.box(i*bay,43.8,1.04,.28,3.54,CREAM,.16)
                    for z in (44.1,46.86):
                        w.panel(i*bay,z,.74,.21,"bc9879",.34)
        for j in range(rows):
            z = start+j*pitch+.52
            for k in (-1,0,1):
                t = s+k*.284*bay
                color = ("465b69","536b79","4d606b")[(i+j+k)%3]
                paint = room_window(color,*w.pt(t,z))
                width = bay*.222
                if m.detail:
                    w.panel(t,z-.11,width+.18,2.64,"503e34",.09)
                    w.panel(t,z+1.18,width,.10,IRON,.19)
                    w.panel(t,z-.23,width+.23,.13,"d2b391",.12)
                    if j < rows-1:
                        w.panel(t,z+2.69,width,.48,"956f53",.07)
                w.panel(t,z,width,2.41,paint,.14)


def party_edge(ring):
    # Stop at Emmet's court return. Keep the street endpoints for bay layout.
    return ring[:ring.index(BACK[4])+1] + [
        (1.08, 14.09), (1.08, 14.85), (ring[-1][0], 14.85), ring[-1]]


def build(m):
    m.prism(party_edge(BASE),0,47.7,BUFF,ROOF)
    m.prism(party_edge(STEP),47.7,50.3,BUFF,ROOF)
    m.prism(party_edge(CROWN),50.3,61.1,BUFF,ROOF)
    for ring, start, rows, pitch in [(BASE,13.92,9,3.71),(CROWN,50.36,3,3.5)]:
        street(m,m.wall(ring[0],ring[1]),8,start,rows,pitch)
        street(m,m.wall(ring[-1],ring[0]),5,start,rows,pitch)
    for a,b,n in [(STEP[0],STEP[1],24),(STEP[-1],STEP[0],15)]:
        w = m.wall(a,b)
        for i in range(n):
            s = .35+(i+.5)*(w.length-.7)/n
            w.panel(s,48,1.2,1.91,room_window("4a606c",*w.pt(s,48)),.11)
        w.box(w.length/2,50.04,w.length,.39,.26,STONE,.12)
    # Exposed flank above the low adjoining property and the recessed return.
    for a,b,n in [((23.34,-12.31),(23.33,7.69),9), (BACK[0],BACK[1],3),
                  (BACK[1],BACK[2],2), (BACK[2],BACK[3],1)]:
        w = m.wall(a,b)
        for j in range(11):
            z = 21.86 + j*3.54
            for i in range(n):
                s = .52+(i+.5)*(w.length-1.04)/n
                w.panel(s,z,1.12,2.24,room_window("505f64",*w.pt(s,z)),.1)
    m.prism([(-10.81,8.44),(-.05,8.4),(-.02,14.11),
             (-8,14.12),(-8,14.85),(-10.85,14.85)],
            61.1,66.1,brick("997358"),ROOF)
    m.prism([(-.02,6.92),(11.84,6.98),(11.86,14.11),(1.63,14.08),
             (-.02,14.11),(-.05,8.4)],61.1,71.5,brick("a38067"),"eae1ce")
    m.prism([(17.68,-9.62),(20.22,-9.59),(20.24,-10.79),(23.34,-10.74),
             (23.34,5.99),(20.04,6.04),(20.04,1.98),(17.66,2.04)],
            61.1,65.9,BUFF,ROOF)
    for ring,z in [(STEP,50.3),(CROWN,61.1)]:
        for a,b in [(ring[-1],ring[0]),(ring[0],ring[1])]:
            w = m.wall(a,b)
            w.box(w.length/2,z,w.length,.26,.39,"c2a788",-.14,top=CREAM)
    for x,y in [(-6,1),(7,-3)]:
        m.box(x,y,61.1,6.8,10,.21,"847e72")
        for i in range(3 if x < 0 else 4):
            yy = y+2.22*(i-1.5)
            m.box(x,yy,61.31,6.2,1.68,1.21,metal("979b96"),top="bfc1b6")
            if m.detail:
                for j in range(-2,3):
                    m.column(x+j*1.18,yy,62.52,.49,.13,IRON,8)
    m.box(-7.5,5.3,61.31,3.8,2.9,2.06,"aaa99f",top="dedad0")
    m.box(7,4.35,61.1,5.6,3.6,1.95,"94897c",top="bdb8aa")
    m.box(-6,11.3,66.1,4.7,1.65,.46,IRON)
    m.box(20.6,-8.6,65.9,2.55,1.6,.62,"ada89d")
    if m.detail:
        for i in range(3):
            m.box(7,3.1+i*1.21,63.05,5.35,.12,.16,IRON)
        for z in (62.9,63.3):
            m.beam((9.7,3.2,z),(18.4,5.3,z),.19,metal("887e71"),6)
        for x,z in [(-6,63),(2,66),(7,66)]:
            m.box(x,8.33 if x<0 else 6.89,z,2.72,.22,1.84,IRON)
        for x in (-11,2,14):
            m.box(x,-2.1,61.1,.42,19.8,.19,"aaa190")
