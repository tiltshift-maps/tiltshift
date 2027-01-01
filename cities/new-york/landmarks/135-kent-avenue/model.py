"""Kent and North Sixth. Local +x follows Sixth inland."""
from art import brick, glass, metal, room_window

PLACE = dict(name="135 Kent Avenue", at=[-73.96224072, 40.71944036],
             angle=-39.538764, group="building", view=[-2, 2, 5, 19.84, 59, 174],
             replace=[[0, 0, 3, 3]], buildingCut=[[-1.9, -15.1, 3.2, .1]])

coal = brick("545153")
trim = brick("3e3a3d")
tin = metal("83878a")
iron = metal("393736")
felt = "d9d7cf"
X, Y = 18.834, 15.15


def upper(w, bays, stair=-1):
    for i, s in enumerate(bays):
        z = 6.23 if i == stair else 5.37
        h = 7.79-z
        pane = room_window(("8297a1", "a9aca9", "667682")[i % 3], *w.pt(s, z))
        w.panel(s, z-.08, 1.16, h+.17, "241f23")
        w.panel(s, z, .96, h, pane, .075)
        w.box(s, 7.84, 1.37, .18, .24, trim, .025)
        w.panel(s, z+h*.52, 1, .085, "29262b", .115)
        if w.model.detail:
            for dx in (-.5, .5):
                w.panel(s+dx, z, .065, h, "353234", .115)
            w.box(s, z-.11, 1.2, .24, .105, "373435", .06)
            for k in range(-3, 4):
                w.panel(s+k*.17, 7.85, .026, .22, "636062", .14)
    # Rectangular brickwork just below the coping
    for z in (8.64, 9.44):
        w.panel(w.length/2, z, w.length, .09, trim)
    n = 6 if w.length > 35 else 5
    for j in range(n):
        s = (j+.5)*w.length/n
        width = w.length/n-.65
        w.panel(s, 8.8, width, .53, "373538")
        w.panel(s, 8.84, width-.12, .46, coal, .075)


def storefront(w, s, width, count, sill, doors=False, grille=False):
    # Dark steel jambs around papered shop windows. Doors have deep returns.
    w.panel(s,sill,width,3.58-sill,"211f21",.04)
    step = (width-.14)/count
    for i in range(count):
        x = s+(i-(count-1)/2)*step
        door = doors and (count <= 2 or i in (1,2))
        bottom = sill+(.13 if door else .21)
        top = 2.65 if door else 3.12
        color = ("bba88a","d0bb98","b9ac94")[i%3]
        w.panel(x,bottom,step-.105,top-bottom,glass(color),.082)
        if not grille:
            w.panel(x,top+.09,step-.105,3.46-top,glass("566067"),.084)
        if door and w.model.detail:
            w.panel(x+(-.32 if i%2==0 else .32),1.04,.055,.5,tin,.13)
    if doors:
        for side in (-1,1):
            w.box(s+side*(width/2-.05),0,.13,.34,3.58,iron,.14)
        w.box(s,3.48,width,.35,.115,iron,.14)
    else:
        w.box(s,sill-.06,width+.13,.25,.105,trim,.08)
    if grille and w.model.detail:
        for j in range(4):
            w.panel(s,3.17+j*.094,width-.2,.038,"5a5756",.09)


