"""Broome Street loft. Local +Y runs from the storefront into the block."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

F, R, W = -14.463, 11.56, 3.754
PLACE = dict(name="462 Broome Street", at=[-74.00092172, 40.72258430],
             angle=-32.723618, group="building", replace=[[0, 0, 2, 2]],
             buildingCut=[[(-3.753, -14.46), (-3.08, -14.46),
                           (-3.08, 13.8), (-3.753, 13.8)]],
             view=[0, -10, 12, 20.46, 52, 5])

stone, edge, deep = "aa9988", "cebcaa", "766960"
ivory, wood, iron = "f0e7d7", "754c39", metal("463f3d")


def build(m):
    box = m.box
    box(0, (F+R)/2, 0, 2*W, R-F, 23, brick("986e5c"), top=False)
    box(0, (R-F)/2, 0, 2*W, -F-R, 5.4, brick("896453"))
    box(0, (F+R)/2, 23, 2*W, R-F, .08, "d6cfc2")
    for side in (-1, 1):
        box(side*(W-.09), (F+R)/2, 23.08, .18, R-F, .32, "b3a293")
    box(0, R-.1, 23.08, 7.14, .2, .32, deep)

    def front(x, z, w, h, d, color):
        box(x, F-d/2+.01, z, w, d, h, color)

    def pane(x, z, w, h, d, color):
        y = F-d
        m.quad((x-w/2,y,z), (x+w/2,y,z), (x+w/2,y,z+h), (x-w/2,y,z+h), color)

    # Fluted shopfront, display to the left, double timber doors and side entry.
    front(0, 0, 7.5, 5.55, .06, ivory)
    for x, w, tint in [(-2.32, 2.26, glass("857574")), (0, 1.98, glass("a47d70")),
                       (2.32, 1.72, glass("526167"))]:
        front(x, .48, w+.12, 4.16, .10, wood if x == 0 else deep)
        pane(x, .78 if x < 0 else 1.34, w, 3.72 if x < 0 else 3.16, .12, tint)
        front(x, 3.76, w, .11, .17, wood if x == 0 else ivory)
        if m.detail:
            front(x, .78, .067, 3.72, .17, wood if x == 0 else ivory)
            if x < 0:
                for z in (1.5, 2.8):
                    front(x, z, w, .045, .16, deep)
            else:
                for s in (-1,1):
                    front(x+s*w/4, .68, w*.39, .48, .16, "95674d" if not x else stone)
                    front(x+s*.13, 1.38, .046, .45, .22, metal("d5b376"))
    for x in (-3.51, -1.15, 1.15, 3.51):
        front(x, 0, .48, .69, .49, "cfc4b7")
        m.column(x, F-.21, .69, .185, 3.64, ivory, 12 if m.detail else 6)
        front(x, 4.33, .48, .32, .46, ivory)
        if m.detail:
            for z in (.67,.82,4.21,4.49):
                front(x,z,.48,.088,.51,ivory)
            for dx in (-.12,-.06,0,.06,.12):
                box(x+dx,F-.21-(.185**2-dx**2)**.5,.92,.023,.025,3.25,"d0c3b3")
    for i in range(3):
        front(0, i*.17, 2.12, .17, 1.02-.25*i, "b5aba0")
    front(0,4.62,7.5,.78,.35,ivory)
    front(0,5.4,7.5,.18,.58,ivory)

    # Two stacked arcades with rusticated piers and recessed apron panels.
    front(0,5.58,7.5,17.35,.07,stone)
    for x in (-3.52,-1.18,1.18,3.52):
        for z, h in ((5.58,7.68),(14.84,6.44)):
            front(x,z,.45,h,.21,edge)
            front(x,z+h-.14,.46,.16,.33,stone)
            if m.detail:
                for i in range(12):
                    front(x,z+i*h/12,.44,h/12-.037,.245,stone)
    for z, h, arch in [(6,3.75,False),(10.47,2.67,True),
                       (15.16,2.7,False),(18.92,2.25,True)]:
        for x in (-2.34,0,2.34):
            tint = room_window("49606b", x, F, z)
            front(x,z-.07,1.73,h+.08,.104,iron)
            pane(x,z,1.52,h,.13,tint)
            front(x,z-.18,1.88,.16,.33,edge)
            if m.detail:
                front(x,z+h*.51,1.58,.075,.18,iron)
                front(x,z,.044,h,.17,iron)
                for s in (-1,1):
                    front(x+s*.86,z,.115,h,.22,deep)
            if arch:
                def point(t,r,d):
                    return (x+r*cos(t),F-d,z+h+r*sin(t))
                n = 12 if m.detail else 6
                for i in range(n):
                    a,b = pi*i/n, pi*(i+1)/n
                    m.tri((x,F-.13,z+h),point(a,.79,.13),point(b,.79,.13),tint)
                    for ri,ro,d,c in [(.79,.88,.17,iron),(.88,1.06,.27,edge)]:
                        m.quad(point(a,ri,d),point(a,ro,d),point(b,ro,d),point(b,ri,d),c)
                        if m.detail:
                            m.quad(point(a,ro,d),point(a,ro,.05),point(b,ro,.05),point(b,ro,d),stone)
                            m.quad(point(a,ri,.05),point(a,ri,d),point(b,ri,d),point(b,ri,.05),deep)
                front(x,z+h+.86,.25,.35,.37,edge)
            else:
                front(x,z+h,1.84,.12,.26,deep)
            if m.detail and z>6:
                front(x,z-.82,1.66,.54,.13,deep)
                front(x,z-.76,1.49,.42,.17,stone)
            # Rear loft sash facing the low service extension.
            rear = room_window("52646b",x,R,z)
            box(x,R+.04,z,1.35,.09,h,rear)
            box(x,R+.09,z-.12,1.57,.22,.12,edge)
            if m.detail:
                box(x,R+.10,z+h*.52,1.4,.055,.08,iron)
                box(x,R+.10,z,.06,.055,h,iron)

    for z,h,d,c in [(14.52,.18,.32,deep),(14.7,.14,.43,edge),
                    (22.44,.19,.31,edge),(22.63,.57,.35,deep),
                    (23.2,.17,.57,stone),(23.37,.16,.68,metal("635951"))]:
        front(0,z,7.5,h,d,c)
    if m.detail:
        for i in range(15):
            x = (i-7)*.49
            front(x,5.16,.15,.24,.49,ivory)
            front(x,22.86,.18,.34,.5,edge)

    # Two ribbed roof lights, front bulkhead and small service vents.
    for y,w,d in [(-5.3,2.45,2.5),(3.3,1.7,3.65)]:
        box(-.46,y,23.08,w,d,.29,deep)
        box(-.46,y,23.37,w-.2,d-.2,.08,glass("70848a"))
        if m.detail:
            for i in range(-2,3):
                box(-.46,y+i*d/6,23.45,w,.065,.06,metal("dbd6c9"))
            box(-.46,y,23.45,.075,d,.08,iron)
    box(2.03,-12.2,23.08,2.66,3.38,2.13,"988879")
    box(2.03,-12.2,25.21,2.82,3.5,.14,metal("aab1b0"))
    box(2.7,-1.4,23.08,1.0,1.64,.49,metal("897e75"))
    if m.detail:
        for x,y in [(-2,9),(1.3,8.6),(2.7,-1.4)]:
            m.column(x,y,23.08,.22,.76,metal("766e66"),8)
            m.column(x,y,23.84,.29,.11,metal("c2bcb4"),8)
