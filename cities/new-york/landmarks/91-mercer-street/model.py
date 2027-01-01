"""91–93 Mercer. The street is at positive X in the building frame."""
from art import brick, glass, metal, room_window

PLACE = dict(name="91–93 Mercer Street", at=[-74.00007018, 40.72324153],
             angle=-32.738546, group="building", view=[6, 0, 20, 19.63, 35, -77],
             replace=[[0, 0, 3, 3]], buildingCut=[
                 [(-5.12, 6.9), (13.841, 6.9), (13.841, 7.66), (-5.12, 7.66)]])

cream = "eadbc1"
shade = "b39b7d"
iron = metal("343039")
trim = metal("544d49")
coping = metal("9e998d")
R = 26.4
sills = [6.15, 10.55, 14.61, 18.67, 22.82]


def build(m):
    corners = [(-13.841, -7.66), (13.845, -7.66),
               (13.842, 7.6604), (-13.8445, 7.6604)]
    m.prism(corners, 0, R, brick("a7755c"), cap="d7cebb")
    south, front, north, back = m.walls(corners)
    front.panel(7.66, 0, 15.32, R, brick("dec6a1"), .025)
    front.panel(7.66, 0, 15.32, 9.72, cream, .055)
    storefront(m, front)
    for floor, z in enumerate(sills):
        for i in range(5):
            x = 7.66 + (i-2)*2.78
            h = [2.92, 2.71, 2.71, 2.71, 2.3][floor]
            sash(m, front, x, z, 1.39, h, True)
            if floor == 0 and i in (0, 4):
                pediment(m, front, x, z+h)
            elif m.detail and floor in (1, 2, 3):
                front.box(x, z+h+.1, .31, .24, .33, cream, .1)
            sash(m, back, x, z, 1.23, h-.26)
        if floor:
            for x in (4.4, 7.1, 20.6, 23.3):
                sash(m, south, x, z, 1.04, 2.12)
    for z, depth, h, paint in [(5.25,.38,.21,shade),(5.46,.54,.22,cream),
                               (9.62,.32,.18,cream),(22.11,.43,.23,cream),
                               (25.47,.45,.23,shade),(25.7,.7,.57,trim),
                               (26.27,1.38,.27,iron),(26.54,1.53,.13,coping)]:
        front.box(7.66,z,15.29,depth,h,paint,depth/2-.04)
    if m.detail:
        for x in (.37, 14.95):
            front.box(x, 5.68, .68, .24, 19.79, cream, .075)
            for j in range(8):
                front.box(x, 5.71+j*.48, .8, .35, .43, "dfcdb1", .13)
        for j in range(23):
            x = .4+j*.66
            front.box(x,25.78,.23,1.07,.49,metal("736962"),.55)
            front.box(x,25.97,.31,.46,.28,coping,1.01)
        for j in range(44):
            front.box(.35+j*.34,22.0,.16,.28,.11,shade,.17)
    escape(m, front)
    roof(m)


def sash(m, wall, x, z, w, h, ornate=False):
    pane = room_window("52616a", *wall.pt(x,z))
    wall.panel(x,z-.08,w+.2,h+.18,iron,.095)
    wall.panel(x,z,w,h,pane,.128)
    if ornate or m.detail:
        wall.box(x,z-.21,w+.43,.36,.14,cream if ornate else shade,.13)
        wall.panel(x,z+h*.51,w,.089,trim,.16)
    if m.detail:
        wall.box(x,z+h+.1,w+.3,.24,.14,shade if ornate else "85533f",.08)
        for side in (-1,1):
            wall.box(x+side*(w/2+.15),z-.07,.11,.19,h+.17,
                     "efdfc4" if ornate else "925e4b",.075)
        wall.panel(x,z,w,.075,trim,.16)


def pediment(m, f, x, z):
    f.box(x,z+.04,2.46,.48,.16,shade,.2)
    m.tri(f.pt(x-1.22,z+.2,.32),f.pt(x+1.22,z+.2,.32),
          f.pt(x,z+.79,.32),cream)
    for side in (-1,1):
        a=x+side*.95
        m.beam(f.pt(x,z+.81,.38),f.pt(x+side*1.28,z+.19,.38),.107,cream,5)
        f.box(a,z-3.06,.25,.39,3.1,"e6d2b0",.19)
        if m.detail:
            for y in (z-.45,z-3.06):
                f.box(a,y,.43,.56,.34,cream,.2)
            m.beam(f.pt(a,z-.29,.51),f.pt(a,z-.29,.59),.135,shade,8)


