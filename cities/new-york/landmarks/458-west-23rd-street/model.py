"""The eastern house of the Fitzroy pair. Street on the negative Y edge."""
from art import brick, metal, glass, room_window

PLACE = dict(name="458 West 23rd Street", group="building",
             at=[-74.003691562835, 40.7472502326135], angle=150.93634,
             replace=[[0, 0, 1, 1]], view=[0, -6.8, 10.8, 20.83, 51, -141])

# City ring in facade axes, including the two short segments at the back.
PLAN = [(-3.483427,-8.598808), (3.481756,-8.598808), (3.483427,8.598808),
        (-3.437829,8.598847), (-3.481745,8.598806), (-3.481714,8.584751)]
STONE, TRIM, LIP = "b88270", "c79480", "d5a58c"
IRON, SASH = metal("333033"), "272326"
F = -8.599


def opening(m, x, z, h, level, rear=False):
    sign = 1 if rear else -1
    y = sign*8.599 - (0 if rear else .115 if level == 0 else .058)
    w = 1.04 if rear or level == 0 else 1.16
    pane = room_window(("46535c", "526169", "394953")[level % 3], x, sign*(8.499 if rear else 8.299), z+h/2)
    def strip(dx, dz, width, height, depth, paint):
        m.box(x+dx, y+sign*depth/2, z+dz, width, depth, height, paint)

    strip(0, -.06, w+.16, h+.12, .063, SASH)
    strip(0, 0, w, h, .095, pane)
    strip(0, h*.5, w, .065, .12, SASH)
    strip(0, -.17, w+.46, .13, .26, LIP if not rear else "ae9180")
    if rear:
        if m.detail:
            strip(0,h+.06,w+.29,.16,.14,"99624e")
        return
    # Shallow segmental heads, with deep outer surrounds on the piano nobile.
    rise = .105
    for i in range(6):
        a, b = i/3-1, (i+1)/3-1
        left, right = x+a*w/2, x+b*w/2
        p, q = z+h+rise*(1-a*a), z+h+rise*(1-b*b)
        m.quad((left,y-.093,z+h-.01),(right,y-.093,z+h-.01),
               (right,y-.093,q),(left,y-.093,p),SASH)
        if m.detail:
            m.quad((left,y-.13,p),(right,y-.13,q),(right,y-.13,q+.085),
                   (left,y-.13,p+.085),TRIM)
    for side in (-1,1):
        if level:
            strip(side*(w/2+.025),-.33,.18,.16,.2,TRIM)
        if level == 1:
            strip(side*(w/2+.145),-.04,.15,h+.29,.155,TRIM)
    if level == 1:
        strip(0,h+.19,w+.44,.115,.16,TRIM)
    if m.detail:
        strip(0,0,.038,h,.135,SASH)
        for fraction in (.25,.75):
            strip(0,h*fraction,w,.028,.13,SASH)
        strip(0,-.105,w+.5,.06,.29,LIP)
        if level == 0:
            for i in range(-3,4):
                strip(i*.14,0,.033,h,.17,IRON)
        if x > 2 and level >= 2:
            strip(0,-.64,.66,.29,.053,"684a40")
            for i in range(3):
                strip(0,-.61+i*.085,.61,.033,.085,IRON)


