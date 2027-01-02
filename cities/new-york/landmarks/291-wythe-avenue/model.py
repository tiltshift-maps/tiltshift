"""Wythe and South First. Local x runs along the southern lot line."""
from art import brick, glass, metal, room_window

PLACE = dict(name="291 Wythe Avenue", at=[-73.9646481, 40.71488361],
             angle=-18.64, group="building", view=[-1, 1, 4.7, 20.15, 58, 146],
             replace=[[0, 0, 1.6, 1.6]])

clay = brick("954f3a")
buff = brick("c08b65")
iron = metal("384348")
edge = metal("56605d")
sand = "d8bb94"
timber = "513932"
sash = "e6d7bb"


def opening(m, wall, x, z, width, height, panes=1, bars=1):
    assert width > .28 * panes and height > .4
    light = room_window("476173", *wall.pt(x, z + height*.25))
    wall.box(x, z, width, .10, height, timber, .027)
    for i in range(panes):
        span = width / panes
        c = x + (i - (panes-1)/2)*span
        wall.panel(c, z+.06, span-.10, height-.12, light, .095)
        if m.detail:
            for side in [-1, 1]:
                wall.panel(c+side*(span/2-.035), z+.03, .05, height-.06, sash, .11)
            wall.panel(c, z+height*.52, span-.10, .055, sash, .115)
            for k in range(1, bars):
                wall.panel(c+span*(k/bars-.5), z+.06, .035, height-.12, iron, .135)
    wall.box(x, z-.10, width+.18, .22, .105, sand, .075)
    if m.detail:
        wall.box(x, z+height, width+.16, .14, .16, brick("ac6647"), .045)
        for k in range(7):
            wall.panel(x+(k-3)*width/7, z+height+.01, .022, .14, "854631", .13)


def door(m, w, x, width):
    w.box(x, 0, width, .13, 2.69, iron, .045)
    w.panel(x, 2.21, width-.18, .36, glass("49606a"), .13)
    for side in (-1, 1):
        c = x+side*width*.225
        w.panel(c, .08, width*.43, 2.06, timber, .13)
        if m.detail:
            for z, h in [(.21, .59), (.93, 1.07)]:
                w.panel(c, z, width*.32, h, "865642", .155)
            w.box(x+side*.085, .89, .045, .09, .27, metal("cb9b51"), .176)
    w.box(x, 2.69, width+.21, .29, .12, edge, .10)


def cornice(m, w, count):
    mid = w.length/2
    for z, h, d, tint in [(9.33,.1,.14,edge),(9.43,.46,.1,iron),
                          (9.89,.12,.35,edge),(10.01,.12,.46,iron),
                          (10.13,.065,.49,"78817a")]:
        w.box(mid, z, w.length, d+.035, h, tint, (d-.035)/2)
    for i in range(count):
        x = .26+(w.length-.52)*i/(count-1)
        w.box(x, 9.46, .16, .26, .43, edge, .165)
        if m.detail:
            w.box(x, 9.75, .205, .34, .14, "69716a", .167)
            w.box(x, 9.39, .11, .20, .15, iron, .11)
    if m.detail:
        for i in range(count*5):
            w.box((i+.5)*w.length/(count*5), 9.81, .078, .10, .08, "828881", .143)


def build(m):
    a, b = (-9.19,-3.77), (2.26,-3.785)
    c, d = (2.26,3.45), (-9.196,5.204)
    e, f = (10.525,-3.795), (10.513,2.185)
    m.prism([a,b,c,d], 0, 3.17, buff, cap=False)
    m.prism([a,b,c,d], 3.17, 9.83, clay, "b69980")
    m.prism([b,e,f,c], 0, 4, brick("c29b77"), "b39881")
    wy, south, wing = m.wall(d,a), m.wall(c,d), m.wall(f,c)
    for w, centers, count in [(wy, [(1.43,1),(4.52,1),(7.45,1)],7),
                              (south, [(1.31,1),(5.72,2),(10.13,1)],10)]:
        for z in (3.88, 6.95):
            for x, n in centers:
                opening(m,w,x,z,1.07*n,1.85,n)
        cornice(m,w,count)
        for z,h,dep,tint in [(2.86,.26,.13,iron),(3.12,.10,.205,edge),(3.22,.06,.24,sand)]:
            w.box(w.length/2,z,w.length,dep,h,tint,dep*.39)
        w.box(w.length/2,0,w.length,.07,.19,"765448",.02)
    # Deep painted surrounds on the former shop bays.
    for w,x,width,n in [(wy,1.8,2.95,3),(south,7.06,2.20,2),(south,10.18,2.16,2)]:
        opening(m,w,x,.61,width,2.05,n)
        for side in (-1,1):
            w.box(x+side*(width/2+.07),.14,.14,.24,2.72,iron,.09)
        w.box(x,.18,width,.14,.32,edge,.06)
        if m.detail:
            for k in range(n):
                w.panel(x+width*((k+.5)/n-.5),.24,width/n-.12,.19,iron,.10)
    door(m,wy,7.65,1.48)
    door(m,south,4.32,1.19)
    opening(m,south,1.38,1.45,1.02,1.05)
    south.box(4.32,2.77,1.61,.64,.09,iron,.31)
    # Low return with paired multi-light bays and stepped parapet.
    door(m,wing,6.55,1.07)
    for x in (1.52,4.12):
        opening(m,wing,x,1.37,2.06,1.24,2,3)
    wing.box(4.16,3.25,5.4,.10,.43,buff,.035)
    wing.box(4.16,4,5.6,.24,.19,buff,-.09)
    wing.box(4.16,4.19,5.72,.32,.08,sand,-.09)
    # Narrow parapets and roof flashings. Keep the party edge inside.
    for p,q,z in [(a,b,9.83),(b,c,9.83),(c,d,9.83),(d,a,9.83),
                  (b,e,4),(e,f,4),(f,wing.xy(1.36),4),
                  (wing.xy(6.96),c,4)]:
        w = m.wall(p,q)
        h = .25 if z>5 else .14
        w.box(w.length/2,z,w.length-.04,.17,h,clay if z>5 else buff,-.095)
        w.box(w.length/2,z+h,w.length-.025,.19,.06,"dbcdaf",-.098)
    m.box(-4.72,3.22,9.83,1.13,.66,.34,clay)
    m.box(-4.72,3.22,10.17,1.23,.74,.10,sand)
    for x,y,z in [(-6.65,-1.2,9.83),(-3.5,.35,9.83),(.83,.56,9.83),
                  (4.6,-1.84,4),(8.58,.34,4)]:
        m.box(x,y,z,.61,.62,.13,"d2bca3")
        m.column(x,y,z+.13,.118,.33,edge,8)
        if m.detail:
            m.column(x,y,z+.46,.17,.07,"c8c4b3",8)
