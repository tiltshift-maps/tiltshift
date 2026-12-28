"""London Clay Townhouse, looking toward the block interior from East 22nd."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="London Clay Townhouse", at=[-73.98799584, 40.73977944],
             group="building", angle=-29.43, frame=365, view=[.3, 8, 10, 20.9, 37, -155],
             replace=[[0, 0, 2, 3]], detail=52)


def build(m):
    stone = ashlar("c9b6a4")
    side = brick("a5806d")
    wine, edge, recess = metal("733642"), metal("904c50"), "452830"
    iron, cap = metal("313235"), metal("555454")
    wood = "b48768"
    box = m.box
    # Maintain the survey front corners. Return behind the east jamb to No. 34.
    main = [(-3.915,-8.62), (4.958,-8.62), (4.969,11.38),
            (4.425,11.38), (4.425,11.92), (-3.855,11.92),
            (-3.89,11.92)]
    m.prism(main, 0, 18, side, "87817b")
    m.prism([(-3.86,-15.14),(-.235,-15.14),(-.235,-8.62),(-3.915,-8.62)],
            0, 5.8, side, "afa395")
    front = m.wall((4.425,11.92),(-3.855,11.92))
    front.panel(4.14, 0, 8.28, 8, wine, .025)
    front.panel(4.14, 8, 8.28, 10, stone, .025)

    def band(z, h, depth, tint):
        front.box(4.14, z, 8.28, depth, h, tint, depth/2+.025)

    def casement(w, s, z, width, height, trim, rows, transom=False):
        w.panel(s, z-.07, width+.16, height+.17, trim, .057)
        w.panel(s, z, width, height, room_window("57717a", *w.pt(s,z)), .085)
        w.panel(s, z, .09, height, trim, .116)
        if transom:
            w.panel(s, z+height*.76, width, .095, trim, .117)
        if m.detail:
            for j in range(1, rows):
                if transom and j == rows-1:
                    continue
                w.panel(s, z+height*j/rows, width, .035, trim, .118)
            for sign in (-1,1):
                w.box(s+sign*(width/2+.043), z-.06, .08, .12, height+.14, trim, .103)

    # Recessed residential portal to the right of the lower shopfront.
    for s, w in [(1.28,1.08),(3.89,3.87),(6.96,1.49)]:
        front.panel(s, .08, w+.15, 2.58, recess, .06)
        front.panel(s, .17, w, 2.4, glass("35454a"), .09)
        front.panel(s, .16, .065, 2.42, iron, .13)
    for s in (.38,6,7.94):
        front.box(s, 0, .51, .26, 2.77, wine, .14)
    band(2.69,.45,.32,wine)
    front.box(6.94, 2.59, 2.66, 1.08, .18, recess, .56)
    front.box(6.94, 2.77, 2.66, .76, .29, wine, .4)
    for s in (1.94,4.14,6.34):
        casement(front,s,3.54,1.92,3.45,wine,4,True)
        front.box(s,3.19,1.98,.12,.23,recess,.09)
        if m.detail:
            front.panel(s,3.23,1.84,.15,edge,.168)
            for offset in (-.48,.48):
                front.panel(s+offset,3.54,.035,3.45,iron,.127)
    for s in (.46,3.04,5.24,7.82):
        width = .53 if s in (.46,7.82) else .2
        front.box(s,3.15,width,.27,4,wine,.18)
        if m.detail:
            for i in (-1,0,1):
                front.box(s+i*width*.31,3.36,.038,.055,3.6,edge,.33)
            for z in (3.15,7.05):
                front.box(s,z,width+.13,.38,.14,edge,.21)
    for z,h,d,c in [(7.16,.15,.36,edge),(7.31,.46,.25,wine),(7.77,.11,.41,recess),
                    (7.88,.16,.55,wine),(17.67,.16,.22,wine),(17.83,.8,.31,wine),
                    (18.63,.13,.52,edge),(18.76,.15,.73,wine),(18.91,.11,.79,cap)]:
        band(z,h,d,c)
    for z,h,rows in [(8.09,2.48,4),(12.09,2.16,4),(15.93,1.23,2)]:
        for s in (1.49,4.14,6.79):
            casement(front,s,z,1.17,h,iron,rows,rows==4)
            front.box(s,z-.13,1.44,.21,.105,"dac9b7",.125)
    for i in range(5):
        s = .27+i*1.935
        front.box(s,17.54,.24,.46,1.23,wine,.31)
        front.box(s,18.36,.32,.61,.27,edge,.375)
        if m.detail:
            front.box(s,17.65,.31,.52,.11,edge,.315)
            front.box(s,17.87,.14,.12,.46,recess,.54)
    if m.detail:
        for i in range(24):
            front.box(.345*i+.17,18.49,.107,.21,.14,edge,.41)
        front.box(8.115,8.05,.074,.1,9.58,cap,.1)

    rear = m.wall((-3.915,-8.62),(4.958,-8.62))
    for z in (3.55,8.22,12.06,15.66):
        for s in (1.42,4.32,7.12):
            if z>6 or s>4:
                casement(rear,s,z,1.8,2.17,iron,2)
    casement(m.wall((-3.86,-15.14),(-.235,-15.14)),1.81,.58,2.55,3.74,iron,3)
    for x in (-3.72,-.35):
        box(x,-11.95,5.8,.17,6.31,.41,cap)

    # Timber roof court, slatted canopy, glazed stair opening and service strip.
    box(.43,1.6,18,8.15,19.87,.09,"c7b29b")
    for x in (-3.77,4.84):
        box(x,1.57,18,.2,20.31,.62,side,top=cap)
    box(.5,-8.5,18,8.64,.21,.73,side,top=cap)
    box(.3,11.76,18,8.2,.31,1.01,wine,top=cap)
    for x in (-3.36,4.13):
        box(x,2,18.09,.14,18,1.65,wood)
        for y in (6.8,10.74):
            box(x,y,19.74,.15,.15,.78,iron)
        if m.detail:
            for j in range(8):
                box(x,2,18.22+.2*j,.168,17.96,.042,"856450")
    for y in (6.8,10.74):
        box(.38,y,20.4,7.8,.14,.14,iron)
    for j in range(13):
        box(-3.22+.6*j,8.77,20.54,.19,4.34,.14,"ebe3d4")
    box(-1.69,3.47,18.09,2.89,4.5,1,cap,top=glass("66828b"))
    for j in range(5):
        box(-1.69,1.32+j*1.07,19.09,2.93,.07,.07,iron)
    box(2.89,3.58,18.09,2.28,3.73,2.31,wood,top=cap)
    box(1.74,3.5,18.12,.06,1.1,2.02,iron)
    for x,y in ((-2.85,.02),(3.54,-.9),(-2.85,-5.91),(3.54,-5.91)):
        box(x,y,18.09,.76,1.52,.54,iron)
        m.column(x,y,18.63,.43,.81,"65744a",7,.25)
    for x in (-1.3,.25,1.8):
        box(x,-7.39,18.09,1.24,1.41,.8,"969695")
        m.column(x,-7.39,18.89,.46,.07,iron,10)
    box(.36,-2.28,18.09,2.3,1.04,.68,wood)
    for y in (-3.34,-1.21):
        box(.36,y,18.09,2.37,.53,.42,"eee2cb")
