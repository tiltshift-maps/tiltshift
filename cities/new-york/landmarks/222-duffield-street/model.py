"""Duffield Street, looking west. Local y increases toward the Aloft."""
from art import glass, metal, room_window

PLACE = dict(name="Sheraton Brooklyn New York Hotel",
             at=[-73.98466276, 40.69149169], angle=-2.22,
             group="building", replace=[[0, 0, 2, 2]],
             view=[6, 0, 36, 18.19, 43, -119], frame=345)

ivory = "ede4d2"
clay = "ad7d62"
bronze = metal("66514a")
silver = metal("c4c5bb")
shadow = metal("39454c")
deck = "868783"
frost = glass("93b7bc")
south, west, east = -14.20, -8.55, 15.29
steps = [south, -9.38, -6.12, -1.90, 1.64, 5.83, 9.33, 13.30]
tops = [8.8, 11, 14.1, 16.7, 19.5, 22.3, 25.6]


def frame(y):
    return 8.45 + (y-south)*.026


def rooms(m, wall, front):
    # Horizontal tile aprons over tripartite ribbon windows.
    for j in range(7):
        w = wall.length / 7
        mid = (j+.5)*w
        high = 24 if front and j >= 3 else 23
        start = j+1 if front else 1
        for f in range(start, high):
            z = 4.8 + 2.94*f
            s = mid - .10*w
            colour = ("527383", "678897", "78959d", "486777")[(j*5+f*3+f//4)%4]
            pane = room_window(colour, *wall.pt(s, z))
            wall.panel(s, z+.32, w*.62, 1.72, pane, .072)
            if m.detail:
                for delta in (-.208, .208):
                    wall.panel(s+w*delta, z+.32, .065, 1.72, silver, .11)
                wall.box(mid, z+2.04, w-.018, .17, 1.16, clay, .06)
                wall.panel(mid, z+1.985, w-.025, .055, bronze, .105)
            else:
                wall.panel(mid, z+2.04, w, 1.16, clay, .09)
        if m.detail:
            wall.panel(j*w+.025, 4.8+start*2.94, .045, (high-start)*2.94,
                       bronze, .16)


def podium(m):
    for i, h in enumerate(tops):
        a, b = steps[i:i+2]
        w = b-a
        back = frame(a)
        m.prism([(back,a),(east,a),(east,b),(frame(b),b)], 0,h,frost, "bebcad")
        face = m.wall((east,a),(east,b))
        face.panel(w/2,0,w,4.65,glass("304954"),.045)
        for k in range(i+1):
            z = 4.8 + 2.94*k
            pane = room_window("406374", *face.pt(w/2,z))
            face.panel(w/2,z+.29,w*.64,1.77,pane,.08)
            if m.detail:
                for t in (.28,.72):
                    face.panel(t*w,z+.29,.066,1.77,silver,.115)
                face.panel(w/2,z+2.06,w,.085,shadow,.12)
        for t in ([.02,.18,.82,.98] if m.detail else [.02]):
            face.panel(t*w,0,.085,h,silver,.15)
        for k in range(i+2):
            face.panel(w/2,4.62+k*2.94,w,.125,shadow,.13)
        face.panel(w/2,h-.21,w,.21,silver,.165)
        # Glazed returns exposed above the previous tread.
        sill = tops[i-1] if i else 0
        side = m.wall((back,a),(east,a))
        if m.detail:
            for k in range(5):
                side.panel((k+.5)*side.length/5,sill,.09,h-sill,shadow,.04)
            side.panel(side.length/2,h-.22,side.length,.22,silver,.05)
            m.box(10.1,(a+b)/2,h,1.13,1.42,.22,"979588")
    lobby = m.wall((east,south),(east,13.30))
    lobby.panel(13.75,2.92,27.5,.13,bronze,.18)
    lobby.panel(13.75,.02,27.5,.32,shadow,.18)
    lobby.panel(1.95,.1,3.45,3.95,"9b9b95",.2)
    for s in (5.2,10,14.6,19.2,23.8):
        lobby.panel(s,.36,.82,4.15,frost,.21)
    for y in (-7.6,-1.9,4.1):
        m.box(15.81,y,0,1.04,2.18,2.55,glass("253841"))
        m.box(15.83,y,2.55,1.12,2.24,.39,shadow)
        if m.detail:
            for dy in (-1,0,1):
                m.box(16.34,y+dy,0,.09,.09,2.56,bronze)
    for i in range(5):
        length = 2.48 if i in (0,4) else 2.92
        m.box(east+length/2,-8.4+3.42*i,4.07,length,3.42,.54,metal("ae9f94"))
    if m.detail:
        for y in (-6.3,-1.65,3):
            m.beam((17.68,y,4.58),(18.7,y,6.65),.046,silver)
            m.quad((18.65,y,6.56),(19.32,y-.65,5.91),
                   (19.16,y-.64,5.18),(18.26,y,5.76),"843f4b")


def machinery(m):
    # Central enclosure has a lower lip on the north and dark inset cap.
    m.box(1.16,3.02,75.9,5.88,15.82,4.9,"a19e93")
    m.box(1.16,1.94,80.8,5.88,13.66,2.2,"d1cfc4",top="454d50")
    m.box(.45,9.34,80.8,3.23,1.11,2.2,"cbc9bc")
    m.box(-4.55,-2.05,72.9,5.58,7.02,3.5,"949897")
    m.box(.03,-12.48,72.9,4.56,3.44,2.8,"afa996")
    m.box(-6.1,-12.3,72.9,3.56,1.73,.55,"518a91")
    for x,y,z in [(-5.8,4.4,72.9),(-5.8,9,72.9),(-4.45,-2,76.4),
                  (1.25,5.4,83),(1.25,2.4,83)]:
        # Topmost units recessed in the screen, flush equipment outlines.
        if z == 83:
            m.quad((x-1.6,y-1,z+.025),(x+1.6,y-1,z+.025),
                   (x+1.6,y+1,z+.025),(x-1.6,y+1,z+.025),silver)
            continue
        m.box(x,y,z,3.35,3.84,1.85,silver)
        if m.detail:
            for dy in (-.86,.86):
                for dx in (-.79,.79):
                    m.column(x+dx,y+dy,z+1.85,.65,.13,shadow,10)
                    m.column(x+dx,y+dy,z+1.98,.23,.08,"838584",8)
    m.column(1.15,-2,83,1.95,.05,"747b7a",16)
    if m.detail:
        for j in range(8):
            m.box(4.13,2.1,76.4+j*.69,.12,11.7,.23,shadow)


def build(m):
    # Follow the fitted seam against the north hotel and west service base.
    m.prism([(-15.25,-14.48),(-9.77,south),(west,south),(west,-5.93),
             (-15.26,-5.93),(-15.24,-10.30)],0,4,"97877b",deck)
    m.prism([(-15.26,-5.93),(west,-5.93),(west,13.28),(-9.64,13.27),
             (-15.33,13.38)],0,7.2,"97877b",deck)
    A, B = (frame(south),south), (frame(13.30),13.30)
    north = [B,(7.62,13.31),(1.93,13.28),(-.82,13.30),
             (-6.26,13.28),(west,13.28)]
    m.prism([(west,south),A]+north,0,72.9,ivory,deck)
    m.prism([(-1.75,-4.85),(frame(-4.85),-4.85)]+north[:4]+[(-1.75,13.29)],
            72.9,75.9,ivory,"a5a299")
    rooms(m,m.wall(A,B),True)
    rooms(m,m.wall((west,13.28),(west,south)),False)
    flank = m.wall((west,south),A)
    flank.panel(8.48,17,16.88,55.8,"c5ae99",.04)
    for s in (.27,5.98,10.62,16.71):
        flank.panel(s,17,.34,55.83,"ad907a",.085)
    for k in range(19):
        flank.panel(8.46,19.26+2.94*k,16.9,.17,"b49981",.105)
    podium(m)
    machinery(m)
