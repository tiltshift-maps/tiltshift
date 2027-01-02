"""58 Met. Local north follows Kent towards Metropolitan."""
from art import brick, metal, glass, room_window

PLACE = dict(name="58 Met", group="building", at=[-73.9648041, 40.71713535],
             angle=-38.31, replace=[[0, 0, 4, 4]], view=[-2, 1, 10, 18.9, 58, 154])

# Counterclockwise from the small clip at Kent and North 1st.
A, B = (-11.820, -21.957), (-9.238, -24.793)
C, D = (13.800, -21.911), (12.657, 6.657)
E, F = (12.497, 8.871), (11.505, 8.797)
G, H = (11.319, 11.278), (8.727, 11.280)
I, J = (8.729, 26.172), (-11.831, 24.890)
K, L, M, N = (8.727, 11.280), (0, 11.28), (0, -11.4), (13.38, -11.4)
WALL = brick("a57d70")
IRON = metal("413d3c")
SILL = metal("827975")
DECK = "b1a79a"


def opening(w, x, z, width, panes, level, index):
    # The bronze aprons continue below the operable part of each sash.
    h = 2.42 if level else 2.62
    apron = .55 if 0 < level < 6 else .10
    g = width - .19
    height = h - apron - .12
    assert g / panes > .25 and height > .8 and width < w.length
    shade = ("526872", "49606b", "647982", "586974")[(level*3+index) % 4]
    paint = room_window(shade, *w.pt(x, z)) if level else glass("555452")
    if not w.model.detail:
        w.panel(x, z, width, h, IRON, .03)
        w.panel(x, z+apron, g, height, paint, .07)
        return
    w.box(x, z, width, .095, h, IRON, .015)
    w.panel(x, z+apron, g, height, paint, .091)
    if apron > .2:
        w.panel(x, z+.055, g, apron-.12, metal("635a51"), .09)
    for j in range(1, panes):
        w.panel(x+g*(j/panes-.5), z+.045, .068, h-.1, IRON, .13)
    w.panel(x, z+apron+height*.55, g, .082, IRON, .14)
    w.box(x, z-.055, width+.07, .19, .07, SILL, .06)


