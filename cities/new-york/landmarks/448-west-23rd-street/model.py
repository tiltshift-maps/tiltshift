"""Max Schwerin's West 23rd Street house. Local +Y faces the street."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Max Schwerin House · 448 West 23rd Street",
             at=[-74.00334412, 40.74705662], angle=-29.06, group="building",
             replace=[[0, 0, 2, 2]], frame=320, view=[.1, 11.5, 10.3, 20.54, 48, -126])

# Custom 450 to the west, footprint boundary with pending 446 to the east.
house = [(3.796,13.138), (-4.101,13.133), (-4.086,12.418),
         (-4.064,-3.516), (-4.062,-5.574), (3.796,-5.574)]
wing = [(3.796,-5.574), (-.930,-5.574), (-.940,-9.755), (-1.500,-9.757),
        (-1.505,-14.976), (-.018,-16.850), (1.858,-16.849), (3.792,-14.813)]
wing_roof = 8.80
# One continuous coping with mitred corners, open against the main wall.
return_edge = [(3.636,-5.574), (3.632,-14.749), (1.789,-16.689),
               (.059,-16.690), (-1.345,-14.920), (-1.340,-9.917),
               (-.780,-9.915), (-.770,-5.574)]
stone, trim, shadow = 'b58f74', 'd0aa89', '805c48'
iron, wood, bronze = metal('262427'), '302525', metal('bd9056')


def build(m):
    masonry = brick('965e49')
    m.prism(house, 0, 18.6, masonry, '857f76')
    m.prism(wing, 0, wing_roof, masonry, '77736d')
    f = m.wall(*house[:2])
    box = f.box
    f.panel(3.948, 0, 7.895, 18.6, stone, .018)
    box(3.948, 2.72, 7.88, .26, .23, trim, .12)
    box(3.948, .05, 7.88, .16, .24, shadow, .08)

    # Segmented head with a raised outer lip and a shaded soffit.
    def curve(x, z, radius, rise, depth, thick, paint, round_head=False):
        n = (12 if round_head else 6) if m.detail else 4
        def section(i):
            a = pi*i/n
            u = x - radius*cos(a)
            h = z + rise*(sin(a) if round_head else sin(a)**2)
            return [f.pt(u,h,depth), f.pt(u,h+thick,depth),
                    f.pt(u,h+thick,.04), f.pt(u,h,.04)]
        for i in range(n):
            a, b = section(i), section(i+1)
            m.quad(a[0],b[0],b[1],a[1],paint)
            m.quad(a[1],b[1],b[2],a[2],paint)
            m.quad(a[3],b[3],b[0],a[0],shadow)

    for row,(z,h,w) in enumerate(((.42,1.94,1.26),(3.1,3.55,1.37),
                                   (8.12,2.38,1.29),(11.7,2.06,1.27),(14.93,1.63,1.24))):
        for x in (1.49,3.95,6.41):
            if x==1.49 and row<2:
                continue
            pane = room_window('46515a', *f.pt(x,z))
            f.panel(x,z-.06,w+.16,h+.15,wood,.05)
            spring = z+h-.13
            f.panel(x,z,w,h-.13,pane,.075)
            for i in range(6):
                u,v = i/3-1,(i+1)/3-1
                m.quad(f.pt(x+u*w/2,spring,.075), f.pt(x+v*w/2,spring,.075),
                       f.pt(x+v*w/2,spring+.13*(1-v*v),.075),
                       f.pt(x+u*w/2,spring+.13*(1-u*u),.075),pane)
            curve(x,spring+.03,w/2+.22,.17,.19,.16,trim)
            box(x,z-.16,w+.55,.34,.13,trim,.15)
            for sign in (-1,1):
                side = x+sign*(w/2+.145)
                box(side,z-.04,.15,.15,h,trim,.105)
                if m.detail and row>=2:
                    box(side,z-.33,.17,.22,.17,shadow,.12)
                    box(side,z-.25,.22,.28,.08,stone,.14)
            if m.detail:
                curve(x,spring+.19,w/2+.33,.18,.32,.09,stone)
                f.panel(x,z,w*.045,h,wood,.111)
                f.panel(x,z+h*.49,w,.075,wood,.114)
                if not row:
                    for k in range(-3,4):
                        box(x+k*.16,z,.032,.05,h-.13,iron,.18)
                    box(x,z+.77,w,.05,.055,iron,.18)
                if (row,x) in [(2,1.49),(4,3.95)]:
                    box(x+.28,z,.53,.42,.36,'a59d90',.26)
                    f.panel(x+.28,z+.06,.42,.24,'514f49',.48)

    # Stoop, paired doors, fanlight, pilasters and projecting pediment.
    x = 1.49
    box(x,0,2.36,1.06,2.94,stone,.52)
    for k in range(13):
        box(x,0,2.31,.252,(13-k)*.21,stone,1.18+.25*k)
        if m.detail:
            box(x,(13-k)*.21-.055,2.36,.29,.06,trim,1.20+.25*k)
    for s in (x-1.11,x+1.11):
        m.beam(f.pt(s,3.86,.89),f.pt(s,1.08,4.27),.047,iron)
        box(s,3.82,.09,1,.09,iron,.49)
        for k in range(0,13,2 if m.detail else 6):
            box(s,(13-k)*.21,.045,.045,1.08,iron,1.18+.25*k)
        box(s,2.92,.08,.08,.95,iron,.93)
        box(s,2.95,.34,.38,3.99,trim,.2)
        box(s,5.89,.42,.54,1.05,stone,.31)
        box(s,6.85,.58,.75,.17,trim,.36)
        if m.detail:
            f.panel(s,3.17,.18,2.56,shadow,.41)
            f.panel(s,3.23,.12,2.44,stone,.43)
            for z,r in [(6.12,.15),(6.63,.22)]:
                m.beam(f.pt(s-.17,z,.57),f.pt(s+.17,z,.57),r,trim,8)
    f.arch(x,2.92,1.98,3.93,wood,.09,14)
    f.arch(x,5.84,1.75,.91,glass('504a43'),.14,12)
    curve(x,5.84,1.03,1,.39,.16,trim,True)
    for s in (1.03,1.95):
        f.panel(s,3,.85,2.76,'211e20',.146)
        if m.detail:
            for z,h in [(3.18,.55),(3.93,1.62)]:
                box(s,z,.65,.09,h,wood,.19)
                f.panel(s,z+.07,.51,h-.14,'19191c',.25)
            box(s+(.34 if s<x else -.34),3.97,.055,.09,.39,bronze,.24)
    box(x,6.99,2.92,.78,.17,trim,.39)
    curve(x,7.14,1.49,.43,.77,.14,trim)
    if m.detail:
        for k in range(-4,5):
            box(x+k*.27,6.84,.13,.24,.16,stone,.59)
        for k in range(-5,6):
            box(x+k*.22,7.15,.23,.42,.42-.014*k*k,shadow,.25)

    # Deep dark cornice with paired consoles and recessed gilded fields.
    box(3.945,17.37,7.88,.38,1.12,wood,.2)
    for z,d,h in [(17.32,.46,.12),(18.31,.71,.14),(18.48,.87,.18)]:
        box(3.945,z,7.88,d,h,iron,d/2)
    for s in (.23,2.43,2.83,5.05,5.45,7.67):
        box(s,17.29,.28,.57,.96,iron,.35)
        box(s,17.99,.32,.8,.31,wood,.4)
        if m.detail:
            box(s,17.33,.34,.69,.17,'534039',.35)
    for s in (1.36,3.95,6.54):
        f.panel(s,17.58,1.66,.36,bronze,.41)
        f.panel(s,17.63,1.54,.26,wood,.43)
    if m.detail:
        for k in range(27):
            box(.3+.28*k,18.15,.13,.22,.17,iron,.51)

    # Garden elevation and dining-room bay. No openings through party walls.
    def garden(wall, positions, floors):
        for z in floors:
            for s in positions:
                pane = room_window('556168', *wall.pt(s,z))
                wall.panel(s,z,1.13,1.96,wood)
                wall.panel(s,z+.08,.98,1.8,pane,.065)
                if m.detail:
                    wall.box(s,z-.09,1.31,.22,.11,'beaa90',.1)
                    wall.panel(s,z+.94,1,.07,wood,.09)
    garden(m.wall(*house[-2:]), [1.45,3.94,6.44], [9.35,12.52,15.58])
    garden(m.wall(*house[-2:]), [1.45], [.54,4.18,6.74])
    for i in (1,3,4,6):
        garden(m.wall(*wing[i:i+2]), [2] if i==1 else [1.34,3.81] if i==3 else [1.23], [.78,4.64])
    m.prism(wing[1:]+wing[:1]+return_edge, wing_roof, 8.99, 'ada494')
    for s in (-3.91,3.64):
        m.box(s,3.78,18.6,.22,18.6,.31,'998a78')
    m.box(-.14,-5.43,18.6,7.30,.23,.25,'a69a86')
    m.box(-.46,3.97,18.6,3.34,3.19,.36,'b8b5ac')
    m.box(-.46,3.97,18.96,3.05,2.9,.08,'a3a198')
    m.box(.47,-2.68,18.6,1.58,1.97,.21,'cdc5b2')
    m.box(.47,-2.68,18.81,1.34,1.75,.11,glass('7b8888'))
    for i,j in [(-3.47,5.74),(3.2,-3.62),(-2.69,1.21)]:
        m.column(i,j,18.6,.21,.76,metal('827870'),8)
        m.column(i,j,19.36,.26,.09,'c7bdb0',8)
