from art import brick, glass, metal, room_window

PLACE = dict(name="School of Visual Arts – 133–141 West 21st Street",
             at=[-73.99505355, 40.74244275], angle=-29.12, group="building",
             replace=[[0, 0, 3, 3]], frame=410, view=[0, -6, 26, 18.81, 28, 10])

F = -16.454
stone, highlight, shade = "baa48c", "ddcab0", "887361"
sash, zinc = metal("353033"), metal("788082")
deck = "505057"


def build(m):
    ring = [(-15.17, F), (15.19, F), (15.19, 16.453),
            (-15.19, 16.453), (-15.19, -.36)]
    m.prism(ring, 0, 48.7, brick("895b4b"), deck)
    front = m.wall((0, F), (1, F))
    panel = front.panel
    panel(0, 0, 30.32, 13.9, shade)
    panel(0, 13.9, 30.32, 34.8, brick("c3a885"))

    def trim(x, z, w, h, depth, paint):
        m.box(x, F-depth/2+.025, z, w, depth+.05, h, paint)

    # Four loft spans and alternating raised and recessed courses.
    for i in range(5):
        x = (i-2)*7.26
        trim(x, 0, 1.26, 1.5, .36, "95837a")
        trim(x, 1.5, 1.18, 11.8, .26, stone)
        trim(x, 13.9, 1.16, 33.7, .23, brick("ceb693"))
        trim(x, 11.35, .52, 2.27, .45, shade)
        trim(x, 12.76, .78, .74, .53, stone)
        m.ellipsoid(x, F-.27, 13.77, .43, .21, .66, highlight, 10, 5)
        if m.detail:
            for j in range(24):
                trim(x, 1.55+j*.46, 1.21, .409, .32, stone)
            for j in range(4):
                trim(x, 11.5+j*.32, .14+j*.045, .21, .49, stone)
            for j in (-1, 0, 1):
                m.beam((x, F-.46, 13.88), (x+j*.23, F-.44, 14.23), .045, shade)

    for z, h, depth, paint in [(12.78,.87,.33,stone), (13.65,.2,.46,shade),
                                (13.85,.23,.65,highlight), (44.1,.24,.4,stone),
                                (47.4,.44,.39,stone), (47.84,.21,.59,shade),
                                (48.05,.38,.86,"69554a"), (48.43,.27,.98,highlight)]:
        trim(0, z, 30.35, h, depth, paint)
    if m.detail:
        for j in range(66):
            trim((j-32.5)*.455, 47.65, .19, .4, .71, stone)

    for bay, x in enumerate((-10.89, -3.63, 3.63, 10.89)):
        # Dark metal storefront, mirrored gallery leaves and stone entry surrounds.
        panel(x, .04, 6.04, 4.23, sash, .08)
        sign = -1 if bay < 2 else 1
        outer = bay in (0, 3)
        door = x+sign*(1.23 if outer else 2)
        if outer:
            for side in (-1, 1):
                trim(door+side*1.48, 0, .41, 3.94, .41, stone)
            trim(door, 3.72, 3.38, .46, .47, stone)
            trim(door, 4.18, 3.55, .18, .62, highlight)
            m.ellipsoid(door, F-.29, 4.33, .34, .19, .46, highlight, 10, 5)
        for j in (-1, 1):
            panel(door+j*.44, .12, .79, 2.4, glass("303c40"), .14)
            if m.detail:
                trim(door+j*.12, .91, .045, .6, .22, "d4b378")
        panel(door, 2.69, 1.78, .6, glass("647379"), .14)
        for j in range(1 if outer else 2):
            sx = x-sign*(1.82 if outer else 1.95-2*j)
            panel(sx, .45, 2.24 if outer else 1.9, 2.94,
                  room_window("83949a", sx, F, .45), .13)
            if m.detail:
                for k in range(3):
                    panel(sx, .13+.095*k, 1.8, .035, zinc, .15)
        if not outer:
            for j in (-2, 0, 2):
                panel(x+j, 3.55, 1.85, .58, glass("65747a"), .14)
        for z in (4.45, 8.68):
            trim(x, z, 6.04, .68, .16, stone)
            trim(x, z+.68, 6.05, .11, .29, highlight)
            if m.detail:
                for dx, w in [(-2.26,1.33), (0,2.85), (2.26,1.33)]:
                    panel(x+dx, z+.1, w, .44, shade, .18)
                    panel(x+dx, z+.15, w-.12, .34, stone, .205)
        if m.detail:
            for j in range(-7, 8):
                u = x+j*.38
                m.quad((u-.025,F-.36,12.8), (u+.025,F-.36,12.8),
                       (u+.025+j*.046,F-.36,13.63), (u-.025+j*.046,F-.36,13.63), shade)
        for level in range(1,12):
            z = [0,5.28,9.52][level] if level < 3 else 14.17+(level-3)*3.74
            h = 3.13 if level < 3 else 2.72
            panel(x, z, 6.03, h, sash, .07)
            for j in range(4):
                u = x+(j-1.5)*1.49
                tint = ("506675","637984","48606d")[(j+bay+level*2)%3]
                panel(u, z+.09, 1.345, h-.2, room_window(tint,u,F,z), .11)
            if m.detail:
                trim(x, z-.085, 6.06, .12, .245, highlight)
                for j in (-1,0,1):
                    trim(x+j*1.49,z,.098,h,.166,sash)
                panel(x, z+h*.48, 5.96, .075, sash, .14)
                if level == 1:
                    panel(x, z+h-.57, 5.96, .1, sash, .14)

    # Blank projecting flag between the west portal and the gallery.
    for z in (3.95, 7.32):
        m.box(-7.26,F-1.65,z,.085,3.42,.085,zinc)
    m.box(-7.26,F-2,4.035,.06,2.36,3.285,"cf3661")

    for side in (-1,1):
        wall = m.wall((15.19*side,0),(15.19*side,side))
        for level in range(4,12):
            z = 14.61+(level-3)*3.74
            for y in (-12.2, 11.4):
                s = y*side
                wall.panel(s,z,1.3,2.13,room_window("465666",*wall.pt(s,z)),.055)
                if m.detail:
                    wall.panel(s,z+.95,1.3,.08,sash,.085)
                    wall.box(s,z-.12,1.52,.27,.12,stone)
    roof(m)


