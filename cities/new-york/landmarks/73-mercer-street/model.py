"""Mercer Street, paired three-bay iron fronts over a single loft block."""
from art import brick, glass, metal, room_window, standing_seam

PLACE = dict(name="73–77 Mercer Street", at=[-74.00046378, 40.72278179],
             angle=57.362, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -4.5, 17.7, 19.78, 43, -68], detail=52)

PLAN = [(-7.678,-13.173), (7.59,-13.171), (7.666,9.356), (7.678,13.173),
        (-7.589,13.171), (-7.641,-2.039), (-7.677,-12.953)]
IVORY, EDGE, SHADE = "eee8d9", "fffaeb", "c1baac"
SASH = "51453e"
F = -13.172
ROOF = 27.13


def build(m):
    m.prism(PLAN, 0, ROOF, brick("956754"), cap="d2d0c6")
    # Castings stand proud of the sash plane. The middle post is doubled.
    def block(x, z, w, h, depth, paint, out=0):
        m.box(x-.044, F-out-depth/2, z, w, depth, h, paint)

    def sheet(x, z, w, h, paint, out):
        l, r, y = x-.044-w/2, x-.044+w/2, F-out
        m.quad((l,y,z),(r,y,z),(r,y,z+h),(l,y,z+h),paint)

    bays = [-6.19,-3.76,-1.33,1.33,3.76,6.19]
    posts = [-7.43,-4.975,-2.545,0,2.545,4.975,7.43]
    levels = [0,5.52,10.21,14.65,18.9,22.88,26.56]
    sheet(0,0,15.25,ROOF,IVORY,.025)
    for i,(z,end) in enumerate(zip(levels,levels[1:])):
        sill = z+.56 if i else .51
        head = end-(.81 if i else .68)
        h = head-sill
        block(0,end-.25,15.26,.25,.46,IVORY)
        if m.detail:
            block(0,end-.36,15.24,.11,.38,SHADE)
            block(0,end-.08,15.26,.09,.55,EDGE)
        for j,x in enumerate(posts):
            if j%3==0:
                w = .57 if j==3 else .38
                block(x,z,w,end-z-.25,.365,IVORY)
                if m.detail:
                    block(x,z+.58,w*.56,end-z-1.35,.045,SHADE,.37)
                    block(x,z+.62,w*.39,end-z-1.45,.05,IVORY,.42)
                    block(x,end-.52,w,.5,.57,EDGE)
            elif m.detail:
                r = .18 if i else .235
                m.lathe(x-.044,F-.245,[(r+.057,sill),(r+.057,sill+.09),
                        (r,sill+.16),(r-.03,head-.27),(r+.02,head-.22),
                        (r+.08,head-.07),(r+.08,head)],IVORY,8)
            else:
                block(x,sill,.35,h,.39,IVORY)
            block(x,z,.39 if j%3 else (.68 if j==3 else .4),sill-z,.43,IVORY)
        for k,x in enumerate(bays):
            pane = room_window(("54707c","657e89","465967")[(i+2*k)%3],x,F,sill)
            if i:
                sheet(x,sill-.04,2.12,h+.13,SASH,.06)
                sheet(x,sill,1.97,h,pane,.095)
                block(x,sill-.105,2.16,.105,.335,EDGE)
                if m.detail:
                    sheet(x,sill,.045,h,SASH,.135)
                    sheet(x,sill+h*.48,1.98,.08,SASH,.14)
                    # Successive shoulders round into the shallow molded lintel.
                    for side in (-1,1):
                        for d,t in ((0,.055),(.055,.12),(.135,.235)):
                            block(x+side*(1.065-t/2),head-.215+d,t,.09,.27,IVORY)
                    block(x,head,2.19,.12,.31,SHADE)
                    block(x,head+.12,2.26,.125,.37,EDGE)
            else:
                door = k in (0,3,5)
                block(x,.12,2.08,head-.12,.08,"776554")
                sheet(x,4.03,1.82,.62,glass("354751"),.12)
                if door:
                    for s in (-1,1):
                        sheet(x+s*.475,1.32,.75,2.52,pane,.125)
                        if m.detail:
                            sheet(x+s*.475,.72,.72,.44,SASH,.12)
                            block(x+s*.12,1.4,.046,.42,.08,"ceab69",.14)
                    for step in range(3):
                        block(x,step*.17,1.98,.17,.91-step*.245,"958677")
                    if m.detail:
                        for s in (-.94,.94):
                            m.beam((x+s-.044,F-.85,.17),(x+s-.044,F-.85,.97),.028,SASH)
                            m.beam((x+s-.044,F-.85,.97),(x+s-.044,F-.16,1.36),.035,SASH)
                else:
                    sheet(x,1.36,1.89,2.49,pane,.12)
                    block(x,1.23,2.04,.13,.25,"aa9781")
                    if m.detail:
                        for s in (-.68,-.225,.225,.68):
                            sheet(x+s,.56,.375,.54,SASH,.12)

    block(0,26.56,15.26,1.07,.43,IVORY)
    block(0,27.46,15.26,.22,.95,EDGE)
    block(0,27.68,15.26,.13,1.04,"bdb5a3")
    for x in posts:
        block(x,26.46,.35,1.04,.77,IVORY)
        if m.detail:
            block(x,26.74,.24,.36,.84,SHADE)
            block(x,27.12,.39,.26,.92,EDGE)
    if m.detail:
        for l,r in zip(posts,posts[1:]):
            for t in (1/3,2/3):
                block(l+(r-l)*t,27,.21,.46,.75,EDGE)

    # Court elevation, simpler brick openings.
    for i,z in enumerate(levels[:-1]):
        for x in (-6,-3.8,-1.6,1.6,3.8,6):
            h = levels[i+1]-z-1.53
            paint = room_window("526570",x,13.21,z+.85+h/2)
            m.quad((x+.68,13.21,z+.85),(x-.68,13.21,z+.85),
                   (x-.68,13.21,z+.85+h),(x+.68,13.21,z+.85+h),paint)
            if m.detail:
                m.box(x,13.26,z+.72,1.63,.21,.13,SHADE)
                m.box(x,13.25,z+.85+h/2,1.4,.06,.07,SASH)
    roofscape(m)


