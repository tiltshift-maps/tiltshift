"""The Worth Building. Local X follows Worth toward Broadway."""
from art import ashlar, brick, metal, room_window, glass

PLACE = dict(name="The Worth Building", group="building",
             at=[-74.0056834, 40.71705925], angle=-31.14115,
             replace=[[0, 0, 3, 3]], view=[-8, -10, 14, 19.13, 33, 73], frame=390)

W, E, F = -28.495, 24.965, -13.088
stone = ashlar("e6d6c3")
ivory = "f5e6ce"
sand = "c6ad95"
iron = metal("393c41")
zinc = metal("767b79")
deck = "b3aaa0"
rear = brick("a37b68")


def frontage(m, wall, spans, corner):
    length = wall.length
    mid = length / 2
    # The lower corner cornice turns onto Church. The paired loft fronts
    # to its east have continuous sills and a higher bracket table.
    crown = 21.78 if corner else 22.3
    wall.box(mid, 0, length, .44, .36, iron, .13)
    wall.box(mid, 4.84, length, .48, .53, stone, .17)
    wall.box(mid, 5.37, length, .65, .19, sand, .245)
    wall.box(mid, crown-.35, length, .82, .35, ivory, .34)
    if m.detail:
        wall.box(mid, crown-.92, length, .38, .15, sand, .15)
        wall.box(mid, crown-.46, length, .63, .11, sand, .25)
        count = round(length / .77)
        for j in range(count):
            wall.box((j+.5)*length/count, crown-.76, .24, .48, .30, ivory, .195)

    floors = [(6.04, 2.91), (10.24, 2.79), (14.21, 2.48), (17.86, 2.12)]
    for z, h in floors:
        wall.box(mid, z-.17, length, .39, .17, ivory, .14)

    for start, end, bays in spans:
        pitch = (end-start-.46)/bays
        for i in range(bays):
            s = start+.23+(i+.5)*pitch
            door = i == bays//2 and (bays == 3 or bays == 5) or bays == 6 and i in (1, 4)
            w = pitch-.28
            wall.panel(s, .35, w, 4.49, iron, .04)
            pane = room_window("485761", *wall.pt(s, 1.1))
            wall.panel(s, 1.06, w-.26, 3.55, pane, .085)
            if door:
                wall.panel(s, 1.06, .105, 2.34, iron, .135)
                wall.panel(s, 3.4, w-.25, .18, iron, .135)
            if m.detail:
                for side in (-1, 1):
                    wall.panel(s+side*w*.23, .53, w*.39, .38, "515257", .09)
                wall.box(s, .96, w-.12, .17, .09, iron, .08)
            if i:
                x = s-pitch/2
                if m.detail:
                    m.lathe(*wall.xy(x, .16), [(.265,.36),(.265,.49),(.19,.58),
                            (.18,4.21),(.23,4.28),(.21,4.84)], ivory, 8)
                else:
                    wall.box(x, .36, .38, .44, 4.48, ivory, .15)

            for level, (z,h) in enumerate(floors):
                tint = room_window(("526373","627280","47596a")[(level+i)%3], *wall.pt(s,z))
                wall.panel(s,z,1.32,h,"8b7665",.045)
                wall.panel(s,z,1.14,h-.11,tint,.085)
                if m.detail:
                    for sign in (-1,1):
                        wall.box(s+sign*.70,z,.155,.195,h,ivory,.09)
                    wall.panel(s,z+h*.49,1.16,.085,"d3c5b2",.13)
                    wall.panel(s,z,.045,h-.11,"b6a996",.145)
                    wall.box(s,z+h,1.6,.28,.125,sand,.105)
                    wall.box(s,z+h+.125,1.86,.46,.12,ivory,.20)
                    if not level and (not corner or start > 6):
                        wall.panel(s,5.59,1.26,.27,"76675c",.055)
                        for k in range(-3,4):
                            wall.panel(s+k*.18,5.59,.085,.27,ivory,.105)
                else:
                    wall.panel(s,z+h,1.76,.22,ivory,.08)

        # Square end piers and the quoin chains between triples.
        for x in ([start+.17] if start else [.20]) + ([end-.20] if end == length else []):
            wall.box(x,.36,.42,.51,4.48,stone,.18)
            if m.detail:
                if corner:
                    for j in range(32):
                        wall.box(x,6.08+j*.45,.38 if j%2 else .56,.22,.36,ivory,.13)
                else:
                    wall.box(x,5.56,.33,.16,15.76,sand,.08)
                    for off in (-.115,.115):
                        wall.panel(x+off,5.56,.065,15.76,ivory,.2)