def roof(m):
    # Registered survey tiers, including the dogleg on the east.
    for x in (-15.05,15.05):
        m.box(x,0,48.7,.26,32.88,.58,stone)
    m.box(0,16.3,48.7,29.84,.26,.58,stone)
    m.box(0,-16.31,48.7,29.84,.26,.58,stone)
    m.box(-13.53,-6.55,48.7,2.76,8.4,2.7,brick("975c4c"),top=zinc)
    m.prism([(9.93,-10.64),(14.91,-10.64),(14.91,-2.35),(12.12,-2.35),
             (12.12,-5.62),(9.93,-5.62)],48.7,52,brick("936052"),zinc)
    m.box(-3.78,-3.33,48.7,11.7,5.5,3.5,brick("78554a"),top="68656a")
    for x in (-6.3,-1.28):
        m.box(x,-3.33,52.2,4.52,4.52,.46,sash)
        m.column(x,-3.33,52.66,2.16,4.13,"946c4e",16)
        m.column(x,-3.33,56.79,2.27,.91,"b59473",16,.1)
        if m.detail:
            for dz in (.12,.57,1.11,1.86,2.8,3.96):
                m.column(x,-3.33,52.66+dz,2.19,.068,sash,16)
    for x in (-8.1,-1.1):
        m.box(x,-10,48.7,3.75,2.4,.36,zinc)
        if m.detail:
            for j in range(6):
                m.box(x+(j-2.5)*.58,-10,49.06,.48,2,.07,glass("465158"))
    for y in (9.7,12.7):
        for x,w in ((-9,8),(3,12)):
            m.box(x,y,48.7,w,1.66,1.27,"dad6c8")
            if m.detail:
                for j in range(1,w//2):
                    m.box(x-w/2+j*2,y,48.76,.09,1.71,1.27,zinc)
    for x,y,n in [(-3,6,5),(5.6,2.4,2)]:
        for j in range(n):
            u = x+j*2.38
            m.box(u,y,48.7,2.27,3.22,1.45,"adaea7")
            for dy in (-.76,.76):
                m.column(u,y+dy,50.15,.65,.12,sash,10)
                if m.detail:
                    m.column(u,y+dy,50.27,.19,.06,zinc,8)
                    for a in (0,1.57):
                        m.box(u,y+dy,50.27,1.14,.115,.04,"858581",angle=a)
