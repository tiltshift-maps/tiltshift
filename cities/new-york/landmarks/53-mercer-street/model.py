"""53 Mercer. Local x runs up Mercer, depth increases toward Greene."""
from art import brick, glass, metal, room_window

PLACE = dict(name="53 Mercer Street", at=[-74.00120758, 40.7219177],
             angle=57.222009, group="building", replace=[[0, 0, 2, 2]],
             frame=320, view=[0, -14.56, 5.8, 21.45, 34, -63])


def build(m):
    front = -14.56058
    end = 14.56115
    step = 12.11
    left, right = -3.93296, 3.92585

    def plan(y):
        d = (y-front)/(end-front)
        return (left+.00696*d, y), (right+.00689*d, y)

    def strip(a, b):
        return [*plan(a), *reversed(plan(b))]

    oxblood = brick("994837")
    common = brick("856255")
    deck = "b3aa99"
    ivory = metal("ede3d2")
    shadow = "938373"
    stone = "d9c1a3"
    bronze = metal("766258")
    copper = metal("bb7554")
    pale = metal("e39b70")
    m.prism(strip(front, end), 0, 5.8, common, cap=False)
    m.cap(strip(step, end), 5.8, deck)
    m.prism(strip(front, step), 5.8, 11.36, common, cap=deck)

    def face(x, z, w, h, color, depth, start=-.02):
        assert min(w, h, depth-start) > 0
        m.box(x, front-(depth+start)/2, z, w, depth-start, h, color)

    # Street brick, narrow stone lintels and two-over-two weighted sashes.
    face(0, 3.95, 7.847, 7.07, oxblood, .035)
    for z, h in ((4.55, 2.44), (8.10, 2.03)):
        for i, x in enumerate((-2.62, 0, 2.62)):
            pane = room_window(("566976", "52616b", "667785")[i], x, front, z)
            face(x, z, 1.28, h, bronze, .082)
            face(x, z+.08, 1.12, h-.16, pane, .111, .06)
            face(x, z+h*.5, 1.17, .075, bronze, .154, .075)
            face(x, z-.115, 1.41, .125, stone, .205)
            face(x, z+h, 1.46, .235, stone, .147)
            if m.detail:
                face(x, z+.045, .035, h-.09, shadow, .137, .074)
                for side in (-1, 1):
                    face(x+side*.595, z+.035, .062, h-.07, shadow, .134, .052)
                face(x, z+h-.046, 1.32, .046, shadow, .17)
                face(x, z-.15, 1.31, .036, bronze, .123)

    # Pressed metal entablature. Four fluted blocks interrupt the recessed frieze.
    for z, h, d, tint in [(10.73,.09,.19,pale), (10.82,.35,.116,copper),
                          (11.17,.12,.28,bronze), (11.29,.16,.43,copper),
                          (11.45,.15,.51,pale)]:
        face(0, z, 7.84, h, tint, d)
    for x in (-3.58,-1.31,1.31,3.58):
        face(x,10.82,.43,.35,stone,.214)
        if m.detail:
            for dx in (-.14,0,.14):
                face(x+dx,10.835,.06,.32,copper,.245,.195)
    for x, w in [(-2.45,1.57),(0,1.91),(2.45,1.57)]:
        face(x,10.895,w,.205,bronze,.14,.09)
        if m.detail:
            face(x,10.932,w-.17,.126,copper,.167,.12)
    for i in range(19):
        x = (i-9)*.41
        face(x,11.045,.175,.245,copper,.38,.105)
        if m.detail:
            face(x,11.21,.223,.08,pale,.416,.26)
    if m.detail:
        for z,d in [(10.755,.23),(11.36,.46),(11.54,.55)]:
            face(0,z,7.85,.036,stone,d,d-.105)

    # Shop with two unequal door leaves on each side of the display.
    face(0,0,7.84,3.84,"c9bdac",.068)
    for i, (x,w) in enumerate([(-2.61,1.54), (0,3.11), (2.61,1.54)]):
        pane = room_window(("595752","75675a","54626a")[i],x,front,.72)
        face(x,.04,w,3.63,ivory,.109,.052)
        face(x,3.15,w-.085,.51,pane,.136,.085)
        face(x,2.985,w,.135,ivory,.187,.08)
        if i == 1:
            face(x,.74,w-.09,2.18,pane,.142,.08)
            face(x,.59,w,.14,ivory,.21,.09)
            face(x,.73,.044,2.23,shadow,.174,.103)
            for dx in (-.76,.76):
                face(dx,.19,1.35,.31,"b6aa97",.139,.1)
                if m.detail:
                    face(dx,.23,1.27,.225,ivory,.166,.12)
        else:
            sign = 1 if i == 2 else -1
            for dx, width in [(-.435,.385),(.241,.767)]:
                cx = x+sign*dx
                face(cx,.74,width,2.17,pane,.143,.09)
                face(cx,.33,width,.247,"ad9b86",.153,.095)
                if m.detail:
                    face(cx,.371,width-.064,.17,ivory,.176,.14)
            face(x-sign*.199,.14,.055,2.84,ivory,.173,.103)
            face(x,.03,w,.112,bronze,.218)
            if m.detail:
                face(x-sign*.105,.83,.044,.41,bronze,.222,.082)
    for x in (-3.69,-1.72,1.72,3.69):
        face(x,0,.337,.29,ivory,.317)
        face(x,.29,.263,3.24,ivory,.248)
        face(x,3.53,.397,.265,stone,.334)
        if m.detail:
            face(x,.31,.137,3.18,"cec4b4",.272,.23)
            for dx in (-.147,0,.147):
                face(x+dx,3.57,.086,.169,ivory,.395,.291)
            face(x,3.79,.456,.084,ivory,.36)
    for z,h,d,c in [(3.82,.09,.302,shadow),(3.91,.296,.229,ivory),
                    (4.206,.106,.33,stone),(4.312,.083,.408,ivory)]:
        face(0,z,7.85,h,c,d)
    # Small unlettered projecting blade.
    m.box(-1.72,front-.73,3.42,.064,1.11,.066,bronze)
    m.box(-1.72,front-.91,2.87,.047,.681,.559,ivory)

    # Lower rear roof and back wall. The courtyard fenestration is inferred.
    for y,z,h in [(end,1.1,1.49),(end,3.66,1.5),(step,6.37,1.84),(step,8.96,1.69)]:
        for x in (-2.39,0,2.39):
            m.box(x,y,z,1.2,.105,h,bronze)
            m.box(x,y+.059,z+.06,1.06,.062,h-.12,room_window("48565d",x,y,z))
            if m.detail:
                m.box(x,y+.074,z+h*.49,1.14,.089,.072,shadow)
                m.box(x,y+.06,z-.09,1.39,.24,.115,stone)
    for x in (-3.81,3.81):
        m.box(x,-1.18,11.36,.185,26.52,.235,shadow)
        m.box(x,13.34,5.8,.19,2.42,.22,shadow)
    m.box(0,11.99,11.36,7.43,.2,.235,shadow)
    m.box(0,14.45,5.8,7.43,.18,.22,shadow)
    m.box(0,-14.4,11.36,7.43,.31,.24,bronze)
    # Low service cluster near the back. No tank on this roof.
    for x,y,w,d in [(-1.65,8.45,1.19,3.7),(.02,8.45,1.19,3.7),
                    (2.16,4.81,1.09,1.59),(-2.35,-3.1,1.16,1.89)]:
        m.box(x,y,11.36,w+.14,d+.14,.21,bronze)
        m.box(x,y,11.57,w,d,.68,metal("d5d1c4"))
        for dy in ([-1.15,0,1.15] if d>3 else [0]):
            m.column(x,y+dy,12.25,.416,.087 if m.detail else .145,metal("647074"),12 if m.detail else 8)
            if m.detail:
                m.column(x,y+dy,12.337,.29,.029,shadow,12)
                for k in range(-2,3):
                    m.box(x+.099*k,y+dy,12.36,.026,.51,.035,stone)
    if m.detail:
        for x in (-2.94,2.97):
            m.box(x,-1,11.36,.084,24,.043,"998d7c")
        for y in (-11,-8,-5,-2,1,4):
            m.box(0,y,11.36,5.78,.036,.024,"9b9385")
