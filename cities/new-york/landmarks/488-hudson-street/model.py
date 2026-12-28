"""P.S. 3, between Hudson and Bedford at the bend in Grove."""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, room_window, shingle

PLACE = dict(name="P.S. 3 Charrette School", at=[-74.00596415, 40.73262129],
             angle=0, group="building", view=[-3,-6,12,18.85,56,53], detail=80,
             replace=[[0,0,4,4]],
             buildingCut=[[(-26.73,19.96),(-26.84,18.87),(-6.22,16.25),(-6.21,17.35)]])

# Survey corners in counterclockwise order, splitting both end elevations
# where the registered high roof meets the auditorium.
A, B, C = (-31.05,-14.02), (15.70,-19.94), (34.14,-13.85)
D, H = (23.42,10.07), (-28.80,3.73)
high = [A,B,C,D,(15.01,6.16),(16.95,.79),(10.7,-1.27),H]
plan = [A,B,C,(17.12,24.12),(3.18,17.87),(3.79,16.10),(-26.74,19.97)]
crown = [(-28.93,-12.37),(15.51,-18),(31.55,-12.71),(22.48,7.56),
         (17.39,5.17),(19.40,-.40),(10.89,-3.21),(-27.15,1.61)]
red = brick("a65c49")
sand = "e3cba7"
iron = metal("423f40")
slate = shingle("71a298")
sash = "886f59"


