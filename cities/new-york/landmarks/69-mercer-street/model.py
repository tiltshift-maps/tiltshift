from art import brick, glass, metal, room_window

PLACE = dict(name="69 Mercer Street", group="building",
             at=[-74.00058918, 40.72263888], angle=57.276652,
             view=[0, -12, 15.9, 20.52, 36, -23],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(3.10, -14.025), (3.848, -14.025),
                           (3.854, 14.025), (3.10, 14.025)]])


def build(m):
    box = m.box
    shell = brick("926658")
    slate = "57595c"
    zinc = metal("a4afb1")
    pearl, ivory, shade = "c3cbcc", "f4e6ce", "818d91"
    iron = metal("637279")
    sash = "443f3b"
    front = -14.025
    ring = [(-3.855, front), (3.848, front), (3.850, -7.051),
            (3.855, 14.025), (-3.849, 14.025), (-3.854, -6.328),
            (-3.855, -11.521)]
    m.prism(ring, 0, 23.30, shell, slate)

    def face(x, z, width, height, color, out, rear=False):
        y = (14.025 if rear else front) + (out if rear else -out)
        a, b = x-width/2, x+width/2
        if rear:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+height), (a,y,z+height), color)

    def ledge(z, h, d, color):
        box(0, front-d/2, z, 7.69, d, h, color)

    # Cream shop, then four diminishing iron orders.
    levels = [(0,4.68), (6.02,9.92), (10.73,14.22),
              (15.02,18.10), (18.88,21.75)]
    for i, (lo, hi) in enumerate(levels):
        h = hi-lo
        paint = pearl if i else ivory
        face(0, lo, 7.69, h, shade if i else ivory, .025)
        for x in (-3.63,3.63):
            box(x, front-.22, lo, .42,.48,h,paint)
        for x in (-1.21,1.21):
            box(x, front-.23, lo, .55,.54,.38 if not i else .14,paint)
            if m.detail:
                m.lathe(x, front-.263, [(.235,lo+.12),(.235,lo+.20),
                        (.18,lo+.28),(.152,hi-.33),(.2,hi-.29),
                        (.17,hi-.23),(.255,hi-.08)], paint, 10)
                box(x, front-.265, hi-.09,.55,.55,.09,paint)
            else:
                m.column(x, front-.26,lo+.13,.19,h-.13,paint,6)
        for j,x in enumerate((-2.42,0,2.42)):
            color = room_window(("546571","738894","475f6d")[(j+i)%3], x, -14.2 if i else front, lo+.17 if i else lo)
            if i:
                face(x,lo+.06,1.98,h-.18,sash,.05)
                face(x,lo+.17,1.80,h-.42,color,.08)
                if m.detail:
                    box(x,front-.115,lo+.15,.055,.065,h-.37,sash)
                    box(x,front-.12,lo+h*.54,1.86,.08,.093,sash)
                    box(x,front-.17,lo,2.06,.36,.12,pearl)
                    box(x,front-.14,hi-.18,2.08,.28,.16,pearl)
            elif j<2:
                for dx in (-.49,.49):
                    face(x+dx,.77,.78,2.46,color,.08)
                    if m.detail:
                        box(x+dx,front-.056,.12,.78,.055,.49,"deceb9")
                        box(x+dx*.22,front-.14,1.01,.05,.12,.29,iron)
                face(x,3.53,1.75,.68,glass("3e484e"),.08)
            else:
                face(x,.11,2.04,.82,"332f2c",.06)
                face(x,1,2.04,3.46,color,.08)
                box(x,front-.13,3.31,2.04,.09,.08,ivory)
            # Plain yard elevation.
            face(x,lo+.53,1.45,h-.85,"513e39",.04,True)
            face(x,lo+.62,1.23,h-1.07,room_window("52626b",x,14.1,lo+.62),.08,True)
            if m.detail:
                box(x,14.15,lo+.5,1.56,.29,.12,"b69c86")
                box(x,14.13,lo+h*.58,1.26,.08,.09,sash)
        if i<4:
            end = levels[i+1][0]
            ledge(hi,end-hi,.33,paint)
            ledge(hi+.05,.12,.53,paint)
            ledge(end-.18,.18,.63,pearl)
            if m.detail:
                ledge(end-.27,.08,.52,shade)
                if i==0:
                    ledge(5.15,.15,.72,ivory)
                    for k in range(17):
                        box((k-8)*.44,front-.48,5.01,.19,.32,.14,ivory)
                    for x in (-2.42,0,2.42):
                        face(x,5.41,2.25,.32,shade,.36)
                        for r,y,c in ((.22,.39,pearl),(.135,.44,shade)):
                            m.beam((x,front-y,5.57),(x,front-y-.06,5.57),r,c,10)

    # Bracketed crown with bosses in the spaces between the consoles.
    ledge(21.75,1.51,.385,shade)
    for z,h,d in [(21.75,.19,.63),(22.78,.17,.8),(22.95,.21,.94),(23.16,.14,1)]:
        ledge(z,h,d,pearl)
    for k in range(10):
        x = (k-4.5)*.79
        w = .43 if k in (0,9) else .26
        box(x,front-.49,21.94,w,.36,.84,pearl)
        box(x,front-.62,22.55,w+.12,.47,.23,pearl)
        if m.detail:
            for dx in (-.07,.07):
                box(x+dx,front-.69,22.12,.042,.06,.42,"e1e4db")
            if k<9:
                m.beam((x+.395,front-.4,22.22),(x+.395,front-.53,22.22),.13,pearl,10,.085)

    # Grated landings and parallel inclined flights, with a raised roof exit.
    heights = [6.02,10.73,15.02,18.88,23.39]
    for i,z in enumerate(heights):
        x,w = (2.85,1.42) if i==4 else (1.23,4.96)
        box(x,-15.03,z-.115,w,1.40,.115,iron)
        if i==4:
            box(x,-14.16,23.3,w,.63,.09,iron)
        box(x,-15.71,z+.82,w,.06,.06,zinc)
        for side in (-1,1):
            edge = x+side*(w/2-.04)
            box(edge,-15.12,z+.82,.06,1.19,.06,zinc)
            box(edge,-15.69,z,.067,.067,.82,iron)
        if m.detail:
            box(x,-15.7,z+.18,w,.05,.055,zinc)
            for k in range(1,round(w/.26)):
                box(x-w/2+k*w/round(w/.26),-15.69,z,.034,.04,.82,iron)
        start = heights[i-1] if i else 4.98
        left = .05 if i else -3.49
        for y in (-15.49,-14.89):
            m.beam((left,y,start),(3.06,y,z),.077,zinc,4)
        if m.detail:
            steps = 15 if i else 20
            for k in range(steps):
                f = (k+.5)/steps
                box(left+(3.06-left)*f,-15.19,start+(z-start)*f,.14,.61,.047,iron)

    # The taller roof stops short of both ends. Dark front volume,
    # ribbed light in the middle and service plant toward the yard.
    m.prism([(-3.854,-9.19),(3.85,-9.19),(3.854,10.9),(-3.85,10.9)],
            23.3,27.10,brick("785950"),slate)
    for x in (-3.74,3.74):
        box(x,.855,27.1,.19,20.09,.28,"b99b88")
        for y,d in ((-11.61,4.82),(12.46,3.11)):
            box(x,y,23.3,.18,d,.32,"a78977")
    for y in (-9.08,10.79):
        box(0,y,27.1,7.28,.20,.27,zinc)
    for y in (-9.21,10.92):
        for x in (-2.34,0,2.34):
            box(x,y,24.07,1.93,.07,2.44,room_window("455660",x,y,24))
    box(.52,1.48,27.1,4.02,3.49,.23,zinc)
    box(.52,1.48,27.33,3.8,3.27,.09,glass("69828a"))
    for x in (-1.34,-.1,1.14,2.38):
        box(x,1.48,27.42,.085,3.3,.11,"d3d7cf")
    for x,y,w,d in [(-2.42,3.08,1.85,2.96),(-1.64,7.23,2.87,2.72),
                    (2.61,5.5,1.1,2.1),(-2.78,-1.48,1.03,1.41)]:
        box(x,y,27.1,w,d,.39,"bec2b8")
        for dy in (-d*.235,d*.235):
            m.column(x,y+dy,27.49,min(d*.19,w*.32),.13,iron,8)
    if m.detail:
        for x in (-2.45,-1.61,-.77):
            box(x,7.22,27.51,.08,2.59,.055,zinc)
        for y in (4.95,5.53,6.11):
            box(.44,y,27.1,1.92,.17,.14,zinc)
