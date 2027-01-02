"""125 Remsen. Local south is the street."""
from art import ashlar, brick, metal, room_window, glass

PLACE = dict(name="125 Remsen Street", group="building",
             at=[-73.99338373, 40.69397717], angle=-19.52,
             view=[0, -6.6, 8.3, 20.45, 53, 14], detail=48,
             replace=[[0, 0, 1.5, 1.5]])

plan = [(-3.9034,-7.5362),(3.9082,-7.5369),(3.9033,7.5358),(-3.9083,7.5366)]
stone, lip, shade = "ae7961", "c79677", "825342"
iron, edge = metal("302e32"), metal("524b48")


def build(m):
    b = m.box
    m.prism(plan, 0, 16.22, brick("906253"), cap="d9d5c9")

    def front(x, z, w, h, depth, color, start=-.025):
        assert w > 0 and h > 0 and depth > start
        b(x, -7.536-(depth+start)/2, z, w, depth-start, h, color)

    front(0, 0, 7.79, 2.19, .104, ashlar("95624f"))
    front(0, 2.19, 7.79, .16, .17, lip)
    front(0, 2.35, 7.79, 12.93, .06, ashlar("b5816b"))

    for side in [-1, 1]:
        street = side < 0
        for level,(z,h) in enumerate([(.38,1.42),(2.68,3.71),(7.6,2.95),(11.95,2.34)]):
            for i,x in enumerate([-2.42,0,2.42]):
                if street and i == 2 and level < 2:
                    continue
                w = 1.32 if street else 1.16
                if not street and level == 1:
                    h = 2.93
                y = side*7.54
                pane = room_window(("425261","536371","394858")[i],x,y,z)
                def trim(dx, base, width, height, out, paint, back):
                    assert width > 0 and height > 0 and out > back
                    b(x+dx, y+side*(out+back)/2, base, width, out-back, height, paint)

                trim(0,z,w,h,.155,iron,-.02)
                trim(0,z+.09,w-.18,h-.18,.184,pane,.14)
                if m.detail:
                    trim(0,z+h*.52,w-.1,.065,.215,iron,.145)
                    if street and not level:
                        for j in range(-3,4):
                            trim(j*.16,z+.03,.035,h-.06,.245,iron,.172)
                if street and level:
                    trim(0,z+h,w+.35,.16,.25,shade,.03)
                    trim(0,z+h+.16,w+.5,.095,.335,lip,.04)
                    if m.detail:
                        trim(0,z+h+.255,w+.56,.07,.38,stone,.05)
                        for dx in [-.64,.64]:
                            trim(dx,z+h-.13 if level==1 else z-.25,.175,.23,.257,stone,.042)
                            trim(dx,z+h-.36 if level==1 else z-.34,.125,.24 if level==1 else .1,.2,shade,.045)
                    if level == 1:
                        continue
                trim(0,z-.14,w+.31,.14,.305,stone,-.01)

    # The high right-hand doorway has a broad transom beneath a projecting hood.
    x = 2.42
    front(x,2.23,1.66,4.17,.19,iron)
    front(x,5.58,1.39,.65,.225,glass("43525a"),.16)
    for sign in (-1,1):
        dx = x+sign*.36
        front(dx,2.33,.69,3.13,.24,"593a31",.17)
        front(dx,3.25,.5,2.03,.263,glass("45505a"),.22)
        if m.detail:
            front(dx,2.49,.48,.58,.272,"76503b",.23)
            front(x+sign*.11,3.28,.05,.4,.31,metal("c59657"),.21)
        front(x+sign*.92,2.28,.22,4.11,.325,stone,.04)
        front(x+sign*.92,5.85,.29,.54,.465,shade,.315)
        front(x+sign*.92,6.17,.33,.22,.55,lip,.42)
    front(x,6.39,2.26,.24,.57,shade,.03)
    front(x,6.63,2.38,.15,.66,lip,.03)

    b(x,-8.31,0,2.04,1.56,2.32,stone)
    for k in range(11):
        b(x,-9.23-.28*k,0,2.04,.28,2.32*(11-k)/12,stone)
    for sign in (-1,1):
        dx = x+sign*.94
        for k in range(12):
            if m.detail or k in (0,3,6,9,11):
                b(dx,-9.09-.28*k,2.32*(11-k)/12-.04,.083,.083,1.2,iron)
        m.beam((dx,-9.09,3.24),(dx,-12.17,1.113),.062,iron,6)
        m.beam((dx,-9.09,3.24),(dx,-7.55,3.24),.062,iron,6)
        b(dx,-12.12,0,.24,.25,1.15,shade)
        b(dx,-12.12,1.15,.31,.32,.105,lip)

    # Modillions and four deeper consoles at the bay divisions.
    front(0,15.25,7.79,.66,.2,iron)
    front(0,15.14,7.79,.12,.31,edge)
    front(0,15.91,7.8,.18,.56,edge)
    front(0,16.09,7.8,.13,.65,iron)
    for dx in [-3.58,-1.21,1.21,3.58]:
        front(dx,14.91,.27,.98,.4,iron,.035)
        front(dx,15.51,.34,.4,.535,edge,.36)
        if m.detail:
            front(dx,15,.34,.14,.46,edge,.34)
    if m.detail:
        for bay in [-2.4,0,2.4]:
            for j in range(-3,4):
                front(bay+j*.265,15.63,.105,.28,.395,edge,.17)

    for dx in [-3.765,3.765]:
        b(dx,0,16.22,.26,15.05,.25,"a6998d")
    b(0,7.4,16.22,7.26,.23,.24,"ab9b8e")
    b(-1.86,1.88,16.22,1.5,2.44,.28,edge)
    b(-1.86,1.88,16.5,1.32,2.21,.11,glass("829598"))
    if m.detail:
        for j in [-1,0,1]:
            b(-1.86,1.88+j*.58,16.59,1.34,.063,.07,edge)
    b(3.22,-.87,16.22,.69,1.44,.96,brick("905e4a"))
    b(3.22,-.87,17.18,.8,1.56,.14,"c1afa0")
    for dx in [-2.49,.87,2.12]:
        b(dx,5.91,16.22,1.05,1.23,.56,"aba99f")
        if m.detail:
            m.column(dx,5.91,16.78,.39,.055,edge,10)
