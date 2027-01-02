"""Spring Street iron front. Local +y runs into the block."""
from art import brick, glass, room_window, window, metal

PLACE = dict(name="115 Spring Street", group="building",
             at=[-73.99994988, 40.7238232], angle=-32.6895,
             replace=[[0, 0, 3, 3]],
             view=[0, -14, 15.5, 20.6, 40, -4], frame=320)

iron = "d4d7d3"
lip = "f0ede3"
shade = "939998"
sash = "483d3b"
rail = "666967"
bays = [-4, -2, 0, 2, 4]


def build(m):
    box = m.box
    # Registered rear step is 2.2 m deep. Keep the masonry on the
    # tapered city outline, including the one-storey shop extension.
    street = [(-5.864, -14.518), (5.870, -14.518)]
    back = [(5.864, 14.517), (-5.870, 14.517)]
    step = [(5.8645, 12.32), (-5.8695, 12.32)]
    wall = brick("a57e6b")
    m.prism(street + back, 0, 5, wall, cap="9a9385")
    m.prism(street + step, 5, 23.16, wall, cap="b2aa9c")
    for side in (-1, 1):
        box(side*5.75, -1.1, 23.16, .22, 26.84, .63, "947768", top="cec5b4")
    box(0, 12.2, 23.16, 11.36, .22, .46, "917b6d")
    for z in (6.8, 11.2, 15.35, 19.3):
        for x in bays:
            box(x, 12.38, z, 1.34, .16, 2.57, room_window("56666b", x, 12.32, z))
            if m.detail:
                box(x, 12.43, z-.14, 1.57, .32, .14, "c3ae97")
                box(x, 12.49, z+1.17, 1.36, .08, .09, sash)
    roof(m)
    # Recess glazing behind the projecting colonnade.
    box(0, -14.56, 0, 11.69, .12, 23.14, iron)
    shop(m)
    floors = [5.94, 10.72, 15.08, 19.24, 23.23]
    for i, (z, end) in enumerate(zip(floors, floors[1:])):
        band(m, z)
        for x in bays:
            h = end-z-1.27
            box(x, -14.65, z+.32, 1.65, .12, h+.18, sash)
            box(x, -14.727, z+.41, 1.51, .064, h,
                room_window("65808c", x, -14.9, z))
            if m.detail:
                box(x, -14.79, z+.41+h*.49, 1.54, .09, .085, sash)
                m.wire((x,-14.78,z+.41), (x,-14.78,z+.41+h), .021, sash)
                box(x, -14.76, z+.21, 1.76, .39, .11, lip)
                box(x, -14.74, end-.79, 1.75, .28, .13, shade)
        columns(m, z, end-.65)
        escape(m, z+.29, end-z if i<3 else None)
    band(m, floors[-1])
    box(0, -14.47, 23.23, 11.7, .97, 1.31, iron)
    box(0, -14.65, 24.54, 11.73, 1.5, .26, shade)
    box(0, -14.73, 24.8, 11.73, 1.68, .2, lip)
    for i in range(-3, 4):
        box(i*1.82, -15.1, 23.32, .29, .56, 1.22, iron)
        if m.detail:
            box(i*1.82, -15.26, 24.18, .36, .43, .36, lip)
    if m.detail:
        for i in range(-21, 22):
            if i % 7:
                box(.26*i, -15.08, 24.3, .14, .38, .24, "c3c4bd")


def band(m, z):
    m.box(0, -14.78, z-.65, 11.71, .56, .44, iron)
    m.box(0, -14.94, z-.21, 11.72, .91, .21, lip)
    if m.detail:
        m.box(0, -14.99, z-.35, 11.65, .58, .14, shade)
        if z == 5.94:
            for i in range(-9,10):
                m.box(.55*i, -15.12, z-.52, .23, .26, .17, "b6b6ad")
    for x in (-5.51, 5.51):
        m.box(x, -15.07, z-.86, .56, .93, .94, "c3c5c1")
        if m.detail:
            m.box(x, -15.49, z-.29, .47, .37, .31, lip)


def columns(m, z, head):
    ground = z == 0
    r = .185 if ground else .14
    for x in (-3, -1, 1, 3):
        base = z+(.53 if ground else .32)
        m.box(x, -14.89, z, .5, .59, base-z, iron)
        if m.detail:
            m.lathe(x, -14.9, [(r+.05,base),(r+.05,base+.09),
                               (r,base+.17),(r,head-.29),
                               (r+.04,head-.24),(r+.04,head-.14),
                               (r+.09,head-.1)], iron, 8)
            m.box(x,-14.9,head-.1,.55,.55,.1,lip)
            if ground:
                for dx in (-.12,-.06,0,.06,.12):
                    y = -14.9-(r*r-dx*dx)**.5
                    m.wire((x+dx,y,base+.17),(x+dx,y,2.09),.014,shade)
                m.column(x,-14.9,2.09,.211,.13,lip)
        else:
            m.column(x, -14.9, base, r, head-base, iron, 6)
    for x in (-5.45,5.45):
        m.box(x,-14.8,z,.77,.59,head-z,iron)
        if m.detail:
            if ground:
                for j in range(10):
                    m.box(x,-15.1,.18+j*.49,.56,.17,.39,lip)
            else:
                m.box(x,-15.1,z+.24,.45,.11,head-z-.56,"c1c6c4")
                for h in (z+.66,head-.51):
                    m.ellipsoid(x,-15.17,h,.108,.08,.108,lip,8,4)


