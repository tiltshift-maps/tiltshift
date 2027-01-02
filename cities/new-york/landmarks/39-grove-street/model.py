"""39 Grove Street. X follows Grove toward Bleecker."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass, lit

PLACE = dict(name="39 Grove Street", group="building", at=[-74.0045393, 40.73295982],
             angle=23.78868, view=[0, -11.6, 7.15, 20.98, 37, -36], frame=320,
             replace=[[0, 0, 1, 1]])

L, R, F, STEP, BACK = -3.961, 3.96, -12.127, 2.57, 12.126
IRON = metal("292e32")
STONE = "c8ae96"
JADE = "60886f"
BLUE = "386d81"


def diamond(m, x, z, size, color, depth=.035):
    m.quad((x-size, F-depth, z), (x, F-depth, z-size),
           (x+size, F-depth, z), (x, F-depth, z+size), color)


def upper(m, wall):
    for row, (z, h) in enumerate(((4.16, 2.21), (8.02, 2.09), (11.7, 1.86))):
        for i, x in enumerate((-2.46, 0, 2.46)):
            s = x-L
            tint = room_window(("52707b", "425561", "647f84")[(row+i)%3], x, F, z)
            wall.arch(s, z, 1.36, h+.72, "463e3a", .04, 14)
            wall.arch(s, z+h-.04, 1.21, .70, "829987", .065, 12)
            wall.panel(s, z+.07, 1.14, h-.12, tint, .085)
            wall.panel(s, z+h*.48, 1.16, .075, IRON, .105)
            wall.box(s, z-.14, 1.57, .28, .14, STONE, .09)
            wall.panel(s, z-.36, 1.47, .21, "96845e", .046)
            diamond(m, x, z+h+.34, .19, BLUE, .09)
            if m.detail:
                for j in (-1, 1):
                    wall.panel(s+j*.19, z+h*.5, .036, h*.5-.05, IRON, .115)
                    wall.box(s+j*.61, z, .065, .075, h, IRON, .081)
                wall.panel(s, z+h*.76, 1.14, .039, IRON, .119)
                for j in range(-3, 4):
                    diamond(m, x+j*.20, z-.255, .085, "ddc899", .07)
                for j in range(9):
                    a = pi*(j+.5)/9
                    diamond(m, x+.48*cos(a), z+h+.48*sin(a), .077, "dfc786", .095)
        for j, x in enumerate((-3.57, -1.23, 1.23, 3.57)):
            diamond(m, x, z+h-.13, .16, JADE if j%2 else BLUE)
            if m.detail:
                diamond(m, x, z+.49, .104, "478ca6")
                diamond(m, x, z+h+.87, .097, "985942")
    for x,z in ((0,4.16),(2.46,8.02)):
        wall.box(x-L,z+.04,.81,.47,.44,"b1babe",.26)
        wall.panel(x-L,z+.11,.69,.3,"52616a",.51)
        if m.detail:
            for j in range(4):
                wall.panel(x-L,z+.14+.065*j,.63,.022,"9fa7a1",.53)


def storefront(m, w):
    w.panel(-L, 0, 7.91, 2.96, JADE, .035)
    w.panel(-L, 2.72, 7.91, .12, "304a63", .056)
    w.box(-L, 2.91, 7.9, .18, .085, "85a188", .08)
    for x,width in ((-3.77,.31),(-1.32,.92),(1.36,.94),(3.66,.48)):
        w.panel(x-L,.08,width,2.52,"b18755",.058)
        if m.detail:
            n = max(1,round(width/.24))
            for i in range(n):
                for k in range(10):
                    w.panel(x-L-width/2+width*(i+.5)/n,.1+k*.25,width/n-.019,.229,
                            ("c49d65","b47c3c","9d723f")[(i+k*2)%3],.078)
    for i,(x,b) in enumerate(((-2.57,1.85),(0,1.62),(2.6,1.46))):
        s=x-L
        w.panel(s,0,b,2.85,IRON,.09)
        for sign in (-1,1):
            w.box(s+sign*(b/2+.05),0,.10,.205,2.96,JADE,.115)
        w.box(s,2.83,b,.245,.17,JADE,.13)
        w.panel(s,3.02,b+.19,.22,"aa905f",.042)
        z = (.31,.66,.94)[i]
        w.panel(s,z,b-.19,2.71-z,glass("31444a") if i==2 else
                room_window("5c6865",x,F,z),.12)
        if i!=1:
            w.panel(s,2.22,b-.18,.085,IRON,.153)
            w.panel(s,z,.073,2.22-z,IRON,.15)
        if m.detail:
            for j in range(9):
                diamond(m,x+(j-4)*b/9,3.13,.085,"f0dca6",.07)
            if i==0:
                for j in range(4):
                    w.panel(s,.62+j*.41,b-.19,.047,IRON,.16)
            if i!=1:
                w.box(s+.11,.98,.04,.12,.28,"b58a4d",.19)
    for x in (-1.35,1.35):
        w.box(x-L,1.87,.21,.26,.38,IRON,.19)
        w.panel(x-L,1.92,.144,.26,lit("ffc47c"),.33)
    # Blank projecting blade and two short hangers.
    m.box(-3.73,F-.69,4.43,.075,1.44,.08,IRON)
    for dy in (.45,1.24):
        m.box(-3.73,F-dy,4.21,.04,.04,.22,IRON)
    m.box(-3.73,F-.85,3.54,.09,1.08,.68,"442f29")

    def fence(a,b,n):
        rail=m.wall(a,b)
        length=rail.length
        rail.box(length/2,0,length,.19,.39,"994f39")
        rail.box(length/2,.39,length,.23,.065,STONE)
        for z in (.49,1.19):
            rail.box(length/2,z,length,.052,.055,IRON)
        for j in range(n+1):
            rail.box(.03+(length-.06)*j/n,.45,.043,.043,.77,IRON)
    for x in (-3.85,-1.65,1.57,3.78):
        fence((x,F-.11),(x,F-2.08),10 if m.detail else 4)
    fence((-1.65,F-2.08),(1.57,F-2.08),17 if m.detail else 6)
    m.box(-.04,F-1.69,0,2.87,.45,.82,"3d4239")
    for j in range(9):
        m.column(-1.29+j*.31,F-1.69,.81,.21,.22+.06*(j%3),
                 ("576d3e","718444","44654b")[j%3],7,upper=.15)


def build(m):
    main=[(L,F),(R,F),(R,STEP),(L,STEP)]
    m.prism(main,0,15.4,brick("996656"),cap="d5d0c4")
    m.prism([(L,STEP),(R,STEP),(R,BACK),(L,BACK)],0,4.5,
            brick("906150"),cap="adaea7")
    street=m.wall(*main[:2])
    street.panel(-L,0,R-L,15.37,"ddb5a8",.017)
    upper(m,street)
    storefront(m,street)
    for z,d,h,color in ((14.48,.29,.12,"605449"),(14.6,.19,.43,"403c39"),
                        (15.03,.61,.14,"71665c"),(15.17,.79,.23,"353c3c"),
                        (15.4,.87,.09,"83827a")):
        street.box(-L,z,7.9,d,h,color,d/2-.05)
    for j in range(15):
        street.box(.30+j*.522,14.6,.14,.42,.43,"534e47",.225)
        if m.detail:
            street.box(.30+j*.522,14.86,.19,.19,.17,"75695c",.405)
    rear=m.wall(main[2],main[3])
    for j,z in enumerate((4.88,8.36,11.95)):
        for s in (1.47,3.96,6.45):
            rear.panel(s,z,1.26,2.06,"57463d")
            rear.panel(s,z+.09,1.08,1.88,room_window("546672",*rear.pt(s,z)),.061)
            rear.panel(s,z+1,1.1,.068,"c5bca7",.085)
            rear.box(s,z-.12,1.43,.25,.12,STONE,.08)
            if m.detail:
                rear.box(s,z+2.06,1.44,.14,.19,"a1927e",.04)
                rear.panel(s,z+.1,.045,1.84,"aca393",.09)
    for y,end,z in ((F+.4,STEP,15.4),(STEP,BACK,4.5)):
        for x in (L+.11,R-.11):
            m.box(x,(y+end)/2,z,.2,end-y,.22,"afa595")
        m.box(0,end-.1,z,7.48,.19,.22,"afa595")
    # Low curb, segmented cover and flue cluster on the east side.
    m.box(2.32,-3.87,15.4,1.54,4.96,.31,"868582")
    for j in range(3):
        m.box(2.32,-5.47+1.6*j,15.71,1.46,1.56,.21,"deddd1")
    for x,y in ((3.25,-8.31),(-3.31,-1.85)):
        m.box(x,y,15.4,.69,1.16,.86,brick("985c47"))
        m.box(x,y,16.26,.79,1.26,.12,STONE)
        for dy in (-.26,.26):
            m.column(x,y+dy,16.38,.17,.25,"8b7160",8,cap="403f3e")
    for x,y,z in ((-1.23,-8.9,15.4),(2.27,6.4,4.5),(-1.65,9,4.5)):
        m.box(x,y,z,1.27,1.47,.36,"878d89")
        m.box(x,y,z+.36,1.37,1.57,.09,"ced0c6")
        m.column(x,y,z+.45,.44,.07,"535c60",12)
        if m.detail:
            for j in range(-3,4):
                m.box(x+j*.1,y,z+.52,.035,.84-.04*j*j,.028,"a4a8a6")