def roofscape(m):
    zinc = metal("827e74")
    for s in (-1,1):
        m.box(s*7.48,(-1.21 if s>0 else 0),ROOF,.2,(23.87 if s>0 else 25.98),.51,"ad9581",-.0034,top=IVORY)
    m.box(-3.8,13,ROOF,7.55,.27,.5,IVORY)
    # Registered roof faces, relative to the footprint roof datum.
    core = [(.49,-3.18),(5.32,-3.20),(5.30,.19),(3.03,.15),(3.03,4.08),(.50,4.10)]
    m.prism(core,ROOF,31.83,standing_seam("969892"),cap="c7c4b8")
    m.box(3.83,11.94,ROOF,7.6,2.44,4,brick("937562"),top="807d78")
    m.box(-.68,1.36,ROOF,2.04,2.6,1.24,zinc,top="524e46")
    m.box(0,-11.05,ROOF,14.62,3.57,.18,"c6b399")
    # Long roof lantern parallel to the cornice.
    m.box(0,-7.21,ROOF,11.65,3.42,.54,zinc)
    for s in (-1,1):
        y = -7.21+s*1.7
        a,b,c,d = (-5.8,y,27.67),(5.8,y,27.67),(5.8,-7.21,28.61),(-5.8,-7.21,28.61)
        m.quad(*( (a,b,c,d) if s<0 else (d,c,b,a) ),glass("91a6a8"))
        m.tri((s*5.8,-8.91,27.67),(s*5.8,-5.51,27.67),(s*5.8,-7.21,28.61),zinc)
        if m.detail:
            for j in range(-6,7):
                m.beam((j*.966,y,27.69),(j*.966,-7.21,28.64),.055,SASH,4)
    m.box(0,-7.21,28.58,11.75,.15,.14,zinc)
    for x,y in [(6.34,6.2),(6.34,8),(-6.38,-3.6),(-4.83,8.92)]:
        m.box(x,y,ROOF,1.21,1.47,1.15,"afaca3")
        if m.detail:
            m.column(x,y,28.28,.44,.075,SASH,10)
            m.column(x,y,28.355,.13,.055,SHADE,8)
    if m.detail:
        for j in range(16):
            m.box(j*.88-6.6,-11.05,27.31,.026,3.54,.02,"9f907f")
        for y in (-2.15,2.89):
            m.box(.45,y,27.25,.14,1.15,2.35,SASH)
        for x in (1.7,3.8,5.9):
            m.box(x,10.69,28,1.31,.12,2.07,glass("44525b"))
