"""The twin marble fronts on Leonard Street."""
from art import metal, glass, room_window, brick

PLACE = dict(name="79–81 Leonard Street", at=[-74.00491126, 40.71752324],
             angle=-30.870704, group="building", replace=[[0, 0, 4, 4]],
             view=[.2, -12.8, 12, 20.27, 34, 22], frame=395)


def build(m):
    stone, edge, shade = "e4cfb4", "f5e5cd", "af947b"
    iron, sash = metal("eeeade"), metal("534e49")
    slate, zinc = metal("414043"), metal("838786")
    wall, roof = brick("987769"), "dad8cc"
    front, back = -14.637, 11.86
    fine = m.detail

    def box(x, y, z, w, d, h, paint):
        assert min(w, d, h) > .02
        m.box(x, y, z, w, d, h, paint)

    def face(x, z, w, h, paint, out, start=0):
        box(x, front-(out+start)/2, z, w, out-start, h, paint)

    # The rear single-storey strip spans the full lot. Keep the party
    # wall on the registered footprint at 75 and the built surface at 83.
    m.prism([(-8.357, front), (8.806, front), (8.78, 14.638),
             (-8.366, 14.638)], 0, 6.1, wall, cap=roof)
    m.prism([(-8.357, front), (8.806, front), (8.782, back),
             (-8.365, back)], 6.1, 23.3, wall, cap=roof)
    face(.22, 0, 17.14, 5.54, slate, .07)
    face(.22, 5.54, 17.14, 17.76, stone, .09)
    centers = [-6.61, -4.02, -1.43, 1.87, 4.46, 7.05]

    # Iron storefront with independent entrances flanking the central displays.
    for i, x in enumerate(centers):
        x += (.16, .04, -.02, .02, -.04, -.16)[i]
        paint = room_window("69848a", x, front, .85)
        if i in (2, 3):
            face(x, .96, 2.42, 4.26, paint, .14, .07)
            face(x, .52, 2.46, .44, sash, .16, .07)
            if fine:
                face(x, 3.5, 2.42, 1.68, "c8baa5", .17, .14)
                for k in range(10):
                    face(x-1.08+.24*k, .56, .055, .36, slate, .2, .16)
        else:
            z = .04 if not i else .48
            face(x, z, 2.06, 5.2-z, sash, .13, .07)
            if i != 5:
                face(x, 3.42, 1.88, 1.58, glass("49606a"), .19, .13)
            for side in (-.48, .48):
                face(x+side, 1.02, .83, 2.23, paint if i != 5 else slate, .2, .13)
                if fine:
                    face(x+side, .56, .78, .34, slate, .18, .13)
                    face(x+side*.32, 1.39, .06, .46, metal("bb9967"), .26, .2)
            if i:
                for k in range(3):
                    face(x, k*.16, 2.17, .16, "827b72", 1.24-.32*k, .07)
    for x in (-8, -5.24, -2.63, .22, 3.07, 5.68, 8.44):
        face(x, 0, .65, .47, slate, .56, .07)
        face(x, .47, .62, .19, edge, .58, .07)
        m.column(x, front-.25, .66, .283, 4.19, stone, 12 if fine else 8, upper=.226)
        m.column(x, front-.25, 4.85, .23, .38, edge, 10, upper=.36)
        face(x, 5.23, .68, .31, stone, .62, .07)
        if fine:
            for dx in (-.18, -.09, 0, .09, .18):
                m.wire((x+dx, front-.25-(.283**2-dx**2)**.5, .68),
                       (x+dx, front-.25-(.226**2-dx**2)**.5, 4.84), .014, shade)
                face(x+dx, 4.95, .065, .24, stone, .61-abs(dx)*.4, .38)

    # Marble courses, corner quoins, and console cornice.
    for z,h,d,p in [(5.54,.5,.52,stone),(6.04,.17,.69,edge),
                    (11.24,.14,.27,edge),(15.64,.15,.28,stone),
                    (19.53,.18,.28,edge),(22.96,.34,.38,stone),
                    (23.3,.18,.51,edge),(23.48,.66,.34,shade),
                    (24.14,.26,.79,stone),(24.4,.2,.93,edge)]:
        face(.22,z,17.14,h,p,d)
    for x in (-8, .22, 8.44):
        face(x, 6.21, .61, 16.75, stone, .18, .09)
        face(x, 22.74, .54, 1.4, edge, .84, .18)
        if fine:
            for k in range(38):
                face(x, 6.36+k*.43, .69 if k%2 else .49, .34, edge, .23, .18)
    for k in range(0,24,1 if fine else 2):
        face(-7.64+k*.684, 23.65, .29, .49, edge, .73, .34)
    if fine:
        for k in range(60):
            face(-7.95+.276*k, 5.87, .145, .17, edge, .65, .52)
            face(-7.95+.276*k, 23.48, .145, .13, stone, .57, .34)

    def hood(x, z, arch):
        # Solid circular segment or triangle with a raised outer moulding.
        n = (8 if fine else 4) if arch else 2
        def point(k, d):
            t = 2*k/n-1
            return x+1.08*t, front-d, z+.37*(1-(t*t if arch else abs(t)))
        for k in range(n):
            a,b = point(k,.48),point(k+1,.48)
            m.tri(a,b,(x,front-.48,z),stone)
            m.quad(a,point(k,.09),point(k+1,.09),b,stone)
            if fine:
                m.wire(a,b,.055,edge)

    levels = [(6.9,3.35),(11.62,3.04),(16.04,2.99),(19.96,2.54)]
    for row,(z,h) in enumerate(levels):
        for i,x in enumerate(centers):
            tint = ("55717b","425b69","607783")[(i+row*2)%3]
            pane = room_window(tint,x,front,z)
            face(x,z,1.62,h,shade,.145,.09)
            face(x,z+.11,1.38,h-.22,pane,.19,.145)
            face(x,z+h*.48,1.41,.086,sash,.235,.19)
            face(x,z-.12,1.95,.12,edge,.355,.09)
            face(x,z+h,2.14,.18,stone,.49,.09)
            if fine:
                for sign in (-1,1):
                    face(x+sign*.824,z,.22,h,edge,.29,.09)
                    face(x+sign*.95,z,.07,h,stone,.22,.09)
                    if row<2:
                        face(x+sign*.91,z+h-.59,.19,.59,stone,.41,.24)
                        face(x+sign*.91,z+h-.28,.23,.28,edge,.47,.29)
                face(x,z+h-.1,1.5,.1,edge,.3,.145)
            if row<2:
                hood(x,z+h+.18,(i%3==1) != bool(row))
            if row==0:
                face(x,6.21,1.71,.57,shade,.15,.09)
                if fine:
                    for j in range(7):
                        m.column(x-.69+.23*j,front-.22,6.21,.103,.32,edge,7,upper=.068)
                        m.column(x-.69+.23*j,front-.22,6.53,.068,.25,stone,7,upper=.1)
            # Plain rear brick, with smaller sash openings.
            box(x,back+.045,z,1.52,.09,h-.22,room_window("4b6269",x,back,z))
            box(x,back+.11,z-.14,1.8,.22,.14,"b59c87")
            if fine:
                box(x,back+.12,z+h*.47,1.52,.06,.09,sash)

    # Four galleries with white X rails, steep flights and the drop ladder.
    def bar(x,z,u,v,d=1.62,r=.031):
        m.wire((x,front-d,z),(u,front-d,v),r,iron)
    for j,z in enumerate([6.64,11.49,15.94,19.84]):
        face(.22,z-.12,5.94,.12,"bcbab2",1.68,.09)
        if fine:
            for k in range(30):
                x=-2.63+k*.196
                m.wire((x,front-.26,z),(x,front-1.59,z),.019,"77746f")
        for k in range(7):
            x = -2.69+k*.97
            bar(x,z,x,z+1.02)
            if k<6:
                bar(x,z,x+.97,z+1.02,r=.022)
                if fine:
                    bar(x,z+1.02,x+.97,z,r=.022)
            if k in (0,6):
                m.wire((x,front-1.62,z+1.02),(x,front-.12,z+1.02),.033,iron)
                m.wire((x,front-1.62,z-.07),(x,front-.12,z-.86),.04,iron)
        bar(-2.69,z+1.02,3.13,z+1.02,r=.044)
        low=[3.42,6.64,11.49,15.94][j]
        for d in (.84,1.48):
            bar(-.48,low,1.08,z,d,.052)
        for k in range(1,12):
            t=k/12
            x,h=-.48+1.56*t,low+(z-low)*t
            m.wire((x,front-.84,h),(x,front-1.48,h),.03,iron)
        if not j:
            face(-.48,3.29,1.16,.13,"bcbab2",1.64,.14)
            for x in (-1,.02):
                bar(x,3.42,x,6.52)

    # Pale membrane, L-shaped high roof, paired roof lights and rear housing.
    for x in (-8.23,8.63):
        box(x,-1.39,23.3,.23,26.49,.38,"c5bdb1")
    box(.17,11.72,23.3,16.6,.27,.38,"cec3b7")
    m.prism([(2.89,-14.63),(8.51,-14.63),(8.51,-6.78),(6.3,-6.78),
             (6.3,-8.44),(2.89,-8.44)],23.3,27.5,"d0cfc5",cap=zinc)
    box(4.85,-14.67,25,1.46,.08,1.85,glass("526471"))
    box(6.42,8.29,23.3,3.82,5.25,2.68,"a09a8e")
    box(6.42,8.29,25.98,4,5.43,.17,zinc)
    box(6.42,8.29,26.15,1.38,1.88,.32,slate)
    for x in (-4.06,4.03):
        box(x,.45,23.3,5.47,4.34,.64,"ede9de")
        box(x,2.04,23.94,5.16,1.02,.09,glass("74868a"))
        if fine:
            for k in range(7):
                box(x-2.52+.84*k,2.04,24.03,.08,1.04,.07,iron)
    box(-5.18,-11.57,23.3,4.6,1.63,.6,"beb9ae")
    for k in range(3):
        m.column(-7.46,-5.3+k*.77,23.3,.22,.84,zinc,8)
