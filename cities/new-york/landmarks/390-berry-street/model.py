"""The two street elevations of the offices at Berry and South Eighth."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="390 Berry Street", group="building", angle=-8.130102,
             at=[-73.9658802, 40.7099423], replace=[[0, 0, 4, 4]],
             view=[2, -2, 9, 19.35, 48, -64], detail=54)

clay = brick("ab6049")
pier = brick("bc7052")
limestone = "e1d5bf"
shadow = "604237"
iron = metal("373336")
cap = metal("afa699")
roof = "999692"


def build(m):
    ring = [(-14.053, -12.019), (4.431, -12.017), (13.328, -12.016),
            (14.084, -12.016), (14.077, 12.02), (-7.391, 12.017),
            (-14.083, 12.017), (-14.088, -3.395)]
    m.prism(ring, 0, 17.04, clay, cap=roof)
    east = m.wall(ring[3], ring[4])
    south = m.wall(ring[0], ring[3])
    # Top storey of the corner pavilion and the shorter service head.
    m.box(11.05, -8.46, 17.04, 6.06, 7.11, 3.34, clay)
    m.box(10.76, 10.50, 17.04, 6.62, 3.03, 3.14, pier)
    m.box(10.76, 10.44, 20.18, 6.64, 3.15, .19, cap)
    for z, w, h, paint in [(20.38, 6.44, .19, shadow), (20.57, 6.72, .10, cap)]:
        m.box(11.05, -8.46, z, w, w+1.05, h, paint, top=roof)
    m.box(-13.9, 0, 17.04, .3, 24, .56, pier)
    m.box(-3.24, 11.84, 17.04, 21.4, .32, .56, pier)

    for x,y,a,b,z in [(11.05,-8.46,6.72,7.77,20.70),
                      (10.76,10.44,6.64,3.15,20.40)]:
        for sign in (-1,1):
            m.box(x+sign*(a/2-.13),y,z-.03,.26,b,.03,cap)
            m.box(x,y+sign*(b/2-.13),z-.03,a-.52,.26,.03,cap)
    # Thin metal guards behind the two street cornices.
    for w, lo, hi in [(south,.4,21.8),(east,7.4,20.65)]:
        n = 14 if w is south else 9
        w.box((hi+lo)/2,18.36,hi-lo,.066,.07,iron,-.22)
        for i in range(n+1):
            w.box(lo+i*(hi-lo)/n,17.58,.06,.06,.80,iron,-.22)
        if m.detail:
            for i in range(n):
                for j in (1,2,3):
                    w.box(lo+(i+j/4)*(hi-lo)/n,17.58,.033,.033,.80,iron,-.22)

    def opening(w, x, z, width, height, rise, stone=False, panes=1, blind=False):
        # Elliptical brick or stone archivolt with its own dark inner reveal.
        r = width/2
        spring = z+height-rise
        assert width > .4 and spring > z and 0 < rise <= r+.01
        tint = clay if blind else room_window("425263", *w.pt(x, z))
        band = "eee1cb" if stone else "cd7856"
        n = 8 if m.detail else 4
        w.panel(x, z, width, spring-z, tint, .14)
        for i in range(n):
            def arc(j, extra, depth):
                a = pi*j/n
                return w.pt(x+(r+extra)*cos(a), spring+(rise+extra)*sin(a), depth)
            m.tri(w.pt(x, spring, .14), arc(i, 0, .14), arc(i+1, 0, .14), tint)
            if m.detail:
                for a,b,d,c in [(0,.085,.17,iron),(.085,.235,.19,band)]:
                    m.quad(arc(i,a,d), arc(i,b,d), arc(i+1,b,d), arc(i+1,a,d), c)
        if not m.detail:
            return
        for sign in (-1,1):
            w.panel(x+sign*(r+.04), z, .08, spring-z, iron, .17)
            if stone:
                w.panel(x+sign*(r+.16), z, .15, spring-z, band, .19)
        if not blind:
            w.panel(x, z+(spring-z)*.59, width, .085, iron, .18)
            for i in range(1,panes):
                w.panel(x-r+width*i/panes, z, .12, height-.09, iron, .20)
        if z > 1:
            w.box(x, z-.13, width+.42, .34, .14, "99816c" if stone else shadow, .11)

    # Limestone wraps the corner only as far as the first South Eighth jamb.
    east.box(12.01, 0, 24.02, .12, 8.56, limestone, .03)
    south.box(27.69, 0, .86, .13, 8.56, limestone, .025)
    if m.detail:
        for i in range(1,16):
            east.panel(12.01, i*.53, 24.02, .037, "a99986", .115)
    east.box(12.01, 8.56, 24.02, .32, .18, "b99a81", .06)
    for w, start, end in [(east,7.11,24.02),(south,.06,22.07)]:
        mid = (start+end)/2
        span = end-start
        w.box(mid, 17.04, span, .41, .56, pier, -.17)
        w.box(mid, 17.46, span, .54, .14, shadow, -.09)
        w.box(mid, 16.32, span, .38, .19, shadow, .04)
        if m.detail:
            count = round(span/.56)
            for i in range(count):
                w.box(start+(i+.5)*span/count, 16.51, .28, .31, .53, pier, .05)
            for z in (15.92,16.10):
                w.panel(mid, z, span, .08, shadow, .06)
    for w, x in [(south,25.11),(east,3.55)]:
        for offset in (-1.14,0,1.14):
            opening(w,x+offset,17.32,.69,1.77,.345)
    # Four unequally spaced bays, with the lobby under the northern triplet.
    for x in (.37, 6.91, 12.95, 19.02, 23.63):
        east.box(x, 0, .69, .39, 8.56, limestone, .095)
        east.box(x, 8.74, .65, .36, 7.57, pier, .09)
        if m.detail:
            for i in range(1,16):
                east.panel(x, i*.53, .69, .044, "9e8c79", .32)
            for z in (9.38,13.33):
                east.panel(x, z, .31, 1.61, "994133", .30)
    for x in (3.62,9.95,16):
        for dx in (-1.05,1.05):
            opening(east,x+dx,4.91,1.12,2.89,.56,True)
        if x == 3.62:
            for dx in (-1.05,1.05):
                opening(east,x+dx,.54,1.24,3.31,.14,True)
                opening(east,x+dx,9.19,1.21,2.84,.21)
                opening(east,x+dx,13.17,1.28,2.86,.64)
        else:
            opening(east,x,.09,3.99,3.91,.51,True,2)
            opening(east,x,9.18,3.55,2.92,.54,panes=3)
            for dx in (-1.39,0,1.39):
                opening(east,x+dx,13.22,.81,2.56,.405)
            east.box(x,3.92,.38,.46,.52,limestone,.12)
    opening(east,21.21,.21,1.2,3.28,.60,True)
    opening(east,21.21,4.91,1.14,2.89,.57,True)
    for z in (9.19,13.17):
        for dx in (-.87,.87):
            opening(east,21.27+dx,z,1.02,2.79,.51 if z>12 else .21,blind=dx>0)
    # Bronze-framed projecting entry hood.
    east.box(16,3.47,4.38,1.88,.14,iron,.91,top=glass("769294"))
    east.box(9.95,3.31,4.23,.74,.53,metal("453740"),.35)
    if m.detail:
        east.panel(16,2.94,3.99,.14,iron,.21)
        for dx in (-.18,.18):
            east.box(16+dx,.75,.052,.14,1.52,metal("c7a567"),.22)
        for dx in (-1.95,-.73,.73,1.95):
            east.box(16+dx,3.61,.08,1.81,.08,cap,.92)

    for x in (.36,5.52,11.06,16.61,22.12,26.97):
        south.box(x,0,.55,.34,16.31,pier,.07)
    for x in (2.96,8.29,13.84,19.37,24.5):
        for dx in ((0,) if x==24.5 else (-1,1)):
            for z in (.73,4.97,9.18,13.17):
                opening(south,x+dx,z,1.22,2.78,.61 if z>12 else .19)
    south.box(8.29,3.08,3.77,1.78,.62,metal("365e53"),.84)
    if m.detail:
        # Inclined access walk, supported handrails and short Berry guards.
        for y in (-12.29,-13.42):
            m.beam((-5.8,y,1.72),(5.22,y,1.03),.046,iron)
            for i in range(11):
                m.box(-5.8+1.102*i,y,.69-.069*i,.067,.067,1.06,iron)
        ramp = [(-5.93,-13.53), (5.38,-13.53), (5.38,-12), (-5.93,-12)]
        deck = [(x,y,.73 if x<0 else .02) for x,y in ramp]
        m.quad(*deck, "b8afa1")
        for i in range(4):
            m.quad((*ramp[i-1],0), (*ramp[i],0), deck[i], deck[i-1], "978778")
        for x in (3.53,21.43):
            for z in (.32,1.33):
                east.box(x,z,4.91,.06,.06,iron,.53)
            east.box(x,.02,4.94,.66,.16,limestone,.32)
            for i in range(19):
                east.box(x-2.43+.27*i,0,.047,.054,1.5,iron,.53)
    # Service spine, two runs of condensers and low ductwork.
    m.box(-1.36,-3.31,17.04,1.95,10.92,.47,cap)
    m.box(-1.39,-.95,17.51,1.71,3.4,1.28,"c6b8a5")
    for x,y in [(-1.87,-5),(-.84,-5),(-1.87,-6.4),(-.84,-6.4),
                (-1.87,-7.8),(-.84,-7.8),(-11.48,9.86),(-12.64,9.86)]:
        base = 17.51 if x>-3 else 17.04
        m.box(x,y,base,.91,1.17,.86,metal("827f79"))
        if m.detail:
            m.column(x,y,base+.86,.34,.065,iron,8)
    m.box(-3.98,-2.06,17.04,1.46,1.13,.28,cap,top=glass("829da2"))