def build(m):
    m.prism(plan,0,1.35,ashlar("928775"),False)
    m.prism(plan,1.35,6,ashlar("d8c5a7"),"898784")
    m.prism(high,6,21.15,red,False)
    m.prism(high,21.15,25.95,slate,"bcab95",crown)
    walls = list(m.walls(high))

    def band(w,z,h,d,color):
        w.box(w.length/2,z,w.length+d,d,h,color)

    def opening(w,x,z,width,count=1,depth=0,attic=False):
        h = 2.23 if attic else 3.14
        panes = room_window("445461",*w.pt(x,z))
        w.panel(x,z,width,h,panes,depth+.09)
        if m.detail:
            w.panel(x,z-.09,width+.22,h+.18,"543b32",depth+.045)
            for i in range(1,count):
                w.panel(x+width*(i/count-.5),z,.115,h,sash,depth+.14)
            for y in (.37,.69):
                w.panel(x,z+h*y,width,.075,sash,depth+.14)
            w.box(x,z-.14,width+.42,.24,.15,sand,depth+.08)
            if z<16 or attic:
                w.panel(x,z+h+.09,.37,.38,sand,depth+.10)
                for side in (-1,1):
                    w.panel(x+side*width*.5,z+h+.09,.22,.28,sand,depth+.09)

    def arch(w,x,width,door=False):
        z = .18 if door else 1.72
        w.arch(x,z,width,5.06-z,glass("293944"),.09,8 if m.detail else 3)
        if door:
            w.panel(x,z,width-.14,3.02,"254771",.15)
            w.panel(x,z,.1,3.02,iron,.2)
            if m.detail:
                for s in (-1,1):
                    w.panel(x+s*.24*width,1.62,width*.32,1.16,glass("233346"),.21)
                w.panel(x,3.22,width,.13,sash,.21)
            for s in ((-1,1) if m.detail else ()):
                w.box(x+s*(width/2+.27),.15,.45,.54,5.26,sand,.21)
            w.box(x,5.38,width+1.5,.85,.39,"b9a487",.30)
            if m.detail: w.box(x,5.77,width+1.78,.96,.18,sand,.34)
            if m.detail: w.box(x,0,width+1.43,.77,.19,"928878",.34)
        if m.detail:
            w.arch(x,z,width+.29,5.21-z,"897963",.04,8)
            w.panel(x,5.01,.33,.39,sand,.14)
            if not door:
                w.panel(x,z+1.47,width,.11,sash,.145)
                w.panel(x,.09,width*.69,.76,iron,.05)

    def dormer(w,x,width,n,gable=False):
        # Brick cheeks penetrate the inclined slate. Two different copper hoods.
        w.box(x,21.15,width,2.19,3.26,red,-.98)
        w.panel(x,23.43,width,.32,sand,.16)
        opening(w,x,21.24,min(width-.93,n*1.37),n,.16,True)
        r = width/2+.2
        profile = [(-r,24.4),(0,25.85),(r,24.4)] if gable else [
            (-r*cos(t*pi/6),24.4+.98*sin(t*pi/6)) for t in range(7)]
        for (a,u),(b,v) in zip(profile,profile[1:]):
            m.tri(w.pt(x,24.39,-2.18),w.pt(x+a,u,-2.18),w.pt(x+b,v,-2.18),red)
            m.tri(w.pt(x,24.39,.11),w.pt(x+b,v,.11),w.pt(x+a,u,.11),red)
            m.quad(w.pt(x+a,u,.48),w.pt(x+b,v,.48),
                   w.pt(x+b,v,-2.18),w.pt(x+a,u,-2.18),slate)
            m.quad(w.pt(x+a,u-.21,.48),w.pt(x+b,v-.21,.48),
                   w.pt(x+b,v,.48),w.pt(x+a,u,.48),iron)
        if m.detail:
            w.box(x,24.25,width+.5,.59,.17,iron,.19)
            for s in (-1,1):
                w.panel(x+s*(width/2-.25),21.17,.23,2.88,"874534",.19)

    grove, bend, bedford, *_, hudson = walls
    west = m.wall(plan[-1],H)
    east = m.wall(D,plan[3])
    for w in (grove,bend,bedford,hudson,west,east):
        band(w,5.84,.22,.42,sand)
        if m.detail:
            band(w,1.25,.21,.24,sand)
            for i in range(8):
                w.panel(w.length/2,1.64+i*.51,w.length,.05,"87745f",.026)
    for w in (grove,bend,bedford,hudson):
        band(w,19.79,1.02,.26,sand)
        band(w,20.81,.43,.89,iron)
        if m.detail:
            band(w,19.74,.13,.45,"f1debc")
            band(w,21.19,.11,1.12,"625652")
            band(w,10.36,.12,.19,"8d4b3a")
            for i in range(int(w.length)):
                w.box(i+.55,20.57,.28,.41,.25,iron,.16)
                w.panel(i+.55,20.03,.74,.36,"c7ae90",.17)

    # Grove: narrow returns, paired projecting classroom pavilions,
    # two sets of triplets separated by the single central light.
    for x in (7.2,39.92):
        grove.box(x,6,7.65,.48,13.73,brick("aa614c"),.04)
        arch(grove,x,2.55,True)
        dormer(grove,x,7.75,3,True)
    for x in (15.9,31.22):
        dormer(grove,x,5.18,2)
    for x in (1.45,12.7,14.55,16.4,18.25,21.64,23.56,25.48,28.87,30.72,32.57,34.42,45.67):
        arch(grove,x,1.31)
    for x in (3.6,6.08,8.95,11.82,15.1):
        arch(hudson,x,2.44 if x==8.95 else 1.49,x==8.95)
    dormer(hudson,8.95,13.55,2,True)
    if m.detail:
        for x in (2.47,15.43):
            for i in range(16):
                def oval(j):
                    return hudson.pt(x+.58*cos(j*pi/8),8.33+.85*sin(j*pi/8),.09)
                m.tri(hudson.pt(x,8.33,.09),oval(i),oval(i+1),sand)
    for x in (4.73,13.17):
        opening(hudson,x,21.24,1.05,1,.16,True)
    for z in (6.89,11.54,16.27):
        for x in (1.73,23.56,45.39):
            opening(grove,x,z,1.21)
        for x in (7.2,39.92):
            opening(grove,x,z,4.55,3,.29)
        for x in (15.92,31.2):
            for s in (-2.62,0,2.62):
                opening(grove,x+s,z,1.49)
        for x in (4.73,8.95,13.17):
            opening(hudson,x,z,2.55 if x==8.95 else 1.26,2 if x==8.95 else 1)

    # The short, angled frontage has two banks of three.
    for w,centres in ((bend,[5.45,13.97]),(bedford,[4.78,13.08,21.38])):
        for x in centres:
            dormer(w,x,5.32,2)
            for s in (-2.22,0,2.22):
                arch(w,x+s,1.8 if s==0 else 1.26)
                for z in (6.89,11.54,16.27):
                    opening(w,x+s,z,1.47)
    for w in (west,east):
        for i in range(5):
            arch(w,w.length/2+2.63*(i-2),2.17 if i in (1,2,3) else 1.31,i in (1,2,3))
    for w in walls[3:7]:
        k = max(1,round(w.length/4.35))
        for i in range(k):
            x = (i+.5)*w.length/k
            for z in (6.89,11.54,16.27,21.38):
                opening(w,x,z,2.45,2,-.37 if z>20 else 0,z>20)
                if z>20:
                    w.box(x,21.15,3.08,1.7,2.7,red,-1.26,iron)

    # Roof access, flue, parapets and the play deck on the low north wing.
    grove.box(23.56,25.95,3.29,4.35,.78,slate,-4.08)
    grove.box(23.56,26.73,3.44,4.5,.14,"67958b",-4.08)
    m.box(7.8,-3.77,25.95,1.57,1.42,.92,red,top=sand)
    m.column(7.8,-3.77,26.87,.44,.10,iron,8)
    for w in [west,east,*list(m.walls(plan))[3:6]]:
        w.box(w.length/2,6,w.length,.27,1.05,red,-.145,sand)
    rear = walls[6]
    rear.box(20,6,15,6.74,.06,"505966",8)
    for x in (16,20,24):
        rear.box(x,6.06,3.05,2.41,.84,"a45246",8)
        for s in (-1,1):
            for t in ((-1,1) if m.detail else (0,)):
                rear.box(x+s*1.39,6.9,.13,.13,1.78,"326c5e",8+t)
            m.quad(rear.pt(x-1.73,8.82,8),rear.pt(x+1.73,8.82,8),
                   rear.pt(x+1.73,8.38,8+s*1.42),rear.pt(x-1.73,8.38,8+s*1.42),
                   "6cb0ca")
