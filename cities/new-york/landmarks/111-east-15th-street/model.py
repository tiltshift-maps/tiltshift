"""The old Century clubhouse, looking up the block from East 15th."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Century Association Building (TBN NYC)",
             at=[-73.9888901, 40.73516968], angle=-28.45117, group="building",
             view=[0,-15,9.6,21.18,36,30], frame=320, detail=52, replace=[[0, 0, 3, 3]])

F = -15.519
W = 7.6865
red = brick("b95e43")
back = brick("906051")
stone = "d4c7b1"
base = "999188"
edge = metal("54555b")
iron = metal("292a30")
slate = metal("817f80")
felt = "c2b9aa"


def build(m):
    # Register the survey's roof partitions to the photogrammetric lot corners.
    m.box(0, 0, 0, 2*W, -2*F, 7.7, back, top="908c86", bottom=False)
    m.box(0, (F+4.55)/2, 7.7, 2*W, 4.55-F, 5.7, back, top=felt, bottom=False)
    wing = [(-W,F), (W,F), (W,10.18), (2.69,10.18), (2.69,5.73),
            (5.65,5.73), (5.65,.54), (2.5,.54), (2.5,-5.1), (-W,-5.1)]
    m.prism(wing,13.4,16.68,back,roof=[(x,-13.97 if y==F else y) for x,y in wing],cap=felt)
    # Rear extension under the projecting service wing
    m.box((W+2.69)/2,7.365,7.7,W-2.69,5.63,5.7,back,bottom=False,top=False)
    # Close the small re-entrant court between floor plates.
    m.box((W+5.65)/2,5.14,7.7,W-5.65,1.18,5.7,back,bottom=False,top=False)
    ring = [(x,-13.97 if y==F else y) for x,y in wing]
    for (x,y),(u,v) in zip(ring,ring[1:]+ring[:1]):
        m.box((x+u)/2,(y+v)/2,16.68,abs(u-x)+.13,abs(v-y)+.13,.32,base)
    for x in (-7.5,7.5):
        m.box(x,10.04,7.7,.21,10.95,.27,base)
    m.box(0,15.4,7.7,14.8,.2,.27,base)
    # Low air handling cabinets and folded runs across the pale roofs
    for x,y,z,w,d,h in [(-3,-9,16.68,6,.65,.31),(-5.7,-10,16.68,.6,1.4,.31),
                        (1,-9,16.68,2,1.1,.32),(-3,1,13.4,3,2,1.1),
                        (-1,10,7.7,4,2.5,1.6),(-4.5,12.8,7.7,3.2,2,1.3),
                        (.65,13.7,7.7,3,1.4,1.15),(4.6,12,7.7,2.6,1.8,1.3)]:
        m.box(x,y,z,w,d,h,metal("958f85"),top="ded6c9")
        if m.detail and h>1:
            for s in (-1,1):
                m.column(x+s*w*.23,y,z+h,.29,.06,edge,10)
    for x in (-5,-2.5,0,2.5,5):
        for z in (1.3,4.75):
            m.box(x,15.55,z,1.25,.1,1.87,room_window("46515a",x,15.52,z))
            if m.detail:
                m.box(x,15.62,z-.1,1.52,.18,.14,base)
                m.box(x,15.62,z+.98,1.25,.06,.08,iron)

    def front(x,z,w,h,color,out,depth=.1):
        m.box(x,F-out+depth/2,z,w,depth,h,color)

    front(0,0,15.34,3.4,base,.08)
    front(0,3.4,15.34,8.85,red,.045)
    for z,h,out,c in [(2.36,.22,.29,stone),(6.95,.4,.15,base),(7.35,.25,.28,stone),
                      (12,.17,.21,stone),(12.17,.55,.26,edge),(12.72,.19,.58,slate)]:
        front(0,z,15.32,h,c,out,out+.04)
    if m.detail:
        for j in range(41):
            front((j-20)*.363,12.46,.15,.26,base,.5,.25)
    # Steep front apron and the three independent dormer cheeks
    m.quad((-W,F-.35,12.91),(W,F-.35,12.91),(W,-14,16.75),(-W,-14,16.75),slate)
    for s in (-1,1):
        x=s*W
        m.tri((x,F-.35,12.91),(x,F,12.91),(x,-14,16.75),base)
        m.beam((x,F-.35,12.91),(x,-14,16.75),.105,stone,6)
    if m.detail:
        for j in range(1,15):
            a=j/15
            y=(F-.35)*(1-a)-14*a-.026
            m.box(0,y,12.91+a*3.84,15.22,.04,.037,metal("666568"))

    def sash(x,z,w,h,dormer=False,door=False):
        o=.24 if dormer else .18
        trim="b0acaa" if dormer else stone
        if dormer:
            front(x,12.93,w+.58,z+h-12.55,slate,.16,1.7)
        front(x,z-.08,w+.58,h+.5,trim,o,.15)
        front(x,z+h+.34,w+.76,.14,trim,o+.18,.42)
        front(x,z-.15,w+.72,.15,trim,o+.13,.35)
        # Shallow segmental opening, dark reveal and a single room behind the sash
        paint=room_window("40505c",x,F,z)
        for r,bot,top,y,c in [(w/2+.07,z-.025,z+h,F-o-.035,iron),
                              (w/2,z+.04,z+h-.09,F-o-.067,paint)]:
            for j in range(8):
                a,b=j/4-1,(j+1)/4-1
                m.quad((x+r*a,y,bot),(x+r*b,y,bot),(x+r*b,y,top-.17*b*b),
                       (x+r*a,y,top-.17*a*a),c)
        front(x,z+h-.035,.29,.55,trim,o+.23,.24)
        front(x,z+h*.49,w,.09,iron,o+.12)
        if not m.detail:
            return
        n=2 if door else 3 if dormer else 5
        for j in range(1,n):
            front(x+w*(j/n-.5),z,w*.017 if not door else .17,h-.16,iron,o+.11,.037)
        for j in (1,3) if dormer else (1,2,4,5):
            front(x,z+h*j/(4 if dormer else 6),w,.032,iron,o+.113,.042)
        for s in (-1,1):
            front(x+s*(w/2+.17),z-.04,.31,.47,trim,o+.07)
            if z==7.6:
                front(x+s*(w/2+.14),7.05,.22,.3,stone,.32)
            if door:
                front(x+s*(w/2+.14),z+h-.2,.2,.5,base,.4)
        if z==2.8:
            for j in range(-4,5):
                front(x+j*.18,z,.033,.72,iron,.41)
            front(x,z+.72,w,.065,iron,.43)

    for x in (-4.85,0,4.85):
        sash(x,13.6,1.12,2.08,True)
        sash(x,7.6,1.68,3.38)
        if x:
            sash(x,2.8,1.68,3.27)
            front(x,.12,1.57,2.22,iron,.17)
            front(x,.3,1.36,1.91,glass("35404b"),.21)
            if m.detail:
                for j in range(-2,3):
                    front(x+j*.24,.26,.043,1.97,iron,.25)
                for j in range(1,7):
                    front(x,.28+j*.28,1.39,.05,iron,.26)
                    for s in (-1,1):
                        front(x+s*.97,j*.31,.34,.23,base,.19)
        else:
            sash(0,3.28,2.41,2.79,door=True)

    front(0,0,3.2,3,stone,.38,.45)
    front(0,0,2.55,2.89,iron,.43)
    for s in (-1,1):
        front(s*.59,.16,1.03,2.42,glass("303942"),.47)
        front(s*.18,.87,.052,.56,metal("ccad72"),.55)
        front(s*2.4,.7,1.04,1.48,iron,.21)
        m.column(s*1.32,F-3.19,0,.05,2.68,iron,6)
    # Blank bowed canopy
    for j in range(10):
        a,b=j/5-1,(j+1)/5-1
        x,u=1.46*a,1.46*b
        h,k=3.12-.34*a*a,3.12-.34*b*b
        y=F-3.32
        m.quad((x,y,h),(u,y,k),(u,F,k),(x,F,h),iron)
        m.quad((x,y,2.6),(u,y,2.6),(u,y,k),(x,y,h),iron)
    m.box(0,F-1.66,2.58,2.92,3.32,.07,iron)
    m.beam((0,F-.3,7.48),(0,F-3.3,9.2),.052,edge,6)
