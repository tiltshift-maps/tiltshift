"""Dreyfus, Kohn & Co. building. Local +X runs down Grand toward Mercer."""
from art import ashlar, glass, metal, room_window

PLACE = dict(name="35 Mercer Street", at=[-74.0017884, 40.72128731],
             group="building", angle=-32.8696, replace=[[0, 0, 3, 3]],
             frame=405, view=[6, 2.7, 11.5, 19.63, 41, -100])

X, Y = 18.331, 5.328
STONE = ashlar("d9bc94")
TRIM = "e7cda7"
IRON = "f7f3e7"
DARK = metal("393537")
RAIL = metal("736351")
SILLS = (6.12, 10.47, 14.45, 18.04)


def lofts(m, wall, grand):
    length = wall.length
    centers = ([1.65, 4.18] + [7.48 + i*3.1 for i in range(8)] +
               [length-4.18, length-1.65] if grand else
               [1.62, 4.06, 6.56, 9.02])
    for row, (z, h) in enumerate(zip(SILLS, (3.25, 2.98, 2.61, 2.12))):
        wall.box(length/2, z-.105, length, .16, .09, "987d61")
        for i, s in enumerate(centers):
            pane = room_window(("475863", "637482", "465463")[(i+row*2)%3],
                               *wall.pt(s, z))
            wall.panel(s, z-.02, 1.68, h+.2, TRIM, .04)
            wall.panel(s, z, 1.42, h, DARK, .075)
            wall.panel(s, z+.08, 1.26, h-.16, pane, .10)
            wall.panel(s, z+h*.5, 1.32, .085, DARK, .13)
            if m.detail:
                wall.panel(s, z+.08, .036, h-.16, DARK, .145)
                wall.box(s, z-.095, 1.81, .28, .13, "79634f", .09)
                for side in (-1, 1):
                    wall.box(s+side*.7, z-.24, .22, .18, .15, TRIM, .06)
                    wall.box(s+side*.78, z+.04, .13, .16, h+.095, TRIM, .065)
                if row in (0, 3):
                    for k in range(3):
                        wall.panel(s, z+.17+k*.13, 1.36, .034, DARK, .17)
                    for dx in (-.52, 0, .52):
                        wall.panel(s+dx, z, .04, .49, DARK, .18)
                if row == 1 and i == (3 if grand else 1):
                    wall.box(s, z+.035, .68, .54, .42, "d3d0c7", .29)
                    wall.panel(s, z+.11, .54, .26, DARK, .58)

    # The terminal pairs on Grand have their own rusticated piers.
    for s in ([.32, 5.62, length-5.62, length-.32] if grand else [.32, length-.32]):
        if m.detail:
            for j in range(31):
                wall.box(s, 5.4+j*.50, .64, .23, .455, TRIM, .04)
        else:
            wall.box(s, 5.4, .64, .22, 15.45, TRIM, .04)


def store(m, wall, grand):
    n = 12 if grand else 4
    step = (wall.length-.64)/n
    for i in range(n):
        s = .32+(i+.5)*step
        entry = i == (11 if grand else 0)
        sill = (.12 if grand else .54) if entry else 1.12
        width = step-.49
        assert width > .4 and 3.87 > sill
        wall.panel(s, sill, width, 3.87-sill, glass("26373f"), .055)
        wall.panel(s, 4.02, width, .59, glass("1f292f"), .055)
        wall.box(s, 3.87, step, .22, .15, IRON, .055)
        wall.panel(s, 4.02, .1, .59, IRON, .085)
        if entry:
            wall.panel(s, sill, .07, 3.87-sill, DARK, .105)
            if m.detail:
                for dx in (-.12, .12):
                    wall.box(s+dx, sill+.98, .045, .14, .48, "caa969", .12)
        elif m.detail:
            wall.box(s, 1.01, width+.06, .26, .11, IRON, .08)
            for dx in (-width/4, width/4):
                wall.panel(s+dx, .29, width/2-.10, .57, "d5d1c5", .04)
                wall.panel(s+dx, .34, width/2-.21, .47, IRON, .07)
    for i in range(n+1):
        s = .32+i*step
        if i in (0, n) or not m.detail:
            wall.box(s, 0, .58 if i in (0, n) else .4, .54, 4.65, IRON, .05)
        else:
            wall.box(s, 0, .54, .56, .48, IRON, .07)
            m.column(*wall.xy(s,.11), .48, .25, 3.8, IRON, 10, upper=.202)
            m.column(*wall.xy(s,.11), 4.28, .205, .23, IRON, 10, upper=.36)
            wall.box(s, 4.51, .74, .72, .14, IRON, .10)


