"""453, eastern half of a paired entrance. Origin at the west front quoin."""
from art import brick, glass, metal, room_window

W, D, E = 6.356, 13.409, 16.602
PLACE = dict(name="453 West 24th Street House", group="building",
             at=[-74.002935342106, 40.748185450616], angle=-28.97338,
             view=[3.18, .7, 6.3, 21.18, 59, 19], frame=320,
             replace=[[3.33, 7.76, 2, 2]],
             buildingCut=[[(6.30, 0), (W, 0), (W, D), (6.30, D)]])


def build(m):
    box = m.box
    red, brown, stair = brick("a65544"), "986f62", "886152"
    cream, ivory, shade = "e3d7c2", "fff7df", "ab9885"
    iron, lead = metal("292830"), metal("606369")
    box(W/2, D/2, 0, W, D, 1.98, brown, bottom=False, top=False)
    box(W/2, D/2, 1.98, W, D, 9.82, red, bottom=False, top="c6c0b1")
    box(4.389, (D+E)/2, 0, 3.938, E-D, 6.2, brick("935646"),
        bottom=False, top="98857a")

    def trim(x, z, w, h, depth, color):
        box(x, -depth/2, z, w, depth, h, color)

    # Brownstone courses, parlor belt and deep wood modillion cornice.
    for z in (.54, 1.13, 1.84):
        trim(W/2, z, W, .035, .024, "715049")
    trim(W/2, 1.94, W, .08, .105, "b28a74")
    for z,h,d,c in [(11.24,.09,.13,shade),(11.33,.32,.18,cream),
                    (11.65,.12,.48,ivory),(11.77,.11,.56,cream),
                    (11.88,.07,.59,ivory)]:
        trim(W/2,z,W,h,d,c)
    for j in range(15):
        x = .238 + j*.42
        box(x,-.29,11.41,.145,.27,.24,ivory)
        if m.detail:
            box(x,-.243,11.35,.11,.19,.06,cream)
            box(x,-.31,11.59,.19,.32,.06,cream)

    def sash(x, y, z, w, h, rows, front=True):
        s = -1 if front else 1
        def layer(dx, dz, width, height, out, depth, color):
            box(x+dx,y+s*out,z+dz,width,depth,height,color)
        layer(0,0,w,h,.046,.092,cream)
        pane = room_window("405461" if front else "495862",x,y,z)
        layer(0,.08,w-.16,h-.16,.098,.04,pane)
        split = .08+(h-.16)*((rows+1)//2)/rows
        layer(0,split-.034,w-.12,.068,.131,.05,ivory)
        if m.detail:
            for sign in (-1,1):
                layer(sign*(w/2-.05),0,.07,h,.11,.055,ivory)
                layer(sign*(w-.16)/6,.07,.03,h-.14,.166,.028,cream)
            for i in range(1,rows):
                if i != (rows+1)//2:
                    layer(0,.07+(h-.16)*i/rows,w-.15,.03,.136,.045,cream)
        layer(0,-.1,w+.16,.1,.108,.216,cream)
        if front and z > 1:
            layer(0,h,w+.11,.19,.09,.18,cream)
            layer(0,h+.19,w+.28,.11,.143,.286,ivory)
            if m.detail:
                layer(0,h+.13,w+.18,.06,.115,.23,shade)
                layer(0,h+.30,w+.32,.04,.16,.32,cream)

    for x in (1.04,3.23,5.29):
        sash(x,0,5.83,1.08,2.18,4)
        sash(x,0,9,1.06,1.66,4)
        if x > 2:
            sash(x,0,2.04,1.14,2.89,5)
            sash(x,0,.19,.98,1.04,2)
            for j in range(6 if m.detail else 3):
                bx=x-.39+j*.78/(5 if m.detail else 2)
                box(bx,-.2,.15,.036,.05,1.12,iron)
            box(x,-.11,1.23,1.02,.22,.055,iron)
    # The right jamb terminates the paired entry surround.
    trim(1,2,1.89,3.1,.08,shade)
    for x in (.145,1.855):
        trim(x,2,.245,3.13,.29,ivory)
        if m.detail:
            trim(x,2,.28,.24,.34,cream)
            trim(x,4.92,.29,.14,.36,cream)
    for x in (.64,1.36):
        trim(x,2,.704,2.48,.119,cream)
        if m.detail:
            for z,h in [(2.15,.77),(3.06,1.28)]:
                trim(x,z,.56,h,.158,ivory)
                trim(x,z+.065,.437,h-.13,.18,"d5c9b6")
            trim(x+(1-x)*.78,2.87,.064,.29,.21,metal("765533"))
    trim(1,4.48,1.44,.55,.115,glass("77634d"))
    for x in (.56,.86,1.16,1.46):
        trim(x,4.48,.036,.55,.16,ivory)
    trim(1,4.44,1.47,.09,.19,ivory)
    for z,w,d,h,c in [(5.03,2,.32,.16,cream),(5.19,2.08,.4,.08,shade),
                      (5.27,2.14,.48,.10,ivory)]:
        trim(w/2,z,w,h,d,c)

    box(1,-.62,0,1.94,1.24,2,stair,bottom=False)
    for j in range(10):
        y, z = -1.39-.30*j, 1.8-.18*j
        box(1,y,0,1.84,.30,z,stair,bottom=False)
        if m.detail:
            box(1,y-.154,z-.057,1.88,.064,.057,"b38a74")
    for x in (.14,1.86):
        m.beam((x,-.18,2.9),(x,-1.24,2.9),.047,iron,6)
        m.beam((x,-1.24,2.9),(x,-4.18,1.136),.047,iron,6)
        for i in range(6 if m.detail else 2):
            box(x,-.23-i*.98/(5 if m.detail else 1),1.99,.052,.052,.93,iron)
        for i in range(20 if m.detail else 6):
            y=-1.27-2.9*i/(19 if m.detail else 5)
            top=2.9+.6*(y+1.24)
            box(x,y,top-1.13,.049,.049,1.14,iron)
            if m.detail:
                for dz in (.22,.68):
                    box(x,y,top-dz,.076,.076,.085,iron)
        box(x,-4.17,.1,.115,.115,1.14,iron)
        m.column(x,-4.17,1.24,.096,.115,iron,8)

    # Garden elevation and lower return with an open terrace.
    for x in (1.21,3.47,5.35):
        sash(x,D,9.2,1,1.48,4,False)
        if x < 2:
            for z in (.32,2.5,5.97):
                sash(x,D,z,1.1,1.12 if z<1 else 2,4,False)
        else:
            sash(x,D,6.23,1.34,2.23,4,False)
            for z in (.44,3.3):
                sash(x,E,z,1.51,2.15,4,False)
    for x in (2.49,6.28):
        box(x,14.99,7.12,.07,3.2,.07,iron)
        for j in range(7):
            box(x,13.46+j*.51,6.2,.05,.05,.94,iron)
    box(4.385,16.55,7.12,3.79,.07,.07,iron)
    for j in range(1,10):
        box(2.49+.379*j,16.55,6.2,.05,.05,.94,iron)

    # Light membrane, upstands, low skylight, service cluster and flues.
    for x in (.09,W-.09):
        box(x,D/2,11.8,.18,D,.25,"98796a")
    box(W/2,D-.1,11.8,W-.36,.2,.21,cream)
    box(3.14,2.12,11.8,5.64,.95,.12,lead)
    for x,y,w,d in [(3.53,7.4,1.06,1.23),(1.17,4.85,.83,1.08)]:
        box(x,y,11.8,w,d,.24,lead)
        box(x,y,12.04,w-.12,d-.12,.06,glass("839da5"))
        if m.detail:
            box(x,y,12.1,.055,d,.045,cream)
    for y in (3.55,9.5):
        box(5.82,y,11.8,.66,1.22,.88,red)
        box(5.82,y,12.68,.78,1.32,.12,cream)
        for dy in (-.28,.28):
            m.column(5.82,y+dy,12.8,.147,.27,lead,8)
    for x,y in [(4.5,3.8),(4.5,5.12)]:
        box(x,y,11.8,.96,1.06,.58,"aba99e")
        m.column(x,y,12.38,.36,.06,lead,10)
        if m.detail:
            for j in range(5):
                box(x,y-.535,11.91+j*.08,.77,.04,.03,lead)