def storefront(m, f):
    f.panel(7.66,.08,8.64,5.14,iron,.11)
    for x in (1.88,13.44,7.66):
        width = 1.61 if x==7.66 else 1.92
        frame = iron if x==7.66 else metal("2e4340")
        f.box(x,.02,width+.25,.34,.17,shade,.24)
        f.panel(x,.19,width+.15,4.08,frame,.14)
        f.panel(x,3.14,width-.1,1.0,glass("556566"),.17)
        for s in (-1,1):
            a=x+s*width/4
            if x!=1.88:
                f.panel(a,1,width/2-.16,1.95,glass("405256"),.182)
            if m.detail:
                f.panel(a,.38,width/2-.16,.44,trim,.19)
                f.panel(a-s*.29,1.14,.047,.45,coping,.22)
        f.box(x,.2,.074,.12,3.97,trim,.164)
        if x!=7.66:
            f.box(x,4.27,2.39,.35,.65,"d4bea0",.135)
            f.box(x,4.18,.41,.53,.86,cream,.2)
    for x in (4.99,10.33):
        f.panel(x,1.01,2.85,2.02,glass("6b7271"),.15)
        for j in (-1,0,1):
            f.panel(x+j*.96,3.19,.86,.93,glass("52616a"),.15)
        if m.detail:
            for j in range(17):
                f.panel(x+(j-8)*.16,.25,.038,.56,trim,.2)
            for z in (.85,3.05,4.17):
                f.box(x,z,2.98,.23,.088,trim,.19)
    for x in (.46,3.24,12.08,14.86):
        f.box(x,0,.74,.43,5.22,"cfbda6",.16)
        if m.detail:
            for j in range(8):
                f.box(x,.07+j*.52,.78,.52,.47,cream,.21)
        for z,w,h in ((4.18,.93,.23),(4.41,.81,.51),(4.92,1.02,.24)):
            f.box(x,z,w,.61,h,cream,.22)
    for x in (6.68,8.64):
        f.box(x,.1,.24,.34,4.98,iron,.17)
        if m.detail:
            for z in (.14,1.8,4.29,4.76):
                f.box(x,z,.32,.44,.19,trim,.19)


def escape(m,f):
    rail = metal("494449")
    levels = [5.69,10.07,14.14,18.2,22.37]
    def p(x,z,d=1.25):
        return f.pt(x,z,d)
    for i,z in enumerate(levels):
        f.box(6.57,z,6.24,1.25,.105,iron,.67)
        f.box(6.57,z+1.03,6.24,.08,.08,rail,1.26)
        for j in range(33 if m.detail else 9):
            x=3.48+j*6.18/(32 if m.detail else 8)
            f.box(x,z+.1,.043,.05,.93,rail,1.26)
        for x in (3.48,9.66):
            f.box(x,z+1,.067,1.24,.07,rail,.65)
            if m.detail:
                m.beam(p(x,z-.62,.09),p(x,z,1.19),.053,iron,4)
        if i:
            b=levels[i-1]
            for d in (.52,1.12):
                m.beam(p(8.25,b,d),p(5.29,z,d),.091,rail,4)
                if m.detail:
                    m.beam(p(8.25,b+.86,d),p(5.29,z+.86,d),.036,rail,4)
            if m.detail:
                for j in range(1,16):
                    f.box(8.25-2.96*j/16,b+(z-b)*j/16,.24,.65,.055,iron,.82)
    for x in (3.54,4.18):
        f.box(x,5.7,.07,.07,21.6,iron,1.34)
    if m.detail:
        for j in range(57):
            f.box(3.86,5.79+j*.38,.64,.055,.043,rail,1.34)


def roof(m):
    for y in (-7.55,7.55):
        m.box(0,y,R,27.68,.21,.35,coping)
    m.box(-13.73,0,R,.21,15,.35,coping)
    # Recessed triangular well inside the tall rear screen.
    rim=[(-13.84,1.22),(-11.77,-.41),(-6.81,5.97),(-8.71,7.66),(-13.84,7.66)]
    m.prism(rim,R,27.6,brick("99664e"),cap="565050")
    for w in m.walls(rim):
        w.box(w.length/2,27.6,w.length,.32,4.3,brick("96644d"),-.16)
    m.box(-10.94,4.99,27.6,2.18,1.37,.9,coping)
    m.box(-10.94,4.99,28.5,1.83,1.04,.1,"605c58")
    # Paired central roof lights and a smaller bank by the north wall.
    for x,y,w,d in ((-1.5,-1,2.3,4.13),(1.6,5.76,1.6,1.45),(4.05,5.76,2.02,1.86)):
        m.box(x,y,R,w,d,.39,trim)
        m.box(x,y,R+.39,w-.18,d-.18,.1,glass("68747a"))
        if m.detail:
            for j in (-1,0,1):
                m.box(x,y+j*d/4,R+.49,w,.075,.08,coping)
            m.box(x,y,R+.49,.075,d,.1,coping)
    m.box(12.16,-6.04,R,2.18,2.33,2.52,brick("a37f65"))
    m.box(12.16,-6.04,R+2.52,2.35,2.5,.16,coping)
    m.box(12.16,-6.04,R+2.68,1.42,1.6,.11,trim)
    if m.detail:
        for x,y in ((3,-3.5),(-4,4),(-5.1,3.9),(6,2)):
            m.column(x,y,R,.13,.71,trim,6)
            m.column(x,y,R+.71,.21,.09,coping,6)
