"""Through loft with two street elevations and stepped penthouse terraces."""
from art import brick, metal, glass, room_window

PLACE = dict(name="16 Desbrosses Street", at=[-74.00894302, 40.7237184],
             angle=-7.47, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -25.7, 11.8, 20.02, 31, -8], frame=340)

D = 26.915
W, E = -5.12, 5.135
buff = brick("d1bca0")
common = brick("ae9077")
sash = metal("e4e4dc")
iron = metal("343636")
cap = metal("756e64")
stone = "e4cfad"
slate = "686661"


def glazing(m, wall, z, h, divisions, row, width=7.42):
    # Each lite has its own shade. Wide undivided panes use a single occupancy decision.
    tones = ("769098", "59707a", "91a6aa", "67757b", "789397")
    wall.panel(0, z, width+.14, h+.1, iron, .025)
    step = width/6
    for i, (a, b) in enumerate(zip(divisions, divisions[1:])):
        x = (a+b-6)*step/2
        w = (b-a)*step-.09
        assert w > 0 and h > .13
        tone = tones[(row*3+i+i//3) % len(tones)]
        pane = room_window(tone, *wall.pt((a-2.5)*step, z))
        wall.panel(x, z+.065, w, h-.13, pane, .055)
        if m.detail and (row+i*3) % 5 == 1:
            wall.panel(x, z+h*.74, w, h*.225, "adb5b0", .07)
    for a in divisions:
        wall.box((a-3)*step, z, .10, .13, h, sash, .055)
    for level in (z, z+h-.065):
        wall.box(0, level, width+.12, .15, .065, sash, .06)


def street(m, north):
    f = m.wall((0, D), (-5, D)) if north else m.wall((0, -D), (5, -D))
    regular = range(7)
    for i, z in enumerate([5.78, 9.52, 13.26, 17.0]):
        tall = i == 3 and not north
        if tall:
            for k, div in enumerate(((0,1,2,3,5,6), (0,1,2,3,5,6), (0,1,3,4,5,6))):
                glazing(m, f, z+(0, 2.13, 3.64)[k], (2.13, 1.51, 2.1)[k], div, i+k)
        else:
            glazing(m, f, z, 1.46 if i == 3 else 2.16, regular, i)
        head = z+(5.74 if tall else 1.46 if i == 3 else 2.16)
        f.box(0, z-.095, 7.73, .29, .095, cap, .09)
        f.box(0, head+.045, 7.74, .31, .175, stone, .085)
        if m.detail:
            f.box(0, head+.225, 7.71, .22, .045, "ac947c", .055)
            for j in range(39):
                f.panel((j-19)*.193, head+.05, .015, .16, "b89c7d", .25)
    f.box(0, 4.61, 7.76, .34, .24, stone, .08)
    f.box(0, 0, 7.56, .31, .15, cap, .09)
    if north:
        for x in (-1.96, 1.96):
            f.panel(x, .15, 3.62, 4.46, iron)
            for j in range(7):
                f.panel(x, .21+j*.62, 3.5, .57,
                        glass("91a6a5" if j < 5 else "536a72") if x > 0 else "45474a", .07)
            if m.detail and x > 0:
                for k in range(-2, 3):
                    f.box(x+k*.59, .16, .04, .14, 4.43, sash, .05)
        return

    # Flanking dark vestibules, frosted studio bay and three-part louver.
    for x in (-2.8, 2.8):
        f.panel(x, .15, 1.96, 4.45, iron)
        f.panel(x, 2.97, 1.74, 1.46, glass("625953"), .07)
        for sign in (-1, 1):
            f.panel(x+sign*.44, .32, .8, 2.46, glass("3a4949"), .065)
            if m.detail:
                f.box(x+sign*.11, 1.04, .035, .18, .65, sash, .09)
                f.box(x+sign*.96, .15, .09, .29, 4.44, iron, .06)
        f.box(x, 2.8, 1.94, .24, .16, iron, .08)
    f.panel(0, .15, 2.83, 4.44, iron)
    for x in (-.69, .69):
        f.panel(x, .22, 1.32, 2.65, glass("829596"), .07)
    f.panel(0, 3.04, 2.68, .79, glass("566463"), .065)
    if m.detail:
        for i in range(6):
            for j in (-1, 0, 1):
                f.box(j*.9, 3.94+i*.105, .86, .16, .048, cap if j else iron, .05)
        f.box(4.38, 6.84, .43, .33, .28, iron, .105)
        f.panel(4.38, 6.88, .36, .14, stone, .28)
        for x in (-2.97, 2.97):
            f.panel(x, 12.48, .59, .4, iron)
            for j in range(4):
                f.panel(x, 12.52+j*.09, .56, .035, cap, .065)


def build(m):
    # Common base up to the Watts parapet. Share the west face with
    # 465 Greenwich, then return to the surveyed line at the court.
    m.prism([(W,-D),(E,-D),(E,D),(-5.13,D),(-5.13,.59),(W,.59)],
            0, 21.2, buff, cap=False)
    m.cap([(-5.13,22.115),(E,22.115),(E,D),(-5.13,D)],21.2,slate)
    # Partition the roof into the eight registered survey levels.
    front = [(W,-D),(E,-D),(E,-20.5),(1.37,-20.5),(-.88,-22.06),
             (-3.15,-22.06),(-3.15,-20.5),(W,-20.5)]
    m.prism(front, 21.2, 24.2, buff, "948981")
    m.prism([front[7],*front[6:1:-1],(E,-16.36),(W,-16.36)],
            21.2, 27.6, common, slate)
    m.prism([(W,-16.36),(E,-16.36),(E,3.23),(.15,3.23),(.15,-3.46),(W,-3.46)],
            21.2, 23.8, common, "827f79")
    m.prism([(W,-3.46),(.15,-3.46),(.15,12.0),(1.7,12.0),(1.7,13.2),
             (E,13.2),(E,22.115),(-5.13,22.115),(-5.13,.59),(W,.59)],
            21.2, 25.4, common, "d4cebf")
    m.prism([(.15,3.23),(E,3.23),(E,6.58),(.15,6.58)],21.2,28,cap,"d9d4c8")
    m.prism([(.15,6.58),(E,6.58),(E,10.04),(1.7,10.04),(1.7,12),(.15,12)],
            21.2,22.8,common,slate)
    m.prism([(1.7,10.04),(E,10.04),(E,13.2),(1.7,13.2)],21.2,28.6,cap,slate)
    street(m, False)
    street(m, True)
    glazing(m, m.wall((0,22.115),(-5,22.115)),21.48,2.7,range(7),6)
    glazing(m, m.wall((0,-16.36),(-5,-16.36)),24.05,2.92,range(7),7)
    for x in (-4.08,3.16):
        m.wall((0,-20.5),(5,-20.5)).panel(x,24.46,1.67 if x<0 else 3.24,2.56,glass("51636b"))
    # Terrace planting and the glazed doors beneath the projecting head.
    for x in (-4.08,3.16):
        f = m.wall((0,-20.5),(5,-20.5))
        width = 1.67 if x < 0 else 3.24
        for k in range(-1,2):
            f.box(x+k*width*.48,24.38,.07,.17,2.74,iron,.055)
        f.box(x,27.1,width+.08,.38,.11,cap,.09)
    for x in (-3.85,3.85):
        m.box(x,-24.6,24.2,.85,2.9,.48,cap)
        for i in range(4):
            m.box(x,-25.65+i*.71,24.68,.74,.67,.46+.07*(i%3),"62734a")
    # Roof garden, pale skylight curbs and service court.
    m.prism([(-4.8,5.7),(-.15,5.7),(-.15,13.6),(4.82,13.6),
             (4.82,19.45),(-4.8,19.45)],25.4,25.47,"617153")
    for x,y,z,w,d in [(-2.42,-.3,25.4,1.54,3),(-3,20.5,25.4,1.5,1.45),
                      (2.88,20.5,25.4,1.5,1.45),(-3.85,-10,23.8,1.25,6)]:
        m.box(x,y,z,w,d,.31,sash,top=glass("75909c"))
        if m.detail:
            for i in (-1,0,1):
                m.box(x,y+i*d/4,z+.31,w,.06,.055,sash)
    for x,y,z in [(1.4,-7,23.8),(2.7,-7,23.8),(3.95,-7,23.8),
                  (2,8,22.8),(3.3,8,22.8),(-2,24,21.2)]:
        m.box(x,y,z,1.06,1.44,.84,"aaa89d",top="c4c2b6")
        if m.detail:
            m.column(x,y,z+.84,.39,.08,iron,10)
    for end,z in [(-D,24.2),(D,21.2)]:
        m.box(0,end,z,10.24,.26,.11,stone)
    for y,z in [(-26.65,24.2),(-4.1,23.8),(26.62,21.2)]:
        m.box(0,y,z,10.12,.11,.19,iron)
        for i in range(-5,6):
            m.box(i,y,z+.19,.055,.055,.82,iron)
        m.box(0,y,z+1.01,10.08,.07,.065,iron)
    for x in (-4.9,4.9):
        m.box(x,-24.21,24.2,.19,4.7,.46,buff)
        m.box(x,24.44,21.2,.19,4.46,.46,buff)
    if m.detail:
        for i in range(11):
            m.box(-1.4,-13.55+i*.22,23.8,3.22,.19,.045,"ae9175")
        for y in (-14,-8.4,-3.7,3.8,12.6,19):
            m.box(E,y,12.75,.13,.31,8.41,common)
