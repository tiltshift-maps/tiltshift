"""48 Willoughby. Local north faces the shopfront."""
from math import cos, sin, pi
from art import brick, ashlar, metal, glass, room_window

PLACE = dict(name="48 Willoughby Street", at=[-73.98691953, 40.69202277],
             angle=-2.622, group="building", replace=[[0, 0, 2, 3]],
             view=[0, 11.5, 6.1, 21.18, 32, 207], frame=320, detail=56)


def build(m):
    buff = "e6d1b1"
    wine = metal("74343a")
    iron = metal("343139")
    zinc = metal("a3a6a2")
    wall = brick("996651")
    deck = "dad8ce"
    box = m.box
    # Take the step from the two CityGML spans, registered to the north edge.
    m.prism([(-3, .01), (3.006, .01), (3.006, 13.34), (-3.013, 13.34),
             (-2.995, 4.67), (-3, 4.67)], -.55, 12, wall, cap=deck)
    m.prism([(-2.845, -13.34), (2.99, -13.34), (3.006, .01),
             (-3, .01), (-3, -8.65), (-2.845, -8.65)], -.55, 8.9, wall, cap="c6c5bb")

    # Shopfront with a separate office entrance on the east and deep display reveals.
    def front(x, z, w, h, reach, paint, start=0):
        assert w > 0 and h > 0 and reach > start
        box(x, 13.34+(reach+start)/2, z, w, reach-start, h, paint)

    stone = ashlar("d6ba98")
    front(0, 0, 5.96, 3.25, .055, iron)
    for x, w in [(-2.8, .36), (1.51, .29), (2.82, .32)]:
        front(x, 0, w, 3.25, .42, stone)
    for x, w in [(-2.06, 1.08), (.45, 1.8)]:
        front(x, 0, w, .42, .41, "bb9674")
        front(x, .42, w, 2.75, .39, iron)
        front(x, .49, w-.09, 2.61, .412, glass("547381"), .385)
        if m.detail:
            front(x, .42, w+.02, .06, .44, zinc, .36)
            front(x, 2.74, w, .045, .43, zinc, .38)
    for x in (-.985, 2.16):
        front(x, .13, .9, 2.33, .082, glass("395463"), .05)
        front(x, 2.54, .9, .56, .083, glass("718894"), .05)
        if m.detail:
            front(x-.31, .84, .045, .58, .15, zinc, .08)
            front(x, .02, .98, .07, .43, stone, .04)
            front(x, 2.46, .98, .055, .12, zinc, .05)
    front(0, 3.2, 5.94, 1.18, .43, stone)
    front(-.63, 3.16, 4.68, .1, .5, zinc)
    front(2.14, 3.32, 1.41, .96, .48, iron)
    front(0, 4.38, 5.95, .34, .46, iron)
    front(0, 4.72, 5.98, 7.37, .15, buff)
    # Projecting office marquee, pale face and claret end panels.
    front(0, 4.93, 5.68, 1.19, 1.14, wine, .12)
    front(0, 4.98, 5.56, 1.09, 1.17, "f1e4cd", 1.13)
    if m.detail:
        for i in range(11):
            front((i-5)*.51, 4.87, .045, .065, 1.11, iron, .15)
        for x in (-2.4, 2.4):
            m.beam((x, 13.48, 6.75), (x, 14.39, 6.1), .032, iron)

    # Long divided office light below the blind arch.
    front(0, 6.12, 4.98, 2.2, .193, iron)
    for i, x in enumerate((-1.8, -.6, .6, 1.8)):
        pane = room_window(("64808b", "8c9c9e")[i%2], x, 13.34, 5.7)
        front(x, 6.18, 1.12, 2.02, .215, pane, .185)
        if m.detail:
            front(x, 7.74, 1.14, .048, .25, iron, .19)
    front(0, 8.3, 5.16, .18, .32, wine)
    for sign in (-1, 1):
        front(sign*2.39, 8.48, .15, 1.39, .235, wine)
        if m.detail:
            front(sign*2.76, 6.14, .16, 5.41, .22, "c6aa87")
    # Continuous segmented arch and the folded metal gable over a shallow fascia.
    def strip(a, b, depth, thickness, paint):
        x,z = a
        u,v = b
        low, high = (13.24 if depth > .5 else 13.45), 13.45+depth
        r = [(x,low,z), (u,low,v), (u,high,v), (x,high,z)]
        t = [(i,j,k+thickness) for i,j,k in r]
        m.quad(*t, paint)
        m.quad(*r[::-1], paint)
        m.quad(r[2],r[3],t[3],t[2],paint)
        m.quad(r[0],r[1],t[1],t[0],paint)

    n = 24 if m.detail else 12
    points = [(2.39*cos(pi*i/n), 9.8+1.78*sin(pi*i/n)) for i in range(n+1)]
    for a,b in zip(points,points[1:]):
        strip(b,a,.16,.15,wine)
    for s in (-1,1):
        m.tri((0,13.49,12.09),(s*2.98,13.49,12.09),(0,13.49,13.64),buff)
        m.tri((0,13.26,12),(s*2.98,13.26,12),(0,13.26,13.55),buff)
        a,b = sorted([(s*2.98,11.94),(0,13.54)])
        strip(a,b,.65,.21,wine)
        strip((a[0],a[1]+.21),(b[0],b[1]+.21),.69,.055,"a65a4c")
        front(2.91*s,11.88,.14,.26,.76,wine)
    # Rear light above the lower wing.
    for x in (-1.8,-.6,.6,1.8):
        box(x,0,9.13,1.01,.12,2.05,iron)
        box(x,-.06,9.21,.88,.05,1.86,room_window("526873",x,0,8.95))
        if m.detail:
            box(x,-.09,10.24,.94,.06,.07,iron)
            box(x,-.07,9.07,1.13,.2,.09,"cbaf91")

    for z,y,d in [(12,6.64,13.24),(8.9,-6.66,13.33)]:
        for x in (-2.73 if z<10 else -2.88,2.88):
            box(x,y,z,.196,d,.25,"aa9280",top="e5d8c5")
        box(0,y-d/2+.1,z,5.24,.18,.18,zinc)
        if m.detail:
            for i in range(1,12):
                box(.05,y-d/2+i*1.1,z,5.29,.03,.018,"b4b4af")
    box(-1.94,3.2,12,1.39,2.96,.14,zinc)
    box(-1.94,3.2,12.14,1.21,2.74,.12,"c1b7a5")
    box(.26,-10.46,8.9,2.55,1.71,.26,iron)
    box(.26,-10.46,9.16,2.33,1.52,.91,zinc)
    for x in (-.27,.79):
        m.column(x,-10.46,10.07,.44,.08,iron,12)
        if m.detail:
            m.column(x,-10.46,10.15,.13,.04,zinc,8)
            for i in range(-2,3):
                box(x,-10.46+i*.12,10.15,.71,.028,.027,"858989")
    for x,y,z in [(2.3,10,12),(-1.98,-5,8.9),(1.9,-11,8.9)]:
        m.column(x,y,z,.16,.56,iron,8)
        m.column(x,y,z+.56,.23,.11,zinc,8)
