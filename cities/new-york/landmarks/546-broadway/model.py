"""Through loft with a narrow iron front on Broadway and a broad brick back."""
from art import brick, glass, metal, room_window

# X runs from Broadway to Crosby. Keep the low northeast strip separate.
PLACE = dict(name="546–548 Broadway", at=[-73.99786055, 40.72333895],
             angle=-32.51, group="building", view=[-35, .55, 14, 19.88, 43, 109],
             frame=356, replace=[[0, 0, 3, 3]],
             buildingCut=[[16.535, 18.875, 14.55, .73]])

IRON = "eee9dc"
EDGE = "fff9eb"
SHADOW = "bdb6a9"
SASH = metal("57463e")
ROOF = "d6d2c6"
MASONRY = brick("a35946")
RING = [(-37.295, -7.03), (-11.85, -7.03), (-11.85, -4.52),
        (-6.48, -4.52), (-6.48, -7.88), (-3.09, -7.88),
        (-3.09, -18.86), (23.82, -18.86), (23.82, 15.44),
        (-6.23, 15.44), (-6.23, 8.15), (-37.295, 8.15)]


def broadway(m):
    f = m.wall(RING[-1], RING[0])
    mid = f.length / 2

    def band(z, h, d, paint):
        f.box(mid, z, f.length, d, h, paint, d/2)

    f.panel(mid, 0, f.length, 27.19, IRON, .025)
    for z, h, d, paint in [(5.14,.24,.32,EDGE), (6.3,.22,.37,SHADOW),
                            (6.52,.34,.51,IRON), (6.86,.13,.61,EDGE),
                            (26,.46,.31,IRON), (26.46,.18,.48,SHADOW),
                            (26.64,.36,.68,IRON), (27,.2,.8,EDGE)]:
        band(z, h, d, paint)
    for s in (.425, f.length-.425):
        f.box(s, 0, .82, .37, 5.14, IRON, .185)
        f.box(s, 5.38, .79, .42, .92, EDGE, .21)
        f.box(s, 7, .76, .34, 19, IRON, .17)
        if m.detail:
            f.panel(s, .55, .49, 4.05, SHADOW, .39)
            f.panel(s, .65, .39, 3.85, IRON, .42)
            f.panel(s, 7.4, .46, 17.7, EDGE, .38)
            for z in (5.84, 20.9, 25.46):
                f.box(s, z-.27, .58, .19, .54, SHADOW, .42)
                f.panel(s, z-.195, .39, .39, EDGE, .54)
    for i in range(5):
        s = mid + (i-2)*2.72
        door = i%2 == 0
        sill = .09 if door else .54
        width = 2.09 if i in (0,4) else 2.41
        f.panel(s, sill, width, 5.08-sill, room_window("38515c", *f.pt(s,sill)), .07)
        f.panel(s, 5.47, width-.12, .71, glass("443f3b"), .06)
        if door:
            f.box(s, 3.86, width+.04, .21, .3, IRON, .15)
            f.panel(s, sill, .13, 3.77, EDGE, .14)
            if m.detail:
                for sign in (-1,1):
                    f.box(s+sign*.19, 1.05, .05, .15, .92, SASH, .17)
                f.panel(s, .12, width, .24, SASH, .18)
        else:
            f.box(s, .32, width+.06, .33, .22, EDGE, .18)
    for i in range(4):
        s = mid + (i-1.5)*2.72
        f.box(s, 0, .27, .35, 5.14, IRON, .18)
        if m.detail:
            f.box(s, .02, .44, .43, .65, SHADOW, .23)
            f.box(s, 4.89, .46, .48, .25, EDGE, .245)

    for level, (z,h) in enumerate(((7.38,4.03),(12.62,3.85),(17.61,3.71),(22.42,3.27))):
        band(z-.22, .19, .33, EDGE)
        if m.detail:
            band(z+h+.08, .14, .23, SHADOW)
        for i in range(5):
            s = mid + (i-2)*2.72
            paint = room_window(("546678","374858","435465")[(i+level)%3], *f.pt(s,z))
            f.panel(s, z-.04, 2.3, h+.08, SASH, .065)
            f.panel(s, z, 2.15, h, paint, .1)
            f.panel(s, z+h*.46, 2.19, .095, IRON, .14)
            if m.detail:
                f.panel(s, z, .075, h, SASH, .17)
                f.box(s, z+h, 2.38, .2, .08, EDGE, .13)
        for i in range(4):
            s = mid + (i-1.5)*2.72
            f.box(s, z, .36, .21, h, IRON, .12)
            if m.detail:
                for y in (z, z+h-.16):
                    f.box(s, y, .49, .27, .16, EDGE, .16)
                f.panel(s, z+.24, .19, h-.48, EDGE, .26)
    if m.detail:
        for i in range(37):
            f.box(.39+i*.4, 26.24, .18, .17, .22, EDGE, .37)
        for s,z in ((4.9,17.61),(7.59,17.61),(4.9,22.42)):
            f.box(s, z, .78, .57, .47, SHADOW, .33)
            f.panel(s, z+.08, .64, .29, SASH, .64)
    escape(m, f)


