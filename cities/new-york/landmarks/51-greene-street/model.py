"""51 Greene, with the Greene Street elevation at negative Y."""
from art import brick, metal, glass, window, room_window

PLACE = dict(name="51 Greene Street", at=[-74.001914, 40.72234386],
             angle=56.895693, group="building", replace=[[0, 0, 3, 3]],
             view=[0, -14.4, 11.8, 20.55, 30, -60], frame=320, detail=65)

F, R = -14.4421, 12.723
iron = metal("302e31")
cream = "ede3d4"
stone = "a67560"
cap = "845549"


def build(m):
    b = m.box
    fine = m.detail
    m.prism([(-4.5983,F),(4.5922,F),(4.5983,R),(-4.5921,R)],
            0,23.16,brick("bf9176"),cap="d2c8b7")
    m.prism([(-4.5921,R),(4.5983,R),(4.5987,14.4429),(-4.5917,14.4429)],
            0,.60,"887b71",cap="9f968c")

    def panel(x,y,z,w,h,color,side=1):
        assert min(w,h)>0
        a,c=x-side*w/2,x+side*w/2
        m.quad((a,y,z),(c,y,z),(c,y,z+h),(a,y,z+h),color)

    # Brownstone hoods step out over the sash. Shorter lights at the attic.
    levels = [5.35,9.02,12.60,16.07,19.42]
    for i,z in enumerate(levels):
        h = [2.52,2.39,2.32,2.2,2.06][i]
        for j,x in enumerate((-3.28,-1.10,1.08,3.26)):
            for sign,y in ((1,F),(-1,R)):
                pane = room_window(("50606a","65747b","465967")[(i+j)%3],x,y,z)
                panel(x,y-sign*.036,z,1.35,h,iron,sign)
                panel(x,y-sign*.072,z+.08,1.18,h-.16,pane,sign)
                panel(x,y-sign*.10,z+h*.5,1.21,.068,iron,sign)
                if fine:
                    b(x,y-sign*.085,z-.09,1.53,.22,.12,cap)
                    for dx in (-.64,.64):
                        b(x+dx,y-sign*.07,z+.03,.06,.10,h-.04,iron)
            b(x,F-.07,z+h,1.52,.20,.16,stone)
            if fine:
                b(x,F-.12,z+h+.16,1.68,.28,.065,cap)

    for z,d,h,color in [(4.40,.32,.48,cream),(4.88,.48,.13,"faf0e0"),
                        (21.97,.29,.13,cap),(22.10,.33,.59,stone),
                        (22.69,.59,.18,cap),(22.87,.76,.29,"885c4a")]:
        b(0,F-d/2,z,9.16,d,h,color)
    if fine:
        for k in range(19):
            b((k-9)*.47,F-.39,22.23,.17,.24,.46,"98634e")

    # Recessed dark loft entrance, two displays and a glazed shop door.
    b(0,F-.04,0,9.16,.10,4.40,cream)
    for i,x in enumerate((-3.18,-1.06,1.06,3.18)):
        door = i in (0,2)
        tint = [glass("493e38"),window("9c917c"),glass("726c64"),window("ad9679")][i]
        panel(x,F-.12,3.32,1.90,.92,tint)
        panel(x,F-.12,.31 if door else .92,1.89,2.87 if door else 2.26,
              "45322b" if not i else tint)
        if door:
            for dx in (-.46,.46):
                panel(x+dx,F-.15,1.33 if not i else .72,.78,1.73 if not i else 2.34,tint)
                if fine:
                    b(x+dx*.21,F-.19,1.24,.043,.12,.48,metal("b99a70"))
                    if not i:
                        b(x+dx,F-.15,.52,.72,.10,.59,"594036")
            b(x,F-.17,.32,.079,.14,2.84,iron if not i else cream)
        else:
            b(x,F-.17,.80,1.93,.22,.12,"cbbba8")
    for k in range(5):
        x=(k-2)*2.12
        w=.42 if k in (0,4) else .24
        b(x,F-.21,0,w,.29,4.4,cream)
        if fine:
            for z,h in ((.29,.18),(1.45,.13),(3.74,.10),(4.18,.19)):
                b(x,F-.29,z,w+.07,.23,h,"d6c7b7")
            for dx in (-w*.26,w*.26):
                b(x+dx,F-.36,1.63,.044,.066,2.06,"fff4e0")
    for k in range(2):
        b(-1.06,F-.55+k*.10,k*.155,6.73,.92-k*.2,.155,iron)

    def bar(a,c,r=.033):
        m.beam(a,c,r,iron,4)

    # Wide lower landing, narrower stack above. Straight flights all descend right.
    for i,z in enumerate(levels):
        left=-4.53 if i==0 else -2.70
        right=2.74 if i else 3.49
        y=F-1.29
        b((left+right)/2,F-.62,z-.13,right-left,1.34,.13,iron)
        b((left+right)/2,y,z+.90,right-left,.072,.073,iron)
        n=30 if fine else 5
        for k in range(n+1):
            x=left+.04+(right-left-.08)*k/n
            b(x,y,z,.043,.052,.91,iron)
        for x in (left+.04,right-.04):
            b(x,F-.65,z+.90,.071,1.30,.073,iron)
            if fine:
                bar((x,F,z-.86),(x,y,z-.09),.047)
                for t in range(1,6):
                    b(x,F-t*.216,z,.04,.04,.92,iron)
        if i:
            dz=z-levels[i-1]
            for v in (F-.39,F-1.11):
                for lift,r in ((0,.105),(.84,.04)):
                    bar((-1.93,v,z+lift),(2.18,v,z-dz+lift),r)
                for k in range(0,16,2 if fine else 5):
                    bar((-1.93+4.11*k/15,v,z-dz*k/15),
                        (-1.93+4.11*k/15,v,z-dz*k/15+.85),.024)
            if fine:
                for k in range(15):
                    b(-1.93+4.11*k/15,F-.75,z-dz*k/15-.055,.30,.74,.055,iron)
    for y in (F-.57,F-1.18):
        bar((-3.45,y,5.29),(-2.43,y,4.22),.088)
        bar((-2.43,y,4.22),(3.5,y,3.94),.074)
        bar((3.5,y,3.94),(2.65,y,5.29))
    if fine:
        for k in range(19):
            b(-2.4+k*.32,F-.875,4.20-k*.015,.054,.61,.048,iron)

    # Pale membrane, low party copings, two hipped roof lights.
    for x in (-4.44,4.44):
        b(x,-.86,23.16,.26,27.15,.36,"aa9183")
    for y in (R-.13,F+.13):
        b(0,y,23.16,8.62,.26,.36,"ad9581")
    for y in (-8.8,5.35):
        b(.52,y,23.16,3.32,3.30,.28,metal("756e68"))
        corners=[(.52+dx,y+dy,23.44) for dx,dy in
                 ((-1.54,-1.54),(1.54,-1.54),(1.54,1.54),(-1.54,1.54))]
        peak=(.52,y,24.59)
        for a,c in zip(corners,corners[1:]+corners[:1]):
            m.tri(a,c,peak,glass("82979e"))
            if fine:
                bar(a,peak,.048)
                bar(tuple((u+v)/2 for u,v in zip(a,c)),peak,.027)
    b(-.48,-1.8,23.16,2.74,3.66,1.84,brick("947666"))
    b(-.48,-1.8,25,2.96,3.88,.17,"746f69")
    for y in (-3.6,-2.1,-.6):
        b(-2.81,y,23.16,1.18,1.14,.86,"988e82")
        if fine:
            m.column(-2.81,y,24.02,.42,.08,iron,10)
    b(.1,9.94,23.16,7.75,4.55,.16,"b69274")
    for y in (7.74,12.12):
        b(.1,y,24.32,7.76,.09,.09,"83634d")
        n=38 if fine else 8
        for k in range(n+1):
            b(-3.70+7.60*k/n,y,23.32,.092,.076,1,"96755e")
