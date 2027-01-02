"""29 Mercer. Local x runs up Mercer, positive y runs into the lot."""
from art import brick, glass, lit, metal, room_window

PLACE = dict(name="29 Mercer Street", group="building",
             at=[-74.00193259, 40.72105201], angle=57.13,
             replace=[[0, 0, 2, 2]], view=[0, -13.85, 10.5, 20.30, 29, -32],
             frame=320)

F = -14.385
stone, light, shade = "cbbbad", "e4d8c5", "96877e"
iron, zinc, dark = metal("b7baba"), metal("796f66"), metal("494445")


def build(m):
    fine = m.detail
    box = m.box
    # Survey rectangle with a two metre low rear extension.
    wall = brick("995f4e")
    box(0, -1, 0, 7.144, 26.77, 21.47, wall, top="c6bfb0")
    box(0, 13.385, 0, 7.144, 2, 7, wall, top="928d82")
    for x in (-3.46, 3.46):
        box(x, -1, 21.47, .22, 26.76, .38, shade, top=light)
    box(0, 12.26, 21.47, 6.7, .25, .38, shade)
    # Roof lantern and vents on curbs, small access housing to street end.
    box(-.35, .6, 21.47, 2.45, 1.86, .36, zinc)
    box(-.35, .6, 21.83, 2.3, 1.72, .13, glass("475761"))
    for x in (-1.44, -.35, .74):
        box(x, .6, 21.96, .065, 1.72, .055, iron)
    box(-2, -10.5, 21.47, 2.26, 2.58, 1.85, shade)
    box(-2, -10.5, 23.32, 2.44, 2.76, .18, iron)
    for x in (-2.72, 2.72):
        for y in (-7, -4, 3, 6, 9):
            box(x, y, 21.47, .48, .51, .29, zinc)
            if fine:
                m.column(x, y, 21.76, .16, .24, dark, 8)

    for z in (8.3, 12.3, 16.1, 19.6):
        for x in (-2.13, 0, 2.13):
            box(x, 12.415, z-.62, 1.19, .09, 2.03, dark)
            box(x, 12.48, z-.52, 1, .05, 1.82,
                room_window("53626a", x, 12.48, z))
            if fine:
                box(x, 12.53, z+.31, 1.04, .06, .075, iron)
                box(x, 12.53, z-.7, 1.39, .21, .13, light)

    def front(x, out, z, w, d, h, paint):
        assert min(w, d, h) > 0
        box(x, F-out+d/2, z, w, d, h, paint)

    def line(x, out, z, xx, depth, end, r=.024, paint="564f49"):
        m.wire((x, F-out, z), (xx, F-depth, end), r, paint)

    # Segmental moulding with a curved soffit and crown.
    def arch(x, z, half, rise, h, near, back, color, n):
        for j in range(n):
            a, b = 2*j/n-1, 2*(j+1)/n-1
            l, r = x+half*a, x+half*b
            u, v = z+rise*(1-a*a), z+rise*(1-b*b)
            p, q = F-near, F-back
            m.quad((l,p,u), (r,p,v), (r,p,v+h), (l,p,u+h), color)
            m.quad((l,p,u+h), (r,p,v+h), (r,q,v+h), (l,q,u+h), color)
            m.quad((l,q,u), (r,q,v), (r,p,v), (l,p,u), shade)
        for s in (-1, 1):
            e = x+s*half
            m.quad((e,p,z), (e,q,z), (e,q,z+h), (e,p,z+h), color)

    # Iron shop front. Recessed central doors between two round shafts.
    front(0, .09, 0, 7.09, .1, 4.98, iron)
    front(-2.22, .22, .72, 1.8, .14, 3.46, glass("65767a"))
    for z in (.65, 1.95, 3.35, 4.18):
        front(-2.22, .28, z, 1.89, .08, .09, light)
    front(2.22, .15, 3.42, 1.79, .07, .74, glass("435356"))
    for x in (-.49, .49):
        front(x, .14, .22, .94, .06, 2.47, "888d8b")
        front(x, .17, .94, .71, .04, 1.6, glass("39464c"))
        if fine:
            front(x, .19, .39, .7, .06, .39, iron)
            front(x*.24, .24, 1, .06, .08, .36, dark)
    for i in range(3):
        front(2.24, 1.06-i*.25, .29*i, 2.13, .98-i*.25, .29, dark)
    front(0, .85, 0, 2.33, .8, .22, shade)
    for x in (-3.35, -1.12, 1.12, 3.35):
        if abs(x) > 3:
            front(x, .36, 0, .37, .29, 4.08, iron)
            if fine:
                front(x, .39, .54, .17, .04, 3.25, "939592")
        else:
            m.column(x, F-.26, .22, .18, 3.84, iron, 12 if fine else 6, upper=.145)
        front(x, .48, 4.03, .43, .41, .25, light)
        if fine:
            for dx in (-.13, 0, .13):
                m.column(x+dx, F-.445, 3.9, .04, .29, iron, 6, upper=.08)
    if fine:
        for i in range(4):
            for j in range(3):
                front((i-1.5)*.47, .135, 2.86+j*.38, .39, .05, .3, "a3a6a4")
            front(1.57+i*.43, .19, 3.42, .045, .05, .74, iron)
        line(0,.08,4.52,0,.87,4.45,.035)
        line(0,.87,4.45,0,.87,4.14,.035)
        m.column(0,F-.87,4.05,.21,.12,zinc,10,upper=.07)
        m.column(0,F-.87,3.96,.074,.09,lit("ffcf86"),8)

    front(0, .16, 4.28, 7.1, .17, 17.18, stone)
    floors = [5.08, 9.4, 13.44, 17.13]
    for k, (sill, limit) in enumerate(zip(floors, floors[1:]+[20.62])):
        head = limit-.87
        front(0, .47, sill-.26, 7.13, .36, .23, shade)
        front(0, .55, sill-.03, 7.14, .43, .1, light)
        if fine:
            front(0, .39, sill-.34, 7.1, .25, .08, zinc)
            if k == 0:
                for j in range(23):
                    front((j-11)*.3, .46, 4.62, .135, .2, .18, light)
        for x in (-3.37, -1.12, 1.12, 3.37):
            front(x, .32, sill+.07, .37, .18, head-sill-.11, stone)
            front(x, .42, head-.12, .4, .15, .17, light)
            if fine:
                front(x, .38, head-.2, .39, .1, .08, shade)
        for x in (-2.24, 0, 2.24):
            pane = room_window("526473" if k%2 else "607380", x, F, sill)
            front(x, .21, sill+.07, 1.82, .06, head-sill+.01, dark)
            front(x, .24, sill+.15, 1.62, .04, head-sill-.15, pane)
            n = 8 if fine else 4
            for j in range(n):
                a, b = 2*j/n-1, 2*(j+1)/n-1
                def tip(t):
                    return (x+t*.81, F-.24, head+.155*(1-t*t))
                m.tri((x,F-.24,head), tip(b), tip(a), pane)
            arch(x, head, .93, .155, .16, .34, .15, light, n)
            mid = (sill+head)/2
            front(x, .29, mid, 1.67, .07, .078, dark)
            if fine:
                arch(x, head+.16, .94, .155, .07, .38, .14, shade, n)
                for dx in (-.86,.86):
                    front(x+dx, .31, sill+.09, .09, .11, head-sill-.09, shade)
                for dx in ((-.27,.27) if k==3 else (0,)):
                    line(x+dx,.253,sill+.12,x+dx,.253,head+.13,.025,"adaba2")
                if k==3:
                    for h in (mid-.6,mid+.69):
                        line(x-.81,.26,h,x+.81,.26,h,.02,"adaba2")

        # Grated escape centered on the middle sash.
        z = sill+.26
        front(0, 1.38, z-.09, 1.93, 1.19, .09, zinc)
        for x in (-.94, 0, .94):
            line(x,1.36,z,x,1.36,z+.86,.034)
            if x:
                line(x,.22,z,x,.22,z+.86,.032)
                line(x,.22,z+.86,x,1.36,z+.86)
                line(x,.19,z-.69,x,1.25,z-.06,.035)
                if fine:
                    line(0,1.36,z,x,1.36,z+.86)
                    line(x,1.36,z,0,1.36,z+.86)
        line(-.94,1.36,z+.86,.94,1.36,z+.86,.035)
        if k:
            low = floors[k-1]+.26
            for d in (.68,1.15):
                line(-.54,d,low,.54,d,z,.046)
            if fine:
                for j in range(1,12):
                    t = j/12
                    q = -.54+1.08*t
                    line(q,.68,low+(z-low)*t,q,1.15,low+(z-low)*t,.032)

    front(0, .39, 20.46, 7.12, .26, .89, zinc)
    front(0, .53, 20.42, 7.13, .38, .13, stone)
    front(0, .74, 21.35, 7.14, .71, .23, shade)
    front(0, .79, 21.58, 7.14, .77, .09, light)
    arch(0,21.42,1.44,.46,.24,.84,.02,stone,12)
    arch(0,21.66,1.44,.46,.08,.88,.01,light,12)
    for j in range(-5,6):
        front(j*.23,.49,21.55,.23,.44,.36-.012*j*j,zinc)
    for x in (-3.31,-1.14,1.14,3.31):
        front(x,.69,20.62,.29,.33,.73,stone)
        if fine:
            front(x,.73,21.15,.38,.4,.16,light)
    if fine:
        for j in range(-20,21):
            front(j*.166,.48,20.86,.087,.11,.16,light)
        for j in range(-5,6):
            front(j*.57,.63,21.04,.14,.26,.31,shade)
