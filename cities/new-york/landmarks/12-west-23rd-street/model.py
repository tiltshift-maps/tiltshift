"""Former Nathan house. Local north points out across West 23rd."""
from art import brick, metal, glass, room_window

PLACE = dict(name="12 West 23rd Street", group="building",
             at=[-73.9902704, 40.74155508], angle=-29.000876,
             frame=320, view=[0, 9, 11, 20.38, 40, -157],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[-4.85, -.36, .62, 24.12]])

plan = [(-5.163,-12.428), (5.163,-12.428), (5.164,12.427), (-5.162,12.427)]
iron, edge, shade = "b6aea2", "e0d8c7", "817b76"
frame = metal("36373a")


def build(m):
    m.prism(plan, 0, 20.98, brick("99695a"), cap="b8b7af")
    # Only the low wing of 182 Fifth meets this return. Its installed
    # corner stops short of the survey subdivision at y = -7.357.
    joint = [plan[1], (5.710, -12.428), (5.715, -8.11), (5.163, -8.11)]
    m.prism(joint, 0, 6.5, brick("99695a"), cap="b8b7af")

    # Close the exposed party face at the clip plane above our parapet.
    for y0,y1,z in [(-8.96,5.05,25.5),(5.05,11.684,22.3)]:
        x = -5.16
        m.quad((x,y0,21.45),(x,y1,21.45),(x,y1,z),(x,y0,z),brick("987161"))
    b = m.box

    # Face coordinates use the viewer's right across the street elevation.
    def trim(x,z,w,h,d,c,y=12.42):
        b(-x,y+d/2,z,w,d,h,c)

    def pane(x,z,w,h,c,y=12.47):
        a, r = -x+w/2, -x-w/2
        m.quad((a,y,z),(r,y,z),(r,y,z+h),(a,y,z+h),c)

    trim(0,0,10.31,20.96,.025,iron)
    trim(0,0,10.3,5.02,.05,"e3d6bf")
    trim(0,5.02,10.3,4.15,.044,"ccc6bf")
    # Separate office entry, shop lights with transoms, recessed shop entry.
    for i,(x,w) in enumerate([(-3.98,1.22),(-2.66,.98),(-.48,2.88),(1.7,1.06),(3.52,2.15)]):
        door = i in (0,4)
        z = .06 if door else .49
        pane(x,z,w,4-z,frame,12.5)
        pane(x,z+.1,w-.16,2.94-z,glass("38505a") if door else glass("58717b"),12.54)
        pane(x,3.23,w-.14,.64,glass("344650"),12.54)
        if m.detail:
            trim(x,3.06,w,.13,.2,edge)
            for s in (-1,1):
                trim(x+s*w/2,0,.105,4,.19,edge)
            if door:
                trim(x+.31,1.02,.058,.75,.17,"c3b293")
            else:
                trim(x,.29,w,.15,.21,edge)
    trim(0,4.01,10.29,.96,.21,"d1bfa2")
    for z in (3.94,4.96):
        trim(0,z,10.31,.1,.29,edge)

    for level,(sill,head) in enumerate([(5.7,8.76),(10.45,13.42),(14.4,17.33),(18.3,20.44)]):
        for i,x in enumerate((-3.19,0,3.19)):
            w = 2.1 if not level else 2.38
            h = head-sill
            paint = room_window(("607987","4e6777","738894")[(level+i)%3],-x,12.43,sill)
            pane(x,sill-.1,w+.22,h+.2,"5f5853",12.5)
            pane(x,sill,w,h,paint,12.54)
            trim(x,sill,.084,h,.08,frame,12.51)
            trim(x,sill+h*(.7 if not level else .3),w,.075,.08,frame,12.51)
            if m.detail:
                for s in (-1,1):
                    trim(x+s*(w/2+.085),sill-.06,.11,h+.13,.18,iron)
                trim(x,head+.08,w+.3,.1,.21,edge)
                trim(x,sill-.14,w+.27,.105,.22,shade)
        if not level:
            for x in (-4.87,-1.6,1.6,4.87):
                trim(x,5.04,.39,3.92,.15,"d9d3ca")
            continue
        for x in (-4.86,-1.595,1.595,4.86):
            lo = sill-.28
            trim(x,lo,.46,head-lo,.255,iron)
            if m.detail:
                if abs(x)>4:
                    for j in range(6):
                        trim(x,lo+j*(head-lo)/6,.54,(head-lo)/6-.046,.32,"cfc5b6")
                else:
                    for off in (-.148,.148):
                        trim(x+off,lo,.052,head-lo,.31,edge)
                trim(x,lo,.58,.17,.38,edge)
                trim(x,head-.25,.53,.24,.35,shade)
                for off in (-.19,0,.19):
                    trim(x+off,head-.23,.11,.19,.43,iron)
            trim(x,head,.62,.14,.43,edge)

    for z in (9.01,10.03,13.94,17.88,20.63,21.3):
        trim(0,z,10.31,.16,.46 if z>20 else .36,edge)
        if m.detail:
            trim(0,z-.1,10.3,.097,.28,shade)
            trim(0,z+.16,10.31,.058,.41,iron)
    trim(0,20.8,10.3,.49,.28,shade)

    # Segmental crowns, with solid tympana and projecting curved lips.
    for z,w,rise in [(9.1,1.28,.41),(21.36,2.06,.79)]:
        n = 16 if m.detail else 8
        def arc(j):
            t = 2*j/n-1
            return t*w,z+rise*(1-t*t)
        for j in range(n):
            a,h = arc(j)
            c,k = arc(j+1)
            for y,sign in [(12.48,1),(12.83,-1)]:
                pts = [(a,y,z-.04),(c,y,z-.04),(c,y,k),(a,y,h)]
                m.quad(*pts[::sign],iron)
            m.quad((a,12.46,h+.15),(c,12.46,k+.15),(c,13,k+.15),(a,13,h+.15),edge)
            for y,sign in [(12.46,1),(13,-1)]:
                pts = [(a,y,h),(c,y,k),(c,y,k+.15),(a,y,h+.15)]
                m.quad(*pts[::sign],edge)
    if m.detail:
        for j in range(-11,12):
            x=j*.435
            trim(x,20.91,.18,.38,.48,iron)
            trim(x,21.12,.235,.16,.54,edge)
            if abs(j)<=3:
                trim(x,21.52,.15,.46-.031*j*j,.49,shade)
        for j in range(-14,15):
            trim(j*.345,9.79,.12,.19,.26,"c7bcaa")

    # Rear court and the exposed return above the east low roofs.
    for z in (5.7,10.45,14.4,18.3):
        for x in (-3.52,-1.26,1.26,3.52):
            p=room_window("526571",x,-12.43,z)
            y=-12.47
            m.quad((x-.57,y,z),(x+.57,y,z),(x+.57,y,z+1.96),(x-.57,y,z+1.96),p)
            if m.detail:
                b(x,y,z-.12,1.38,.22,.12,iron)
                b(x,y,z+.98,1.15,.09,.064,frame)
        if z>9:
            for y in (-10.5,-6,-4,.3):
                p=room_window("465866",5.16,y,z)
                m.quad((5.2,y-.5,z),(5.2,y+.5,z),(5.2,y+.5,z+1.85),(5.2,y-.5,z+1.85),p)
                if m.detail:
                    b(5.2,y,z-.12,.2,1.22,.12,iron)

    for x in (-5.05,5.05):
        b(x,0,20.98,.22,24.85,.52,shade,top=edge)
    for y in (-12.31,12.31):
        b(0,y,20.98,9.87,.23,.52,iron,top=edge)
    hut=[(1.71,-6.97),(2.19,-6.97),(2.19,-8.8),(5.16,-8.8),(5.16,-3.94),(1.71,-3.94)]
    m.prism(hut,20.98,25.05,brick("88665c"))
    m.prism(hut,25.05,25.2,shade,cap="999892")
    b(3.8,-3.9,21,1.02,.12,2.24,metal("5e6464"))
    b(-1.92,10.36,20.98,4.3,1.6,.33,"e8e6df")
    b(-2.98,-7.66,20.98,1.21,1.18,.52,metal("878986"))
    if m.detail:
        m.column(-2.98,-7.66,21.5,.42,.06,"494b48",10)
        for x in (-3.6,-.45):
            b(x,10.36,21.31,.09,1.59,.06,iron)
        for x in (-4,-1.8,.4):
            m.column(x,-10.48,20.98,.12,.67,shade,7)
        b(-3,1.13,20.98,.13,6.8,.1,shade)
        b(-.35,4.54,20.98,5.43,.13,.1,shade)