def build(m):
    # The low garage fills the eastern court. Two arms flank its raised deck.
    m.prism([A,B,C,D,E,F,G,H,I,J], 0, 3.65, WALL, "948c82")
    upper = [A,B,C,N,M,L,K,I,J]
    m.prism(upper, 3.65, 19.02, WALL, DECK)
    kent = m.wall(J,A)
    met = m.wall(I,J)
    first = m.wall(B,C)
    # Penthouse fronts extend to the outer masonry in two different places.
    p, q = kent.xy(19.52), kent.xy(39.15)
    r, s = met.xy(5.55), met.xy(15.76)
    west = [p,q,(-1.15,q[1]),(-1.15,p[1])]
    north = [r,s,(s[0],12.45),(r[0],12.45)]
    for ring in (west, north):
        m.prism(ring, 19.02, 22.03, WALL, DECK)

    def elevation(w, counts, levels=range(1,6), door=None, garage=None):
        step = w.length/len(counts)
        for i, count in enumerate(counts):
            x = step*(i+.5)
            width = min(step-.57, .73*count+.16)
            for floor in levels:
                if floor == 0 and i == door:
                    w.box(x, 0, width+.34, .18, 3.38, IRON, .06)
                    for side in (-1,1):
                        w.panel(x+side*.51,.14,.93,2.31,glass("364b50"),.18)
                        w.box(x+side*.12,.9,.055,.13,.67,SILL,.21)
                        w.box(x+side*(width/2+.18),0,.23,.48,3.47,WALL,.205)
                    w.panel(x,2.58,width-.1,.57,glass("526469"),.18)
                    w.box(x,3.31,width+.62,.84,.18,IRON,.36)
                elif floor == 0 and i == garage:
                    w.box(x,0,step-.24,.16,3.16,IRON,.045)
                    for j in range(9):
                        w.panel(x,.09+j*.327,step-.49,.26,metal("635f5e"),.165)
                else:
                    z = .62 if not floor else 3.92+3.03*(floor-1)
                    opening(w,x,z,width,count,floor,i)

    elevation(kent,[4,3,4,3,3,4,4,3,3,4,3,4],range(6),door=7)
    elevation(met,[4,4,3,4,4],range(6),door=0)
    elevation(first,[4,3,3,4,4,3],range(6),garage=5)
    elevation(m.wall(A,B),[3],range(6))
    elevation(m.wall(p,q),[2,3,3,2,3], [6])
    elevation(m.wall(r,s),[3,3,2], [6])
    elevation(m.wall(M,L),[3,4,3,3,4,3])
    elevation(m.wall(L,K),[3,3])
    elevation(m.wall(N,M),[3,4,3,3])
    elevation(m.wall(H,I),[3,3,4,3])
    elevation(m.wall(west[2],west[3]),[3,3,4,3,3],[6])
    elevation(m.wall(north[3],r),[3,3,3],[6])

    # Thin coping and solid terrace dividers with a lighter metal top.
    for ring,z in ((upper,19.02),(west,22.03),(north,22.03)):
        for w in m.walls(ring):
            w.box(w.length/2,z-.04,w.length,.18,.12,IRON,-.065)

    def screen(a,b,z,h=.92):
        w = m.wall(a,b)
        w.box(w.length/2,z,w.length,.14,h,metal("675f58"))
        if m.detail:
            w.box(w.length/2,z+h,w.length,.18,.055,SILL)

    # The Metropolitan terrace is divided across the shorter wing.
    screen((-6.44,17.8),(2.55,17.8),22.03)
    screen((-1.38,17.8),(-1.38,24.72),22.03)
    screen((-6.44,13.0),(-6.44,24.72),22.03)
    for x,y in [(-4.1,21.7),(.75,19.1),(-4.9,14.3)]:
        m.box(x,y,22.03,1.64,.93,.58,"745e50",bottom=False)
        m.box(x,y,22.61,1.48,.8,.44,"657252",bottom=False)
    for y in (-14,-9,-4,1):
        screen((-11.4,y),(-1.55,y),22.03)
    screen((-1.55,-16.4),(-1.55,4.95),22.03)
    for y in (10,16,21):
        screen((-11.36,y),(-7.45,y),19.02)
    for x in (2,6.8,11):
        screen((x,-22.05),(x,-12),19.02)
    screen((.28,-11),(.28,11),3.65)
    screen((.28,11),(10.9,11),3.65)
    m.box(5.65,0,3.65,9.7,16,.12,"c4b29d",bottom=False)
    for y in (-7,7):
        for x in (2,9):
            m.box(x,y,3.77,1.3,1.6,.58,"655648",bottom=False)
            m.box(x,y,4.35,1.15,1.47,.53,"64764e",bottom=False)

    # Stair overruns, ventilators and compressor bank at the inside corner.
    for x,y,w,d,z,h in [(-6,6.65,6,3,19.02,3.26),
                        (6,21,4,4.6,19.02,3.35),
                        (-4,-12,3.9,2.55,22.03,1.64)]:
        m.box(x,y,z,w,d,h,brick("907066"),top="a29b90",bottom=False)
        m.box(x,y,z+h,w+.17,d+.17,.15,SILL)
        m.box(x+.4,y,z+h+.15,1.08,1,.23,metal("806356"),bottom=False)
    for x,y,z in [(5.6,14.6,19.02),(5.6,16.9,19.02),
                  (-4,3.35,22.03),(-8.4,-19,19.02),
                  (-.2,14.7,22.03)]:
        m.box(x,y,z,3.32,1.66,1.13,metal("d2d0c2"),bottom=False)
        if m.detail:
            for dx in (-.93,.93):
                m.column(x+dx,y,z+1.13,.53,.11,IRON,10)
                m.column(x+dx,y,z+1.24,.17,.05,SILL,8)
    for x in (16.3,21.2,32.45,37.7):
        kent.box(x,0,3.41,.78,.73,WALL,.34)
        kent.box(x,.73,3.25,.65,.52,"697946",.34)
