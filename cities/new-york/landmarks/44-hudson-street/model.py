"""Hudson frontage at negative X. Positive Y faces the lower corner building."""
from art import brick, glass, metal, room_window

PLACE = dict(name="44 Hudson Street", at=[-74.00876403, 40.7172703],
             group="building", angle=-8.026, view=[-10, 0, 11, 20.25, 62, 79],
             replace=[[0, 0, 3, 3]], buildingCut=[[0, 2.83, 24.91, 1.66]])

stone = "eee4d5"
shade = "b9ad9c"
iron = metal("204439")
edge = metal("416255")
dark = "182927"
red = brick("a15843")
cap = metal("63534a")


def build(m):
    roof = 21.4
    m.box(0, 0, 0, 24.92, 7.326, roof, brick("805044"), top="776f69", bottom=False)

    # Front panels use an outward coordinate from the masonry line.
    def panel(y, z, width, height, paint, out, depth=.06):
        m.box(-12.46-out+depth/2, y, z, depth, width, height, paint)

    def pane(y, z, width, height, color, out=.155):
        x = -12.46-out
        a, b = y+width/2, y-width/2
        m.quad((x,a,z), (x,b,z), (x,b,z+height), (x,a,z+height), color)

    # Raised iron storefront, outside doors and paired central display.
    panel(0, 0, 7.32, 9.13, red, .04)
    panel(0, .68, 6.1, 7.86, iron, .10)
    for s in (-1, 1):
        for i in range(4):
            panel(2.13*s, i*.175, 2.06, .175, "464b48", 1.15-.26*i, 1.16-.26*i)
        panel(3.34*s, .08, .61, .61, shade, .14)
        for z in (1.42, 2.48, 3.54, 4.6, 5.66, 6.72, 7.78):
            panel(3.34*s, z, .61, .125, stone, .12)
        y = 2.18*s
        panel(y, .71, 1.39, 2.91, dark, .14)
        panel(y, .78, 1.21, 2.77, iron, .18)
        pane(y, 1.52, .99, 1.91, glass("35494a"), .20)
        if m.detail:
            panel(y, .95, .93, .4, edge, .22)
            panel(y-.43*s, 1.69, .055, .38, metal("d4b887"), .27)
    panel(0, 0, 2.64, 1.46, iron, .19, .2)
    panel(0, 1.38, 2.8, .13, edge, .31, .21)
    pane(0, 1.52, 2.5, 2.03, room_window("3c5656",-12,0,1.52))
    for y in (-2.97,-1.39,1.39,2.97):
        panel(y, .68, .19, 7.8, iron, .24, .16)
        if m.detail:
            for z in (.69, 3.55, 5.62, 8.22):
                panel(y, z, .29, .17, edge, .29, .15)
    for y,w in ((-2.18,1.29),(0,2.5),(2.18,1.29)):
        pane(y, 3.87, w, .61, glass("68817c"))
        pane(y, 4.82, w, 1.01, shade)
        if m.detail:
            for i in range(1,round(w/.2)):
                panel(y-w/2+i*w/round(w/.2),3.87,.032,.61,edge,.19)
    for y in (-2.18,-.645,.645,2.18):
        w = 1.27 if abs(y)>1 else 1.15
        pane(y, 5.98, w, 1.82, room_window("56767b",-12.46,y,5.98))
        pane(y, 7.94, w, .43, glass("809491"))
    for z,h,p,o in ((3.6,.18,iron,.26),(4.58,.17,edge,.3),(5.82,.12,iron,.27),
                    (8.43,.63,stone,.17),(9.06,.17,iron,.43),(9.23,.09,edge,.5)):
        panel(0,z,7.31 if z>8 else 6.09,h,p,o,o)
    for i in range(15):
        panel((i-7)*.49,8.72,.14,.34,iron,.34,.18)

    # Quoins, recessed red spandrels and two orders of dressed window surrounds.
    panel(0,9.32,7.32,12.08,red,.04)
    for s in (-1,1):
        panel(s*3.39,9.32,.53,7.4,stone,.15)
        if m.detail:
            for j in range(15):
                panel(s*3.37,9.37+j*.48,.56,.4,"ded3c1",.19)
    for z,h in ((9.32,.26),(12.07,.27),(13.45,.18),(16.2,1.13),(19.82,1.58)):
        panel(0,z,6.54 if z<16 else 7.32,h,stone,.17,.14)
    for y in (-2.43,-.81,.81,2.43):
        for i,(z,h) in enumerate(((9.57,2.54),(13.61,2.62),(17.33,2.49))):
            panel(y,z,1.38,h,dark,.11,.08)
            pane(y,z+.08,1.17,h-.16,room_window(("607780","53656c","4c5961")[i],-12.46,y,z))
            trim = stone if i<2 else cap
            panel(y,z+h*.51,1.24,.085,trim,.205)
            panel(y,z-.04,1.47,.12,shade,.26,.18)
            if m.detail:
                for s in (-1,1):
                    panel(y+s*.616,z,.075,h,trim,.193,.09)
                panel(y,z+h-.09,1.26,.09,trim,.19)
            if i<2:
                panel(y,z+h-.03,.34,.32,shade,.29,.15)
                panel(y,z+h+.16,.42,.16,stone,.33,.19)
    for y in (-3.24,-1.62,0,1.62,3.24):
        panel(y,9.4,.35,7.0,stone,.21,.18)
        if m.detail:
            for z in (9.64,13.7):
                for j in range(5):
                    panel(y,z+.49*j,.074,.22,cap,.24)
            panel(y,12.42,.11,.89,shade,.25)
            for z in (12.31,13.28,16.2):
                panel(y,z,.51,.15,"fff3dc",.29,.14)
    for y in (-3.51,-3.06,-1.62,0,1.62,3.06,3.51):
        panel(y,17.28,.29,2.66,red,.20,.17)
        for j in range(6):
            panel(y,17.34+.46*j,.32,.24,stone,.30,.15)
    panel(0,20.12,7.31,.12,"e1d5c5",.23,.12)
    panel(0,21.4,7.32,.33,red,.12,.45)
    panel(0,21.73,7.32,.11,cap,.20,.6)

    # Plain party walls, restrained rear sashes.
    for z in (1.4,5.85,9.77,13.73,17.4):
        for y in (-2.14,0,2.14):
            m.box(12.5,y,z,.1,1.37,2.31,dark)
            m.box(12.57,y,z+.09,.05,1.16,2.1,room_window("4b5d60",12.46,y,z))
            if m.detail:
                m.box(12.61,y,z+1.15,.08,1.21,.08,cap)
                m.box(12.54,y,z-.06,.25,1.56,.12,shade)

    # Correct the stepped survey penthouse to the south party line.
    hut = [(-3.91,-3.663),(-.11,-3.663),(-.11,-.92),(-1.24,-.92),
           (-1.24,-.30),(-3.91,-.30)]
    m.prism(hut,21.4,24.3,brick("8b6355"),cap="d5cebc")
    m.box(-2.55,-.26,21.43,.96,.1,2.1,iron)
    for s in (-1,1):
        m.box(0,s*3.565,21.4,24.92,.19,.28,red,top=shade)
    m.box(12.34,0,21.4,.22,6.94,.3,red,top=shade)
    deck_rise = .09
    m.box(9.0,0,roof,6.39,6.92,deck_rise,"c9c2af")
    m.box(-2.64,1.17,21.4,3.02,2.3,.39,shade,top=stone)
    m.box(-2.64,1.17,21.79,2.28,1.43,.12,glass("597477"))
    for x,y in ((-8.9,1.61),(3.7,-1.7),(10.56,2.29),(7.05,-2.48)):
        base = roof + deck_rise if x > 5.805 else roof
        fan = base + .64
        m.box(x,y,base,1.22,1.18,.64,metal("968e80"),top="c8c3b6")
        if m.detail:
            m.column(x,y,fan,.39,.09,metal("474947"),10)
            for dx in (-.2,0,.2):
                m.box(x+dx,y,fan+.09,.04,.66,.04,shade)
    if m.detail:
        for x in (-3.25,-2.64,-2.03):
            m.box(x,1.17,21.91,.06,1.46,.06,stone)
        for z in (21.97,22.39):
            m.box(-7.97,3.49,z,8.68,.052,.052,cap)
        for j in range(7):
            m.box(-12.27+j*1.43,3.49,21.66,.055,.055,.77,cap)