def build(m):
    # Nested roof plates, keeping the low rear service wing and both
    # re-entrant corners of the yard clear.
    def plate(z, top, left, front, right_back, inner, paint, cap):
        ring = [(left,front),(E,front),(E,right_back)] + inner
        m.prism(ring,z,top,paint,cap)
    yard = [(-5.827,7.333),(-21.71,7.333),(-21.71,10.445)]
    plate(0,16.6,W,F,15.67,[(-5.827,15.67)]+yard+[(W,10.445)],rear,deck)
    step = [(.93,13.1),(.93,11.48),(-5.827,11.48)]+yard
    plate(16.6,22.3,W,F,13.1,step+[(W,10.445)],rear,deck)
    plate(22.3,23.4,-26.18,-10.13,13.1,step+[(-26.18,10.445)],"918579",deck)
    high = [(.93,8.21),(.93,11.48),(-5.827,11.48)]
    plate(23.4,26,-26.18,-10.13,8.21,high+yard+[(-26.18,10.445)],zinc,"afa79c")
    plate(26,29.1,-14.28,-2.74,8.21,high+[(-5.827,7.333),(-14.28,7.333)],"958d85",deck)
    for x,y,w,d in [(-7.4,-3.445,3.22,1.41),(2.77,-4.205,3.9,2.93),
                    (14.8425,-3.095,20.245,.71)]:
        m.box(x,y,26,w,d,3.1,"958d85",top=deck,bottom=False)

    # Stone facing over the two street elevations.
    split = W+22.87
    for a,b,spans in [((W,F),(split,F),[3,3,3]), ((split,F),(E,F),[6,6]),
                      ((W,10.445),(W,F),[2,5,2])]:
        wall=m.wall(a,b)
        corner = spans[0]!=6
        wall.panel(wall.length/2,0,wall.length,22.3,stone,.018)
        n=sum(spans)
        cuts=[wall.length*sum(spans[:i])/n for i in range(len(spans)+1)]
        frontage(m,wall,list(zip(cuts,cuts[1:],spans)),corner)

    # Entry canopy near the eastern end, blank painted valance.
    x=E-3.94
    m.box(x,F-1.19,3.58,2.52,2.45,.23,metal("203e64"))
    for dx in (-1.15,1.15):
        m.box(x+dx,F-2.30,0,.085,.085,3.58,iron)

    # Setback apartment and courtyard glazing.
    for a,b,n,zs in [
        ((-26.18,-10.13),(E,-10.13),21,[22.55]),
        ((-26.18,10.4),(-26.18,-10.13),8,[22.55]),
        ((-14.28,-2.74),(-9.03,-2.74),2,[26.36]),
        ((4.72,-3.45),(E,-3.45),8,[26.36]),
        ((E,15.67),(-5.827,15.67),12,[1.4,5.45,9.4,13.34]),
        ((E,13.1),(.93,13.1),9,[17.25,20.55]),
        ((-5.827,7.333),(-21.71,7.333),6,[1.5,6,10,14,18,22.56]),
        ((E,8.21),(.93,8.21),8,[24,26.75])]:
        wall=m.wall(a,b)
        for z in zs:
            for j in range(n):
                s=wall.length*(j+.5)/n
                h=2.62 if z==22.55 else 1.94
                w=1.91 if z>=22.55 else 1.24
                wall.panel(s,z,w,h,room_window("485965",*wall.pt(s,z)),.055)
                if m.detail:
                    wall.box(s,z-.105,w+.17,.21,.105,"bcae9e",.08)
                    wall.panel(s,z,.07,h,zinc,.10)

    # Terrace edges, service units and roof hatches.
    for a,b in [((W+.15,F+.18),(E-.14,F+.18)),((W+.15,10.38),(W+.15,F+.18))]:
        wall=m.wall(a,b)
        wall.box(wall.length/2,22.3,wall.length,.18,.48,"cfc1ae")
        if m.detail:
            wall.box(wall.length/2,22.78,wall.length,.23,.075,zinc)
    for x,y,z in [(-21,1,26),(-19,1,26),(-17,1,26),(-10,3,29.1),
                  (3.6,4,29.1),(16,5,29.1),(21,1,29.1),(20,10,23.4)]:
        m.box(x,y,z,1.55,2.15,.71,zinc,top="ddd6c9")
        if m.detail:
            m.column(x,y,z+.71,.56,.12,iron,10)
            m.column(x,y,z+.83,.23,.06,zinc,8)
    for x,y,w,d in [(-12,-1,2.3,1.55),(2.65,-3,2.7,3.5),(18,2,1.6,2.4)]:
        m.box(x,y,29.1,w,d,1.18,"b7afa1",top="e1dacc")
    if m.detail:
        for i in range(10):
            m.box(22.7,i*1.12-2.8,29.1,.73,.81,.46,zinc,top="dad6c9")
