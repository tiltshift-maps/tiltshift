"""Wythe Townhouse. Local +X runs down North Seventh from Wythe."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Wythe Townhouse · 145 Wythe Avenue", at=[-73.96035023, 40.71933136],
             angle=-39.183, group="building", view=[-1, 0, 5, 20.15, 56, 166],
             detail=52, replace=[[0, 0, 3, 3]])


def build(m):
    iron = metal("272930")
    zinc = metal("45464b")
    rim = metal("74777c")
    sill = "797979"
    charcoal = brick("48484c")
    tile = "d8cdb9"
    box = m.box
    front = m.wall((-10.11, 3.09), (-10.11, -3.089))
    street = m.wall((0, 3.09), (-10.11, 3.09))

    def pane(wall, s, z, width, height, day="76909b", ledge=True):
        wall.panel(s, z, width, height, iron, .036)
        wall.panel(s, z+.085, width-.15, height-.16,
                   room_window(day, *wall.pt(s, z)), .061)
        if ledge:
            wall.box(s, z-.09, width+.14, .19, .105, sill, .06)
        if m.detail:
            for edge in (-1, 1):
                wall.box(s+edge*(width-.065)/2, z, .065, .1, height, iron, .06)
            wall.box(s, z+height-.04, width, .12, .06, zinc, .065)

    def fence(a, b, z, h=.93, spacing=.22):
        w = m.wall(a, b)
        w.box(w.length/2, z+h-.045, w.length, .055, .055, iron)
        n = max(1, round(w.length/(spacing if m.detail else 1.05)))
        for j in range(n+1):
            w.box(j*w.length/n, z, .032, .032, h, iron)

    # The shop door sits inside a return in the original masonry.
    shell = [(-10.109,-3.089),(.56,-3.089),(.56,3.09),(-10.111,3.09)]
    m.prism(shell[:3]+[shell[3],(-10.11,2.76),(-9.66,2.76),
                       (-9.66,1.71),(-10.11,1.71)], 0, 2.55, charcoal, cap=False)
    m.prism(shell, 2.55, 8.77, charcoal, tile)
    door = m.wall((-9.66,2.76),(-9.66,1.71))
    pane(door,.525,.02,1.05,2.52,"405560",False)
    pane(front,3.69,.42,3.98,2.27,"738b93")
    front.box(3.69,.42,.085,.14,2.27,iron,.08)
    front.box(3.69,2.69,4.13,.17,.23,zinc,.065)
    front.box(3.69,2.91,4.2,.23,.045,rim,.075)
    for z in (3.53,6.04):
        for s in (1.04,3.02,4.99):
            pane(front,s,z,1.01,1.69)
    for s,z in ((7.85,.61),(2.61,.61),(6.05,3.58),(6.05,6.08),(4.23,6.08)):
        pane(street,s,z,.86,1.56,"8ea3ac")
    pane(street,.15,.02,1.04,2.42,"36444d",False)
    street.box(.91,2.1,.22,.15,.25,"ffe3bb",.09)
    for z,w,d,h,color in [(8.02,5.96,.2,.14,zinc),(8.38,6.12,.42,.13,iron),
                          (8.51,6.17,.52,.19,zinc),(8.7,6.17,.59,.075,rim)]:
        front.box(3.09,z,w,d,h,color,d/2-.02)
    if m.detail:
        for j in range(14):
            front.box(.29+.43*j,8.18,.105,.3,.2,iron,.14)
        for j in range(3):
            front.box(5.96,.55+.29*j,.19,.07,.18,"d5d2c4",.05)
        for w,ss in ((street,(1,1.85,2.92,4.18,5.35)),(front,(.28,.9,1.51,2.45,4.3,5.55))):
            for s in ss:
                w.box(s,3.02,.14,.08,.15,zinc,.06)
        door.box(.84,.97,.04,.14,.43,rim,.12)

    # Staggered landings and stair across the right two bays.
    for z,start in ((3.34,4.34),(5.89,2.31)):
        front.box((start+5.8)/2,z,5.8-start,1.03,.1,iron,.51)
        fence(front.xy(start,1),front.xy(5.8,1),z+.1,.82,.16)
        fence(front.xy(start),front.xy(start,1),z+.1,.82)
        if m.detail:
            for s in (start+.12,5.62):
                m.beam(front.pt(s,z-.53),front.pt(s,z,.94),.045,iron,4)
    for out in (.18,.8):
        for lift in (0,.72):
            m.beam(front.pt(3.18,5.97+lift,out),front.pt(4.93,3.43+lift,out),.043,iron,4)
    for j in range(11):
        front.box(3.25+.157*j,5.8-.227*j,.2,.67,.05,iron,.49)
    if m.detail:
        for s in (5.48,5.85):
            front.box(s,1.62,.05,.065,3.23,iron,1.06)
        for j in range(12):
            front.box(5.665,1.69+j*.275,.39,.05,.035,iron,1.06)

    # Suspended zinc wing with an open light court at the brick junction.
    box(5.335,0,0,9.55,6.17,.09,"777476")
    for x in (1,5.6,9.84):
        for y in (-2.86,2.72):
            m.column(x,y,.09,.105,2.52,iron,8)
    for j in range(5):
        box(1.67+1.865*j,2.98,.1,1.83,.09,2.08,"426039" if j%2 else "536b42")
        box(.75+1.865*j,3,.06,.055,.1,2.4,rim)
    box(5.335,0,2.5,9.55,6.178,.54,zinc)
    wing = [(.56,-3.089),(10.109,-3.089),(10.109,3.09),(2.53,3.09),
            (2.53,-.75),(.56,-.75)]
    m.prism(wing,3.04,9.82,zinc,"999388")
    skin = m.wall((10.109,3.09),(.56,3.09))
    pane(skin,5.36,3.34,3.27,2.23,"8b9698",False)
    pane(skin,3.43,6.55,.6,2.12,"9ca4a4",False)
    skin.box(5.41,3.34,.075,.13,2.23,iron,.085)
    skin.panel(1.23,2.74,2.4,6.95,glass("465461"),.04)
    # Return the street screen across both open court levels.
    for z,h in ((3.34,2.23),(6.62,3.08)):
        pane(m.wall((2.53,3.09),(2.53,-.75)),1.9,z,3.55,h,"72868a",False)
        pane(m.wall((2.53,-.75),(.56,-.75)),.98,z,1.87,h,"788e91",False)
    for z in (3.04,5.61,6.45,7.48,8.6,9.76):
        skin.box(8.56,z,1.99,.085,.06,iron,.09)
    for s in (0,.63,1.26,1.89,2.46,7.56,8.26,8.93,9.52):
        skin.box(s,2.81,.052,.09,6.98,iron,.09)
    if m.detail:
        for j in range(95):
            s=.05+j*.1
            low=5.59 if 3.72<s<7 else 2.8
            if 3.12<s<3.74:
                skin.box(s,low,.027,.07,6.54-low,rim,.08)
                low=8.69
            skin.box(s,low,.027,.07,9.8-low,rim if j%3 else iron,.08)
            if 3.72<s<7:
                skin.box(s,2.8,.027,.07,.52,rim,.08)
    back = m.wall((.56,-3.089),(10.109,-3.089))
    end = m.wall((10.109,-3.089),(10.109,3.09))
    for z in (3.47,6.68):
        for s in (3.36,5.3,7.24):
            pane(back,s,z,1.61,2.01,"677c85",False)
        pane(end,4.53,z,2.28,2.15,"576974",False)

    # Pale roof terrace, stairs to planted upper deck and stair enclosure.
    for y in (-2.99,2.99):
        fence((-10,y),(.51,y),8.77)
    fence((-10,-2.99),(-10,2.99),8.77)
    fence((.51,-.72),(.51,2.99),8.77)
    for j in range(6):
        box(-1.09+.3*j,-1.94,8.77,.3,1.53,.175*(j+1),sill)
    box(.4,-1.94,8.77,.32,1.53,1.05,sill)
    box(1.58,-1.97,9.82,1.85,1.91,1.94,zinc,top=rim)
    pane(m.wall((.655,-1.015),(.655,-2.925)),.93,9.84,1.12,1.77,"404e55",False)
    box(5.37,.25,9.82,5.47,5.27,.13,"778052")
    for a,b in [((2.64,2.89),(8.1,2.89)),((8.1,2.89),(8.1,-2.4)),
                ((8.1,-2.4),(2.64,-2.4)),((2.64,-.73),(2.64,2.89))]:
        fence(a,b,9.95)
    m.column(-4.6,-1.25,8.77,.49,.1,iron,12)
    m.dome(-4.6,-1.25,8.87,.46,.24,glass("abc0c8"),12,4)
    for y in (-1.34,1.26):
        box(9.09,y,9.82,1.29,1.35,.68,rim,top="acaca5")
        m.column(9.09,y,10.5,.44,.06,iron,10)
    def planting(x,y,z,l,d):
        box(x,y,z,l,d,.43,zinc)
        n=round(max(l,d)*1.6) if m.detail else 3
        for j in range(n):
            t=(j+.5)/n-.5
            m.dome(x+t*l,y,z+.4,.43,.37+.11*(j%3),
                   ("56703d","708748","475e39")[j%3],7 if m.detail else 5,3 if m.detail else 2)
    for y in (-2.56,2.56):
        planting(-7.29,y,8.77,4.96,.65)
    planting(5.44,2.35,9.95,4.7,.64)
    planting(1.55,1.55,3.04,1.8,.75)
    m.column(1.52,1.44,3.42,.06,3.14,"715340",6)
    m.dome(1.52,1.44,6.25,.85,1.68,"789649",9,4)
    if m.detail:
        for i in range(9):
            box(-9+i,0,8.771,.019,5.91,.013,"b3aa98")
        for j in range(2):
            box(-7.7,.2+j*1.22,8.78,1.99,.83,.26,"eee8dc")
            box(-8.46,.2+j*1.22,9.04,.48,.83,.23,"f7f3ed")
