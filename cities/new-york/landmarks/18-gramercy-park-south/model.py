from art import brick, ashlar, metal, glass, room_window, pavers

PLACE = dict(name="18 Gramercy Park South", group="building",
             at=[-73.98646623, 40.73748140], angle=-29.29685,
             replace=[[-.53, .74, 3, 3]], view=[0, 0, 28, 18.65, 60, -112])

# From the south tip around Irving Place to the park and back down the party wall.
plan = [(-5.420,-20.619), (-1.027,-20.618), (-1.027,-17.145),
        (6.511,-17.145), (6.51,-8.105), (1.725,-8.105),
        (1.725,-3.412), (6.51,-3.412), (6.51,4.918),
        (1.725,4.918), (1.725,9.537), (6.51,9.537),
        (6.51,18.637), (-5.421,18.637)]
clay = brick("ae7056")
trim = ashlar("ebd9bd")
sash = "e6dfcd"
iron = metal("38383b")
deck = pavers("c6bba7")


def build(m):
    m.prism(plan, 0, .64, ashlar("988b7e"), cap=False)
    m.prism(plan, .64, 51.1, clay, deck)
    walls = m.walls(plan)
    park = walls[12]
    ends = [walls[i] for i in (3, 7, 11)]

    def opening(w, s, z, width=1.12, height=1.91, frame=True):
        pane = room_window("52616a", *w.pt(s, z))
        if frame:
            w.panel(s, z-.085, width+.18, height+.17, sash, .045)
        w.panel(s, z, width, height, pane, .095)
        if m.detail and frame:
            w.panel(s, z+height*.48, width, .072, sash, .14)
            w.panel(s, z-.105, width+.29, .10, trim, .14)
            if width > .75:
                w.panel(s, z, .052, height, sash, .16)

    # A two-storey portico, eleven plain rows, paired piano bays and attic.
    for w in [park]+ends:
        c = w.length/2
        bays = [-4.16,-1.39,1.39,4.16] if w is park else [-2.4,-.58,.58,2.4]
        for i in range(16):
            z = [.99, 4.56][i] if i<2 else 7.86+(i-2)*3.062
            for j, dx in enumerate(bays):
                narrow = w is not park and j in (1,2)
                if i==0 and j in (1,2):
                    continue
                opening(w, c+dx, z+(.55 if narrow else 0),
                        .39 if narrow else 1.12, 1.32 if narrow else (2.39 if i==0 else 1.91))
                if m.detail and i==1 and not narrow:
                    w.panel(c+dx, 3.64, 1.32, .68, "884d3c")
                    w.panel(c+dx, 3.72, 1.16, .52, clay, .09)
        for z in (6.82, 40.78, 47.16):
            w.box(c,z,w.length,.28,.26,trim,.055)
            if m.detail:
                w.box(c,z+.24,w.length,.41,.1,sash,.10)
        for z,h in [(41.04,6.12)] + ([(.64,6.18)] if w is not park else []):
            for dx in ([-5.18,-3.12,3.12,5.18] if w is park else [-3.42,-1.41,1.41,3.42]):
                w.box(c+dx,z,.38,.20,h,trim,.04)
                if m.detail:
                    for t in [0,h-.41]:
                        w.box(c+dx,z+t,.51,.29,.4,trim,.07)

    for i in (2,4,5,6,8,9,10):
        w = walls[i]
        for row in range(14):
            for s in (w.length*.27,w.length*.73):
                opening(w,s,7.86+row*3.062,.94,1.91,m.detail)
    # South return and narrow projecting tail behind the lower adjoining roof.
    for row in range(14):
        z = 7.86 + row*3.062
        for s in (1.15, 3.19):
            opening(walls[0], s, z, .94, 1.91, m.detail)
        opening(walls[1], 1.74, z, .68, 1.65, m.detail)
        opening(walls[2], 1.58, z, .94, 1.91, m.detail)

    # Close the street mouths only at lobby height.
    for i in (5,9):
        y = sum(p[1] for p in plan[i:i+2])/2
        m.box(6.21,y,0,.56,4.70,5.53,clay)
        m.box(6.21,y,5.53,.64,4.70,.14,trim)
        m.box(6.21,y,5.66,.54,2.45,.38,clay)
        m.box(6.21,y,6.04,.61,2.53,.12,trim)
        m.box(6.51,y,4.42,.12,.74,.74,trim)
        opening(m.wall((6.5,y-1),(6.5,y+1)),1,.94,1.22,2.23)

    # Park entrance, pedestals, entablature and roof railing.
    c = park.length/2
    park.box(c,0,7.92,2.23,.53,"938577",1.09)
    park.box(c,0,3.6,1.0,.26,trim,2.7)
    park.panel(c,.51,2.86,3.15,trim)
    park.panel(c,.53,2.32,2.84,glass("383634"),.11)
    park.box(c,3.57,3.25,.43,.21,trim,.16)
    park.box(c,2.87,3.02,5.52,.34,metal("454050"),2.82)
    park.box(c,2.92,3.05,5.55,.055,sash,2.82)
    for dx in (-3.42,-2.13,2.13,3.42):
        x,y = park.xy(c+dx,1.68)
        m.box(x,y,.53,.78,.78,.49,"90877e")
        m.column(x,y,1.02,.28,5.35,sash,10 if m.detail else 6,upper=.226)
        if m.detail:
            for z in (1.02,5.99,6.23):
                m.column(x,y,z,.34,.14,trim,10)
    for z,width,h in [(6.32,7.76,.74),(7.06,8,.21)]:
        park.box(c,z,width,2.28,h,sash,1.11)
    for z in (7.34,8.13):
        park.box(c,z,7.73,.085,.08,iron,2.14)
    for i in range(11):
        s=c-3.8+i*.76
        park.box(s,7.27,.07,.07,.89,iron,2.14)
        if i<10 and m.detail:
            m.beam(park.pt(s,7.34,2.14),park.pt(s+.76,8.13,2.14),.033,iron,4)
    m.light(*park.pt(c,2.4,1),4,"ffce92")

    # Seven surveyed roof planes. Leave the long west firewall blind.
    def tier(x0,x1,y0,y1,z,top,paint=clay):
        m.box((x0+x1)/2,(y0+y1)/2,z,x1-x0,y1-y0,top-z,paint,
              top=deck,bottom=False)

    for a,b,z in [(-17.145,-8.105,51.5),(-3.412,4.918,52.1),(9.537,18.637,51.3)]:
        tier(1.725,6.51,a,b,51.1,z)
    tier(-5.42,1.725,14.18,18.637,51.1,51.3)
    tier(-5.42,1.725,-17.145,-8.105,51.1,55)
    tier(-5.42,1.725,4.918,14.18,51.1,54.5)
    tier(-5.42,1.725,-8.105,4.918,51.1,59.32)
    for y,sign in [(14.18,1),(-17.145,-1)]:
        w=m.wall((-1.85+sign*3.57,y),(-1.85-sign*3.57,y))
        for s in (1.4,3.57,5.74):
            opening(w,s,51.97,1.24,1.77)
    for a,b in [(-17.145,-8.105),(4.918,14.18)]:
        w=m.wall((1.725,a),(1.725,b))
        for s in (1.4,3.48,5.56,7.64):
            opening(w,s,52.29,1.08,1.77)
    for w,z in zip([park]+ends, [51.3,51.5,52.1,51.3]):
        w.box(w.length/2,z-.14,w.length,.39,.22,trim,-.11)
    for x in (-5.25,1.55):
        m.box(x,-1.59,59.32,.34,13,.44,clay)
    for y in (-7.94,4.75):
        m.box(-1.85,y,59.32,6.43,.32,.44,clay)
    tier(-4.46,-1.42,-7,-2.33,59.32,60.8,metal("dad5c7"))
    tier(-4.27,.48,.76,3.66,59.32,60.52,metal("85847f"))
    tier(-.98,.75,-4.48,-.32,59.32,60.1,"99968b")
    tier(-4.63,-2.26,-16.2,-12,55,56,"958979")
    tier(-4.82,.91,10.8,12.34,54.5,55.35,"98958f")
    if m.detail:
        for x in (-3.68,-2.21):
            for y in (-5.94,-3.62):
                m.column(x,y,60.73,.55,.07,iron,10)
        for i in range(7):
            m.box(-3.85+i*.64,2.22,60.52,.35,2.46,.05,iron)
        for y in (-6.16,-4.65,1.88,3.4):
            m.box(1.75,y,56.1,.08,1.16,1.7,iron)
            for j in range(6):
                m.box(1.81,y,56.19+j*.27,.08,1.17,.08,"958d81")
