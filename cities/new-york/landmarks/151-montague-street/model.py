"""Montague Street paired shops and studio stair."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window, window

PLACE = dict(name="151–153 Montague Street", at=[-73.99323462, 40.69474636],
             group="building", angle=-19.615, view=[0,-14.5,6.1,20.95,52,-32], frame=395,
             clear=[[1.43,-15.99,.5,.5]], replace=[[0,0,2,2]], detail=52,
             buildingCut=[[(-5.727,-14.42),(-5.26,-14.42),(-5.26,9.44),(-5.729,9.44)],
                          [(-3.9,13.59),(5.727,13.59),(5.727,14.43),(-3.9,14.43)]])

stone, trim, shadow = "d2cfc1", "f0eada", "948e81"
frame = metal("a5ada5")
F = -14.43


def build(m):
    box = m.box
    # One continuous floor plate, second storey stops short of rear wall.
    box(0,0,0,11.46,28.86,4.7,brick("978173"),top="bbb8ae",bottom=False)
    box(0,-3.865,4.7,11.46,21.13,4.91,brick("ad917d"),top="d6d2c8",bottom=False)
    for sign in (-1,1):
        box(sign*5.63,-3.865,9.61,.2,21.13,.25,stone)
        box(sign*5.63,10.565,4.7,.2,7.73,.19,stone)
    box(0,6.6,9.61,11,.2,.25,stone)
    box(0,14.33,4.7,11,.2,.19,stone)

    # Shallow curb and folded roof seams, services concentrated at back.
    for x,y,w,d in [(-3.95,5.45,1.12,1.18),(-2.42,5.34,.94,1.4),(3.92,10,1.08,.9)]:
        z = 9.61 if y<6 else 4.7
        box(x,y,z,w,d,.33,metal("878b86"),top="a8aaa3")
        m.column(x,y,z+.33,.33,.055,metal("555c5a"),10)
        if m.detail:
            m.column(x,y,z+.385,.09,.01,"939690",8)
            for i in (-1,0,1):
                box(x,y-d/2-.02,z+.15+.055*i,w*.78,.04,.026,"535956")
    if m.detail:
        for x,y,w,d in [(-2,-1,4,.08),(-3.96,-3,.08,4),(1,1,.08,3),(1.74,2.46,1.48,.08)]:
            box(x,y,9.61,w,d,.055,"b5b3a9")
        for x in (-3.6,3.6):
            m.column(x,3.45,9.61,.119,.36,"777975",8)
    for x in (-3.7,-2,1.7,3.4):
        box(x,6.72,5.87,1.27,.06,2.21,room_window("536467",x,6.7,5.87))
        box(x,6.8,5.76,1.46,.25,.11,stone)

    def front(x,out,z,w,d,h,color):
        box(x,F-out,z,w,d,h,color)

    def awning(x,w,z,reach,fall,color):
        a,b=x-w/2,x+w/2
        y=F-.31
        m.quad((a,y-reach,z),(b,y-reach,z),(b,y,z+fall),(a,y,z+fall),color)
        box(x,y-reach,z-.18,w,.055,.19,color)
        if m.detail:
            for side in (a,b):
                m.beam((side,y,z-.12),(side,y-reach,z-.12),.024,frame)
                m.beam((side,y,z+fall),(side,y-reach,z),.023,frame)

    # Recessed storefronts between projecting end piers.
    front(0,.055,0,11.46,.11,9.62,stone)
    for sign in (-1,1):
        x=sign*5.145
        front(x,.21,0,1.17,.42,8.78,stone)
        front(x,.245,0,1.17,.49,.65,trim)
        if m.detail:
            for z in (1.98,3.58,5.18,6.78,8.38):
                front(x,.426,z,1.14,.016,.022,"b8b6aa")
        front(sign*3,.19,.16,3.1,.17,3.93,frame)
        front(sign*1.99,.31,.25,.86,.09,2.98,glass("334752"))
        pane=window("51676b") if sign>0 else glass("65777a")
        front(sign*3.49,.3,1.03,1.96,.07,2.2,pane)
        front(sign*3,.3,3.35,2.94,.07,.63,glass("3e4b4b"))
        if m.detail:
            front(sign*2.25,.396,1.34,.048,.065,.54,trim)
            front(sign*3.49,.35,1.01,2.04,.13,.08,trim)
            for dx in (-.49,.49):
                front(sign*3.49+dx,.31,.38,.83,.1,.5,stone)
                front(sign*3.49+dx,.37,.48,.64,.06,.3,trim)
            if sign<0:
                front(-3.49,.355,1.03,.075,.08,2.25,frame)
    front(-3,.38,4,3.17,.47,.14,shadow)
    awning(3,3.16,3.49,.86,.66,"272b33")
    front(2.24,.43,0,4.54,1.08,.18,"c5bbaa")
    front(-3.47,.33,0,2.15,.81,.15,"c5bbaa")

    # Panelled spandrel and six studio lights.
    front(0,.21,4.23,9.1,.14,1.32,"acaea5")
    front(0,.22,5.51,9.16,.27,.12,trim)
    for i in range(6):
        x=1.5*i-3.75
        front(x,.2,5.63,1.28,.11,2.51,room_window("42575f",x,-14.3,5.9))
        front(x,.29,4.4,1.31,.09,.96,stone)
        front(x,.31,6.85,1.36,.12,.075,frame)
        awning(x,1.41,7.53,.65,.64,"187066")
        if m.detail:
            front(x,.31,5.6,1.39,.26,.075,trim)
            diamond=[(x+dx,F-.39,4.88+dz) for dx,dz in [(-.56,0),(0,-.35),(.56,0),(0,.35)]]
            for a,b in zip(diamond,diamond[1:]+diamond[:1]):
                m.beam(a,b,.038,trim,4)
                m.tri(a,b,(x,F-.46,4.88),"dddaca")
    for i in range(7):
        x=1.5*i-4.5
        front(x,.22,5.62,.18,.28,2.66,stone)
        if m.detail:
            front(x,.365,5.63,.07,.052,2.63,trim)

    # Round-headed stair door and classical surround.
    front(0,.32,.18,2.92,.49,4.02,stone)
    front(0,.59,.22,1.61,.085,2.4,frame)
    for s in (-1,1):
        front(s*.39,.66,.85,.65,.065,1.63,glass("35444a"))
        if m.detail:
            front(s*.39,.65,.34,.58,.08,.39,stone)
            front(s*.108,.73,1.22,.045,.07,.51,trim)
        x=s*1.22
        front(x,.61,.18,.62,.62,.57,trim)
        m.column(x,F-.61,.75,.244,2.94,trim,12,.197)
        for z,w,h in [(.75,.53,.1),(3.61,.49,.12),(3.73,.59,.28),(4.01,.71,.16)]:
            front(x,.61,z,w,w,h,stone)
    def arc(i,r,y):
        return (r*cos(i*pi/16),F-y,2.62+r*sin(i*pi/16))
    for i in range(16):
        m.tri((0,F-.67,2.62),arc(i,.8,.67),arc(i+1,.8,.67),glass("30434c"))
        m.quad(arc(i,.8,.68),arc(i,.94,.68),arc(i+1,.94,.68),arc(i+1,.8,.68),trim)
    front(0,.52,4.15,3.22,.91,.16,trim)
    m.tri((-1.62,F-.79,4.3),(1.62,F-.79,4.3),(0,F-.79,5.08),shadow)
    for s in (-1,1):
        m.beam((s*1.63,F-.83,4.27),(0,F-.83,5.09),.127,trim,6)

    # Deep modillion cornice.
    for z,d,h,c in [(8.26,.5,.12,trim),(8.38,.58,.17,stone),(8.55,.44,1.11,shadow),
                    (9.5,.98,.2,stone),(9.7,1.06,.17,trim),(9.87,1.11,.13,frame)]:
        front(0,d/2,z,11.46,d,h,c)
    for i in range(8):
        x=(i-3.5)*1.54
        front(x,.53,8.67,.21,.31,.84,stone)
        front(x,.673,9.21,.25,.5,.31,trim)
        if m.detail:
            front(x,.63,8.64,.27,.27,.13,trim)
            front(x,.72,9.39,.33,.55,.11,stone)
            m.beam((x,F-.55,8.78),(x,F-.86,9.28),.118,stone,4)
