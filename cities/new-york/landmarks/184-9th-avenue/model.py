"""Osborn's northern house, facing Ninth. Local X goes toward 182."""
from art import brick, glass, metal, window

PLACE = dict(name="184 Ninth Avenue", at=[-74.0018525, 40.7453284],
             angle=-118.906, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -7.2, 7.9, 20.82, 65, 152])

half = 3.6065
front, step, back = -9.066, 4.53, 9.066
stone, ledge, shadow = "a37b69", "bc9982", "58433e"
wood, ivory, bronze = "473933", "fff0ce", metal("51443e")
tar = "4b4d55"


def apartments(m, rear=False):
    y = step if rear else front
    sign = -1 if rear else 1
    w = m.wall((0, y), (sign, y))
    # One material per whole room, even behind divided sashes.
    occupied = {(0, 1), (2, 2)} if rear else {(0, 2), (1, 0)}
    for floor, (sill, height) in enumerate([(4.32, 2.63), (8, 2.12), (11.28, 1.9)]):
        if rear and not floor:
            sill, height = 5.48, 1.55
        width = 1.12 if rear else 1.31
        for bay, x in enumerate((-2.23, 0, 2.23)):
            tint = ("42545b", "536269", "354756")[(bay + floor) % 3]
            pane = (window if (floor, bay) in occupied else glass)(tint)
            w.panel(x, sill-.08, width+.18, height+.19, shadow, .035)
            w.panel(x, sill, width, height, pane, .07)
            w.box(x, sill-.15, width+.29, .24, .14, ledge, .09)
            w.box(x, sill+height*.5-.04, width, .07, .08, wood, .115)
            if m.detail:
                for d in [-1, 1]:
                    w.box(x+d*(width/2+.02), sill, .08, .12, height, wood, .11)
                    if not rear:
                        w.panel(x+d*width/6, sill, .034, height, bronze, .102)
                w.box(x, sill+height, width+.1, .09, .08, wood, .11)
                if not rear:
                    for f in (.25, .75):
                        w.panel(x, sill+height*f, width, .036, bronze, .104)
                else:
                    w.box(x, sill+height+.1, width+.31, .2, .17, "98715c", .06)


def crown(m):
    w = m.wall((0, front), (1, front))
    # Built-up Italianate fascia and four stepped scroll consoles.
    for z, h, depth, color in [(13.68,.13,.19,wood), (13.81,.83,.105,"675349"),
                                (14.64,.13,.39,wood), (14.77,.29,.58,"826857"),
                                (15.06,.14,.7,wood), (15.2,.24,.77,"bcaa91"),
                                (15.44,.16,.85,"e1cfb3")]:
        w.box(0, z, 2*half, depth, h, color, depth/2)
    for x in (-3.31, -1.11, 1.11, 3.31):
        for z, depth, width, h in [(13.55,.24,.28,.23),(13.78,.33,.36,.21),
                                   (13.99,.29,.27,.22),(14.21,.42,.3,.18),
                                   (14.39,.57,.38,.25),(14.64,.62,.44,.13)]:
            w.box(x,z,width,depth,h,"8f7360",depth/2)
        if m.detail:
            for z,d,r in [(14.48,.52,.105),(13.88,.29,.078)]:
                m.beam((x-.2,front-d,z),(x+.2,front-d,z),r,ledge,8)
    if m.detail:
        for x in (-2.22,0,2.22):
            w.panel(x,13.96,1.61,.51,"967862",.13)
            w.panel(x,14.02,1.48,.38,"70574a",.15)
            for i in range(-4,5):
                w.box(x+i*.19,14.55,.095,.14,.09,ledge,.23)


