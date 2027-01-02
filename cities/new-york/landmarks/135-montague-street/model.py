"""Montague Street shopfront with a three-bay stone colonnade."""
from math import cos, sin, tau
from art import glass, metal, room_window, brick

PLACE = dict(name="133–135 Montague Street", at=[-73.99387323, 40.69492316],
             angle=-19.63339, group="building", view=[0, -11, 5.5, 20.98, 58, 11], frame=420,
             detail=65, replace=[[0, 0, 2, 2]])

F = -13.631
plan = [(-6.037, F), (6.068, F), (6.062, -1.074), (6.061, 3.768),
        (6.056, 13.502), (-6.048, 13.758), (-6.040, -5.759)]
stone, light, recess = "d6c8b6", "eddfca", "ad9c89"
iron, slate = metal("28303a"), metal("59626b")


def build(m):
    fine = m.detail
    deck = 9.77
    m.prism(plan, 0, deck, brick("876453"), cap="686669")
    # A shallow limestone facing and the granite water table.
    def face(x, z, w, h, out, paint, start=-.015):
        m.box(x, F-(start+out)/2, z, w, out-start, h, paint)

    face(.015, 0, 12.09, 9.55, .08, stone)
    face(0, 0, 7.12, .55, .18, "978e86")
    face(0, .55, 7.18, .15, .23, light)
    for x in (-5.76, -3.39, 3.39, 5.79):
        face(x, 0, .47, 8.38, .19, stone)
        face(x, 0, .50, .48, .24, recess)
        face(x, 8.05, .51, .34, .29, light)

    # Narrow outer lights above the doors, broad central display windows.
    def opening(x, z, w, h, bar, door=False):
        face(x, z, w, h, .137, iron)
        pane = glass("263444") if door else room_window(
            "537088" if z > 4 else "426070", x, F, z)
        face(x, z+.09, w-.16, h-.18, .16, pane, .13)
        face(x, z+h-bar, w, .082, .2, iron, .12)
        if door:
            face(x, z+.07, .07, h-bar-.07, .21, iron, .115)
            if fine:
                for dx in (-.11, .11):
                    face(x+dx, 1, .035, .32, .24, metal("bcc0be"), .15)
        else:
            face(x, z-.075, w+.12, .075, .245, light if z > 4 else iron)
            if fine:
                for dx in (-1, 1):
                    face(x+dx*(w/2+.05), z, .1, h, .21, stone)
                face(x, z+h, w+.1, .09, .18, recess)

    for x in (-2.14, 0, 2.14):
        opening(x, .78, 1.72, 3.38, .78)
        opening(x, 5.65, 1.72, 2.23, .64)
        face(x, 4.41, 1.67, 1.01, .109, recess)
        face(x, 4.46, 1.57, .91, .14, stone)
        if fine:
            for dx in (-.84, .84):
                face(x+dx, 4.56, .095, .69, .186, light)
                for z in (4.63, 5.12):
                    face(x+dx, z, .16, .075, .21, recess)
    for z in (4.23, 5.46):
        face(0, z, 6.31, .085, .183, light)

    # Engaged columns, stepped collars and flared capitals.
    for x in (-3.21, -1.07, 1.07, 3.21):
        if fine:
            profile = [(.29,.69),(.29,.78),(.25,.82),(.27,.87),(.22,.94),
                       (.193,7.83),(.22,7.87),(.20,7.94),(.28,8.22),(.29,8.31)]
        else:
            profile = [(.27,.69),(.22,.94),(.19,7.9),(.29,8.31)]
        m.lathe(x, F-.21, profile, light, 14 if fine else 8)
        face(x, 8.3, .6, .1, .53, stone)
        if fine:
            for dx in (-.15, 0, .15):
                m.beam((x+dx*.7, F-.35, 7.94), (x+dx, F-.46, 8.22),
                       .036, stone, 5, .068)

    def roundel(x, z, r, out, paint):
        n = 16 if fine else 8
        m.beam((x, F-.07, z), (x, F-out, z), r, paint, n)
        center = (x, F-out, z)
        def edge(i):
            return (x+r*cos(tau*i/n), F-out, z+r*sin(tau*i/n))
        for i in range(n):
            m.tri(center, edge(i), edge(i+1), paint)

    for x in (-4.58, 4.58):
        opening(x, 5.83, 1.36, 2.2, .62)
        roundel(x, 5.04, .41, .155, light)
        roundel(x, 5.04, .32, .178, "82919a")
        opening(x, .01, 1.52, 3.0, .52, True)
        for dx in (-.84, .84):
            face(x+dx, .01, .16, 3.36, .22, light)

    # Broken scroll pediment over the secondary entrance.
    face(4.58, 3.02, 1.85, .28, .225, stone)
    for sign in (-1, 1):
        path = [(4.58+sign*u, F-.23, z) for u,z in
                [(1,3.31),(.68,3.39),(.32,3.61),(.23,3.63)]]
        for a,b in zip(path,path[1:]):
            m.beam(a,b,.086,light,6)
        roundel(4.58+sign*.24, 3.59, .13, .34, recess)
    m.lathe(4.58,F-.17,[(.13,3.27),(.07,3.68),(.19,3.97),(.12,4.05)],light,8)
    # Canvas hood, valance, projecting blade and paired sconces.
    m.prism([(-5.57,F-1.48),(-3.59,F-1.48),(-3.59,F),(-5.57,F)],
            3.21,3.95,iron,roof=[(-5.57,F-.19),(-3.59,F-.19),(-3.59,F),(-5.57,F)],bottom=True)
    face(-4.58, 3, 1.98, .21, 1.48, iron, 1.41)
    for z in (4.9, 7.53):
        face(-3.63,z,.09,.105,.87,iron)
    face(-3.63,4.33,.12,3.45,1.31,iron,.56)
    if fine:
        for x in (-5.75,-3.52):
            face(x,2.12,.11,.52,.35,iron)
            face(x,2.22,.2,.36,.55,"d2c6ab",.32)
            for z in (2.16,2.58):
                face(x,z,.25,.06,.58,iron,.29)

    # Rosette frieze below a dentilled cornice and three open parapet panels.
    for z,h,out,col in [(8.4,.13,.45,light),(8.53,.13,.32,stone),
                        (8.66,.49,.195,stone),(9.15,.16,.31,recess),
                        (9.31,.12,.45,stone),(9.43,.14,.54,light)]:
        face(.01,z,12.07,h,out,col)
    if fine:
        for j in range(6):
            roundel(-5.7+2.28*j,8.91,.163,.235,light)
            roundel(-5.7+2.28*j,8.91,.093,.26,recess)
        for j in range(73):
            face(-5.9+j*.164,9.16,.082,.145,.38,light,.29)
    face(0,9.57,11.99,.24,.24,stone,-.19)
    for x,w in [(-4.55,2.89),(-1.06,.44),(1.06,.44),(4.55,2.89)]:
        face(x,9.81,w,.6,.2,stone,-.15)
        if fine:
            face(x,9.89,w-.15,.43,.225,light,.18)
    for center in (-2.12,0,2.12):
        for j in range(8):
            x = center + (j-3.5)*.205
            if fine:
                m.lathe(x,F-.035,[(.074,9.81),(.043,9.93),(.079,10.06),
                                    (.04,10.29),(.074,10.41)],light,6)
            else:
                m.column(x,F-.035,9.81,.064,.6,light,5,cap=False)
    face(0,10.41,12,.105,.26,light,-.21)

    # Rear wall follows the slight skew of the survey. Sparse service openings.
    for x in (-3.8,-1.38,1.04,3.46):
        y = 13.63-.02116*x
        for z in (1.15,5.67):
            m.box(x,y,z,1.36,.18,1.86,iron,-.02116)
            m.box(x,y+.095,z+.09,1.17,.055,1.67,room_window("526472",x,y,z),-.02116)
            if fine:
                m.box(x,y+.083,z+.99,1.34,.14,.07,iron,-.02116)
                m.box(x,y,z-.1,1.51,.4,.1,recess,-.02116)
    for x in (-5.91,5.92):
        m.box(x,-.1,deck,.21,26.8,.29,"96847a")
    m.box(0,13.47,deck,11.98,.22,.29,"96847a",-.02116)
    # Weathered membrane, raised curbs, air handlers and short duct links.
    if fine:
        for j in range(8):
            m.box(-5.1+j*1.46,0,deck,.035,26.52,.025,"797777")
    for x,y,w,d in [(2.91,-6.6,2.1,2.85),(3.54,.55,1.78,2.64),
                    (-.42,-2.32,1.38,1.61),(-2.95,-4.72,1.07,1.38)]:
        m.box(x,y,deck,w+.22,d+.22,.16,slate)
        m.box(x,y,9.93,w,d,.81,metal("aba9a0"))
        m.box(x,y,10.74,w+.07,d+.07,.09,metal("c4c2ba"))
        m.column(x,y,10.83,w*.32,.07,iron,14 if fine else 8)
        m.column(x,y,10.9,w*.11,.04,slate,8)
        if fine:
            for j in range(5):
                m.box(x,y-d/2,10.09+.105*j,w*.74,.075,.052,slate)
    for x,y,w,d in [(3.23,-3.15,.74,4.42),(1.4,-2.41,2.54,.76),
                    (3.22,-10.26,.64,4.52)]:
        m.box(x,y,deck,w,d,.43,metal("938e89"))
