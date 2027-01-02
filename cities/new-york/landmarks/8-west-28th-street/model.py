"""Viele House. Positive y faces West 28th, east is viewer left."""
from art import brick, glass, metal, room_window

PLACE = dict(name="8 West 28th Street", group="building",
             at=[-73.98818278, 40.74482321], angle=-29.03,
             replace=[[0, 0, 2, 2]], view=[-.16, 13.9, 9, 21.15, 35, -175], frame=365)


def build(m):
    buff = brick("d5a886")
    side = brick("a57460")
    sandstone, shade = "efc8a4", "bb8868"
    bronze, edge = metal("55423c"), "957464"
    iron = metal("322e30")
    deck = "bcb9af"
    # The rear light well takes a bite out of the west side of the ell.
    main = [(-1.44, -15.884), (3.772, -15.884), (3.78, 14.545),
            (-4.11, 14.545), (-4.10, -6.54), (-1.44, -6.54)]
    wing = [(-2.244, -15.884), (-1.44, -15.884), (-1.44, -6.54),
            (-4.10, -6.54), (-4.10, -9.005), (-2.242, -9.005)]
    m.prism(main, 0, 16.6, side, cap=deck)
    m.prism(wing, 0, 12.9, side, cap="928981")
    c = -.165

    def face(x, z, w, h, paint, depth, start=0):
        assert w > 0 and h > 0 and depth > start
        m.box(x, 14.545+(depth+start)/2, z, w, depth-start, h, paint)

    def panel(x, z, w, h, paint, out):
        assert min(w, h) > 0
        y = 14.545 + out
        a, b = x+w/2, x-w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    panel(c, 0, 7.88, 16.6, buff, .015)
    # Rusticated lower piers become slender pilasters with flared capitals.
    for s in (-1, 1):
        x = c+s*3.54
        face(x, 0, .77, 8.84, buff, .22)
        face(x, 8.84, .75, .46, sandstone, .28)
        face(x, 9.52, .63, 6.24, buff, .235)
        for z, w, h, d in [(9.52,.76,.19,.33),(15.76,.72,.24,.31),(16,.79,.18,.39)]:
            face(x, z, w, h, sandstone, d)
        if m.detail:
            for k in range(10):
                face(x, .54+.84*k, .78, .18, shade, .285, .21)
            for j in range(-2,3):
                face(x+j*.13, 15.79, .07, .2, shade, .355, .30)

    # Two different entries, the retail door with a narrow sidelight.
    face(2.405, 0, 1.48, 4.12, "682f2a", .115)
    face(-.77, 0, 4.86, 4.12, iron, .15)
    for x, w, z, h in [(2.41,1.04,1,1.55),(2.41,1.26,3,.67),
                       (1.03,.91,.37,2.55),(.27,.38,.79,2.13),
                       (-.79,1.53,.79,2.13),(-2.4,1.53,.79,2.13)]:
        panel(x, z, w, h, room_window("42535a",x,14.7,z), .183)
        if m.detail:
            for a in (x-w/2,x+w/2):
                face(a,z,.045,h,bronze,.205,.095)
    if m.detail:
        face(-.78,3.16,4.55,.67,"454041",.18,.14)
        for x in (-.79,-2.4):
            face(x,.15,1.32,.43,"423b39",.19,.14)
        for x in (.66,1.94):
            face(x,1.05,.055,.48,"d5af73",.255,.10)
        face(2.4,0,1.52,.13,shade,.43,.11)
    face(c,4.12,6.68,.16,bronze,.67)
    m.quad((3.16,15.215,4.28),(-3.49,15.215,4.28),
           (-3.49,14.77,4.64),(3.16,14.77,4.64),"c5947a")
    face(c,4.64,6.41,.43,edge,.24)
    face(c,5.07,6.51,.115,bronze,.36)

    # Projected four-light showroom with slender metal colonnettes.
    face(c,5.185,6.28,3.19,bronze,.18)
    for i in range(4):
        x = c+(i-1.5)*1.55
        paint = room_window("637580",x,14.78,5.25)
        panel(x,5.25,1.42,3.05,paint,.21)
        for z in (6.27,7.27):
            face(x,z,1.43,.078,bronze,.26,.17)
        if m.detail:
            face(x,4.72,1.39,.26,"aa8572",.27,.22)
    for i in range(5):
        x = c+(i-2)*1.55
        face(x,5.185,.105,3.19,edge,.32,.16)
        if m.detail:
            for z in (5.19,8.24):
                face(x,z,.17,.125,sandstone,.37,.20)
    face(c,8.375,6.41,.16,bronze,.36)
    face(c,8.535,6.28,.765,shade,.14)
    face(c,9.30,7.84,.22,bronze,.36)

    # Continuous stone surrounds with pierced-looking spandrel relief.
    for x in (c-1.64,c+1.64):
        face(x,8.91,1.99,.34,sandstone,.305,.13)
        face(x,9.52,1.93,6.66,sandstone,.19)
        face(x,9.52,2.08,.13,edge,.375,.16)
        for z in (9.69,13.19):
            face(x,z,1.37,2.65,iron,.216,.18)
            panel(x,z+.075,1.23,2.49,room_window("435766",x,14.77,z),.24)
            face(x,z+1.29,1.33,.09,iron,.285,.20)
        panel(x,12.63,1.32,.39,"996e57",.21)
        if m.detail:
            for s in (-1,1):
                face(x+s*.816,9.66,.25,6.29,"e8bd9a",.274,.17)
            face(x,15.96,2,.15,shade,.31,.18)
            for j in range(-2,3):
                a = x+j*.25
                for sign in (-1,1):
                    m.tri((a-.111,14.78,12.82),(a,14.78,12.82+sign*.153),
                          (a+.111,14.78,12.82),sandstone)
    face(c,16.18,7.86,.17,sandstone,.42)
    face(c,16.35,7.84,.54,edge,.265)
    face(c,16.89,7.86,.16,bronze,.42)
    face(c,17.05,7.84,.69,bronze,.24)
    face(c,17.74,7.86,.17,edge,.74)
    face(c,17.91,7.87,.12,iron,.83)
    for k in range(13):
        x = c+(k-6)*.603
        face(x,17.14,.18,.60,"74594a",.53,.215)
        if m.detail:
            face(x,17.52,.26,.215,edge,.68,.39)
    if m.detail:
        for k in range(38):
            face(c+(k-18.5)*.203,16.76,.10,.128,"d0a78b",.37,.25)

    # Party copings, access enclosure, duct and utility plant.
    m.box(c,14.42,16.6,7.855,.25,1.43,"908274")
    for x, y0 in [(-3.99,-6.54),(3.66,-15.88)]:
        m.box(x,(y0+14.29)/2,16.6,.19,14.29-y0,.39,"958779")
    m.box(1.16,-15.77,16.6,5.18,.2,.31,"877c72")
    m.box(-1.7,7.6,16.6,2.86,3.42,1.91,"ada092")
    m.box(-1.7,7.6,18.51,3.05,3.61,.16,"e6dfcf")
    m.box(-1.7,7.6,18.67,.12,3.45,.08,"c4b7a6")
    m.box(2.47,6.2,16.6,1.08,5.64,.82,"9b9d98",top="e2ddcd")
    for y in (-1.35,-3.22):
        m.box(.58,y,16.6,1.8,1.50,.69,metal("959894"))
        m.column(.58,y,17.29,.51,.09,iron,12)
        if m.detail:
            m.column(.58,y,17.38,.18,.07,edge,8)
    if m.detail:
        for j in range(4):
            m.box(2.47,4.1+j*1.4,17.42,1.07,.07,.06,edge)
        m.box(-1.68,5.88,16.6,.94,.09,1.74,bronze)
    for x in (-.38,1.14,2.66):
        for z in (1.05,5.6,9.75,13.62):
            m.box(x,-15.91,z,1,.09,1.96,room_window("4f6067",x,-15.91,z))
            if m.detail:
                m.box(x,-15.96,z+.94,1.02,.08,.08,iron)
                m.box(x,-15.95,z-.13,1.22,.21,.13,shade)
