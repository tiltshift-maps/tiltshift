"""The Von Hoffman, West 26th Street. Local +Y runs into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Von Hoffman Building", at=[-73.9899893, 40.74444327],
             angle=-29, group="building", replace=[[0, 0, 3, 5]],
             view=[0, -10.8, 14.8, 20.15, 39, 33], frame=340)

PLAN = [(-3.292,-13.723), (3.398,-13.721), (3.396,-3.513),
        (2.615,-3.513), (2.614,.403), (3.395,.403), (3.393,13.671),
        (-3.297,13.669), (-3.297,11.993)]
BUFF = brick("cd996c")
STONE = "e8c599"
CREAM = "f9dfb9"
SHADE = "ae7853"
IRON = metal("394841")
SASH = "322e32"


def build(m):
    fine = m.detail
    m.prism(PLAN, 0, 27.88, brick("996857"), cap="938982")

    def front(x, z, width, height, reach, paint, start=-.035):
        assert width > 0 and height > 0 and reach > start
        m.box(x, -13.72-(reach+start)/2, z, width, reach-start, height, paint)

    def band(z, h, d, color):
        front(.05, z, 6.64, h, d, color)

    # Limestone street level. The taller transom and steps belong to the lobby.
    band(0, 4.96, .08, "c4b5a0")
    front(-1.86, .33, 1.72, 3.64, .14, SASH)
    front(-1.86, 2.86, 1.54, 1, .18, glass("547381"))
    for x in (-2.15, -1.57):
        front(x, .95, .35, 1.59, .19, glass("425260"))
    for j in range(3):
        front(-1.86, .13*j, 1.83, .13, .83-.22*j, "ad9985")
    for x in (-3, -.72):
        front(x, 0, .53, 4, .29, "ded0bb")
        if fine:
            front(x, 1.86, .38, 1.94, .33, "baa48b")
            for j in range(5):
                front(x, 1.99+.36*j, .22, .21, .39, STONE)
    front(-1.86, 4, 2.81, .78, .27, "dacaaf")
    if fine:
        front(-1.86, 4.14, 2.49, .48, .31, "c4af97")
        front(-1.86, 2.72, 1.74, .11, .24, STONE)
    front(1.29, 0, 3.52, 4.06, .13, SASH)
    for x,w,z in ((.61,1.98,.57),(2.34,1.15,.18)):
        front(x, z, w, 3.1-z, .17, room_window("39566a", x,-14,z))
    if fine:
        front(.61,.57,.07,2.53,.215,IRON)
        front(2.34,.18,.06,2.92,.215,IRON)
    # Sloped fabric canopy with a short valance.
    canopy = "155249"
    m.prism([(-.48,-14.95),(3.12,-14.95),(3.12,-13.78),(-.48,-13.78)],
            3.21, 4.44, canopy,
            roof=[(-.48,-14.02),(3.12,-14.02),(3.12,-13.78),(-.48,-13.78)],
            bottom=True)
    front(1.32, 2.96, 3.6, .25, 1.23, "133e39", 1.09)
    band(4.78,.22,.36,STONE)
    band(5,22.37,.065,BUFF)

    # Sashes sit behind the giant order. Individual faces retain room light.
    for story,(z,h) in enumerate(((5.14,2.38),(9.13,2.47),(13.07,2.47),
                                  (17.01,2.47),(21.6,2.08),(24.9,1.94)),2):
        for x in (-1.97,.05,2.07):
            front(x,z,1.36,h,.138,SASH)
            front(x,z+.09,1.17,h-.18,.17,room_window("526c83",x,-13.89,z))
            front(x,z-.12,1.52,.12,.265,STONE)
            if fine:
                front(x,z+h*.48,1.21,.075,.209,SASH)
                if 3 <= story <= 5:
                    for dx in (-.74,.74):
                        front(x+dx,z,.12,h,.19,STONE)
                    front(x,z+h,1.61,.15,.23,CREAM)
                if story in (3,4):
                    front(x,z+h+.15,1.57,.35,.204,SHADE)
                    for j in range(-2,3):
                        front(x+.30*j,z+h+.19,.21,.27,.25,STONE)
                    front(x,z+h+.50,1.66,.09,.285,CREAM)
            if story == 2:
                m.prism([(x-.09,-14),(x+.09,-14),(x+.09,-13.75),(x-.09,-13.75)],
                        7.52,8.41,CREAM,
                        roof=[(x-.19,-14),(x+.19,-14),(x+.19,-13.75),(x-.19,-13.75)])
    if fine:
        for x,w in ((-2.96,.57),(-.96,.60),(1.06,.60),(3.06,.57)):
            for j in range(7):
                front(x,5.17+j*.38,w,.077,.178,STONE)
        for x,z in ((.05,9.15),(2.07,13.09),(.05,17.03)):
            front(x,z,.64,.42,.48,"d6d3c6")
            front(x,z+.06,.52,.30,.51,IRON)
    band(8.58,.24,.38,STONE)
    band(8.82,.19,.62,CREAM)
    for x in (-2.9,3):
        front(x,9.01,.71,11.16,.54,BUFF)
        front(x,19.35,.72,.82,.59,STONE)
        if fine:
            for j in range(6):
                front(x,9.8+.33*j,.73,.095,.607,STONE)
            for j in range(-2,3):
                front(x+.12*j,19.45,.06,.46,.64,CREAM)

    for x in (-.96,1.06):
        front(x,9.01,.64,.49,.58,BUFF)
        m.column(x,-14.08,9.5,.244,10.24,CREAM,12 if fine else 8,upper=.208)
        front(x,19.74,.63,.43,.68,STONE)
        if fine:
            for z,r in ((9.49,.29),(11.85,.26),(12.57,.25),(19.61,.26)):
                m.column(x,-14.08,z,r,.11,STONE,12)
            for dx in (-.21,.21):
                m.beam((x+dx,-14.29,19.94),(x+dx,-14.48,19.94),.14,CREAM,10)
            for j in range(-2,3):
                front(x+.082*j,9.63,.038,2.17,.618-.023*abs(j),STONE,.39)
        for dx in (-.152,.152):
            m.column(x+dx,-14,21.49,.097,2.31,CREAM,8)
            front(x+dx,23.58,.25,.22,.43,STONE)

    for z,h,d,c in ((20.17,.21,.71,CREAM),(20.38,.81,.44,STONE),
                    (21.19,.3,.87,CREAM),(23.8,.23,.39,CREAM),
                    (24.53,.15,.31,STONE),(27.1,.24,.35,IRON),
                    (27.34,.56,.48,metal("476259")),(27.9,.4,.94,IRON)):
        band(z,h,d,c)
    for x in (-3.01,3.11):
        front(x,21.49,.27,2.31,.33,STONE)
    for x in (-2.96,-.96,1.06,3.06):
        front(x,24.72,.55,2.38,.21,STONE)
        if fine:
            front(x,24.92,.39,1.98,.252,CREAM)
    for j in range(13):
        x = .05+(j-6)*.51
        front(x,20.84,.17,.35,.78,SHADE)
        front(x,27.43,.21,.47,.85,IRON)
        if fine:
            front(x,21.04,.23,.15,.84,CREAM)
            front(x,27.77,.26,.13,.91,metal("607569"))
            front(x,20.45,.31,.26,.48,CREAM)

    # Plainer rear sash, independent of street rooms.
    for floor in range(6):
        z = 5.44 + floor*3.84
        for x in (-2.02,.05,2.12):
            m.box(x,13.695,z,1.12,.11,2,room_window("475b66",x,13.7,z))
            if fine:
                m.box(x,13.74,z-.12,1.31,.26,.12,"bd9e85")
                m.box(x,13.76,z+.96,1.14,.08,.08,SASH)

    # Low coping follows the light slot. Survey bulkhead shares the west wall.
    for x,y,w,d in [(-3.19,0,.18,27.36),(3.29,-8.62,.18,10.19),
                    (3.29,7.03,.18,13.26),(2.52,-1.555,.18,3.92),
                    (3,.49,.77,.17),(3,-3.60,.77,.17),(.05,13.56,6.25,.18)]:
        m.box(x,y,27.88,w,d,.42,"b19c86")
    m.box(-1.506,-1.69,27.88,3.55,4.70,2.77,brick("99735b"))
    m.box(-1.506,-1.69,30.65,3.56,4.78,.15,"dccbb5")
    m.box(2,8.9,27.88,1.35,2.44,.65,"b9b0a3")
    if fine:
        m.box(.28,-1.53,27.88,.09,1.02,2.14,IRON)
        for y in (8.4,9.4):
            m.column(2,y,28.53,.43,.08,IRON,12)