def shop(m):
    columns(m, 0, 5.29)
    for x, sill in zip(bays, (2.52,.82,1.03,1.03,.84)):
        m.box(x,-14.68,0,1.94,.19,5.29,sash)
        m.box(x,-14.81,4.13,1.59,.11,.99,glass("394b52"))
        m.box(x,-14.81,sill,1.61,.11,4-sill,
              window("53656b") if x==0 else glass("35474d"))
        if x in (-2,4):
            m.box(x,-14.91,.24,.09,.15,3.79,sash)
            m.box(x,-15.04,0,1.94,.86,.22,"777672")
            if x==4:
                m.box(x,-14.89,2.86,1.7,.12,.14,sash)
        if m.detail:
            if x in (-2,4,-4):
                for dx in (-.41,.41):
                    m.box(x+dx,-14.81,.33,.63,.12,.37,"564845")
                    m.box(x+dx*.43,-14.98,1.17,.046,.11,.34,metal("ae9380"))
                    if x==-4:
                        m.box(x+dx,-14.83,1.22,.22,.14,.67,glass("323437"))
            else:
                m.box(x,-14.87,.88,1.73,.29,.13,shade)
                for k in range(-4,5):
                    m.wire((x+k*.18,-14.81,.16),(x+k*.18,-14.81,.86),.023,rail)


def escape(m, z, rise):
    left, right = -3.22, 1.08
    def line(a,b,r=.028):
        m.wire(a,b,r,rail)
    m.box(-1.07,-15.52,z-.105,4.3,1.56,.105,metal("707574"))
    for y in (-16.3,-14.92):
        line((left,y,z+.98),(right,y,z+.98),.042)
    for x in (left,right):
        line((x,-16.3,z+.98),(x,-14.92,z+.98),.04)
        line((x,-14.92,z),(x,-14.92,z+.98),.04)
        line((x,-14.78,z-.72),(x,-16.19,z-.06),.053)
    count = 24 if m.detail else 8
    for j in range(count+1):
        x = left+4.3*j/count
        if m.detail:
            line((x,-16.3,z),(x,-16.46,z+.46),.02)
            line((x,-16.46,z+.46),(x,-16.3,z+.98),.02)
        else:
            line((x,-16.3,z),(x,-16.3,z+.98))
    if rise:
        for y in (-16.13,-15.38):
            m.beam((.22,y,z),(-2.31,y,z+rise),.071,rail,4)
            line((.22,y,z+.89),(-2.31,y,z+rise+.89))
            for t in (0,.5,1):
                x,h=.22-2.53*t,z+rise*t
                line((x,y,h),(x,y,h+.89))
        for j in range(1,16):
            x,h=.22-2.53*j/16,z+rise*j/16
            line((x,-16.13,h),(x,-15.38,h),.058)
    if z<7:
        for x in (-3.18,-2.68):
            line((x,-16.32,4.94),(x,-16.32,11.24),.06)
        for j in range(20):
            line((-3.18,-16.32,5+j*.32),(-2.68,-16.32,5+j*.32))


def roof(m):
    z = 23.16
    m.box(0,-11.36,z,10.96,4.92,.1,"946e59")
    for x,y in ((-2.7,-6.2),(1.48,-3.65),(-2.86,6.12)):
        m.box(x,y,z,2.35,3.61,.29,"746f65")
        m.box(x,y,z+.29,2.12,3.37,.17,glass("66808a"))
        if m.detail:
            for j in range(-2,3):
                m.box(x,y+.65*j,z+.46,2.18,.07,.06,"cac4b6")
            m.box(x,y,z+.52,.09,3.38,.07,"e5dcc6")
    m.box(4.11,6.75,z,2.78,5.3,1.84,brick("947361"),top="787369")
    for x,y in ((2.21,10.63),(4.59,10.7),(-4.6,1.31)):
        m.box(x,y,z,1.36,1.51,.85,"a19c8f")
        m.column(x,y,z+.85,.52,.12,"53575a",10)
        if m.detail:
            m.column(x,y,z+.97,.15,.09,"c4c3b9",8)