def garden(m):
    box = m.box
    box(-2.24,F-1.46,.02,1.84,2.92,.09,"aa9182")
    box(1,F-2.76,0,4.85,.21,.21,"a28878")
    box(1,F-2.24,.18,4.58,.77,1.08,"48623c")
    for x in (-.95,2.96):
        box(x,F-1.34,.18,.68,1.21,1.05,"445d39")
    for z in (.31,1.14):
        box(1,F-2.76,z,4.84,.07,.065,IRON)
        box(-1.39,F-1.73,z,.065,2.08,.065,IRON)
    for i in range(7):
        box(-1.4+i*.8,F-2.76,.19,.065,.075,1.08,IRON)
    if m.detail:
        for i in range(18):
            x = -1.27+i*.265
            for dx in (-.092,.092):
                box(x+dx,F-2.76,.34,.03,.034,.64,IRON)
                m.beam((x+dx,F-2.76,.98),(x,F-2.76,1.075),.021,IRON,4)
        for i in range(13):
            box(-1.39,F-.8-i*.15,.15,.034,.035,1,IRON)
        for i in range(11):
            box(-1+i*.4,F-2.22,1.22,.41,.73,.1+.04*(i%3),
                ("536f40","597343","4c673d")[i%3])
    x,y = -1.29,F-2.64
    m.column(x,y,.19,.058,2.11,IRON,8)
    for z,r,h in ((.21,.14,.31),(2.16,.16,.14),(2.65,.22,.08)):
        m.column(x,y,z,r,h,IRON,8)
    m.column(x,y,2.3,.12,.35,"f3e6cf",6,upper=.205)
    m.column(x,y,2.73,.22,.18,IRON,8,upper=.045)


def build(m):
    box = m.box
    m.prism(PLAN,0,18.65,brick("965f4e"),cap="504d54")
    box(0,F-.028,0,6.961,.061,18.56,STONE)
    box(0,F-.069,0,6.955,.093,2.83,"a66f5f")
    box(0,F-.133,2.78,6.96,.31,.23,TRIM)
    box(0,F-.18,2.98,6.96,.39,.075,LIP)
    # Low entry with glazed transom, paired globes and recessed panel.
    x = -2.24
    box(x,F-.1,.09,1.68,.21,2.69,SASH)
    box(x,F-.21,.14,1.36,.065,2.14,"432e29")
    box(x,F-.25,.39,1.15,.038,1.75,"302525")
    box(x,F-.215,2.38,1.45,.04,.32,glass("788273"))
    if m.detail:
        for dx in (-.42,0,.42):
            box(x+dx,F-.25,2.38,.039,.05,.32,IRON)
        box(x+.56,F-.29,1,.067,.07,.27,metal("c19a57"))
    for dx in (-.99,.99):
        m.column(x+dx,F-.24,2.3,.12,.21,"fff0cb",8)
        box(x+dx,F-.17,2.51,.075,.32,.074,IRON)
    garden(m)

    for level,(z,h) in enumerate(((.57,1.63),(4.04,2.68),(8.55,2.29),
                                  (12.48,2.04),(15.83,1.5))):
        for x in (-2.24,0,2.24):
            if level or x != -2.24:
                opening(m,x,z,h,level)
            opening(m,x,z,h,level,True)

    bronze = metal("493932")
    for z,d,h,c in ((17.79,.24,.13,bronze),(17.92,.19,.47,"62483e"),
                    (18.39,.54,.14,bronze),(18.53,.66,.16,metal("695348"))):
        box(0,F-d/2,z,6.96,d,h,c)
    for i in range(9):
        x = (i-4)*.81
        box(x,F-.22,17.86,.19,.43,.53,bronze)
        if m.detail:
            box(x,F-.27,18.18,.245,.47,.15,"806252")
            for dx in (-.26,.26):
                box(x+dx,F-.225,18.29,.106,.26,.1,bronze)

    for x in (-3.37,3.37):
        box(x,0,18.65,.19,17.16,.23,"86756d")
    box(0,8.49,18.65,6.95,.19,.22,"876f65")
    for x,y in ((-1.73,-5.95),(1.01,5.97)):
        box(x,y,18.65,1.65,1.32,.24,"38373b")
        box(x,y,18.89,1.49,1.16,.11,glass("6c838d"))
        if m.detail:
            for dx in (-.74,0,.74):
                box(x+dx,y,18.93,.065,1.22,.11,"ada697")
    box(1.95,.42,18.65,.88,1.02,.54,"976150")
    box(1.95,.42,19.19,.99,1.11,.12,"c3846c")
    for x,y in ((-2.98,-.32),(-2.98,4.61),(2.93,-3.8)):
        m.column(x,y,18.65,.135,.57,bronze,8)
