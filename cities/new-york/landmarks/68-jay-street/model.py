"""Grand Union's successive factories. Local south is Front Street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="68 Jay Street", group="building",
             at=[-73.98715295, 40.70279571], angle=-2.563,
             replace=[[0, 0, 5, 5]], frame=405, view=[2, 1, 18, 18.37, 52, -119])

X, Y = 31.401, 30.575
old = brick("a96149")
red = brick("a75540")
tea = brick("b7674d")
shadow = "613830"
stone = "d4b59b"
iron = metal("493e39")


def elevation(m, a, b, count, floors, height, street, base, broad=()):
    w = m.wall(a, b)
    span = w.length / count
    step = (height - 5.15) / (floors - 1)
    # Cornice and continuous sill courses turn the stepped corners.
    w.box(w.length/2, height-.39, w.length, .53, .29, base, .04)
    for row in ((2, 8) if floors == 10 else (1, 4)):
        z = 4.45 + (row-1)*step
        w.panel(w.length/2, z-.22, w.length, .16, stone, .235)
        if m.detail:
            w.box(w.length/2, z-.36, w.length-.06, .42, .14, shadow, .06)
    if m.detail:
        w.box(w.length/2, height-.72, w.length-.04, .44, .14, shadow, .02)
        w.panel(w.length/2, height-.14, w.length, .11, stone, .32)
    for i in range(count+1):
        width = .69 if floors == 10 else .52
        t = min(w.length-width/2, max(width/2, i*span))
        w.box(t, 0, width, .26, height-.39, base, .055, top=False)
        if m.detail:
            for z in (height-.97, 4.45+(1 if floors == 10 else 3)*step-.92):
                w.panel(t, z, width-.12, .47, shadow, .21)
                for f in (-.26, 0, .26):
                    w.panel(t+width*f, z+.02, .065, .43, "c17c58", .25)

    for i in range(count):
        t = (i+.5)*span
        large = i in broad
        for row in range(1, floors):
            z = 4.45 + (row-1)*step
            h = step*.665
            wide = large or (street == "Front middle" and row == 1 and i == 1)
            dx = span*.22
            size = span*(.702 if wide else .265)
            for j, u in enumerate([t] if wide else [t-dx, t+dx]):
                tint = ("465964", "536775", "657884", "394e5b")[(row*3+i*7+j)%4]
                pane = room_window(tint, *w.pt(u, z))
                w.panel(u, z, size, h, pane, .064)
                if not m.detail:
                    continue
                w.panel(u, z-.04, size+.17, h+.1, shadow, .028)
                w.panel(u, z+h*.49, size, .077, iron, .101)
                w.panel(u, z-.125, size+.24, .135, stone, .116)
                if wide:
                    frame = "813c2e" if i == count-2 else iron
                    w.panel(u, z, .14, h, frame, .135)
                    w.panel(u, z+h+.055, size+.22, .2, stone, .123)
                    for f in (-.25, .25):
                        w.panel(u+size*f, z, .066, h, frame, .122)
                    if row == 4 or i >= count-2:
                        for f in (.23, .76):
                            w.panel(u, z+h*f, size, .055, frame, .11)
                else:
                    # Low segmental head and two raking courses of projecting brick.
                    top = z+h
                    m.tri(w.pt(u-size/2, top, .064), w.pt(u+size/2, top, .064),
                                w.pt(u, top+.145, .064), pane)
                    for side in (-1, 1):
                        edge = u+side*(size/2+.1)
                        l, r = sorted((u, edge))
                        p, q = (top, top+.145) if side < 0 else (top+.145, top)
                        m.quad(w.pt(l, p, .13), w.pt(r, q, .13),
                               w.pt(r, q+.17, .13), w.pt(l, p+.17, .13), "783e30")
                if (17*i+row*3+j) % 31 == 0:
                    w.box(u, z+.04, .76, .46, .47, "aeada4", .19)
                    w.panel(u, z+.12, .58, .29, iron, .427)
            if m.detail and not wide:
                w.panel(t, z-.28, .18, .18, iron, .093)
                if row == 5:
                    w.panel(t, z+h+.43, span-.94, .23, "8c4737", .085)

        entrance = street == "Jay" and i == 6
        freight = street == "Jay north" and i == 0
        dock = ((street == "Pearl" and i in (1, 3, 5, 11, 12, 13))
                or (street == "Jay" and i in (4, 5))
                or (street == "Water west" and i == 2))
        width = span-.99
        if dock or freight:
            w.panel(t, .02, width, 3.48, "ac4934" if freight else metal("605957"), .065)
            if m.detail:
                if freight:
                    w.panel(t, .02, .07, 3.48, shadow, .102)
                else:
                    for n in range(9):
                        w.panel(t, .26+n*.355, width, .051, iron, .095)
                w.box(t, 3.52, width+.24, .67, .21, red if freight else iron, .24)
        else:
            sill = .77 if street == "Pearl" else .12
            w.panel(t, sill, width, 3.48-sill, room_window("364854", *w.pt(t, sill)), .055)
            if m.detail:
                for f in (-.31, 0, .31):
                    w.panel(t+width*f, sill, .099, 3.48-sill, iron, .095)
                w.panel(t, 2.63, width, .12, iron, .126)
                w.panel(t, 3.47, width+.11, .39, "523b30" if i%2 else iron, .104)
                if street in ("Jay north", "Front middle", "Front east") and i%2:
                    w.box(t, 3.25, width+.1, .96, .2, iron, .435)
        if entrance:
            for side in (-1, 1):
                w.box(t+side*(width/2-.15), 0, .4, .49, 4.09, stone, .17)
            w.box(t, 2.73, width-.39, .41, 1.31, "824838", .145)


def build(m):
    # Shared datum, then the three taller expansions. Registered roof breaks
    # are rounded locally after translating the roof survey onto the block.
    m.box(0, 0, 0, 2*X, 2*Y, 24.1, old, top="605856", bottom=False)
    m.prism([(-.27,-Y), (15.49,-Y), (15.49,-4.61), (10.43,-4.61),
             (10.43,-1.4), (-.27,-1.4)], 24.1, 29.9, red, "544e50")
    m.prism([(15.49,.44), (20.55,.44), (20.55,5.41), (X,5.41),
             (X,Y), (15.49,Y)], 24.1, 30.4, red, "635c5b")
    high = [(15.49,-Y), (X,-Y), (X,5.41), (20.55,5.41), (20.55,.44), (15.49,.44)]
    m.prism(high, 24.1, 37.6, tea, "a59582")
    elevation(m, (-X,-Y), (-.27,-Y), 7, 6, 24.1, "Front west", old)
    elevation(m, (-.27,-Y), (15.49,-Y), 3, 8, 29.9, "Front middle", red)
    elevation(m, (15.49,-Y), (X,-Y), 3, 10, 37.6, "Front east", tea, (1,))
    elevation(m, (X,-Y), (X,5.41), 7, 10, 37.6, "Jay", tea, range(1,7))
    elevation(m, (X,5.41), (X,Y), 7, 8, 30.4, "Jay north", red)
    elevation(m, (X,Y), (15.49,Y), 3, 8, 30.4, "Water east", red)
    elevation(m, (15.49,Y), (-.27,Y), 3, 6, 24.1, "Water middle", old)
    elevation(m, (-.27,Y), (-X,Y), 7, 6, 24.1, "Water west", old)
    elevation(m, (-X,Y), (-X,-Y), 14, 6, 24.1, "Pearl", old)

    # Upper returns visible above the older warehouses.
    for a,b,z,n in [((15.49,.44),(15.49,-Y),30.5,6),
                    ((X,5.41),(20.55,5.41),30.5,3),
                    ((-.27,-1.4),(-.27,-Y),24.6,6)]:
        wall = m.wall(a,b)
        for i in range(n):
            t = (i+.5)*wall.length/n
            for floor in (0,1):
                sill = z+.32+floor*3.07
                wall.panel(t, sill, 1.48, 1.96, room_window("465862", *wall.pt(t,sill)), .07)

    def house(x,y,z,w,d,h):
        m.box(x,y,z,w,d,h-z,red,top="ac7055",bottom=False)
        if m.detail:
            m.box(x,y,h-.23,w+.23,d+.23,.17,iron)
            m.box(x,y-d/2,z+.27,min(w*.53,1.6),.15,(h-z)*.61,iron)

    house(13.81,-26.79,29.9,3.32,7.48,33.1)
    house(26.7,-6,37.6,3.89,4.94,42.4)
    house(29.98,-6,37.6,2.67,4.94,40.8)
    house(-25.86,-23,24.1,3.57,4.36,28)
    house(-29.63,-22.8,24.1,3.53,3.06,28)
    house(-29.42,1.85,24.1,3.83,3,26.4)
    house(-14.92,10.68,24.1,3.18,3.56,26.2)
    house(-1.68,-4.7,24.1,2.53,6.54,26)
    house(-1.76,21.98,24.1,3.25,8.35,27.1)
    house(2.5,19,24.1,5.22,5.74,27.1)
    house(10,24,24.1,4.3,6,26.7)
    # Tall vent at the junction of the two Jay roofs.
    m.column(13.58,-2.45,24.1,1.16,15.9,brick("855340"),12)
    m.column(13.58,-2.45,40,1.33,.52,shadow,12,cap="352f30")
    for y in (15,19):
        m.box(23.5,y,30.4,2,2.7,.32,iron,top=glass("84949a"),bottom=False)
    for x,y,w,d in [(-16,-16,29,8),(-16,5,29,7),(-7,-6,9,6),(6,7,10,13)]:
        m.box(x,y,24.1,w,d,.11,"928881",bottom=False)
        if m.detail:
            for j in range(1, int(w/1.7)):
                m.box(x-w/2+j*1.7,y,24.21,.055,d,.026,"72675f",bottom=False)
    # Low coping on the two visible terrace edges and stepped inner returns.
    for x,y,z,w,d in [(15.66,-15,37.6,.32,30.8),(23.45,-30.38,37.6,15.9,.29),
                      (31.2,-19.5,37.6,.29,21),(31.2,1,37.6,.29,8.5),(15.71,15.56,30.4,.31,29.5),
                      (31.2,18,30.4,.29,25),(23.45,30.39,30.4,15.9,.29),
                      (-.08,-15.8,29.9,.29,28.4),(-8,30.39,24.1,46.55,.29),
                      (-31.21,17.15,24.1,.29,26),(-31.21,-10.5,24.1,.29,20),(-31.21,-27.5,24.1,.29,5),(-15.85,-30.39,24.1,30.7,.29)]:
        m.box(x,y,z,w,d,.39,red,top="a78170",bottom=False)
    for x in (18.6,28):
        for u in (-1.85,1.85):
            for v in (-3,3):
                m.box(x+u,-24+v,37.6,.22,.22,2.52,iron,bottom=False)
            m.box(x+u,-24,40.12,.25,6.65,.24,iron)
        for i in range(9 if m.detail else 5):
            m.box(x,-27.2+i*(.8 if m.detail else 1.6),40.36,4.45,.18,.19,"82533f")
