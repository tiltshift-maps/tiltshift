"""West end of Chelsea Terrace. X runs down 24th toward Ninth Avenue."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="459 West 24th Street House", group="building",
             at=[-74.00305393, 40.74831634], angle=-28.97,
             replace=[[0, 0, 1.2, 1.2]],
             buildingCut=[[(-3.396, 2.07), (-2.8, 2.07),
                           (-2.8, 5.544), (-3.396, 5.544)]],
             clear=[[-.32, -10.7, .9, 1.1]], frame=320,
             view=[-.22, -6.9, 5.55, 21.26, 33, 44])

F = -7.864
iron = metal("292e33")
chalk = "f6f2e3"
stone = "996f61"
cream = "ded4ae"
shadow = "65564d"


def build(m):
    box = m.box
    main = [(-3.399, F), (2.917, F), (2.92, 5.545), (-3.396, 5.545)]
    m.prism(main, 0, 2.16, ashlar("997e6e"), cap=False)
    m.prism(main, 2.16, 11.2, brick(cream), cap="d5c9b4")
    m.prism([(.386, 5.545), (2.92, 5.545), (2.92, 10.403), (.386, 10.403)],
            0, 9, brick("967061"), cap="aaa49b")

    def front(x, z, width, height, tint, out, depth):
        box(x, F-out+depth/2, z, width, depth, height, tint)

    # Brownstone water table, a recessed-looking frieze and a modillion cornice.
    for z, h, out, color in [(2.09,.16,.16,stone), (10.25,.09,.14,"b8ab8e"),
                              (10.34,.38,.11,"d9ccad"), (10.72,.12,.44,chalk),
                              (10.84,.18,.49,"dfdaca"), (11.02,.18,.56,chalk)]:
        front(-.24,z,6.30,h,color,out,out+.015)
    for i in range(12):
        x = -3.13+i*.525
        front(x,10.44,.17,.28,chalk,.39,.31)
        if m.detail:
            front(x,10.38,.13,.06,"e5ddca",.28,.19)
            front(x,10.65,.24,.07,"e9e4d6",.42,.35)

    # Graduated sash, fine raised hood mouldings and projecting sill baskets.
    for row, (z,h,w) in enumerate([(.52,1.27,.91),(2.47,2.31,1.02),
                                    (5.76,1.84,.98),(8.48,1.33,.93)]):
        for x in (-2.31,-.32,1.73)[:2 if row < 2 else 3]:
            pane = room_window("425560",x,F,z)
            front(x,z-.06,w+.18,h+.14,shadow,.045,.06)
            front(x,z,w,h,chalk,.076,.045)
            front(x,z+.066,w-.12,h-.132,pane,.1,.04)
            front(x,z+h*.49,w-.07,.06,chalk,.13,.04)
            front(x,z-.11,w+.27,.115,"dcd4bd" if row else stone,.19,.21)
            if row:
                front(x,z+h+.04,w+.26,.16,"e4dac2",.15,.18)
                front(x,z+h+.20,w+.44,.095,chalk,.24,.26)
                if m.detail:
                    front(x,z+h+.155,w+.35,.045,"c8bca7",.2,.21)
                    for side in (-1,1):
                        front(x+side*(w/2+.026),z,w*.055,h,"d4c6ac",.112,.082)
            if row <= 1:
                high = .52 if row else 1.21
                for dz in (0,high):
                    front(x,z+dz,w+.14,.046,iron,.344,.055)
                    for side in (-1,1):
                        front(x+side*(w/2+.045),z+dz,.044,.046,iron,.30,.31)
                count = 10 if m.detail else 5
                for j in range(count+1):
                    u = x+(w+.06)*(j/count-.5)
                    a,b = (u,F-.321,z+.02),(u,F-.321,z+high+.02)
                    if row and m.detail:
                        c,d = (u,F-.42,z+.18),(u,F-.31,z+.4)
                        for v,t in ((a,c),(c,d),(d,b)):
                            m.wire(v,t,.018,iron)
                    else:
                        m.wire(a,b,.02,iron)
            if m.detail and (row,x) in [(1,-2.31),(2,1.73)]:
                front(x,z+.07,.63,.34,"c2bfb3",.38,.32)
                for j in range(4):
                    front(x,z+.125+.054*j,.47,.022,"777974",.40,.03)

    # Paneled door with a small dark light, sidelights and a deep transom.
    x = 1.78
    front(x,2.16,1.84,2.81,"514644",.055,.07)
    front(x,2.18,1.65,2.69,chalk,.10,.06)
    front(x,4.49,1.53,.32,glass("273336"),.13,.05)
    front(x,2.22,1.04,2.21,"d9d6cc",.135,.05)
    front(x,4.01,.63,.26,glass("312e30"),.16,.04)
    for s in (-1,1):
        front(x+s*.68,2.99,.18,1.42,glass("344450"),.13,.055)
        front(x+s*.96,2.16,.21,2.8,stone,.32,.34)
        if m.detail:
            front(x+s*.874,2.21,.067,2.59,"c09984",.365,.09)
            for z,h in [(2.35,.60),(3.1,.73)]:
                front(x+s*.216,z,.352,h,chalk,.16,.04)
            front(x+s*.96,4.78,.28,.18,"b38c76",.405,.43)
    front(x,4.96,2.25,.21,stone,.39,.43)
    front(x,5.17,2.27,.095,"bd9e86",.45,.47)
    if m.detail:
        front(1.36,2.97,.065,.25,metal("896643"),.21,.09)

    # Only the western half of the paired stoop. Separate rails on both cheeks.
    landing = F-1.12
    box(x,F-.55,0,2.08,1.14,2.16,stone)
    for i in range(11):
        h = (11-i)*.18
        y = landing-(i+.5)*.26
        box(x,y,0,2.08,.26,h,"976958",top="bc9480")
        if m.detail:
            box(x,y-.135,h-.055,2.10,.064,.055,"cfae92")
    for u in (.82,2.74):
        end = landing-2.86
        for a,b in [((u,F,3.05),(u,landing,3.05)),
                    ((u,landing,3.05),(u,end,1.07))]:
            m.beam(a,b,.048,iron,6)
        for j in range(5):
            box(u,F-.19-.22*j,2.16,.042,.043,.89,iron)
        for i in range(11):
            y = landing-i*.26-.09
            z = 1.98-i*.18
            box(u,y,z,.05,.05,1.025,iron)
            if m.detail:
                m.column(u,y,z+.7,.046,.085,iron,6)
                m.wire((u,y,z+.3),(u,y-.18,z+.62),.018,iron)
                m.wire((u,y-.18,z+.62),(u,y,z+.8),.018,iron)
        box(u,end,0,.155,.16,1.17,iron)
        m.column(u,end,1.17,.111,.145,iron,8,upper=.028)

    # Short private area fence and gate, without public paving.
    m.tree(-.32, -10.7, 0, 2.75)
    y = -12.13
    for u in (-3.24,-1.32,.58,2.8):
        box(u,y,0,.095,.095,1.19,iron)
        m.column(u,y,1.19,.083,.14,iron,6,upper=.015)
    for z in (.17,1.02):
        box(-.22,y,z,6.09,.05,.055,iron)
    n = 42 if m.detail else 22
    for j in range(n):
        u = -3.19+5.94*j/(n-1)
        m.wire((u,y,.12),(u,y,1.14),.019,iron)

    # Yard elevations are interpretive. Keep the top of the narrow return low.
    for u,y in [(-2.38,5.545),(-.61,5.545),(1.63,10.403)]:
        for z in (.49,2.68,5.78,8.52):
            if y > 10 and z > 8:
                continue
            h = 1.39 if z < 1 or z > 8 else 1.79
            box(u,y+.015,z,1.12,.08,h,"d0c5ad")
            box(u,y+.065,z+.08,.96,.05,h-.16,room_window("485763",u,y,z))
            if m.detail:
                box(u,y+.1,z+h/2,1,.04,.065,"e8ddca")
                box(u,y+.08,z-.08,1.24,.2,.09,"a79680")
    for z in (.69,3.04,6.17):
        box(.37,8,z,.06,.87,1.31,"d0c5ad")
        box(.33,8,z+.07,.04,.74,1.17,room_window("415565",.386,8,z))

    for u in (-3.28,2.8):
        box(u,-1.15,11.2,.19,13.39,.16,"bcab95")
    box(-.23,5.43,11.2,5.84,.20,.16,"bfae98")
    for u,y in [(2.44,-3.9),(2.44,2.38)]:
        box(u,y,11.2,.49,.94,.69,brick("ab8269"))
        box(u,y,11.89,.57,1.04,.105,"cebaa2")
        if m.detail:
            for v in (y-.22,y+.22):
                m.column(u,v,11.995,.14,.17,"a27660",8,cap="534443")
        else:
            box(u,y,11.995,.26,.69,.17,"a27660")
    for u,y in [(-1.61,-4.79),(-.14,1.82)]:
        box(u,y,11.2,.86,1.01,.21,metal("92897a"))
        box(u,y,11.41,.68,.84,.075,glass("87979b"))
        if m.detail:
            box(u,y,11.485,.045,.85,.03,"c8c7bb")
    box(1.52,7.5,9,.85,.82,.39,"bab4a5",top="817e76")
