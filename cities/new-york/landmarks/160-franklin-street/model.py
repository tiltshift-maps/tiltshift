from art import brick, glass, metal, room_window

PLACE = dict(name="160 Franklin Street", group="building",
             at=[-74.00819149, 40.7194528], angle=-7.35,
             view=[0, -10.7, 12.6, 20.6, 45, -3], frame=320,
             replace=[[0, 0, 2, 3]])

iron = metal("37606a")
edge = metal("66868a")
deep = "253d47"
stone = "f0dfc2"
sand = "d3bd9c"
red = brick("bb6545")
deck = "888682"


def build(m):
    # The long axis follows the lot. West party wall changes neighbors
    # at y=4.58 and 8.53 but stays straight to within millimetres.
    w, d = 3.7665, 11.52
    m.prism([(-w,-d), (w,-d), (w,d), (-w,d)], 0, 22.2,
            brick("946554"), cap=deck)
    front = m.wall((-w,-d), (w,-d))
    rear = m.wall((w,d), (-w,d))

    def trim(x,z,width,h,color,out):
        front.box(w+x,z,width,out,h,color,out/2)

    def panel(x,z,width,h,color,out):
        front.panel(w+x,z,width,h,color,out)

    # Shop and loft vestibule under a bracketed iron entablature.
    trim(0,0,7.52,4.48,iron,.085)
    for x in (-3.39,3.39):
        trim(x,0,.72,4.46,iron,.25)
        for z in (.13,1.27,2.75,4.08):
            trim(x,z,.74,.105,edge,.31)
        if m.detail:
            for z in (.38,1.55,3.02):
                panel(x,z,.48,.87,deep,.26)
                panel(x,z+.05,.39,.77,iron,.28)
    for x in (-1.02,1.02):
        m.column(x,-d-.155,0,.149,4.38,iron,12)
        for z,r,h in [(0,.205,.29),(.29,.18,.11),(4,.18,.15),(4.15,.215,.19)]:
            m.column(x,-d-.155,z,r,h,edge,10)
        if m.detail:
            for z in (.46,1.18,1.33,2.75,2.88,3.92):
                m.column(x,-d-.155,z,.166,.052,edge,12)
            for dx in (-.085,0,.085):
                m.box(x+dx,-d-.286,.49,.022,.046,.65,edge)
    for x in (-2.08,0,2.08):
        panel(x,3.22,1.72,.86,glass("738585"),.103)
        if x == 2.08:
            panel(x,1.04,1.69,1.98,room_window("867d6c",x,-d,1.04),.105)
        else:
            for dx in (-.425,.425):
                panel(x+dx,.91,.705,2.1,glass("536876"),.108)
                if m.detail:
                    panel(x+dx,.18,.68,.55,deep,.105)
                    panel(x+dx,.23,.59,.45,iron,.118)
                    trim(x+dx*.24,.97,.04,.41,"c49b61",.16)
    trim(0,4.32,7.51,.31,deep,.33)
    trim(0,4.63,7.53,.14,edge,.51)
    trim(0,4.77,7.52,.12,stone,.45)
    if m.detail:
        for i in range(21):
            trim((i-10)*.35,4.34,.14,.26,iron,.45)

    # Five banks of three sashes. Pale quoins interrupt the red end piers.
    for floor in range(5):
        z = 5.4+3.4*floor
        trim(0,z-.51,7.51,.51,red,.079)
        trim(0,z-.14,6.08,.14,stone,.29)
        trim(0,z,6.02,2.89,deep,.06)
        for side in (-1,1):
            x = 3.355*side
            trim(x,z,.79,2.89,red,.135)
            for dz in (.06,1.54,2.73):
                trim(x,z+dz,.805,.145,stone,.185)
            if floor == 2:
                trim(x,z-.5,.81,.56,sand,.21)
                if m.detail:
                    for a,b in ((0,0),(.14,0),(-.14,0),(0,.14),(0,-.14)):
                        m.box(x+a,-d-.23,z-.28+b,.105,.07,.105,iron)
            if floor in (3,4):
                trim(x,z+.23,.225,2.46,"ac553e",.17)
            x = .97*side
            trim(x,z,.255,2.88,iron,.218)
            trim(x,z+2.55,.325,.22,edge,.255)
            if m.detail:
                trim(x,z+.17,.112,2.24,edge,.23)
                for dz in (.03,2.33,2.47,2.79):
                    trim(x,z+dz,.295,.061,iron,.28)
        for j,x in enumerate((-1.94,0,1.94)):
            tint = ("53717a","617e85","475f6b")[(j+floor*2)%3]
            pane = room_window(tint,x,-d,z)
            panel(x,z+.07,1.57,2.48,pane,.09)
            trim(x,z+1.24,1.59,.075,edge,.126)
            if m.detail:
                for dx in (-.805,.805):
                    trim(x+dx,z+.03,.045,2.6,iron,.136)
                trim(x,z+2.56,1.6,.062,iron,.14)
                trim(x,z+.015,1.6,.052,iron,.157)
        trim(0,z+2.76,5.91,.126,iron,.208)
        # More restrained openings towards the interior of the block.
        for s in (1.44,3.76,6.08):
            rear.panel(s,z,1.37,2.32,deep)
            rear.panel(s,z+.105,1.18,2.1,room_window("57717a", *rear.pt(s,z)),.064)
            rear.box(s,z-.09,1.51,.18,.11,sand,.072)
            if m.detail:
                rear.panel(s,z+1.16,1.21,.079,iron,.088)
                rear.box(s,z+2.32,1.52,.15,.18,"ba9277",.06)

    trim(0,21.89,7.51,.21,sand,.27)
    trim(0,22.1,7.52,.77,stone,.19)
    trim(0,22.87,7.53,.125,sand,.33)
    for x in (-3.31,3.31):
        trim(x,22.1,.55,.72,"e0ceae",.245)

    # Shallow parapets and stepped lift/stair enclosure on the west.
    for x in (-3.675,3.675):
        m.box(x,0,22.2,.18,23.04,.46,"9c8172")
    m.box(0,11.42,22.2,7.16,.2,.48,"a8917d")
    m.box(0,-11.4,22.2,7.16,.24,.67,sand)
    m.prism([(-3.68,-6.72),(-1.25,-6.72),(-1.25,-1.98),
             (-1.75,-1.98),(-1.75,.66),(-3.68,.66)],
            22.2,24.5,brick("946552"),cap="ada59b")
    m.box(-2.5,-4.86,24.5,1.44,1.65,.16,"777575")
    m.box(-2.5,-4.86,24.66,1.27,1.46,.14,"c0bbb0")
    for x,y in ((2.49,-9.23),(2.08,-8.87),(-2.9,3.05)):
        m.column(x,y,22.2,.18,.63,"6d6259",8)
        m.column(x,y,22.83,.23,.11,"ad8068",8)
    if m.detail:
        for y in (1.6,4.3,7,9.7):
            m.box(0,y,22.2,7.12,.056,.023,"777674")
        m.box(-2.75,0.69,22.21,.94,.09,1.92,deep)
