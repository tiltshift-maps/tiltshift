"""Guardian annex. Local X runs along East 17th toward Irving Place."""
from art import glass, metal, brick, room_window

PLACE = dict(name="Guardian Life Insurance Company Annex",
             at=[-73.98795235, 40.73647691], angle=-28.963, group="building",
             view=[1, -2, 10, 19.05, 46, 49], detail=52, replace=[[0, 0, 3, 3]])

# Registered street lines. West contacts follow the finished Park Avenue South walls.
HOTEL_S, HOTEL_N = -31.920, -31.925
PARK = -14.140
# Keep the original dock and service-door stations as the blank jambs widen.
DOCK = ((-31.37,-23.48),(-24.46,-23.45))
PLAN = [(-24.45,-25.80),(22.83,-25.77),(22.82,-23.57),(24.56,-23.60),
        (24.57,28.91),(22.64,28.91),(22.64,29.41),(-8.30,29.43),
        (-8.30,28.79),(PARK,28.79),(PARK,20.51),(-11.28,20.49),
        (-11.34,15.82),(PARK,15.78),(PARK,1.35),(-28.97,1.35),
        (-28.99,-1.59),(HOTEL_N,-1.55),(HOTEL_S,-23.4824),DOCK[1]]
SILVER = metal("dcdfdc")
FIN = metal("f5f4ee")
FRAME = metal("808b8c")
BASE = "23262b"
DECK = "998f83"
SILLS = (.98, 4.53, 8.34, 12.15)


def screen(m, w, count, lobby=False):
    pitch = w.length/count
    mid = w.length/2
    w.box(mid, .69, w.length, .13, 15.51, SILVER, .06)
    for i in range(count):
        x = (i+.5)*pitch
        for f, z in enumerate(SILLS):
            entry = lobby and i in (1, 2) and f == 0
            sill = .04 if entry else z
            h = z + (2.28 if not f else 2.60) - sill
            tone = ("425961","53717a","648188","798e90","48656e")[(i*7+f*3+i*f)%5]
            pane = room_window(tone, *w.pt(x, sill))
            w.panel(x, sill, pitch-.10, h, pane, .176)
            if m.detail:
                w.panel(x, sill-.04, pitch-.07, h+.10, FRAME, .15)
                w.panel(x, sill+h-.10, pitch-.12, .075, "293b42", .20)
                if not entry and (3*i+f*7)%11 in (0,1,4):
                    shade = (.33,.71,1.16)[(i+f)%3]
                    w.panel(x, sill+h-.13-shade, pitch-.17, shade, "b6bcb5", .214)
                if entry:
                    w.box(x, .03, .07, .10, 2.62, FRAME, .22)
                    for dx in (-.15,.15):
                        w.box(x+dx, .86, .045, .07, .56, FIN, .31)
                if not f and not entry and i%2 == 0:
                    w.panel(x-pitch/2+.02, 0, .04, .68, FRAME, .035)
    for i in range(count+1):
        x = i*pitch
        w.box(x, .66, .095, .36, 15.60, SILVER, .21)
        if m.detail:
            w.box(x, .66, .16, .06, 15.60, FIN, .415)
    w.box(mid, 16.19, w.length+.12, .48, .09, FIN, .12)
    if lobby:
        w.box(2*pitch, 2.64, 2*pitch+.18, 1.93, .20, FRAME, 1.02)
        w.box(2*pitch, 2.74, 2*pitch+.22, 1.98, .12, SILVER, 1.03)
        w.box(pitch, 2.86, .21, 1.66, 3.54, SILVER, 1.17)
        w.panel(pitch, 2.94, .16, 3.35, "313648", 2.02)