def bakery(m):
    w = m.wall((0, front), (1, front))
    w.box(0,3.85,7.21,.15,.14,ledge,.06)
    # Apartment entry at the left, dark joinery and glazed transom.
    w.box(-2.79,0,1.36,.14,3.43,wood,.07)
    w.panel(-2.79,.06,1.06,2.61,"855334",.155)
    w.panel(-2.79,2.78,1.04,.51,glass("384541"),.16)
    w.panel(-2.79,.7,.85,1.73,glass("4e5353"),.18)
    if m.detail:
        for x in (-3.39,-2.19):
            m.column(x,front-.16,0,.082,2.7,wood,8)
            w.box(x,2.58,.2,.22,.12,wood,.16)
        for x in (-2.93,-2.65):
            w.panel(x,.7,.047,1.73,wood,.21)
        for z in (1.09,1.51,1.94):
            w.panel(-2.79,z,.85,.05,wood,.21)
        w.box(-2.34,1,.045,.06,.4,metal("ceaa66"),.22)
    # White recessed shop door between two projecting display cases.
    w.box(.78,0,1.25,.13,3.38,ivory,.065)
    w.panel(.78,.25,.94,2.07,glass("465958"),.16)
    w.panel(.78,.025,1.04,.18,metal("b39458"),.16)
    for x in (-.94,2.5):
        w.box(x,0,2.14,.45,.45,brick("914f3e"),.225)
        w.box(x,.45,2.14,.46,2.93,ivory,.23)
        w.panel(x,.56,1.99,2.09,glass("526d71"),.49)
        w.panel(x,.58,1.98,.46,"dfdcca",.52)
        w.panel(x,2.75,2,.53,glass("788581"),.49)
        if m.detail:
            w.box(x,2.74,.065,.07,.59,ivory,.51)
            w.box(x,.43,2.15,.53,.1,ivory,.25)
            # Slatted mint benches
            mint = "8dc9a9"
            w.box(x,.41,1.46,.49,.09,mint,.87)
            w.box(x,.88,1.46,.07,.09,mint,.66)
            for i in range(-5,6):
                w.box(x+i*.12,.49,.054,.055,.39,mint,.66)
            for d in (-.69,.69):
                for off,h in ((.66,.97),(1.06,.68)):
                    w.box(x+d,0,.068,.07,h,mint,off)
                w.box(x+d,.64,.08,.51,.07,mint,.86)
    for x,off,width in [(-1.48,.69,.83),(.78,.17,.99),(3.02,.5,.91)]:
        w.box(x,2.75,width,.49 if x < 0 else .24,.54,"c1beb1",off)
        w.panel(x,2.79,width-.08,.46,metal("494b50"),off+(.27 if x < 0 else .15))
        if m.detail:
            for i in range(5):
                w.panel(x,2.82+i*.09,width-.09,.035,"aba99e",off+(.3 if x < 0 else .18))
    w.box(-1.14,4.68,.055,1.19,.065,bronze,.59)
    w.box(-1.14,3.53,.09,.83,1.04,"f8e3aa",.68)
    if m.detail:
        for off in (.38,.99):
            w.box(-1.14,4.56,.035,.035,.13,bronze,off)
        w.box(.42,1,.04,.08,.34,bronze,.21)


def build(m):
    # Continuous party lines. The upper block stops short of the service roof.
    box = m.box
    box(0,(front+step)/2,0,2*half,step-front,14.89,brick("915e4d"),top=tar)
    box(0,(step+back)/2,0,2*half,back-step,5.1,brick("845649"),top="606168")
    m.wall((0,front),(1,front)).panel(0,0,2*half,14.89,stone,.014)
    apartments(m)
    apartments(m,True)
    bakery(m)
    crown(m)
    box(0,front+.18,14.89,2*half,.36,.71,"d8c4ab")
    for x in (-3.516,3.516):
        box(x,-2.09,14.89,.18,13.23,.31,"74554b",top="ae9681")
        box(x,6.8,5.1,.18,4.54,.22,"795e54")
    box(0,4.43,14.89,6.85,.2,.31,"795e54")
    # Low dark curbs around the roof lights.
    for x,y,a,b,h in [(1.86,-6.17,1.62,2.19,.57),(-.93,-2.22,1.13,1.73,.32),
                      (1.74,1.37,1.32,2.01,.41)]:
        box(x,y,14.89,a,b,h,"373639",top="aaa396")
        box(x,y,14.89+h,a-.18,b-.19,.07,glass("374859"))
        if m.detail:
            box(x,y,14.96+h,.045,b-.19,.056,metal("676564"))
    for x,y in [(-2.86,-.69),(.54,-4.32),(-2.63,2.62)]:
        m.column(x,y,14.89,.14,.42,"969187",8)
        m.column(x,y,15.31,.21,.1,metal("c4bcb0"),8)
    box(-1.72,6.41,5.1,1.55,1.84,.75,metal("a6a59b"))
    m.column(-1.72,6.41,5.85,.55,.08,"45484b",12)
    box(-.36,6.41,5.1,1.19,.6,.56,"878780")
    if m.detail:
        for i in range(-3,4):
            box(-1.72+i*.13,6.41,5.93,.05,.81,.034,"959593")
