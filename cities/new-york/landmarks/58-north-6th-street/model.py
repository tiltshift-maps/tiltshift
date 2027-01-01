"""LOOVE Labs. Across the facade +x points toward Kent, +y runs back."""
from art import brick, metal, glass, room_window, window

F, R = -15.1511, 15.1518
A, B, C = -11.68, -6.99, 6.08


def left(y):
    return -3.63030 - .000290 * (y-F)


def right(y):
    return 3.63911 - .000290 * (y-F)


def plan(a, b):
    return [(left(a), a), (right(a), a), (right(b), b), (left(b), b)]


PLACE = dict(name="LOOVE Labs", at=[-73.96203559, 40.71931154],
             angle=140.455607, group="building", frame=320, view=[0, -11.4, 7.45, 20.67, 43, 178],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(2.92, -14.54), (right(-14.54), -14.54),
                           (right(R), R), (2.92, R)]])


def build(m):
    box = m.box
    masonry = brick("936559")
    umber = brick("79534a")
    graphite = metal("283035")
    iron = metal("984437")
    zinc = metal("b7babc")
    roof = "b4ada5"
    blue = "1988aa"

    # Continuous party walls, stepped at the terraces. Recess both street doors.
    base = plan(F, R)
    base[1:1] = [(-3.14,F), (-3.14,F+.48), (-1.89,F+.48), (-1.89,F),
                 (.03,F), (.03,F+.27), (3.39,F+.27), (3.39,F)]
    m.prism(base, 0, 5.1, masonry, cap=roof)
    m.prism(plan(F, C), 5.1, 6.1, masonry, cap="716f6e")
    m.prism(plan(A, C), 6.1, 10.7, "ab9f90", cap="aaa69c")
    m.prism(plan(B, C), 10.7, 15.5, "c0b4a5", cap="cbc6bc")

    # Flush outer brick above the openings and the long soldier course.
    box(-2.515,F+.24,2.52,1.25,.48,2.58,masonry,bottom=True,top=False)
    box(1.71,F+.135,4.76,3.36,.27,.34,masonry,top=False)
    box(0,F-.025,5.14,7.23,.06,.27,umber)
    box(0,F-.04,6.01,7.25,.13,.09,graphite)
    box(-2.59,F+.41,.04,.99,.11,2.46,iron)
    box(-2.61,F+.34,1.37,.23,.05,.67,glass("354650"))
    box(-2.52,F+.23,0,1.24,.47,.05,"c9b8a8")
    box(-2.06,F+.22,2.21,.14,.18,.15,"cf4232")
    if m.detail:
        for i in range(65):
            box(-3.52+i*.11,F-.06,5.15,.025,.026,.24,"b68876")
        box(-2.63,F+.34,.57,.32,.04,.07,zinc)
        box(-2.21,F+.32,.98,.045,.08,.29,"edbc74")
        box(-1.98,F+.33,1.32,.11,.09,.25,graphite)
        box(-.43,F-.09,0,.13,.15,.53,"ce8044")
        box(-.29,F-.09,.43,.39,.15,.13,"ce8044")

    # Four tall lights, the right pair opening under the transom.
    box(1.71,F+.21,0,3.36,.10,4.76,graphite)
    for i in range(4):
        x = .48 + i*.82
        pane = window("526875") if i == 2 else glass(("384957","45606b","546770","405964")[i])
        for z,h in ((.14,2.23),(2.47,2.17)):
            box(x,F+.13,z,.74,.06,h,pane)
        if m.detail:
            box(x-.41,F+.08,.03,.065,.12,4.69,graphite)
            if i >= 2:
                box(x+(.29 if i==2 else -.29),F+.015,.87,.035,.08,.76,zinc)
    box(1.71,F-.14,4.74,3.67,.69,.43,iron)
    box(1.71,F-.17,4.69,3.71,.73,.055,graphite)

    # Blue terrace enclosure and open mesh parapet.
    box(0,A-.03,6.1,7.24,.07,4.59,blue)
    box(-2.51,A-.09,6.1,1.2,.09,2.42,"743932")
    box(-2.51,A-.15,7.94,.74,.05,.27,glass("b09c79"))
    for i in range(7):
        box(-3.54+1.18*i,F+.1,6.1,.055,.055,.91,zinc)
    for z in (6.13,6.97):
        box(0,F+.1,z,7.16,.07,.055,zinc)
    if m.detail:
        for i in range(60):
            box(-3.48+.117*i,F+.1,6.16,.023,.03,.81,zinc)
        for z in (6.38,6.63,6.86):
            box(0,F+.1,z,7.09,.035,.027,zinc)

    # Projecting loft shade, red edge frame and slender supports at the left.
    box(-1.94,A-.75,10.34,3.29,1.55,.16,iron)
    for x in (-3.46,-.44):
        box(x,A-1.42,6.1,.085,.085,4.24,iron)
        if m.detail:
            m.beam((x,A-1.42,9.47),(x,A-.58,10.32),.045,iron)
    for y in (A-1.48,A-.1):
        box(-1.94,y,10.49,3.28,.08,.21,zinc)

    def openings(y, sign, z, centers, w, h):
        for x in centers:
            box(x,y+sign*.065,z,w,.1,h,graphite)
            pane = window("566e78") if (x,z) in ((0,11.41), (-.63,11.5)) else room_window("476575",x,y,z)
            box(x,y+sign*.135,z+.09,w-.16,.055,h-.18,pane)
            if m.detail:
                box(x,y+sign*.18,z,.055,.045,h,graphite)
                box(x,y+sign*.18,z+h*.68,w,.045,.055,graphite)
                box(x,y+sign*.10,z-.07,w+.16,.26,.1,zinc)

    openings(A,-1,6.87,[1.79],2.32,1.84)
    openings(B,-1,11.41,[-2.19,0,2.19],1.71,2.69)
    for z in (6.24,11.5):
        openings(C,1,z,[-2.33,-.63,1.79],1.29,2.25)
    box(0,B-.12,15.23,7.23,.28,.22,metal("817a72"))
    # Seamed flat roof with perimeter flashing, grouped plant and rear doghouse.
    for x in (-3.55,3.55):
        box(x,(B+C)/2,15.5,.14,C-B,.16,zinc)
    for y in (B+.07,C-.07):
        box(0,y,15.5,6.96,.14,.16,zinc)
    if m.detail:
        for i in range(1,11):
            box(0,B+i*1.18,15.5,6.94,.045,.026,"aea9a0")
    for x,y,w,d,h in [(-1.98,.65,1.43,1.1,.68),(-.45,.84,1.05,.87,.44),
                      (1.37,1.04,.78,.72,.39),(-2.62,-4.72,.52,.54,.31)]:
        box(x,y,15.5,w,d,h,metal("888583"),top=zinc)
        if m.detail or h == .68:
            m.column(x,y,15.5+h,min(w,d)*.34,.05,graphite,10)
    box(.14,.79,15.5,4.92,.27,.24,"978d83")
    box(1.22,10.28,5.1,4.54,6.62,3.38,umber,top="aa9d90")
    box(1.22,10.28,8.48,4.72,6.79,.13,"998e84")
    box(-2.45,10.28,5.1,1.94,6.37,.13,"645953")
    if m.detail:
        for y in (8.82,11.57):
            m.column(2.53,y,8.61,.14,.39,graphite,8)
