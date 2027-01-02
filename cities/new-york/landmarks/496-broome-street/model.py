"""Broome Street studio, viewed from across the stoop."""
from art import brick, glass, metal, window

PLACE = dict(name="496 Broome Street (The Lennon House)", group="building",
             at=[-74.00256473, 40.72336466], angle=-32.67634,
             replace=[[0, 0, 1.6, 1.6]], view=[0, -11, 5.8, 21.25, 42, 36])

PLAN = [(-2.922, -11.375), (2.927, -11.375), (2.925, -1.922),
        (2.922, 11.376), (-2.927, 11.376), (-2.924, -.844)]
FRONT = -11.375


def build(m):
    red = brick("a35542")
    buff = "f3d59b"
    iron = metal("383947")
    reveal = "242431"
    edge = metal("596071")
    coping = metal("68695f")
    m.prism(PLAN, 0, 10.35, red, cap="807973")

    def relief(x, z, width, height, depth, paint, start=0):
        assert min(width, height, depth) > 0
        m.box(x, FRONT-start-depth/2, z, width, depth, height, paint)

    def face(x, z, w, h, out, color):
        assert min(w, h) > 0
        a, b, y = x-w/2, x+w/2, FRONT-out
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), color)

    # Shallow brick parapet with stepped pendant and two smaller terminals.
    m.box(0, FRONT+.16, 10.35, 5.84, .32, .33, red)
    m.box(0, FRONT+.14, 10.68, 5.84, .44, .08, coping)
    for z in (9.96, 10.51):
        relief(0, z, 5.8, .075, .055, buff)
    for x, w, top in [(-2.57,.41,11), (0,.92,11.13), (2.57,.41,11)]:
        relief(x, 9.89, w, top-9.89, .29, red, -.15)
        relief(x, top, w+.07, .09, .42, coping, -.21)
        relief(x, top-.09, w, .09, .046, buff, .14)
        for sign in (-1, 1):
            relief(x+sign*(w/2-.04), 9.89, .08, top-9.98, .046, buff, .14)
    for z, width, h in [(9.57,.55,1.47), (9.32,.46,.25), (9.09,.34,.23)]:
        relief(0,z,width,h,.11,red,.06 if z==9.57 else 0)
        for sign in (-1,1):
            relief(sign*(width/2-.05),z,.10,h,.05,buff,.17 if z==9.57 else .11)

    # One continuous lintel, four vertically divided sash units.
    relief(0,6.1,4.72,2.26,.062,reveal)
    relief(0,6.01,5.82,.12,.26,"bda98f")
    for i in range(4):
        x = (i-1.5)*1.14
        for j, color in enumerate(("505865","97a5b0")):
            face(x,6.18+j*1.05,1.045,.98,.078,
                 window(color) if i == 1 else glass(color))
        relief(x,7.16,1.06,.066,.056,iron,.062)
    for i in range(5):
        x = (i-2)*1.14
        relief(x,6.13,.085,2.17,.083,iron,.062)
        if m.detail:
            relief(x,6.17,.032,2.1,.024,"948572",.145)

    # Metal fascia stops short above the entrance.
    relief(-.43,4.87,4.96,1.14,.175,edge)
    relief(2.48,4.87,.79,.16,.09,reveal)
    if m.detail:
        for x in (-1.67,-.43,.81):
            relief(x,4.89,.025,1.09,.022,iron,.175)

    relief(0,0,5.8,4.87,.07,iron)
    for x in (-2.79,-.99,.99,2.79):
        w = .24 if abs(x)>2 else .35
        relief(x,0,w,4.87,.132,iron,.07)
        for z in (.68,1.61,3.22,4.64):
            relief(x,z,w+.025,.14,.065,edge,.202)
        if m.detail:
            for k in (-1,0,1):
                for z,h in ((.84,.73),(1.8,1.38),(3.42,1.15)):
                    relief(x+k*.067,z,.029,h,.037,edge,.202)
            relief(x,.12,w-.06,.46,.041,reveal,.202)

    # Ground floor prismatic glass. One occupied panel above the entrance.
    def lattice(x, z, w, h, cols, rows, opaque=False, occupied=False):
        dx, dz = w/cols, h/rows
        bar = .046
        assert dx > bar and dz > bar
        if m.detail:
            for i in range(cols):
                for j in range(rows):
                    tint = ("818e95","a2b4b5","69757f","9ba7aa")[(i*7+j*j+j*i)%4]
                    paint = reveal if opaque else (window(tint) if occupied else glass(tint))
                    face(x-w/2+(i+.5)*dx,z+j*dz+bar/2,dx-bar,dz-bar,.085,paint)
        else:
            if not opaque:
                face(x,z,w,h,.085,window("98a9ab") if occupied else glass("889ba1"))
        for i in range(1,cols):
            relief(x-w/2+i*dx,z,bar,h,.047,iron,.07)
        for j in range(1,rows):
            relief(x,z+j*dz-bar/2,w,bar,.061,iron,.07)

    for x in (-1.74,0):
        lattice(x,.7,1.59,4.14,5,16)
        relief(x,.62,1.61,.079,.11,edge,.07)
        if m.detail:
            lattice(x,.04,1.57,.56,5,3,True)
    lattice(1.74,3.37,1.59,1.47,5,6,occupied=True)
    relief(1.74,2.81,1.59,.55,.093,iron,.07)
    lattice(1.74,.53,1.46,2.25,4,8,True)
    if m.detail:
        relief(1.83,1.39,.045,.29,.14,"c5ab78",.07)
        relief(1.26,1.51,.105,.22,.095,"b7ac93",.07)
    for i in range(3):
        depth = 1.01-.285*i
        relief(1.74,.17*i,1.62,.17,depth,"b5a99a",.07)
        relief(1.74,.17*i+.119,1.63,.05,.058,iron,depth+.07)
    for x in (1,2.48):
        for d,z,h in ((.98,.17,.78),(.36,.51,.82)):
            m.box(x,FRONT-d,z,.06,.06,h,iron)
        m.beam((x,FRONT-.98,.95),(x,FRONT-.36,1.33),.043,iron,6)
        m.beam((x,FRONT-.36,1.33),(x,FRONT-.18,1.33),.043,iron,6)

    # Low curb and roof light inside the three party walls.
    for x in (-2.81,2.81):
        m.box(x,.06,10.35,.18,22.16,.23,coping)
    m.box(0,11.24,10.35,5.8,.21,.24,coping)
    m.box(0,6,10.35,3.64,3.22,.28,iron)
    m.box(0,6,10.63,3.46,3.04,.07,glass("72919c"))
    for x in (-1.14,-.57,0,.57,1.14):
        m.box(x,6,10.7,.06,3.04,.055,coping)
    if m.detail:
        for y in (5.26,6,6.74):
            m.box(0,y,10.7,3.46,.05,.035,edge)
