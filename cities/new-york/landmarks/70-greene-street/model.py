"""Greene Street is downstage (-Y). The left party wall belongs against 72."""
from art import brick, metal, glass, room_window, standing_seam

PLACE = dict(name="70 Greene Street", group="building",
             at=[-74.00062551, 40.7231484], angle=-122.724029,
             view=[0, -10.1, 10.9, 21.11, 39, 119], frame=330,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-3.9407, -13.02), (-3.18, -13.02),
                           (-3.18, 13.21), (-3.935, 13.21)]])

stone, edge, shade = "d6b58e", "efd5ab", "97765b"
iron, wood = metal("303035"), "493631"


def build(m):
    box = m.box
    fine = m.detail
    f = -13.584
    # Survey edge breaks at both ends of the common walls.
    outline = [(-3.941, f), (3.936, f), (3.937, -9.17), (3.942, 12.996),
               (3.942, 13.584), (-3.935, 13.584), (-3.935, 12.578),
               (-3.940, -10.03)]
    m.prism(outline, 0, 15.43, brick("aa5541"), cap="938577")

    def panel(x, y, z, w, h, paint):
        a, b = x-w/2, x+w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # Dark wood shopfront, separate loft and retail doors under transoms.
    box(0,f-.03,0,7.84,.09,4.36,wood)
    for x,w in [(-2.57,1.51),(0,2.45),(2.57,1.51)]:
        sill = .64 if x == 0 else .28
        panel(x,f-.10,sill,w,3.13-sill,room_window("526067",x,f,sill))
        panel(x,f-.11,3.32,w,.55,glass("34414c"))
        box(x,f-.145,3.15,w+.12,.14,.12,iron)
        if fine:
            if x:
                box(x,f-.14,.16,.065,.1,2.97,wood)
                for side in (-1,1):
                    box(x+.10*side,f-.23,1.02,.035,.06,.51,edge)
            else:
                box(0,f-.14,.53,2.58,.2,.1,shade)
                for i in range(-10,11):
                    box(i*.11,f-.112,.12,.05,.06,.32,iron)
    for x in (-3.69,-1.56,1.56,3.69):
        box(x,f-.11,0,.45,.32,4.1,stone)
        box(x,f-.15,3.87,.49,.39,.25,edge)
        if fine:
            box(x,f-.155,0,.48,.4,.22,shade)
            box(x,f-.18,3.83,.48,.43,.05,shade)
    for z,h,d,c in [(4.1,.36,.32,stone),(4.46,.1,.48,edge),(4.56,.52,.16,stone),
                    (8.37,.46,.14,stone),(11.59,.43,.14,stone)]:
        box(0,f-d/2,z,7.85,d,h,c)

    # Three progressively shorter tiers. Segmental window heads under peaked hoods.
    for k,(sill,head) in enumerate([(4.79,7.97),(8.78,11.22),(11.99,14.37)]):
        for x in (-2.61,0,2.61):
            pane = room_window(("496074","384e60","627888")[k],x,f,sill)
            panel(x,f-.165,sill,1.22,head-sill,iron)
            panel(x,f-.19,sill+.11,1.05,head-sill-.11,pane)
            box(x,f-.215,(sill+head)/2,1.12,.075,.083,wood)
            box(x,f-.16,sill-.04,1.61,.37,.12,edge)
            for s in (-1,1):
                box(x+.724*s,f-.095,sill,.228,.24,head-sill,stone)
                if fine:
                    box(x+.724*s,f-.145,head-.16,.27,.27,.15,edge)
                    box(x+.59*s,f-.18,sill+.08,.065,.1,head-sill-.09,wood)
            for j in range(-3,3):
                a,b = j/3,(j+1)/3
                def arc(t):
                    return head+.14*(1-t*t)
                def peak(t):
                    return head+.49+.24*(1-abs(t))
                m.quad((x+.61*a,f-.19,head),(x+.61*b,f-.19,head),
                       (x+.61*b,f-.19,arc(b)),(x+.61*a,f-.19,arc(a)),pane)
                m.quad((x+.84*a,f-.24,arc(a)),(x+.84*b,f-.24,arc(b)),
                       (x+.84*b,f-.24,peak(b)),(x+.84*a,f-.24,peak(a)),stone)
                if fine:
                    m.quad((x+.84*a,f-.24,peak(a)),(x+.84*b,f-.24,peak(b)),
                           (x+.84*b,f,peak(b)),(x+.84*a,f,peak(a)),edge)
            if fine:
                m.beam((x,f-.25,head+.46),(x,f-.31,head+.46),.109,shade,8)
                m.beam((x,f-.31,head+.46),(x,f-.33,head+.46),.065,edge,8)
                if x:
                    for i in range(-3,4):
                        box(x+i*.14,f-.255,sill+.08,.032,.035,.2,iron)
                    box(x,f-.255,sill+.26,1.1,.045,.04,iron)

        # Landings with crossed fronts and a through ladder.
        box(0,f-.58,sill,1.91,.92,.09,iron)
        for x in (-.9,0,.9):
            box(x,f-1,sill,.06,.06,.91,iron)
        box(0,f-1,sill+.91,1.87,.07,.063,iron)
        for s in (-1,1):
            box(.9*s,f-.6,sill+.91,.055,.8,.055,iron)
            for z in (0,.85):
                m.beam((0,f-1,sill+z+.05),(.9*s,f-1,sill+.90-z),.032,iron,4)
        if k:
            low = (4.79,8.78)[k-1]
            for x in (.16,.71):
                box(x,f-.68,low,.05,.055,sill-low,iron)
            if fine:
                for i in range(1,11):
                    box(.435,f-.68,low+(sill-low)*i/11,.55,.05,.038,iron)

    for z,d,h,c in [(15.08,.29,.14,edge),(15.22,.39,.37,shade),
                    (15.59,.52,.15,stone),(15.74,.65,.16,edge)]:
        box(0,f-d/2,z,7.86,d,h,c)
    for s in (-1,1):
        box(3.66*s,f-.28,14.82,.41,.58,.91,stone)
        if fine:
            for i in range(4):
                box(3.66*s,f-.25,14.78+i*.13,.37,.16+i*.12,.12,edge)
    if fine:
        for i in range(-18,19):
            box(i*.18,f-.145,14.95,.103,.28,.17,stone)

    # L-shaped penthouse, a street terrace and lower service recess at rear.
    roof = [(-3.932,-11.78),(3.93,-11.78),(3.93,2.08),(-.06,2.08),
            (-.06,10.82),(-3.932,10.82)]
    m.prism(roof,15.43,20.33,"b4aa9a",cap="8e8981")
    for a,b in zip(roof,roof[1:]+roof[:1]):
        dx,dy = b[0]-a[0],b[1]-a[1]
        box((a[0]+b[0])/2+(0 if dx else (-.08 if dy>0 else .08)),
            (a[1]+b[1])/2+(0 if dy else (.08 if dx>0 else -.08)),
            20.33,abs(dx) or .16,abs(dy) or .16,.37,"cdc4b5")
    for x in (-2.05,2.05):
        panel(x,-11.82,15.59,2.23,2.85,room_window("48616a",x,-11.82,15.59))
        box(x,-11.87,15.59,.084,.11,2.86,iron)
        box(x,-11.87,18.44,2.41,.12,.11,edge)
    for i in range(9):
        box((i-4)*.94,f+.15,15.43,.048,.05,1.44,iron)
    for z in (16.17,16.5,16.87):
        box(0,f+.15,z,7.6,.048,.047,iron)
    box(0,12.19,15.43,7.85,2.77,.77,"a69584",top="99948c")
    box(1.94,6.45,15.43,3.96,8.73,.44,"998d7c")
    for i in range(4):
        for x in (-2.43,0,2.43):
            z=1.12+3.64*i
            box(x,13.61,z,1.44,.1,2.39,shade)
            box(x,13.67,z+.1,1.24,.06,2.18,room_window("485e6a",x,13.67,z))
            if fine:
                box(x,13.73,z+1.18,1.29,.09,.08,wood)
                box(x,13.7,z,1.57,.32,.13,stone)

    # Green roof lantern, low plant enclosures and condenser banks.
    box(0,-7.62,20.33,4.56,3.93,.12,iron)
    box(0,-7.62,20.45,4.33,3.71,.15,glass("527679"))
    for x in (-1.1,0,1.1):
        box(x,-7.62,20.6,.07,3.8,.076,iron)
    box(0,-7.62,20.6,4.42,.09,.08,iron)
    box(-1.6,-3.95,20.33,2.85,2.35,.35,standing_seam("d3c9b5"))
    for x,y,z in [(-2.1,.28,20.33),(-2,5.96,20.33),(-2,8.33,20.33),
                  (1.23,3.4,15.87),(1.23,5.6,15.87),(2.83,8.71,15.87)]:
        box(x,y,z,1.38,1.75,.32 if z>20 else .88,"c6bfb2")
        if fine:
            m.column(x,y,z+(.32 if z>20 else .88),.53,.04,iron,10)
