"""862 Broadway, viewed across the bend north of Union Square."""
from art import brick, glass, metal, room_window

N = (-10.25167, 5.43269)
S = (-9.61998, -2.49031)
SE = (7.88181, -5.34962)
NE = (11.85896, 1.82035)


def along(a, b, t):
    return tuple(x + t*(y-x) for x, y in zip(a, b))


# Re-register the roof break and intersect it with both surveyed party lines.
A = along(S, SE, .699)
B = along(N, NE, .639)
PLACE = dict(name="862 Broadway", at=[-73.98998864, 40.73725289], angle=0,
             group="building", view=[-7, 1, 8.4, 20.62, 64, 88],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[N, along(N, S, .125), along(NE, SE, .125), NE]])

stone = "e6d4b7"
light = "f6e7cc"
iron = metal("272c33")
red = brick("a15340")


def storefront(w, fine):
    c = w.length/2
    w.panel(c, 0, 7.94, 4.43, stone, .025)
    w.panel(c, 0, 7.27, 3.56, iron, .055)
    # Display, recessed pair of doors, sidelight and separate stair entrance.
    for i, (x, width) in enumerate(((1.72, 2.51), (3.65, .99), (4.71, .99),
                                    (5.79, .96), (6.94, 1.04))):
        sill = .13 if i in (1, 2, 4) else .39
        pane = room_window(("567483", "364753", "384e57", "637d85", "30424a")[i],
                           *w.pt(x, sill))
        w.panel(x, sill, width, 2.81-sill, pane, .085)
        w.panel(x, 2.94, width, .53, glass("627781"), .085)
        if fine:
            if i == 0:
                w.box(x-.46, .38, .052, .065, 2.46, iron, .11)
            if i in (1, 2, 4):
                w.box(x + (.39 if i == 1 else -.39), .94, .045, .09, .84,
                      metal("c9ac79"), .135)
            else:
                w.panel(x, .34, width, .05, "a3a09a", .12)
    for x in (.19, 7.76):
        w.box(x, 0, .35, .19, 3.56, stone, .08)
        if fine:
            for i in range(1, 9):
                w.panel(x, i*.4, .34, .024, "998975", .19)
    w.box(c, 3.53, 7.92, .23, .73, stone, .10)
    for z, h, d, col in [(3.65,.06,.29,light), (4.06,.1,.31,light),
                         (4.23,.12,.4,stone), (4.35,.1,.49,light)]:
        w.box(c,z,7.92,d,h,col,d/2)
    w.panel(c, 4.43, 6.49, 3.55, iron, .04)
    for i in range(3):
        x = c + (i-1)*2.12
        pane = room_window(("618092", "4c6878", "74909a")[i], *w.pt(x, 4.55))
        w.panel(x, 4.55, 2, 2.68, pane, .08)
        w.panel(x, 7.35, 2, .51, glass("456170"), .08)
        if fine:
            w.box(x, 4.52, .052, .07, 2.73, iron, .11)
            w.panel(x, 7.19, 2, .04, "97a4a4", .13)
    if fine:
        # Rail visible through the bottom of the tall shop windows.
        w.panel(c,4.88,6.27,.033,"788187",.16)
        for i in range(36):
            w.panel(c+(i-17.5)*.176,4.54,.018,.34,"737c81",.16)
    for side in (-1, 1):
        x = c + side*3.5
        w.box(x, 4.44, .48, .2, 3.56, stone, .08)
        if fine:
            for j in range(4):
                w.panel(x+(j-1.5)*.114,4.7,.036,2.96,"aa957d",.198)
            for z in (5.62, 6.65, 7.68):
                w.box(x,z,.49,.1,.17,light,.2)
    w.box(c,7.94,7.49,.26,.37,stone,.11)
    w.box(c,8.31,7.64,.52,.1,light,.24)
    if fine:
        for i in range(25):
            w.box(c+(i-12)*.3,8.03,.12,.19,.28,light,.29)
        for x in (c-1.06,c+1.06):
            w.box(x,7.87,.105,.21,.42,stone,.29)


def upper(w, fine):
    c = w.length/2
    for z, h in ((8.6,2.16), (12.37,1.65)):
        for i in range(3):
            x = c + (i-1)*2.67
            w.panel(x, z-.09, 1.26, h+.18, "543d34", .028)
            w.panel(x, z-.05, 1.14, h+.1, stone, .05)
            pane = room_window(("55707d","47606f","66808c")[i], *w.pt(x,z))
            w.panel(x, z, .98, h, pane, .08)
            w.panel(x, z+h*.48, 1.05, .076, light, .113)
            if fine:
                w.panel(x,z,.032,h,stone,.101)
            w.box(x,z-.15,1.34,.24,.14,stone,.08)
            w.box(x,z+h+.025,1.37,.22,.2,stone,.08)
            w.box(x,z+h+.225,1.64,.39,.11,light,.15)
            if fine:
                w.box(x,z+h+.15,1.51,.3,.08,"c8b49b",.12)
    # Corbelled brick lattice below the three raised parapet sections.
    for z in (14.94,15.55):
        w.box(c,z,7.87,.15,.13,brick("8f4236"),.05)
    if fine:
        for i in range(15):
            x = c + (i-7)*.513
            for z, dx in ((15.07,0),(15.23,.125),(15.39,0)):
                for s in (-1,1) if dx else (0,):
                    w.box(x+s*dx,z,.164,.15,.14,"ba664b",.09)
    w.box(c,16.24,7.94,.29,.06,metal("594944"),-.12)
    for x, width in ((.61,1.21),(c,1.8),(7.34,1.19)):
        w.box(x,16.3,width,.25,.15,red,-.12)
        w.box(x,16.45,width,.29,.05,metal("594944"),-.12)


def build(m):
    m.prism([N,S,A,B], 0, 15.88, red, "938f86")
    m.prism([A,SE,NE,B], 0, 6.12, brick("855143"), "777872")
    for ring, z, h in (([N,S,A,B],15.88,.36), ([A,SE,NE,B],6.12,.18)):
        for w in m.walls(ring):
            if w.a == N:
                w.box(w.length/2,z,7.94,.24,h,red,-.12,top=False)
                continue
            w.box(w.length/2,z,.999*w.length,.16,h,"996451",-.08,top="c3b8a5")
    front = m.wall(N,S)
    storefront(front,m.detail)
    upper(front,m.detail)
    back = m.wall(A,B)
    for z in (8.62,12.33):
        for i in range(3):
            x = 1.42+i*2.42
            back.panel(x,z,1.21,2.02,"493e37")
            back.panel(x,z+.08,1.04,1.85,room_window("50636a",*back.pt(x,z)),.064)
            back.box(x,z-.09,1.34,.21,.1,"b9aa96",.07)
            if m.detail:
                back.panel(x,z+.99,1.1,.06,"b5afa2",.094)
    # Low service fittings within the roof envelopes.
    side = m.wall(S,A)
    for x, y, width, depth in ((7.9,1.5,2.35,1.16),(10.3,4.8,1.1,1.24)):
        side.box(x,15.88,width,depth,.12,"524f49",-y)
        side.box(x,16,width-.2,depth-.2,.39,metal("adafa8"),-y)
        if m.detail:
            for k in range(6):
                side.box(x,16.39,width-.42,.055,.025,"545b58",-y+.105*(k-2.5))
