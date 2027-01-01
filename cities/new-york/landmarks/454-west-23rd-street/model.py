"""454 West 23rd. Positive y faces the street, positive x is the entry end."""
from art import brick, glass, metal, room_window

PLACE = dict(name="454 West 23rd Street", at=[-74.00355203, 40.74719125],
             group="building", angle=-29.06351, view=[0, 2, 10, 20.55, 46, -142],
             detail=52, replace=[[0, 0, 3, 6]])

front = 8.599
iron = metal("302e30")
stone = "cfb699"
trim = "e1c8a6"
shade = "95775a"
bays = (-2.06, 0, 2.06)


def build(m):
    b = m.box
    plan = [(-3.29355, -front), (3.29148, -front),
            (3.29314, front), (-3.29190, front)]
    m.prism(plan, 0, 17.9, brick("927060"), "766e68")
    b(0, 6.0245, 17.9, 6.58, 5.149, .5, "786a5f")
    # Stone street face and channelled basement
    b(0, front, 0, 6.58, .04, 17.12, stone)
    for i in range(6):
        b(0, front+.04, i*.49, 6.58, .09, .455, "bea586")
    b(0, front+.07, 2.94, 6.58, .23, .16, trim)
    b(2.06, front+.09, 0, 1.54, .065, 2.94, "463b34")
    b(2.06, front+.13, .04, 1.18, .048, 2.69, iron)
    for z,h in ((.37,1.8),(2.31,.31)):
        b(2.06, front+.16, z, .94, .035, h, glass("575556"))
    for x in (1.06,3.06):
        b(x, front+.2, 2.57, .16,.23,.18,iron)
        b(x, front+.22, 2.44, .13,.13,.13,"fff3ce")

    # Shallow segmental heads. Sweep a raised moulding over each sash.
    def arc(x, z, w, d, h, color):
        n = 6 if m.detail else 3
        def pt(i, y, lift):
            u = 2*i/n-1
            return (x+u*w/2,front+y,z+.145*(1-u*u)+lift)
        for i in range(n):
            a,c = i,i+1
            m.quad(pt(c,d,0),pt(a,d,0),pt(a,d,h),pt(c,d,h),color)
            m.quad(pt(a,d,h),pt(a,.022,h),pt(c,.022,h),pt(c,d,h),color)
            m.quad(pt(a,.022,0),pt(a,d,0),pt(c,d,0),pt(c,.022,0),shade)

    for k,(z,h) in enumerate(((.18,2.17),(3.37,2.95),(7.59,2.11),
                               (11.26,1.84),(14.51,1.42))):
        for x in bays:
            if not k and x>0:
                continue
            y = front+(.06 if k else .13)
            pane = room_window("53616b",x,front,z)
            b(x,y,z,1.13,.085,h,iron)
            b(x,y+.05,z+.07,.98,.033,h-.1,pane)
            if k:
                for edge in (x-.594,x+.594):
                    b(edge,front+.1,z,.108,.17,h+.1,trim)
                    if m.detail:
                        b(edge,front+.11,z-.21,.145,.18,.2,shade)
                b(x,front+.13,z-.105,1.49,.29,.14,trim)
                arc(x,z+h,1.62,.285,.18,trim)
                if m.detail:
                    arc(x,z+h-.085,1.39,.193,.083,shade)
                    arc(x,z+h+.145,1.67,.33,.075,stone)
                    for j in range(6):
                        def head(i,t):
                            u = i/3-1
                            return (x+.49*u,y+.067,z+h-.03+t*.124*(1-u*u))
                        m.quad(head(j+1,0),head(j,0),head(j,1),head(j+1,1),pane)
            if m.detail:
                b(x,y+.082,z+.05,.041,.04,h-.06,iron)
                for f in ((.33,.66) if k==1 else (.49,)):
                    b(x,y+.082,z+h*f,1,.041,.06,iron)
                if not k:
                    for j in range(-4,5):
                        b(x+j*.114,y+.126,z,.034,.04,h,iron)
                if (k,x) in ((2,2.06),(2,-2.06),(3,0)):
                    b(x,front+.19,z+.06,.61,.38,.36,"bdb8aa")
                    b(x,front+.39,z+.11,.5,.025,.23,"665f55")
            if k==1:
                for dz in (0,.85):
                    b(x,front+.26,z+dz,1.29,.065,.06,iron)
                for j in range(-5,6,1 if m.detail else 2):
                    path=[(x+j*.124,front+d,z+t) for d,t in
                          ((.26,0),(.425,.26),(.26,.78),(.26,.93))]
                    for a,c in zip(path,path[1:]):
                        m.beam(a,c,.024,iron,4)

    # Paired corbels and deep shadow under the metal crown
    b(0,front+.08,16.98,6.58,.26,1.26,iron)
    for z,d,h in ((16.9,.34,.12),(17.14,.31,.07),(18.01,.56,.15),(18.16,.7,.24)):
        b(0,front+d/2,z,6.58,d,h,metal("48403c"))
    for x in (-2.81,-1.37,-.71,.71,1.37,2.81):
        for z,d,w,h in ((16.72,.39,.21,.43),(17.15,.45,.16,.56),(17.71,.58,.25,.31)):
            b(x,front+d/2,z,w,d,h,iron)
        if m.detail:
            for z,d in ((16.76,.41),(17.7,.56),(17.95,.59)):
                b(x,front+d,z,.29,.09,.084,metal("645849"))
    if m.detail:
        for i in range(-13,14):
            b(i*.235,front+.36,17.91,.12,.19,.12,iron)

    # Garden side with a shallow Juliet rail at the duplex
    for k,z in enumerate((.49,3.55,7.55,11.23,14.29)):
        h = (1.85,2.72,2.09,1.83,2.28)[k]
        for x in bays:
            b(x,-front-.03,z,1.32,.1,h,iron)
            b(x,-front-.095,z+.07,1.16,.04,h-.14,room_window("536370",x,-front,z))
            b(x,-front-.1,z-.11,1.47,.23,.13,"b09a85")
            if m.detail:
                b(x,-front-.13,z,.049,.04,h,iron)
                b(x,-front-.13,z+h*.56,1.18,.04,.06,iron)
    b(0,-front-.18,14.16,5.95,.42,.12,iron)
    b(0,-front-.36,15.18,5.95,.06,.07,iron)
    for j in range(-18,19,1 if m.detail else 3):
        b(j*.163,-front-.36,14.28,.035,.035,.92,iron)

    # Register the GML notch to the newer plan. Split terraces either side.
    hut=[(-3.29,-2.52),(1.55,-2.52),(1.55,-1.74),(3.29,-1.74),
         (3.29,3.45),(-3.29,3.45)]
    m.prism(hut,17.901,21.6,"b6aa9b","e1ddd0")
    for sign,y,z,xs in ((1,3.45,18.4,bays),(-1,-2.52,17.9,(-2.2,-.85,.5))):
        for x in xs:
            b(x,y+sign*.04,z,1.33,.11,2.65,iron)
            b(x,y+sign*.105,z+.06,1.2,.04,2.48,room_window("556874",x,y,z))
        b(0,sign*8.43,z,6.53,.21,.32,"9b9084")
        b(0,sign*8.34,z+.95,6.52,.06,.07,iron)
        for j in range(-8,9,1 if m.detail else 2):
            b(j*.4,sign*8.34,z,.046,.05,.96,iron)
        for x in (-3.17,3.17):
            b(x,sign*5.49,z,.21,6.15,.54,"958777")
            if m.detail:
                b(x,sign*5.49,z+.54,.245,6.16,.075,"d2c9ba")
        if m.detail:
            for j in range(12):
                b(0,sign*(3.64+j*.39),z,6.05,.022,.018,"564f49")
    b(-.53,.43,21.6,3.08,2.96,.22,metal("847972"))
    b(-.53,.43,21.82,2.84,2.72,.18,glass("51545c"))
    b(2.18,.48,21.6,.84,1.42,.23,metal("938d82"))
    if m.detail:
        for x in (-1.24,-.53,.18):
            b(x,.43,21.87,.045,2.75,.13,metal("afa89f"))
        for j in range(6):
            b(2.18,j*.18,21.83,.72,.075,.035,iron)
