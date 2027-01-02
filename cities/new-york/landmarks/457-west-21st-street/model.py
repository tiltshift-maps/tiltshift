"""Painted brick row house on the north side of West 21st."""
from art import brick, metal, room_window, glass

PLACE = dict(name="457 West 21st Street", group="building",
             at=[-74.00428924, 40.74628787], angle=-28.97658,
             replace=[[0, 0, 1, 1]],
             view=[0, -5.5, 11.5, 20.68, 38, 24], frame=355)

front, step, back = -9.104, 4.35, 9.104
cream = brick("ded4bd")
stone = "eee4ce"
iron = metal("393a39")
sash = "f6f0de"


def opening(m, wall, x, z, width, height, street, level, shift=0):
    # Shallow segmental brick heads, with a deeper shadow above the sash.
    pane = room_window("435967", *wall.pt(x,z))
    x += shift  # Keep the original room seed as the west edge moves.
    rise = .14 if street else .07

    def segment(w, sill, spring, depth, paint):
        wall.panel(x, sill, w, spring-sill, paint, depth)
        pt = lambda u: wall.pt(x+u*w/2, spring+rise*(1-u*u), depth)
        for a,b in [(-1,-.5),(-.5,0),(0,.5),(.5,1)]:
            m.tri(wall.pt(x, spring, depth), pt(b), pt(a), paint)

    top = z+height
    segment(width+.18, z-.03, top+.12, .03, "534d44")
    segment(width+.10, z, top+.05, .055, sash)
    segment(width, z+.04, top, .08, pane)
    wall.box(x,z-.105,width+.32,.24,.115,stone,.08)
    wall.panel(x,z+height*.51,width,.065,sash,.102)
    if not m.detail:
        return
    wall.box(x,z-.16,width+.21,.15,.055,"ac9981",.055)
    if street:
        for side in (-1,1):
            wall.box(x+side*(width/2+.045),z+.02,.062,.13,height-.02,
                     "e9e0cd",.052)
        # Individual radiating voussoirs above the dark reveal.
        for i in range(-5,6):
            def pt(j, r):
                u = j/5.5
                return wall.pt(x+u*(width/2+.10+r*.065),
                               top+.13+.14*(1-u*u)+r*.215,.044)
            a,b = i-.47,i+.47
            m.quad(pt(a,0),pt(b,0),pt(b,1),pt(a,1),
                   ("d7cbb2","e5dbc4","dcd1bc")[i%3])
        if level in (0,1,3):
            wall.panel(x,z+.05,.034,height+.025,sash,.115)
        if level == 0:
            for dx in (-.31,-.16,0,.16,.31):
                wall.box(x+dx,z,.033,.06,height,iron,.135)
            for dz in (.25,.94):
                wall.box(x,z+dz,width+.19,.15,.047,iron,.08)


def build(m):
    box = m.box
    # Tile 3/-2_1, command 318. Follow its two roof tiers only as far
    # as the garden end of the adjoining wall, then resume survey width.
    bend = (-2.54383, -.88240)
    lower = [(-2.58290,front),(3.109,front),(3.111,back),(-3.108,back),
             (-3.108,7.53747),(-2.56272,7.53747),(-2.55446,4.68430),bend]
    upper = [*lower[:2],(3.110,step),(-2.55382,step),bend]
    roof = "c6bbaa"
    m.prism(lower,0,9.3,cream,cap="998d80")
    m.prism(upper,9.3,16.85,cream,cap=roof)
    street = m.wall((-3.110,front),lower[1])
    garden = m.wall(lower[2],lower[3])
    attic = m.wall(upper[2],(-3.1085,step))

    for level,(z,h,w) in enumerate(((.76,1.25,.88),(3.38,2.45,1.02),
                                    (7.29,2.14,.99),(10.84,1.92,.96),
                                    (14.04,1.60,.93))):
        for bay,x in enumerate((1.04,3.03,5.02)):
            if level or bay != 2:
                opening(m,street,x,z,w,h,True,level,.36 if bay == 0 else 0)
            opening(m,garden if level<3 else attic,6.22-x,z,min(.93,w),
                    min(1.89,h),False,level,-.36 if level >= 3 and bay == 0 else 0)

    # Low right-hand vestibule under a square stone head.
    door = 5.02
    street.box(door,.04,1.51,.14,2.48,"46372d",.035)
    street.panel(door,.14,1.22,2.24,"322b29",.125)
    street.panel(door,2.05,1.11,.24,glass("635948"),.148)
    for dx in (-.74,.74):
        street.box(door+dx,.08,.145,.24,2.48,"cabb9f",.055)
    street.box(door,2.56,1.73,.29,.19,stone,.09)
    street.box(door,0,1.58,.54,.13,"8d8277",.23)
    if m.detail:
        for dx in (-.285,.285):
            street.panel(door+dx,.31,.465,.51,"534236",.15)
            street.panel(door+dx,.94,.465,.96,glass("364448"),.15)
            street.box(door+dx,.92,.54,.19,.045,"765941",.08)
        street.box(door-.08,.97,.047,.135,.32,metal("b28b51"),.148)
        street.box(door-.92,1.14,.15,.13,.31,iron,.052)
        for i in range(9):
            street.box(door+(i-4)*.17,2.76,.151,.11,.26,
                       ("d4c7af","e8dbc2")[i%2],.03)

    # Projecting dark fascia and modillions beneath the coping.
    for z,d,h,t in [(16.10,.19,.108,"807562"),(16.208,.30,.45,iron),
                    (16.658,.53,.135,"292c2b"),(16.793,.63,.107,"565750")]:
        street.box(3.375,z,5.66,d,h,t,d/2-.046)
    for i in range(13):
        street.box(.744+i*.438,16.27,.114,.29,.37,"616158",.23)
    box(3.01,-2.375,16.85,.18,13.45,.55,"b6a892",top="ebe1d1")
    box(-2.43,-2.375,16.85,.18,13.45,.15,"b6a892",top="ebe1d1")
    box(3.01,6.73,9.30,.17,4.74,.26,"b7ab99")
    # Turn the low coping around the exposed back corner.
    m.prism([(-2.53,4.36),(-2.36,4.36),(-2.36,7.73),(-2.92,7.73),
             (-2.92,9.10),(-3.09,9.10),(-3.09,7.56),(-2.53,7.56)],
            9.30,9.56,"b7ab99")
    box(.29,step-.1,16.85,5.35,.20,.36,"af9e88")
    box(.29,front+.094,16.85,5.32,.18,.28,"777569")
    box(0,back-.10,9.3,5.96,.18,.24,"b4a58f")
    # Low service curbs and flues leave the main deck open.
    for x,y in ((-2.00,-6.15),(2.55,1.75)):
        box(x,y,16.85,.55,1.36,.35,brick("967962"))
        box(x,y,17.2,.64,1.45,.075,"d0c4b4")
        for dy in (-.41,.41):
            m.column(x,y+dy,17.275,.135,.125,iron,8)
    box(-1.26,1.78,16.85,1.23,1.69,.18,"887c70")
    box(-1.26,1.78,17.03,1.08,1.54,.09,glass("899797"))
    if m.detail:
        for y in (1.38,1.78,2.18):
            box(-1.26,y,17.1,1.14,.055,.065,iron)
