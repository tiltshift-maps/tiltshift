"""200 Waverly Place. Local +X faces the street, +Y toward Charles."""
from art import ashlar, brick, glass, metal, room_window

# Photogrammetric ring in the block frame, starting at the south front corner.
PLAN = [(9.188,-8.745),(9.024,8.736),(2.751,8.745),(2.744,5.15),
        (1.713,4.617),(-5.011,4.612),(-5.01,8.646),(-9.421,8.648),
        (-9.424,-8.75),(-4.281,-8.753),(-4.287,-4.493),
        (3.577,-4.496),(3.573,-8.753)]
PLACE = dict(name="200 Waverly Place", at=[-74.00168856,40.73486132],
             angle=11.02, group="building", view=[4,0,10.6,20.21,56,-72],
             frame=365, detail=52, replace=[[0,0,4,4]])

IRON = metal("30383a")
SAND = "d4b89d"
TRIM = "ebd4b6"
RECESS = "715347"
RED = brick("ad5845")


def build(m):
    m.prism(PLAN,0,19.81,brick("977362"),"d8d4c9")
    f = m.wall(*PLAN[:2])
    mid = f.length/2

    def band(s,z,w,h,color,d=.2):
        f.box(s,z,w,d*1.10,h,color,d*.45-.015)

    # Rusticated base, red face brick and two shallow projecting end bays.
    band(mid,0,17.46,4.02,ashlar("c2a58e"),.14)
    band(mid,4.02,17.46,15.79,RED,.12)
    for s in [2.56,2*mid-2.56]:
        band(s,4.04,4.92,15.68,RED,.30)
    for z in [3.83,7.03,10.15,13.27,16.39]:
        band(mid,z,17.46,.13,SAND,.39)
        if m.detail:
            band(mid,z-.085,17.46,.08,RECESS,.35)
    for z,h,d,c in [(3.96,.16,.51,TRIM),(19.08,.19,.43,SAND),
                    (19.27,.29,.38,RECESS),(19.56,.12,.55,SAND),
                    (19.68,.23,.69,TRIM),(19.91,.11,.74,"836758")]:
        band(mid,z,17.46,h,c,d)
    if m.detail:
        for j in range(35):
            band(.24+.5*j,19.28,.18,.27,SAND,.52)
        for s in [.28,4.83,2*mid-4.83,2*mid-.28,5.33,2*mid-5.33]:
            for z in [4.28,4.85,5.42,5.99,6.56,16.65,17.2,17.75,18.3,18.85]:
                band(s,z,.38,.135,SAND,.34)

    # Outer single sash windows and two double openings under the escape.
    for level in range(6):
        sill = 1.04 if not level else 4.49+3.12*(level-1)
        for side in [-1,1]:
            for j,offset in enumerate([7.32,5.02,2.09]):
                s = mid+side*offset
                paired = j == 2 and level > 0
                width = 2.02 if paired else 1.12
                depth = .31 if level and j<2 else .16
                pane = room_window("49626a",*f.pt(s,sill+.95))
                f.panel(s,sill,width,1.96,IRON,depth)
                f.panel(s,sill+.09,width-.15,1.78,pane,depth+.04)
                if paired:
                    f.panel(s,sill,.105,1.96,IRON,depth+.08)
                if m.detail:
                    f.panel(s,sill+.99,width,.068,IRON,depth+.085)
                    for sign in [-1,1]:
                        f.box(s+sign*(width/2+.07),sill,.125,.19,1.96,
                              SAND if level in (1,5) or paired else RECESS,depth-.05)
                    f.box(s,sill-.14,width+.44,.32,.14,TRIM,depth-.04)
                    # Flared lintel with stepped central key.
                    top = sill+1.96
                    a = width/2+.11
                    m.quad(f.pt(s-a,top,depth+.02),f.pt(s+a,top,depth+.02),
                           f.pt(s+a+.17,top+.3,depth+.02),f.pt(s-a-.17,top+.3,depth+.02),SAND)
                    f.box(s,top-.035,.22,.25,.41,TRIM,depth)
                    if level==1 or paired:
                        f.box(s,top+.31,.58,.23,.14,SAND,depth-.01)
                else:
                    f.panel(s,sill+1.96,width+.31,.24,SAND,depth+.02)
                if not level:
                    f.panel(s,.12,1,.46,IRON,.16)
    # Burgundy doors, glass lights, short stoop and columned portico.
    band(mid,.61,2.25,2.99,RECESS,.23)
    for sign in [-1,1]:
        s = mid+sign*.445
        f.panel(s,.64,.865,2.51,"872a30",.26)
        f.panel(s,1.29,.62,1.57,glass("362e31"),.30)
        if m.detail:
            f.panel(s,.8,.60,.32,"641f25",.31)
            f.box(mid+sign*.1,1.56,.05,.14,.37,"ddad61",.31)
        x,y = f.xy(mid+sign*1.45,.77)
        m.box(x,y,0,.65,.65,1.32,SAND)
        m.column(x,y,1.31,.255,2.05,"cba88d",12,.21)
        for z in [1.3,3.28]:
            m.box(x,y,z,.68,.68,.18,TRIM)
    f.panel(mid,3.17,1.76,.27,glass("725047"),.275)
    for j in range(4):
        f.box(mid,.16*j,2.26,1.96-.34*j,.16,SAND,1.03-.17*j)
    for z,h,d,c in [(3.44,.14,1.23,TRIM),(3.58,.34,1.17,SAND),(3.92,.2,1.39,TRIM)]:
        band(mid,z,3.88,h,c,d)
    for sign in [-1,1]:
        s = mid+sign*5.24
        for z in [.2,1.39]:
            f.box(s,z,6.96,.07,.075,IRON,1.03)
        count = 37 if m.detail else 9
        for i in range(count):
            f.box(s-3.45+6.9*i/(count-1),0,.052,.055,1.58,IRON,1.03)
        for end in [-3.45,3.45]:
            f.box(s+end,1.31,.07,1.01,.07,IRON,.54)

    for floor in range(5):
        z = 4.14+floor*3.12
        f.box(mid,z,6.48,1.23,.105,IRON,.68)
        f.box(mid,z+.99,6.48,.075,.075,IRON,1.26)
        count = 29 if m.detail else 7
        for i in range(count):
            f.box(mid-3.2+6.4*i/(count-1),z+.09,.055,.055,.92,IRON,1.26)
        for side in [-1,1]:
            f.box(mid+side*3.2,z+.99,.075,1.17,.075,IRON,.68)
            if m.detail:
                m.beam(f.pt(mid+side*3,z-.63,.1),f.pt(mid+side*3,z,1.21),.05,IRON,4)
        if floor<4:
            for d in [.44,1.07]:
                m.beam(f.pt(mid-.98,z+.1,d),f.pt(mid+.98,z+3.16,d),.068,IRON,4)
            if m.detail:
                for i in range(1,12):
                    f.box(mid-.98+1.96*i/12,z+.1+3.06*i/12,.20,.69,.055,IRON,.755)

    # Yard and cut-in light court walls.
    for i,n in [(2,2),(4,4),(5,2),(7,8),(9,2),(10,4),(11,2)]:
        wall = m.wall(PLAN[i],PLAN[i+1])
        for j in range(n):
            s = wall.length*(j+.5)/n
            for floor in range(6):
                z = 1.05+floor*3.13
                wall.panel(s,z,.91,1.69,room_window("45565b",*wall.pt(s,z)),.05)
                if m.detail:
                    wall.panel(s,z+.83,.94,.07,"c2b29c",.092)
                    wall.box(s,z-.1,1.12,.21,.1,SAND,.06)

    # Preserve City's relative 2.6 m bulkhead rise and L return.
    head = [(-5.78,-4.49),(.77,-4.49),(.77,-.89),(-1.71,-.89),
            (-1.71,-2.08),(-5.78,-2.08)]
    m.prism(head,19.81,22.27,brick("a18977"))
    m.prism(head,22.27,22.41,"827871","e7e3da")
    m.box(-.46,-2.16,22.41,1.77,1.69,.17,IRON,top=glass("9da7a5"))
    for a,b in zip(PLAN[1:],PLAN[2:]+PLAN[:1]):
        edge=m.wall(a,b)
        edge.box(edge.length/2,19.81,edge.length,.15,.26,"b4a696",-.08)
    for x in [-3.9,.86]:
        m.box(x,3.93,19.81,.54,.86,.86,RED,top=SAND)
        if m.detail:
            for y in [3.74,4.12]:
                m.column(x,y,20.67,.125,.28,IRON,8)