def build(m):
    m.box(0, 0, 0, 2*X, 2*Y, 4.14, brick("454244"), top=False)
    m.box(0, 0, 4.14, 2*X, 2*Y, 5.14, coal, top=felt)
    sixth = m.wall((X,Y), (-X,Y))
    kent = m.wall((-X,Y), (-X,-Y))
    upper(sixth, [1.65,4.1,6.45,8.82,11.4,14.3,17.3,20.35,23.7,
                  27.34,30.8,33.19,35.65], 9)
    upper(kent, [2.51,5.85,8.5,12.39,15.42,17.86,19.54,22.58,25,27.79])
    for w in (kent,sixth):
        w.box(w.length/2,4.87,w.length,.095,.085,trim,.045)
        storefront(w,1.14 if w is kent else 36.53,2.25,2,.02,True)
    for s,width,n in ((4.68,3.75,2),(9.22,3.92,2),(13.88,3.95,2),
                      (18.65,4.05,2),(23.04,3.43,2),(26.47,1.76,1)):
        storefront(kent,s,width,n,.78,grille=True)
    kent.panel(29,.02,1.12,3.3,iron)
    kent.panel(29,.09,.93,2.85,"29272b",.08)

    storefront(sixth,1.91,2.94,2,.55)
    storefront(sixth,6.5,2.4,2,.55)
    storefront(sixth,10.3,4.06,4,.02,True)
    storefront(sixth,15.15,4.06,4,.02,True)
    storefront(sixth,19.86,5.02,3,.19)
    storefront(sixth,24.35,3.8,4,.02,True)
    storefront(sixth,32.45,4.78,3,.79)
    sixth.panel(27.83,0,1.42,2.82,"1f1c1d")
    sixth.panel(27.83,.13,1.11,2.37,iron,.08)
    sixth.panel(27.83,.85,.64,1.48,glass("495861"),.13)
    sixth.panel(27.48,3.94,1.16,1.93,"282527")
    sixth.panel(27.48,4.05,.99,1.71,glass("81949a"),.12)
    if m.detail:
        sixth.box(17.24,3.96,17.9,.12,.14,trim,.06)
        sixth.box(28.8,.06,.076,.12,4.8,iron,.1)
        sixth.panel(27.03,1.1,.17,.34,tin,.1)

    # White membrane, older dark patches and perimeter upstand.
    for x,y,dx,dy in ((-15.3,10,6.4,9.7),(16,12.7,5,4), (14,-10,6,8)):
        m.box(x,y,9.28,dx,dy,.035,"78736e")
    for sign in (-1,1):
        for x,y,w,d in ((0,sign*(Y-.12),2*X,.24),(sign*(X-.12),0,.24,2*Y-.48)):
            m.box(x,y,9.28,w,d,.41,coal,top=False)
            m.box(x,y,9.69,w,d,.11,tin)
    for x,y,w,d,h in ((-9.8,13,2.64,4.3,12.8),(-2.1,-13.48,2.86,3.34,12.3)):
        m.box(x,y,9.28,w,d,h-9.41,coal if y>0 else "aaa7a1",top=False)
        m.box(x,y,h-.13,w+.06,d+.06,.13,tin)
    m.box(-8.02,14.52,9.28,.89,1.12,4.24,trim,top="463936")
    m.box(-8.02,14.52,13.52,.98,1.21,.14,trim,top="352c29")
    for x,y in ((-3,7.3),(2,6.2),(10,-5.8),(13,-10.3),(-2,-3)):
        m.box(x,y,9.28,3,4,.24,"817976")
        m.box(x,y,9.52,2.23,3.29,1.02,tin,top="acaea9")
        if m.detail:
            for dy in (-.79,.79):
                m.column(x,y+dy,10.54,.61,.08,iron,10)
                m.column(x,y+dy,10.62,.21,.05,tin,8)
    for x,y in ((-14,10),(-13,-3),(-13,-7),(10,9),(10,5),(10,1)):
        m.box(x,y,9.28,1.45,1.76,.25,"8d847d",top=glass("49545b"))
    # Low acoustic cabinet with cooler, turbine and riser
    m.box(5,-8,9.28,2.7,1.65,1.49,"c5c6c2",top=False)
    m.box(5,-8,10.77,2.82,1.76,.09,"ecebe6")
    m.box(3.45,-8,10.04,.46,1.22,.65,"aeafac")
    m.column(5,-6.5,9.28,.21,.88,tin,8)
    m.column(5,-6.5,10.16,.32,.43,tin,10,upper=.24)
    m.column(14.72,-10,9.28,.16,3.76,tin,8)
    if m.detail:
        for x,y in ((-9.8,10.83),(-2.1,-11.79)):
            m.box(x,y,9.29,1.15,.1,2.22,iron)
            m.box(x,y,11.51,1.38,.28,.095,tin)
        for a,b in (((-3,7.3),(2,7.3)),((2,7.3),(2,-3)),((2,-3),(-2,-3)),
                    ((5,-8),(10,-8)),((10,-8),(10,-5.8))):
            m.beam((*a,9.56),(*b,9.56),.12,tin,6)
