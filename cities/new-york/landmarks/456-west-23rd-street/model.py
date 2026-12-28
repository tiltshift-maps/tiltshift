"""Christy House. Local north is the West 23rd Street elevation."""
from art import brick, metal, glass, window, warm

PLACE = dict(name="Christy House", group="building", at=[-74.00362081, 40.74722033],
             angle=-29.06295, replace=[[0, 0, 2, 2]], detail=52,
             view=[0, 5, 10.6, 20.68, 47, -157])

IRON = metal("313039")
EDGE = metal("514942")
STONE = "b6a18a"
LIGHT = "cfbda3"
WOOD = "553830"


def build(m):
    b = m.box
    plan = [(-3.3552, -8.5994), (3.3531, -8.5993),
            (3.355, 8.5982), (-3.3533, 8.5982)]
    m.prism(plan, 0, 18.04, brick("966954"), cap="e0ded4")
    b(0, 8.595, 0, 6.69, .1, 2.85, "ac9882")
    b(0, 8.59, 2.85, 6.69, .07, 14.98, STONE)
    b(0, 8.68, 2.75, 6.7, .26, .16, LIGHT)
    if m.detail:
        for i in range(1, 7):
            b(0, 8.65, i*.39, 6.68, .018, .035, "766153")

    # Shallow segment heads on the street, straight lintels in the garden.
    def panel(x, y, z, width, height, rise, tint):
        n = 6 if rise and m.detail else 2 if rise else 1
        for j in range(n):
            l, r = 2*j/n-1, 2*(j+1)/n-1
            u, v = x+l*width/2, x+r*width/2
            m.quad((v,y,z), (u,y,z), (u,y,z+height-rise*l*l),
                   (v,y,z+height-rise*r*r), tint)

    levels = [(.52,1.75), (3.45,2.89), (7.8,2.09), (11.26,1.91), (14.54,1.58)]
    for side in (1, -1):
        front = side == 1
        y = 8.68 if front else -8.64
        occupied = {(1,0), (2,2), (4,1)} if front else {(0,1), (2,0), (3,2)}
        for f, (z,h) in enumerate(levels):
            for bay,x in enumerate((-2.1,0,2.1)):
                if front and f == 0 and bay == 2:
                    continue
                w = (1.17 if f < 2 else 1.04) if front else .97
                paint = window("809097") if (f,bay) in occupied else glass(
                    ("465663","556675","394a57")[(bay+f)%3])
                if front:
                    panel(x,y,z-.06,w+.16,h+.16,.115,"392f2c")
                    panel(x,y+.025,z,w,h,.105,paint)
                else:
                    b(x,y,z,w,.06,h,paint)
                    b(x,y,z+h,w+.22,.14,.14,"b58e72")
                b(x,y+.07*side,z-.14,w+.34,.32,.13,LIGHT)
                if m.detail:
                    yy = y+.065*side
                    b(x,yy,z+h*.49,w,.045,.065,IRON)
                    for dx in (-w/6,w/6):
                        b(x+dx,yy,z,.032,.04,h-.04,IRON)
                    if front:
                        b(x,yy,z+h*.76,w,.04,.041,IRON)
                        if f == 1:
                            b(x,yy,z+h-.52,w,.05,.1,IRON)
                        if f == 0:
                            for i in range(-4,5):
                                b(x+i*.125,8.81,z,.034,.055,h-.08,IRON)
                        if f >= 2 and bay == 1:
                            b(x,8.7,z-.47,.79,.2,.32,"73655a")
                            for i in range(4):
                                b(x,8.81,z-.43+i*.067,.68,.04,.035,IRON)
                if front and f == 1:
                    b(x,8.89,z-.1,1.43,.06,.055,IRON)
                    b(x,8.9,z+.52,1.36,.06,.06,IRON)
                    if m.detail:
                        for i in range(-5,6):
                            xx = x+i*.13
                            curve = [(xx,8.89,z-.1),(xx,9.03,z+.09),
                                     (xx,9.03,z+.23),(xx,8.9,z+.52)]
                            for a,c in zip(curve,curve[1:]):
                                m.beam(a,c,.022,IRON,4)

    # Recessed dark timber entrance and fenced areaway, open in front of door.
    b(2.1,8.7,0,1.53,.1,2.72,"312827")
    b(2.1,8.77,.08,1.17,.055,2.23,WOOD)
    b(2.1,8.79,2.33,1.18,.04,.28,glass("394851"))
    b(2.1,8.9,0,1.55,.54,.1,LIGHT)
    for x in (1.38,2.82):
        b(x,8.83,.08,.13,.24,2.58,EDGE)
        b(x,8.84,2.55,.22,.26,.14,"756354")
    if m.detail:
        for x in (1.83,2.37):
            for z,h in ((.24,.49),(.87,1.18)):
                b(x,8.82,z,.42,.04,h,"372526")
                b(x,8.85,z+.05,.33,.035,h-.1,"69483a")
        b(2.27,8.9,.91,.06,.09,.31,"c29755")
        b(1.13,8.83,1.91,.18,.26,.3,warm("ffd396"))
        b(1.13,8.84,2.21,.27,.29,.09,IRON)
    b(-1.06,9.39,0,4.5,1.52,.12,"887764")
    for z in (.24,.98):
        b(-1.06,10.12,z,4.5,.06,.06,IRON)
        b(1.16,9.42,z,.06,1.38,.06,IRON)
    for i in range(4):
        b(-3.28+i*1.48,10.12,.12,.095,.095,1.03,IRON)
    if m.detail:
        for i in range(30):
            b(-3.22+i*.148,10.12,.12,.035,.04,.95,IRON)
        for i in range(9):
            b(1.16,8.8+i*.15,.12,.04,.035,.95,IRON)

    # Deep continuous fascia with paired scroll blocks between window axes.
    b(0,8.69,17.01,6.69,.27,.82,IRON)
    for z,d,h in ((16.94,.36,.1),(17.61,.48,.13),(17.81,.69,.23)):
        b(0,8.59+d/2,z,6.7,d,h,EDGE)
    for x in (-3.02,-1.06,1.06,3.02):
        for dx in (-.17,.17):
            b(x+dx,8.87,16.82,.21,.34,.87,IRON)
            if m.detail:
                for z,d,h in ((16.74,.39,.15),(17.22,.48,.15),(17.45,.56,.22)):
                    b(x+dx,8.65+d/2,z,.255,d,h,EDGE)
    if m.detail:
        for i in range(34):
            b(-3.2+i*.194,9.09,17.68,.105,.15,.13,IRON)

    for x in (-3.25,3.25):
        b(x,0,18.04,.19,17.19,.21,"b9b1a3")
    b(0,-8.51,18.04,6.32,.17,.18,"c4bcb0")
    for x,y,w,d in ((.18,1.03,1.15,.84),(-.69,-5.52,1.56,.95)):
        b(x,y,18.04,w,d,.26,"aca79e")
        b(x,y,18.3,w-.18,d-.18,.07,glass("70838a"))
        if m.detail:
            b(x,y,18.37,.055,d,.045,EDGE)
    for x,y in ((2.87,3.6),(2.87,-2.6),(-2.92,-4.2)):
        b(x,y,18.04,.42,.65,.49,"a49285")
        m.column(x,y,18.53,.14,.26,EDGE,8)
