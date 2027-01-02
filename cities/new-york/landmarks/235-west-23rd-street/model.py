from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="235 West 23rd Street", group="building",
             at=[-73.99675868, 40.74487272], angle=-28.9788,
             frame=320, view=[0, -9, 17, 19.56, 44, 62],
             replace=[[0, 0, 3, 3]])

F = -13.395
PLAN = [(-8.943, F), (9.096, F), (9.097, 2.928), (6.787, 2.928),
        (6.787, 4.982), (9.097, 4.982), (9.098, 13.472), (-8.941, 13.473)]
stone = ashlar("d8cbb5")
edge = "eee1cc"
shadow = "978874"
iron = metal("37383d")
slate = metal("696766")


def build(m):
    m.prism(PLAN, 0, 33.3, brick("ad8771"), cap="d8d1bf")
    facade(m)
    roof(m)
    # The light court opens beyond the east party wall.
    for i in range(7):
        z = 5.48 + 3.83*i
        for x in (-7.3, -5.1, -2.9, -.7, 1.5, 3.7, 5.9, 7.65):
            m.quad((x+.66,13.51,z),(x-.66,13.51,z),(x-.66,13.51,z+2.33),
                   (x+.66,13.51,z+2.33),room_window("485664",x,13.51,z))
            if m.detail:
                m.box(x,13.54,z-.14,1.55,.22,.14,"cbb9a5")
                m.box(x,13.54,z+1.21,1.32,.08,.09,iron)
        for y in (-3.3, -.9, 1.52, 3.96, 6.49, 8.94, 11.42):
            x = 6.83 if y == 3.96 else 9.14
            m.quad((x,y-.59,z),(x,y+.59,z),(x,y+.59,z+2.2),
                   (x,y-.59,z+2.2),room_window("465561",x,y,z))
            if m.detail:
                m.box(x,y,z-.12,.19,1.41,.12,"cebba0")
                m.box(x,y,z+1.1,.09,1.18,.08,iron)


def facade(m):
    def panel(x,z,w,h,out,paint):
        y = F-out
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),paint)

    def band(z,h,out,paint):
        m.box(.077,F-out/2,z,18.02,out,h,paint)

    def sash(x,z,w,h,div=1):
        panel(x,z,w,h,.146,iron)
        for j in range(div):
            u = x-w/2+(j+.5)*w/div
            panel(u,z+.10,w/div-.13,h-.21,.178,room_window("43566d",u,F,z))
        if m.detail:
            m.box(x,F-.2,z+h*.52,w,.075,.088,iron)
            m.box(x,F-.155,z+h-.11,w+.1,.23,.11,shadow)

    band(0,8.36,.068,"bcb5aa")
    for x,w in [(-8.55,.73),(-5.27,.61),(5.42,.61),(8.69,.73)]:
        m.box(x,F-.103,0,w,.145,8.36,iron)
    for x in (-6.89,7.04):
        sash(x,4.97,1.35,1.78)
        panel(x,0,2.53,3.04,.14,iron)
        for s in (-1,1):
            panel(x+s*.58,.13,1.035,2.35,.18,glass("35424a"))
            if m.detail:
                m.box(x+s*.16,F-.21,1,.045,.09,.46,edge)
        panel(x,2.61,2.2,.29,.18,glass("64696b"))
    sash(.077,4.97,8.56,1.78,7)
    if m.detail:
        for j in range(5):
            panel(-6.89,6.87+j*.102,1.18,.07,.14,slate)
    panel(.077,0,8.51,3.42,.143,iron)
    for j in range(8):
        x = .077+(j-3.5)*1.04
        z = .11 if j in (3,4) else .54
        panel(x,z,.973,3.25-z,.185,room_window("354751",x,F,0))
        if m.detail:
            panel(x,2.44,.97,.14,.21,"983c35")
    # Sloping canvas and boxed valance, with closed cheeks.
    low, high = F-1.59, F-.064
    l,r = -4.68,4.83
    red = "cc4942"
    m.quad((l,low,3),(r,low,3),(r,high,4.35),(l,high,4.35),red)
    m.quad((l,high,3),(r,high,3),(r,low,3),(l,low,3),"843739")
    for x in (l,r):
        m.tri((x,low,3),(x,high,3 if x==r else 4.35),
              (x,high,4.35 if x==r else 3),red)
    m.box(.075,low,2.78,9.51,.08,.22,"ae3536")
    band(8.36,.23,.29,iron)
    band(8.59,19.05,.088,stone)
    band(27.64,4.0,.091,ashlar("c6b79f"))
    for i in range(6):
        z = 8.64+3.76*i+(0.64 if i==5 else 0)
        top = i==5
        if m.detail and not top:
            for j in range(10):
                panel(.077,z+.26+j*.354,17.96,.029,.11,"b6a58f")
        for j,x in enumerate((-6.62,-3.76,-1.84,.077,2,3.92,6.78)):
            w = (1.26 if j in (1,5) else 1.67) if top else 1.42
            sash(x,z,w,2.64 if top else 2.52)
            if m.detail:
                for sign in (-1,1):
                    m.box(x+sign*(w/2+.048),F-.146,z,.096,.12,2.51,edge)
        if i:
            band(z-.16,.15,.29,edge)
    band(27.12,.31,.4,shadow)
    band(27.43,.21,.56,edge)
    for z,w,h,d in [(26.9,.53,.49,.63),(27.39,.78,.41,.67),(27.8,.38,.15,.55)]:
        m.box(.077,F-d/2,z,w,d,h,"ccb99a")
    band(31.64,.2,.34,edge)
    band(31.84,.86,.21,shadow)
    for j in range(18):
        x = .077+(j-8.5)*.98
        m.box(x,F-.5,31.87,.31,.67,.83,stone)
        if m.detail:
            m.box(x,F-.57,32.47,.42,.78,.19,edge)
    if m.detail:
        for i in range(66):
            m.box(-8.69+i*.27,F-.32,31.38,.14,.48,.26,edge)
    band(32.70,.32,1.0,stone)
    band(33.02,.28,1.15,edge)
    for j in range(10):
        m.box(.077+(j-4.5)*1.95,F-.16,33.3,.38,.58,.67,stone)
    m.box(.077,F-.16,33.97,17.99,.52,.14,shadow)
    if m.detail:
        for j in range(9):
            for k in range(1,6):
                m.box(.077+(j-4.5+k/6)*1.95,F-.16,33.3,.11,.2,.67,edge)


