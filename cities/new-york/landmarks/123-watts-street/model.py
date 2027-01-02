"""Watts Street loft. Local +Y faces the street, +X is viewer's left."""
from art import brick, glass, metal, window

PLACE = dict(name="123 Watts Street", at=[-74.00902494, 40.72386543],
             angle=-7.47, group="building", view=[0, 10, 9, 20.22, 37, -168], frame=320,
             replace=[[0, 0, 2, 2]], detail=55)


def build(m):
    slate = brick("696879")
    flank = brick("796c69")
    iron = metal("302e33")
    zinc = metal("88868a")
    roof = "504d54"
    west, east, front = -3.836, 3.852, 11.627

    def block(l, r, back, face, base, top, paint):
        assert r > l and face > back and top > base
        m.box((l+r)/2, (back+face)/2, base, r-l, face-back, top-base, paint)

    # Three CityGML planes. Set the last skin behind the projecting reveals.
    block(west, east, -11.627, -8.85, 0, 7.3, flank)
    block(west, east, -8.85, 11.30, 0, 16.4, slate)
    block(.28, east, 2.1, 10.2, 16.4, 20.6, slate)
    block(.28, east, 10.2, 11.30, 16.4, 18.59, slate)
    block(west, .28, -8.85, 2.1, 16.4, 20.6, flank)
    block(.28, east, -8.85, 2.1, 16.4, 20.6, flank)

    # West jamb meets the adjacent warehouse capital and pilaster.
    for a,b,x in [(0,.35,west),(.35,4.56,-3.35),(4.56,5.48,west),
                  (5.48,16.4,-3.39 if m.detail else west)]:
        block(x,-2.91,11.30,front,a,b,slate)
    for l,r in [(.28,1.31),(2.94,east)]:
        block(l,r,11.30,front,0,18.59,slate)
    block(1.31,2.94,11.30,front,2.99,3.54,slate)
    block(1.31,2.94,11.30,front,17.30,18.59,slate)

    def panes(l,r,y,z,h,n,paint,sign=1):
        # Recessed glazing held in a dark frame with proud metal divisions.
        width = (r-l)/n
        assert width > .16 and h > .16
        m.box((l+r)/2,y,z,r-l,.16,h,iron)
        for i in range(n):
            x = l+(i+.5)*width
            m.box(x,y+sign*.086,z+.065,width-.085,.04,h-.13,paint)
            if i and m.detail:
                m.box(x-width/2,y+sign*.117,z+.02,.06,.08,h-.04,metal("494248"))

    panes(1.31,2.94,11.37,0,2.99,1,glass("38444b"))
    if m.detail:
        block(2.52,2.58,11.47,11.55,0,2.99,iron)
        block(1.54,1.59,11.47,11.6,.82,1.49,zinc)
        block(1.33,2.92,11.46,11.52,.03,.18,iron)
        block(1.25,3,11.55,11.74,3.43,3.54,"969097")
        block(2,2.24,11.6,11.79,3.10,3.25,iron)
        block(2.025,2.215,11.77,11.81,3.12,3.21,"e2d7bc")
        block(-3.29,-3.06,11.59,11.76,3.97,4.20,"a94b43")

    stops = [3.54,4.86,8.85,12.33,15.59,17.30]
    for i,(a,b) in enumerate(zip(stops,stops[1:])):
        panes(1.31,2.94,11.38,a,b-a,1,
              window("577585") if i == 2 else glass("547383"))
        if m.detail:
            block(1.32,2.93,11.45,11.57,a,a+.064,iron)

    # Low basement lights, three-light studio windows and weighty brick aprons.
    bands = [(0,.73),(.99,3.99),(5.6,7.69),(9.11,11.13),(12.52,14.53)]
    for i,(a,b) in enumerate(bands):
        tint = ["36414a","759198","66818a","516773","8ca2ad"][i]
        panes(-2.91,.28,11.38,a,b-a,3,window(tint) if i==3 else glass(tint))
        top = bands[i+1][0] if i<4 else 16.4
        color = brick("7b6560") if i in (1,2) else slate
        block(-2.91,.28,11.30,11.69,b,top,color)
        if m.detail:
            block(-2.98,.28,11.57,11.79,top-.115,top,"857675")
            block(-2.90,.27,11.48,11.65,b-.064,b,iron)
            for j in range(22):
                x = -2.92+j*.145
                block(x,x+.022,11.785,11.80,top-.106,top-.01,"574f50")

    # Street terrace, slender guard with a central upright and a glazed return.
    block(-3.81,.26,2.11,11.30,16.4,16.46,"877466")
    for x in (-3.73,-1.77,.18):
        m.box(x,11.41,16.4,.055,.07,1.17,iron)
    block(-3.77,.22,11.37,11.45,17.55,17.62,iron)
    if m.detail:
        for j in range(17):
            y = 2.36+j*.53
            block(-3.78,.23,y,y+.021,16.46,16.48,"5d514d")
        block(-3.81,-3.67,2.12,11.28,16.46,16.71,slate)
    panes(-3.5,-.06,2.17,16.46,2.85,3,glass("506570"))

    # Rear light well. Keep the two-storey tail below the main studio stack.
    for i,(y,z) in enumerate([(-11.69,1),(-11.69,4.34),(-8.91,8.57),
                              (-8.91,12.4),(-8.91,16.74)]):
        for j,x in enumerate((-1.87,1.87)):
            paint = window("657984") if (i,j) in [(1,1),(3,0)] else glass("50646e")
            panes(x-1.39,x+1.39,y,z,2.27,3 if m.detail else 1,paint,-1)
            if m.detail:
                m.box(x,y-.085,z-.10,2.96,.28,.10,"95877e")
                m.box(x,y-.12,z+1.69,2.8,.045,.06,iron)

    for l,r,a,b,z in [(west,east,-11.627,-8.85,7.3),
                      (west,east,-8.85,2.1,20.6),(.28,east,2.1,10.2,20.6),
                      (.28,east,10.2,11.30,18.59)]:
        block(l+.02,r-.02,a,b,z,z+.045,roof)
        for x in (l+.085,r-.085):
            m.box(x,(a+b)/2,z,.17,b-a,.21,slate)
            if m.detail:
                m.box(x,(a+b)/2,z+.21,.18,b-a,.045,zinc)
    for y in (4.37,5.91):
        m.box(2.18,y,20.645,1.83,1.29,.26,zinc)
        m.box(2.18,y,20.905,1.59,1.08,.075,glass("91abb1"))
        if m.detail:
            m.box(2.18,y,20.98,.065,1.11,.045,iron)
    block(-2.85,.74,-4.24,-1.52,20.645,20.86,metal("67646a"))
    block(-2.74,.63,-4.13,-1.63,20.86,20.98,glass("455563"))
    if m.detail:
        for j in range(6):
            m.box(-2.45+j*.56,-2.88,20.98,.045,2.53,.06,zinc)
    for x in (-2.95,2.8):
        m.column(x,-7.6,20.64,.15,.48,zinc,8)
        m.column(x,-7.6,21.12,.22,.08,iron,8)
