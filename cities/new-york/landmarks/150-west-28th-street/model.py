"""Dezer Industrial Building. Local north faces the Flower District."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Dezer Industrial Building", at=[-73.99282199, 40.74676847],
             angle=-28.988, group="building", view=[0, 0, 34, 18.91, 43, -170],
             detail=105, replace=[[0, 0, 4, 4]])

stone = ashlar("d2bfa4")
trim = "ebdab9"
buff = brick("ae8766")
flank = brick("a97759")
roof = "9a9690"
shadow = "584339"
bronze = metal("503c34")
west, east = -11.25, 11.83
front = 14.23


def build(m):
    def lights(w, n, z, h, face=False):
        span = w.length / n
        width = min(2.03, span * (.74 if face else .59))
        for i in range(n):
            s = (i+.5)*span
            pane = room_window(("384751", "495862", "354451")[i % 3], *w.pt(s, z))
            if m.detail:
                w.panel(s, z-.09, width+.19, h+.18, shadow, .045)
                w.panel(s, z-.14, width+.26, .095, stone, .095)
                w.panel(s, z+h*.66, width, .075, bronze, .115)
                w.panel(s, z, .07, h, bronze, .12)
            w.panel(s, z, width, h, pane, .08)
            if face and m.detail:
                for dx in (-.33, 0, .33):
                    w.panel(s+dx, z-.78, .22, .5, "907055", .07)

    def course(w, z, h, color):
        w.box(w.length/2, z, w.length, .26, h, color, .07)

    def needle(w, s, z, h):
        x, y = w.xy(s, .19)
        m.column(x, y, z, .28, h, stone, 6)
        m.column(x, y, z+h, .34, .19, trim, 6)
        m.column(x, y, z+h+.19, .32, .58, trim, 6, .035)
        if m.detail:
            m.column(x, y, z-.4, .06, .4, stone, 6, .28)
            m.column(x, y, z+.24, .33, .14, trim, 6)
            w.panel(s, z+.49, .105, h-.61, "aa9277", .49)

    # Deep two-storey base and the paired retail wings.
    w = m.wall((east, front), (west, front))
    m.prism([(west,-15.73),(east,-15.73),(east,front),(west,front)], 0, 9.7, stone, cap=roof)
    bay = w.length/9
    lights(w, 9, 6.42, 2.58, True)
    course(w, 9.36, .32, trim)
    for i in range(9):
        s = bay*(i+.5)
        portal = 3 <= i <= 5
        w.panel(s, 0, 2.22, 4.85, bronze, .08)
        if portal:
            w.arch(s, 3.61, 2.22, 1.97, bronze, .12)
            w.arch(s, 3.65, 2.01, 1.78, glass("51484a"), .15)
            w.box(s, 2.84, 2.32, .36, .52, bronze, .19)
            if m.detail:
                for j in (-1,0,1):
                    p = s+j*.73
                    w.arch(p, 5.32, .68, .87, "a18a72", .18, 6)
                    w.arch(p, 5.33, .52, .76, trim, .21, 6)
                w.panel(s, 3.5, .075, 1.9, bronze, .22)
        else:
            w.box(s, 2.91, 2.48, 1.08, .36, "324b48" if i>5 else "3e3640", .47)
            w.panel(s, 3.32, 2.04, 1.41, glass("52636a"), .15)
        w.panel(s, .12, 2.04, 2.58, glass("2c393c"), .15)
        w.panel(s, .1, .1, 2.66, bronze, .23)
        if i==5:
            w.box(s, 2.71, 2.38, .55, .11, "b29867", .28)
            for dx in (-.14,.14):
                w.panel(s+dx, .94, .06, .56, "d4b377", .26)
    for i in range(3,7):
        needle(w, i*bay, 3.81, 2.23)
        w.panel(i*bay, 0, .33, 1.26, "817573", .11)

    # Successive front and rear setbacks have different elevations.
    tiers = [
        (40, [(east,front),(west,front)], [9], 9),
        (46.7, [(east,11.8),(7.13,11.77),(4.94,13.77),(-5.35,13.65),(-7.17,11.92),(west,11.88)], [3,1,4,1,3], 2),
        (54.8, [(east,9.7),(6.77,9.71),(4.61,11.66),(-4.28,11.59),(-6.08,9.81),(west,9.81)], [3,1,3,1,3], 2),
        (61.7, [(east,8.22),(6.19,8.18),(4.06,10.21),(-3.66,10.08),(-5.45,8.3),(west,8.33)], [3,1,3,1,3], 2),
        (63.9, [(east,7.52),(5.91,7.52),(3.78,9.56),(-3.38,9.45),(-5.18,7.67),(west,7.66)], [3,1,3,1,3], 1)]
    backs = [(46.5,-12.57),(52.4,-11.24),(58.7,-10.14),(63.9,-9.42)]
    bottom = 9.7
    for k,(top, edge, counts, floors) in enumerate(tiers):
        mid = -5
        m.prism([(west,mid),(east,mid)]+edge, bottom, top, buff, cap=roof)
        for j,n in enumerate(counts):
            wall = m.wall(edge[j], edge[j+1])
            pitch = (top-bottom)/floors
            for f in range(floors):
                lights(wall,n,bottom+f*pitch+pitch*.2,pitch*.62,True)
            for i in range(n+1):
                s = i*wall.length/n
                if i<n:
                    wall.box(s+.1,bottom,.24,.28,top-bottom,stone if j%2 else buff,.09)
                if not k and 0<i<n:
                    needle(wall,s,36.1,3.8 if i in (3,6) else 2.79)
                    if m.detail:
                        wall.arch(s-bay/2,36.33,2.25,3.13,shadow,.025)
                if m.detail and i<n and k:
                    for u in range(4):
                        wall.panel(s+(u+.5)*wall.length/n/4,top-.56,.16,.43,"84674e",.13)
            course(wall,top-.13,.13,stone)
            if not k:
                course(wall,35.82,.19,stone)
                course(wall,10,.33,trim)
        bottom = top

    bottom = 9.7
    for (top,y),count in zip(backs,(11,2,2,1)):
        m.prism([(west,y),(east,y),(east,-5),(west,-5)],bottom,top,flank,cap=roof)
        step = (top-bottom)/count
        for i in range(count):
            lights(m.wall((west,y),(east,y)),8,bottom+(i+.19)*step,min(2.28,.61*step))
        bottom = top
    for floor in range(16):
        z = 10.4+floor*3.32
        # Unbroken masonry above the party walls, with recessed loft bays.
        for x,limit in [(east,24),(west,15.8)]:
            if z<limit: continue
            a,b = (x,-8.86),(x,7.21)
            lights(m.wall(a,b) if x==east else m.wall(b,a),5,z,2.08)
    for x in (east,west):
        for i in range(6):
            m.box(x,-8.86+i*3.214,24 if x==east else 15.8,
                  .23,.34,39.9 if x==east else 48.1,stone)

    # Interlocking lift house, lower service roofs and tank platform.
    for z,ring in [
        (67,[(2.42,-7.34),(9.42,-7.34),(9.42,-1.94),(5.64,-1.94),(5.64,-1.41),(2.42,-1.41)]),
        (68.4,[(.71,-.63),(5.64,-.63),(5.64,-1.94),(9.42,-1.94),(9.42,3.02),(4.45,3.02),(4.45,2.43),(.71,2.43)]),
        (67.2,[(-3.96,-.2),(.71,-.2),(.71,2.43),(-3.68,2.43),(-3.96,2.49)]),
        (70.6,[(-3.68,2.43),(4.45,2.43),(4.45,7.85),(-3.68,7.85)])]:
        m.prism(ring,63.9,z,flank,cap="c6beb1")
    for x,y,r in [(4.1,-5.55,1.38),(4.2,-2.63,1.19),(7.6,-4.4,1.67)]:
        m.column(x,y,67,r*.73,.45,bronze,10)
        m.column(x,y,67.45,r,2.51,metal("928777"),14)
        m.column(x,y,69.96,r+.06,.52,"b4aba0",14,.09)
        if m.detail:
            for z in (67.7,68.65,69.7):
                m.column(x,y,z,r+.045,.08,bronze,14)
    for i in range(3):
        m.box(-8.6,-5+i*3.6,63.9,2.25,2.78,.42,metal("bab6ae"))
    if m.detail:
        for y in (-5,-1.4,2.2):
            for j in range(5):
                m.box(-8.6,y+j*.44-.88,64.32,1.96,.13,.06,metal("787674"))
        for x in (-3.39,3.99):
            m.box(x,7.88,64,.49,.45,6.6,stone)
        for j in range(3):
            m.box(.39,7.9,69.63+j*.31,7.15,.12,.1,trim)
    for i in range(8):
        m.box(-3.42+i*1.08,7.87,67.3,.25,.24,3.3,stone)