def plant(m):
    # East bank of five multi-fan condensers and the inner duct loop.
    steel = metal("bcb8ac")
    m.box(20.45, 17, 16.2, 6.5, 21, .24, FRAME, bottom=False)
    for i in range(5):
        y = 24.9-i*2.99
        m.box(20.7,y,16.44,4.42,2.52,1.22,steel,top="ded8c6",bottom=False)
        if m.detail:
            for x in (19.4,20.7,22):
                for dy in (-.57,.57):
                    m.column(x,y+dy,17.66,.46,.09,FRAME,10,cap="474c49")
                    m.column(x,y+dy,17.75,.14,.05,steel,6)
            for z in (16.68,16.92,17.16,17.4):
                m.box(20.7,y-1.27,z,4.19,.05,.08,FRAME)
    m.box(13.4,19.3,16.2,6.9,8.2,.42,FRAME,bottom=False)
    for x in (11,14.8):
        m.box(x,19,16.62,1.52,6.4,1.48,steel,top="75756e",bottom=False)
    for y in (16.6,20.8):
        m.box(12.9,y,17.47,2.28,.82,.63,SILVER)
    for x,y in ((19.3,9.4),(21.8,8.4),(21.8,10.5)):
        m.box(x,y,16.44,1.68,1.72,.92,steel,bottom=False)
        m.column(x,y,17.36,.55,.31,SILVER,8,cap=FRAME)
    for x,y,w,d in ((23.65,16.7,.36,22),(18,5.88,10.96,.36),
                    (12.7,10.44,.36,8.76),(15.5,14.64,5.26,.36)):
        m.box(x,y,16.61,w,d,.39,SILVER)
        if m.detail:
            m.box(x+.56,y+.58,16.57,w,d,.27,steel)


def build(m):
    m.prism(PLAN, -.32, 16.2, brick("494746"), cap=DECK)
    walls = m.walls(PLAN)
    screen(m, walls[0], 18, True)
    screen(m, walls[6], 12)
    for k in (0, 6):
        w = walls[k]
        w.panel(w.length/2, 0, w.length, .69, BASE, .019)
    for k in (1, 5, 7, 19):
        w = walls[k]
        w.panel(w.length/2,.69,w.length,15.51,SILVER)
        if m.detail:
            for z in SILLS:
                for level in (z,z+2.60):
                    w.panel(w.length/2,level,w.length,.04,FRAME,.065)
    # The loading dock has a broad single upper light and a dark expansion joint.
    dock = m.wall(*DOCK)
    dock.box(3.05,4.05,5.94,.13,12.15,SILVER,.07)
    for z in SILLS[1:]:
        dock.panel(3.05,z,5.66,2.60,room_window("49626b",*dock.pt(3.05,z)),.19)
    dock.box(3.05,3.88,6.1,.48,.25,FRAME,.24)
    for x in (1.59,4.51):
        dock.panel(x,0,2.83,3.87,metal("696b68"),.09)
        if m.detail:
            for i in range(24):
                dock.panel(x,.12+i*.15,2.83,.046,BASE,.14)
    for k,n in ((8,3),(2,1),(4,1)):
        w = m.wall(PLAN[8], (-13.59,28.79)) if k == 8 else walls[k]
        for i in range(n):
            x=w.length*(i+.5)/n
            w.panel(x,0,1.18,2.52,BASE,.06)
            if m.detail:
                w.box(x,2.52,1.31,.13,.08,FRAME,.075)
    # West roof steps are part of the survey, separate from the plant.
    for ring,top in [([(-28.98,-7.16),(-8.70,-7.15),(-8.66,1.30),PLAN[14],
                       (-28.97,1.35),(-28.99,-1.59)],18.9),
                     ([PLAN[10],(-11.28,20.49),(-8.85,20.48),(-8.87,26.97),
                       (PARK,27)],18.4)]:
        m.prism(ring,16.2,top,"82776b",cap=DECK)
    plant(m)
    if m.detail:
        for k in (0,6):
            w = walls[k]
            for z in (16.57,17.04):
                w.box(w.length/2,z,w.length,.055,.06,FRAME,-.55)
            for i in range(13):
                w.box(w.length*i/12,16.2,.06,.06,.84,FRAME,-.55)
        for x in (-26,-22,-18,-14):
            m.box(x,-7.18,16.53,2.83,.09,1.72,FRAME)
            for j in range(6):
                m.box(x,-7.25,16.64+j*.26,2.76,.10,.055,BASE)