def escape(m, f):
    enamel = metal("ded8c8")
    def rod(s, d, z, t, e, y, radius=.024):
        m.wire(f.pt(s,z,d), f.pt(t,y,e), radius, "e5dece")

    for z,y in zip((7.13,12.37,17.36,22.17), (12.37,17.36,22.17,27.5)):
        f.box(10.45,z-.12,6.2,1.38,.12,enamel,.69)
        rod(7.35,1.37,z+1,13.55,1.37,z+1,.044)
        for j in range(25 if m.detail else 7):
            s = 7.35 + 6.2*j/(24 if m.detail else 6)
            rod(s,1.37,z,s,1.37,z+1)
        for s in (7.35,13.55):
            rod(s,0,z+1,s,1.37,z+1,.04)
            rod(s,0,z-1,s,1.26,z-.09,.043)
            if m.detail:
                for d in (.38,.72,1.06):
                    rod(s,d,z,s,d,z+1)
        for d in (.48,1.16):
            rod(8.46,d,z,11.42,d,y,.058)
        if m.detail:
            for j in range(1,16):
                rod(8.46+2.96*j/16,.48,z+(y-z)*j/16,
                    8.46+2.96*j/16,1.16,z+(y-z)*j/16,.045)
        if y == 27.5:
            for d in (.48,1.16):
                rod(11.42,d,y,11.42,0,27.17,.05)
    for s in (12.52,13.2):
        rod(s,1.32,3,s,1.32,7.13,.044)
    for j in range(13):
        rod(12.52,1.32,3+j*.32,13.2,1.32,3+j*.32)


def crosby(m):
    f = m.wall(RING[7], RING[8])
    mid = f.length/2
    f.box(mid,0,34.3,.23,6.36,"ddd0b7",.115)
    f.box(mid,6.36,34.3,.47,.35,"f4e4ca",.23)
    for i in range(11):
        s = mid + (i-5)*3.08
        z = .08 if i in (0,5,10) else .72
        f.panel(s,z,2.52,5.93-z,room_window("364751",*f.pt(s,z)),.27)
        f.panel(s,4.37,2.56,.17,"cfbfa4",.32)
        if m.detail:
            f.panel(s,z,.1,4.29-z,SASH,.34)
            f.box(s,5.96,2.78,.24,.22,IRON,.22)
    for z,h in ((25.74,.22),(26.6,.24),(26.96,.24)):
        f.box(mid,z,34.3,.44,h,"b77154",.22)
    for j in range(15):
        s = mid+(j-7)*2.24
        for level,z in enumerate((7.66,12.94,17.96,22.67)):
            h = (3.56,3.31,3.06,2.72)[level]
            f.panel(s,z,1.39,h,room_window("394854",*f.pt(s,z)),.07)
            f.panel(s,z+h,1.68,.24,"d4b999",.105)
            if m.detail:
                f.box(s,z-.15,1.65,.24,.15,"dbc6a9",.12)
                f.panel(s,z+h*.5,1.4,.1,SASH,.13)
                f.panel(s,z,.07,h,SASH,.16)
        if m.detail:
            f.box(s,26.09,.36,.34,.51,"904531",.17)
    # Lower end bay under the return of the next roof.
    f = m.wall((23.82,15.44),(23.82,19.25))
    f.panel(1.9,.22,2.86,5.62,metal("564e48"),.06)
    if m.detail:
        for i in range(15):
            f.panel(1.9,.42+i*.35,2.82,.06,"847a69",.09)