def roof(m):
    for x,y,w,d in [(-8.82,.04,.23,26.85),(.08,13.34,17.54,.25),
                    (8.97,9.15,.24,8.33),(8.97,-11.58,.24,3.56),
                    (8.97,-5.3,.24,.76)]:
        m.box(x,y,33.3,w,d,.59,stone,top=edge)
    m.box(6.87,-7.77,33.3,4.45,4.02,4.3,brick("bda38e"),top=edge)
    m.prism([(6.48,-4.89),(9.096,-4.89),(9.096,2.928),(5.65,2.928),
             (5.65,-1.69),(6.48,-1.69)],33.3,37.1,stone,cap=edge)
    for x,y,z in [(6.87,-9.81,34.1),(7.81,-4.925,33.98)]:
        m.box(x,y,z,1.15,.09,2.2,slate)
    # Ribbed roof lights, machinery on the west and central round vessel.
    for y in (-6.37,6.25):
        m.box(.16,y,33.3,6.23,5.88,.34,slate)
        m.box(.16,y,33.64,6,5.66,.27,"ccc8b7")
        for j in range(7):
            m.box(.16+(j-3)*.945,y,33.91,.13,5.66,.17,slate)
        if m.detail:
            for t in (-2.6,0,2.6):
                m.box(.16,y+t,34.08,5.92,.09,.08,iron)
    for y in (-1.7,1.63):
        m.box(-5.45,y,33.3,4.18,2.55,1.41,metal("93908a"),top="bbb9b0")
        for x in (-4.38,-6.52):
            m.column(x,y,34.71,.71,.13,iron,10)
            if m.detail:
                m.column(x,y,34.84,.47,.05,slate,10)
    m.box(.24,0,33.3,3.26,3.26,.97,slate)
    m.column(.24,0,34.27,1.54,2.43,"a28060",16)
    m.column(.24,0,36.7,1.54,.76,"b69271",16,upper=.12)
    if m.detail:
        for z in (34.34,35.03,35.88,36.56):
            m.column(.24,0,z,1.58,.09,iron,16)