def bands(m, w, grand):
    for z, depth, h, color in [(4.65,.38,.45,IRON), (5.1,.55,.2,"eee7da"),
                                (5.30,.65,.10,IRON), (20.85,.26,.17,TRIM),
                                (21.02,.4,.48,DARK), (21.5,.76,.23,"4d4138"),
                                (21.73,.82,.11,"917963")]:
        # One continuous L with the corner square owned by Mercer.
        extra = 0 if grand else depth
        w.box((w.length+extra)/2, z, w.length+extra, depth, h, color, depth/2)
    if m.detail:
        for n, z, depth, h, color in [(58 if grand else 17, 5.01,.50,.09,IRON),
                                       (46 if grand else 14,21.17,.72,.33,"ae9679")]:
            for i in range(n):
                w.box((i+.5)*w.length/n, z, .205, depth, h, color, depth/2)


def escape(m, w):
    mid = w.length/2
    def rod(x, z, d, xx, zz, dd, r=.035):
        m.beam(w.pt(mid+x, z, d), w.pt(mid+xx, zz, dd), r, RAIL, 4)
    for j, z in enumerate(SILLS):
        w.box(mid, z-.18, 5.36, 1.35, .13, RAIL, .675)
        w.box(mid, z+.92, 5.36, .08, .08, RAIL, 1.31)
        count = 28 if m.detail else 6
        for i in range(count+1):
            rod(-2.62+5.24*i/count, z-.07, 1.31, -2.62+5.24*i/count, z+.94, 1.31)
        for side in (-2.62, 2.62):
            rod(side,z+.96,0,side,z+.96,1.31)
            rod(side,z-1,0,side,z-.18,1.27,.06)
        if j:
            low = SILLS[j-1]
            for d in (.33,1.04):
                rod(-1.18,low-.06,d,1.18,z-.06,d,.085)
            if m.detail:
                for k in range(15):
                    f = k/15
                    w.box(mid-1.18+2.36*f, low+(z-low)*f-.06, .19,.79,.055,RAIL,.685)
        if j in (0,3):
            bottom, top = (3.8,z+.9) if not j else (z,22.68)
            for x in (-2.45,-1.82):
                rod(x,bottom,1.34,x,top,1.34,.045)
            for i in range(int((top-bottom)/.34)):
                rod(-2.45,bottom+i*.34,1.34,-1.82,bottom+i*.34,1.34)


def approach(m):
    for i in range(3):
        m.box(X+.84-i*.26,-3.82,i*.18,1.68-i*.52,2.62,.18,DARK)
    # Sloping ramp and paired railings along Mercer.
    for x in (X+.15, X+1.49):
        m.quad((x,-2.51,0),(x,5,0),(x,5,.05),(x,-2.51,.54),DARK)
        for i in range(6):
            m.box(x,-2.51+i*1.5,.50-i*.098,.065,.065,1.04,DARK)
        for h in (.98,.54):
            m.beam((x,-2.51,.54+h),(x,4.99,.05+h),.046,DARK,5)
    m.quad((X+.15,-2.51,.54),(X+1.49,-2.51,.54),
           (X+1.49,5,.05),(X+.15,5,.05),DARK)


def roof(m):
    for y in (-Y+.11,Y-.11):
        m.box(0,y,21.5,2*X,.22,.57,"73645d")
    for x in (-X+.11,X-.11):
        m.box(x,0,21.5,.22,2*Y-.44,.57,"73645d")
    m.box(10.93,-4.0,21.5,6.04,2.656,4.5,"ada191")
    m.box(10.93,-4.0,26,6.04,2.656,.2,"ded9cf")
    m.box(12,2.1,21.5,3.8,2.25,.32,"c6bfb2")
    m.box(12,2.1,21.82,3.55,2,.17,glass("889599"))
    if m.detail:
        for i in range(6):
            m.box(10.3+i*.68,2.1,21.98,.06,2.04,.065,"d2cabf")
        m.box(9.38,-2.64,21.5,1.17,.11,2.44,DARK)
        m.box(12.25,-2.64,23.91,1.59,.11,1.14,"645f57")
    for x,y,n in [(-1,-3.42,2),(-15.82,-2.59,3)]:
        m.box(x,y,21.50,2.56,n*1.27,.36,"484540")
        for i in range(n):
            for dx in (-.61,.61):
                cy = y+1.25*(i-(n-1)/2)
                m.box(x+dx,cy,21.86,1.1,1.1,.8,"c3beb1")
                if m.detail:
                    m.column(x+dx,cy,22.66,.39,.07,DARK,10)


def build(m):
    m.box(0,0,0,2*X,2*Y,4.65,"ede8db")
    m.box(0,0,4.65,2*X,2*Y,16.85,STONE,top="804d4a")
    for grand, w in enumerate((m.wall((X,-Y),(X,Y)), m.wall((X,Y),(-X,Y)))):
        store(m,w,grand)
        lofts(m,w,grand)
        bands(m,w,grand)
        if grand:
            escape(m,w)
    approach(m)
    roof(m)