def roofs(m):
    for x,y,w,d in [(-30.39,-3.93,9.87,6.2),(-27.19,6.83,7.86,2.55)]:
        h = 4.3 if y < 0 else 1.9
        m.box(x,y,27.2,w,d,h,brick("958578"),top="c9c4b7",bottom=False)
        if m.detail:
            for i in range(3):
                m.box(x-2.2+i*2.2,y-d/2-.04,27.62,1.43,.11,.93,metal("655d55"))
    # Tank bears on a steel curb on the taller mechanical room.
    for radius,z,h,paint in [(1.81,31.5,.37,metal("52504c")),(1.73,31.87,3.22,"957052")]:
        m.column(-31,-3.8,z,radius,h,paint,16)
    m.column(-31,-3.8,35.09,1.73,.86,metal("73665b"),16,0)
    if m.detail:
        for z in (32,32.64,33.28,33.92,34.86):
            m.column(-31,-3.8,z,1.77,.08,metal("504c44"),16)
    for x,y,w,d in [(1,6,5,5),(7,6,2.6,2),(3,.4,2.3,1.6),(17,5,1.6,3.4),
                    (10,-7,3.6,2.7),(16,-3.7,3,2),(5,-15,2.7,1.8),(16,-15,2.9,1.8)]:
        m.box(x,y,27.2,w,d,.41,metal("796e63"),bottom=False)
        if w == 5:
            m.prism([(x-2.5,y-2.5),(x+2.5,y-2.5),(x+2.5,y+2.5),(x-2.5,y+2.5)],
                    27.61,29.36,metal("6e6761"),
                    roof=[(x-.7,y-.7),(x+.7,y-.7),(x+.7,y+.7),(x-.7,y+.7)])
        else:
            m.box(x,y,27.61,w-.23,d-.23,.13,glass("516370"),bottom=False)
            if m.detail:
                for a in (-.17,.17):
                    m.box(x+w*a,y,27.74,.08,d-.25,.075,SHADOW,bottom=False)
    for x,y in ((21,13.6),(21,-5),(-9,2),(-17,5),(-17,2),(-1,-6)):
        m.box(x,y,27.2,1.74,1.58,1.15,metal("9c998d"),top=IRON,bottom=False)
        if m.detail:
            m.column(x,y,28.35,.53,.09,metal("514e49"),10)
    for wall in m.walls(RING):
        wall.box(wall.length/2,27.2,wall.length-.32,.17,.24,"bcb4a6",-.095)


def build(m):
    m.prism(RING,0,27.2,MASONRY,cap=ROOF)
    m.box(16.535,17.345,0,14.57,3.81,8.9,MASONRY,top="a7a296")
    broadway(m)
    crosby(m)
    roofs(m)
    for a,b,n in [(RING[5],RING[6],4),(RING[9],RING[10],3),
                  ((9.25,15.44),RING[9],6),(RING[8],(9.25,15.44),6)]:
        f = m.wall(a,b)
        for j in range(n):
            s = (j+.5)*f.length/n
            for z in (12.9,17.9,22.6):
                f.panel(s,z,1.14,2.65,room_window("514b49",*f.pt(s,z)),.065)
                if m.detail:
                    f.panel(s,z-.14,1.36,.14,"b8977f",.1)
