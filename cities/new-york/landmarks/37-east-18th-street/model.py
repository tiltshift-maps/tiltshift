"""Ely Building, surveyed envelope before the roof alteration."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Ely Building", at=[-73.98936645, 40.73771085],
             group="building", angle=-29.16, view=[.33, -6, 25.5, 19.40, 50, 10],
             replace=[[0, 0, 3, 3]])

W, E, F, R = -10.90, 11.565, -12.623, 11.415
C = (W + E) / 2
stone = ashlar("ddd3bc")
edge = "ede2c9"
shade = "afa48e"
iron = metal("364444")
verdigris = metal("46796e")
masonry = brick("9d5642")


def build(m):
    box = m.box
    # Leave depth inside the facade line for the recessed loft windows.
    ring = [(W, F+.29), (E, F+.29), (E, R), (-3.472, R),
            (-3.472, 14.78), (W, 14.78)]
    m.prism(ring, 0, 45.84, masonry, cap="c5bfb2")

    def front(x, z, width, height, paint, out=0):
        box(x, F+(.31-out)/2, z, width, .31+out, height, paint)

    def panel(x, z, width, height, paint, out=-.19):
        a, b, y = x-width/2, x+width/2, F-out
        m.quad((a,y,z), (b,y,z), (b,y,z+height), (a,y,z+height), paint)

    def course(z, h, proj, tint):
        front(C, z, E-W, h, tint, proj)

    # Four giant piers, with a separate lower order under the frieze.
    course(0, 45.84, -.25, stone)
    for i in range(4):
        x = C+(i-1.5)*6.94
        front(x, 0, 1.63, 10.1, stone, .07)
        front(x, 10.1, 1.53, 30.63, stone)
        for z, h, w in [(0,.56,1.83),(.56,.15,1.94),(9.39,.38,1.75),(9.77,.23,1.93)]:
            front(x,z,w,h,edge,.19)
        if m.detail:
            for j in range(9):
                panel(x+(j-4)*.17,9.46,.095,.23,shade,.21)

    for i in (-1,0,1):
        x = C+i*6.94
        # Dark shopfronts, a central transom grid and inset door lights.
        front(x,0,5.31,5.56,iron,-.15)
        for j in (-1,0,1):
            u = x+j*1.73
            door = (i,j) in [(-1,-1),(0,0)]
            sill = .12 if door else .46
            panel(u,sill,1.59,3.55-sill,glass("395157"),-.12)
            panel(u,3.78,1.59,1.23,glass("586765"),-.12)
            if m.detail and door:
                front(u,.1,.09,3.49,iron,-.04)
                for k in (-1,1):
                    front(u+k*.16,.94,.045,.84,"c7ac72",.01)
        for k in (-1,1):
            front(x+k*.865,0,.15,5.13,iron,-.06)
        front(x,5.13,5.31,.65,stone)
        # Third floor transition and six stories of shallow paneled spandrels.
        for row in range(8):
            z, h = [(5.78,3.6),(11.08,2.94)][row] if row<2 else (16.48+(row-2)*4.09,2.56)
            panel(x,z,5.41,h,iron,-.215)
            for j in (-1,0,1):
                u = x+j*1.78
                paint = room_window(("607882","516772","788789")[(j+row+i)%3],u,F,z)
                panel(u,z+.1,1.28,h-.2,paint)
                if m.detail:
                    if row>=2:
                        panel(u,z+1.03,1.34,.095,iron,-.145)
                    else:
                        panel(u,z,.05,h,iron,-.14)
                    for k in (-1,1):
                        panel(u+k*.693,z,.075,h,"526059",-.13)
            for k in (-1,1):
                front(x+k*.89,z,.375,h,stone,-.075)
            panel(x,z-.115,5.41,.14,edge,.015)
            if row>=2:
                panel(x,z+h,5.41,1.415,stone,-.11)
                if m.detail:
                    panel(x,z+h+.28,5.41,.1,shade,-.045)
                    panel(x,z+h+.38,5.41,.09,edge,-.015)

    for z,h,p,t in [(9.98,.87,.05,stone),(10.85,.23,.33,edge),
                    (14.02,1.24,.07,stone),(15.26,.17,.21,shade),
                    (15.43,.28,.49,edge),(15.71,.66,.035,stone),
                    (40.73,.22,.26,edge),(40.95,4.89,0,stone)]:
        course(z,h,p,t)
    if m.detail:
        for j in range(20):
            x = C+(j-9.5)*1.14
            panel(x,14.49,.57,.72,edge,.135)
            for k in (-1,0,1):
                panel(x+.155*k,14.52,.052,.64,shade,.15)
            panel(x,14.39,.61,.10,shade,.155)
    # Attic lights and deep copper cornice with paired stepped fascia.
    for i in range(12):
        x = C+(i-5.5)*1.745
        panel(x,41.43,.98,1.96,iron,.032)
        panel(x,41.56,.76,1.65,room_window("475f63",x,F,41.56),.06)
        if m.detail:
            front(x,41.31,1.06,.14,edge,.13)
            panel(x,42.76,.83,.085,iron,.09)
    for z,h,p,t in [(43.74,.16,.19,shade),(43.9,.29,.32,iron),
                    (44.19,.15,.46,verdigris),(44.34,1.01,.33,iron),
                    (45.35,.24,1.82,verdigris),(45.59,.47,1.74,iron),
                    (46.06,.54,1.96,verdigris)]:
        course(z,h,p,t)
    for i in range(18):
        x = C+(i-8.5)*1.275
        front(x,44.59,.31,.76,verdigris,1.57)
        if m.detail:
            front(x,44.38,.39,.48,iron,.94)
            front(x,45.13,.45,.22,"609287",1.67)
    if m.detail:
        for i in range(64):
            panel(C+(i-31.5)*.35,43.94,.17,.21,verdigris,.386)

    # Brick flank facing the gap, and the shorter back wall above the yard.
    for row in range(9):
        z = 6.24+4.18*row
        for side, centers in [(True,(6.45,9.12)), (False,(-2,.52,3.04,5.56,8.08,10.6))]:
            for u in centers:
                x,y = (E,u) if side else (u,R)
                def face(w,base,h,t,d):
                    def pt(v,a):
                        return (x+d,y+v,a) if side else (x-v,y+d,a)
                    m.quad(pt(-w,base),pt(w,base),pt(w,base+h),pt(-w,base+h),t)
                face(.69,z,2.39,iron,.026)
                face(.56,z+.12,2.15,room_window("556974",x,y,z),.051)
                if m.detail:
                    face(.57,z+1.03,.1,iron,.077)
                    face(.77,z-.12,.15,shade,.09)

    # Roof edge, elevator houses, glazed lantern and rear service range.
    for x,y,w,d in [(W+.1,1.2,.2,26.96),(E-.1,-.46,.2,23.75),
                    (-7.18,14.68,7.44,.2),(-3.57,13.1,.2,3.36),(4.05,R-.1,15.03,.2)]:
        box(x,y,45.84,w,d,.76,masonry,top="d1c9b4",bottom=False)
    for x,y,w,d,h in [(-9.45,-3.82,2.89,4.94,49.9),(-9.6,1.84,2.59,3.59,48.8),
                      (7.16,9.83,8.78,3.14,49.7)]:
        box(x,y,45.84,w,d,h-46.02,"988f84",bottom=False)
        box(x,y,h-.18,w+.14,d+.14,.18,"c9c4b9")
        if m.detail:
            for j in range(5):
                box(x,y+(j-2)*d/6,h,.83*w,.066,.055,"a6a299")
    box(.23,.52,45.84,3.96,3.54,.36,"827b70")
    box(.23,.52,46.2,3.62,3.18,.19,glass("56666b"))
    if m.detail:
        for j in range(5):
            box(.23+(j-2)*.82,.52,46.39,.08,3.22,.08,"9fa8a6")
        for j in range(12):
            box(1.5,-10.6+j*1.52,45.85,16,.044,.03,"b0a99b")
    for x,y,r in [(-7.86,11.84,1.87),(-4.81,11.55,1.02)]:
        m.column(x,y,45.84,r*.8,.94,iron)
        m.column(x,y,46.78,r,2.42,"977257" if r>1.5 else "a5a9a8")
        m.column(x,y,49.2,r+.09,.66,"c49d78" if r>1.5 else "d4d5cb",upper=.09)
        if m.detail:
            for z in (47,48.97):
                m.column(x,y,z,r+.055,.075,iron,n=12,cap=False)
