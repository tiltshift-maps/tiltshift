"""137 Fifth Avenue. Local X runs from the storefront to the rear yard."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="137 Fifth Avenue", at=[-73.99050143, 40.73972177],
             angle=-29.46974, group="building", replace=[[0, 0, 2, 2]],
             view=[-10, 0, 27, 19.04, 37, 153])

stone = ashlar("d5c3ab")
edge = "ebdcc3"
shade = "a3907d"
iron = metal("393c3c")
black = "252b30"
coping = "cac0ae"
side = brick("af9078")
X = 15.2294
# CityGML party lines in the footprint frame. Keep just inside both neighbors.
SOUTH, FRONT_N, BACK_N = -4.974, 3.552, 3.493
Y = (FRONT_N - SOUTH) / 2


def north(x):
    return FRONT_N + (BACK_N - FRONT_N) * (x + X) / (2 * X)


def strip(a, b, lower, upper):
    return [(a, lower(a)), (b, lower(b)), (b, upper(b)), (a, upper(a))]


def build(m):
    # Recessed window plane behind the continuous limestone outer piers.
    def south(x):
        return SOUTH

    m.prism(strip(-X+.24, X, south, north), 0, 46.03, side, cap="98948d")
    f = m.wall((-X, FRONT_N), (-X, SOUTH))
    back = m.wall((X, SOUTH), (X, BACK_N))
    def ledge(z, depth, height, tint, width=2*Y):
        f.box(Y, z, width, depth+.25, height, tint, (depth-.25)/2)

    for s in (.59, 2*Y-.59):
        f.box(s, 0, 1.18, .25, 45.1, stone, -.12)
        f.box(s, 0, 1.18, .35, .56, iron, -.07)
        for z in (6.63, 11.28, 43.72):
            f.box(s, z, .81, .20, .75, shade, .08)
            f.box(s, z+.08, .69, .21, .59, edge, .10)
            if m.detail:
                for dz,w in ((-.22,.21),(-.10,.38),(.19,.44),(.28,.58),(.46,.40)):
                    f.box(s,z+dz,w,.17,.14,stone,.19)
        if m.detail:
            for i in range(13):
                f.panel(s,.66+i*.57,1.17,.038,shade,.027)

    # Shop glazing with a separate narrow office door at the right.
    ledge(0, .03, .19, iron)
    for s,w in ((1.94,1.46),(4.16,2.84),(6.52,1.57)):
        f.panel(s,.19,w,3.52,glass("57767c"),-.17)
        f.box(s,2.61,w,.14,.12,iron,-.08)
        for sign in (-1,1):
            f.box(s+sign*(w/2-.04),.19,.09,.2,3.54,iron,-.05)
        if m.detail and s!=4.16:
            f.box(s+.36,1.01,.055,.1,.67,"be9a60",.04)
    ledge(3.71,.52,.15,black,7.67)
    ledge(3.86,.33,.32,iron,7.39)
    ledge(4.18,.38,.09,black,7.35)
    for s in (Y-1.04,Y+1.04):
        m.column(*f.xy(s,.015),4.27,.108,3.26,iron,10)
        for z in (4.27,7.31):
            f.box(s,z,.31,.36,.21,iron)
    ledge(7.53,.03,1.12,stone)
    ledge(8.35,.31,.19,edge)
    ledge(8.54,.16,.11,shade)

    for floor in range(2,13):
        z = 4.27 if floor==2 else 8.65+(floor-3)*3.65
        h = 3.26 if floor==2 else 2.52
        if floor>2:
            ledge(z+h,.036,1.13,stone,6.18)
            ledge(z-.07,.17,.13,edge,6.46)
        for j in (-1,0,1):
            s = Y+j*2.07
            w = 2.04 if floor==2 else 1.73
            paint = room_window(("48616e","597283","435665")[(floor+j)%3],*f.pt(s,z))
            f.panel(s,z,w,h,black,-.21)
            f.panel(s,z+.08,w-.15,h-.16,paint,-.17)
            if m.detail:
                if floor!=2:
                    f.panel(s,z+.06,.095,h-.12,black,-.105)
                f.panel(s,z+h*.44,w-.12,.073,black,-.09)
            # Rear sash windows facing the light well.
            r = back.length/2+j*2.43
            back.panel(r,z+.22,1.51,2.08,"604f48")
            back.panel(r,z+.29,1.35,1.92,room_window("526572",*back.pt(r,z)),.066)
            if m.detail:
                back.panel(r,z+1.15,1.35,.09,black,.105)
                back.box(r,z+.13,1.62,.19,.11,coping,.05)
            if floor in (10,11):
                f.panel(s,z+2.83,1.66,.43,shade,.07)
                f.panel(s,z+2.89,1.52,.31,stone,.11)
        if floor>=3:
            for s in (Y-1.035,Y+1.035):
                f.box(s,z,.34,.25,h,stone,-.12)
                if floor in (3,10,11,12):
                    f.box(s,z+h+.16,.36,.18,.43,edge,.075)
                    f.box(s,z+h+.29,.22,.16,.19,shade,.13)

    # Two carved belt courses and a deep, dark bracketed cornice.
    for z in (12.3,34.2):
        ledge(z-.42,.10,.18,shade)
        ledge(z-.24,.34,.17,stone)
        ledge(z-.07,.46,.13,edge)
        for i in range(4):
            f.box(Y+(i-1.5)*2.07,z-.69,.33,.38,.45,stone,.06)
    ledge(44.42,.16,.19,edge)
    ledge(44.61,.25,.49,iron)
    ledge(45.1,.4,.58,black)
    ledge(45.68,1.04,.19,iron)
    ledge(45.87,1.09,.16,black)
    for i in range(13):
        s = .37+i*.65
        f.box(s,45.04,.21,.75,.64,iron,.47)
        if m.detail:
            f.box(s,45.48,.31,.81,.17,"56534c",.52)
    if m.detail:
        for z in (8.17,11.72,33.62,44.82):
            for i in range(32):
                f.box(.23+i*.26,z,.127,.28,.17,edge if z<40 else "595856",.12)
        for s,z in ((Y-.39,19.6),(Y+1.68,36.07)):
            f.box(s,z,.68,.51,.41,"b9b4a4",.05)
            f.panel(s,z+.07,.57,.27,iron,.33)

    # Parapet, three separate service volumes and two round tank profiles.
    def inner_north(x):
        return north(x) - .19

    def inner_south(x):
        return SOUTH + .19

    for low, high in ((south, inner_south), (inner_north, north)):
        m.prism(strip(-X, X, low, high), 46.03, 46.56, side, cap=coping)
    for a in (-X, X-.19):
        m.prism(strip(a, a+.19, inner_south, inner_north), 46.03, 46.56, stone, cap=coping)
    for x,w,d,top in ((-10.27,9.50,2.73,48.13),(1.86,9.30,3.59,48.63),(10.59,3.44,3.30,48.83)):
        y = SOUTH+d/2+.195
        m.box(x,y,46.03,w,d,top-46.16,brick("998373"))
        m.box(x,y,top-.13,w,d,.13,"d4cfc2")
        if m.detail:
            for i in (-1,1):
                m.box(x+i*w*.27,y+d/2,46.53,.86,.09,.81,iron)
                for j in range(4):
                    m.box(x+i*w*.27,y+d/2+.05,46.62+j*.19,.8,.08,.05,shade)
    for x,r,tint in ((1.95,1.04,"876858"),(5.12,1.35,"b6a78f")):
        m.column(x,SOUTH+1.84,48.63,r,.94,brick(tint),16)
        m.column(x,SOUTH+1.84,49.57,r+.06,.43,metal("918679"),16,upper=.07)
        if m.detail:
            for z in (48.79,49.42):
                m.column(x,SOUTH+1.84,z,r+.025,.05,iron,16,cap=False)
    for x,y,w,d in ((-7,1.26,2.95,1.35),(-2.7,2,1.9,1.62),(7.1,1.9,3.8,1.28),(12,.9,1.61,1.6)):
        y += SOUTH+Y
        m.box(x,y,46.03,w,d,.69,"b8b7ae",top="dedbce")
        for sign in (-1,1):
            m.column(x+sign*w*.23,y,46.72,min(w,d)*.205,.08,iron,10)
