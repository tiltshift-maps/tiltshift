"""503–511 Broadway. Local +x up Broadway, +y through to Mercer."""
from art import brick, metal, glass, room_window, rectangle

PLACE = dict(name="503–511 Broadway", at=[-73.9997952, 40.72257443],
             angle=56.516, group="building", view=[0, -6, 16, 19.09, 52, -69],
             replace=[[0, 0, 3, 3]], buildingCut=[[
                 (17.99,-30.58),(18.865,-30.58),(18.89,30.58),(17.99,30.58)
             ]],
             detail=58)

W, D = 37.756, 61.176
F = -D/2
ivory, porcelain, shadow = "e4ddd0", "fff5e5", "a99889"
iron, edge = metal("39353e"), metal("625b60")
slate, zinc = metal("55565a"), metal("a2adae")


def broadway(m):
    # Three iron fronts under one bracketed crown.
    posts = [-18.46 + 14.46*j/6 for j in range(6)]
    posts += [-4+13.44*j/6 for j in range(6)]
    posts += [9.44+9.02*j/4 for j in range(5)]
    def trim(x,z,w,h,depth,color):
        y=F+.17-depth
        x -= .013
        a,b=x-w/2,x+w/2
        if depth>.4:
            m.quad((a,F+.17,z),(b,F+.17,z),(b,y,z),(a,y,z),color)
        m.sides([(a,F+.17),(a,y),(b,y),(b,F+.17)],z,
                [(a,F+.17),(a,y),(b,y),(b,F+.17)],z+h,color)
        m.quad((a,y,z+h),(b,y,z+h),(b,F+.17,z+h),(a,F+.17,z+h),color)
    def panel(x,z,w,h,color,d=.04):
        y=F+d
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),color)
    trim(0,0,W,6.3,.085,iron)
    trim(0,6.3,W,18.1,.085,shadow)
    for row,(z,t) in enumerate(zip([0,6.3,11.2,15.85,20.15],[6.3,11.2,15.85,20.15,24.4])):
        paint,hi = (ivory,porcelain) if row else (iron,edge)
        trim(0,t-.48,W,.48,.42,paint)
        trim(0,t-.16,W,.16,.65,hi)
        if m.detail:
            trim(0,t-.56,W,.09,.49,hi)
            trim(0,t-.33,W,.065,.55,hi)
        for i,x in enumerate(posts):
            major=i in (0,6,12,16)
            if major or not m.detail:
                trim(x,z,.82 if major else .34,t-z-.48,.4,paint)
            else:
                m.column(x,F-.04,z,.19 if row else .23,t-z-.5,paint,8,cap=False)
            if m.detail:
                w=.83 if major else .52
                trim(x,z,w,.22,.51,hi)
                trim(x,t-.77,w,.23,.5,hi)
                if not major:
                    panel(x,t-.94,.43,.18,paint,-.27)
                if not row:
                    trim(x,.18,w,.98,.52,iron)
                    trim(x,1.16,w+.07,.14,.56,edge)
                    trim(x,2.58,w,.12,.49,edge)
            if i==16:
                continue
            c=(x+posts[i+1])/2
            width=posts[i+1]-x-.37
            door=not row and i in (0,3,6,10,14)
            sill=z+(.24 if row else .10 if door else .56)
            h=t-.73-sill
            tint=room_window(("496071","627884","526976")[(row+i)%3],c,F,z)
            panel(c,sill,width,h,tint)
            if m.detail:
                panel(c,sill+h*(.52 if row else .68),width,.095,hi,-.035)
                panel(c,sill-.1,width,.13,paint,-.08)
                if door:
                    trim(c,sill,.09,h*.68,.26,edge)
                    trim(c,0,width,.1,.79,edge)
                    for side in (-1,1):
                        trim(c+side*.14,1,.035,.8,.33,zinc)
    trim(0,24.4,W,1.32,.34,ivory)
    trim(0,25.49,W,.29,.97,porcelain)
    trim(0,25.19,W,.17,.69,ivory)
    for j in range(64):
        x=(j-31.5)*.58
        if m.detail:
            trim(x,24.52,.16,.77,.62,porcelain)
            panel(x,25.02,.21,.27,ivory,-.58)
    for i in (0,6,12,16):
        x=posts[i]
        trim(x,24.36,.61,1.43,1.05,ivory)
        trim(x,25.62,.76,.33,1.13,porcelain)
        m.beam((x,F-.82,25.87),(x,F-1,25.87),.39,ivory,10)
        if m.detail:
            m.beam((x,F-1,25.87),(x,F-1.05,25.87),.2,shadow,8)


def mercer(m):
    y=-F
    m.box(.013,y-.12,0,W,.16,6.23,iron)
    m.box(.013,y-.12,6.23,W,.16,19.55,brick("97594b"),top=False)
    for z in (6.05,25.25):
        m.box(.013,y,z,W,.76,.42,slate)
    for i in range(15):
        x=(i-7)*2.43
        for r,z in enumerate((.34,7.28,12.05,16.56,20.88)):
            h=(5.32,3.36,3.19,3.05,2.9)[r]
            w=1.51 if r else 2.09
            pane=room_window("536571",x,y,z)
            m.quad((x+w/2,y,z),(x-w/2,y,z),(x-w/2,y,z+h),(x+w/2,y,z+h),pane)
            if m.detail:
                a=z+h*.52
                m.quad((x+w/2,y+.05,a),(x-w/2,y+.05,a),
                       (x-w/2,y+.05,a+.1),(x+w/2,y+.05,a+.1),iron)
                m.quad((x+.88,y,z-.15),(x-.88,y,z-.15),
                       (x-.88,y,z),(x+.88,y,z),"b59e88" if r else edge)
                m.quad((x+.88,y,z+h),(x-.88,y,z+h),(x-.88,y,z+h+.24),
                       (x+.88,y,z+h+.24),"d1ba9e" if r else iron)
                if not r:
                    m.box(x+1.18,y,0,.27,.34,6,edge)
    for x in (-13,11.1):
        for j,z in enumerate((7,11.8,16.3,20.6)):
            m.box(x,y+.57,z,4.55,1.24,.15,slate)
            m.box(x,y+1.17,z+1,.1+4.5,.09,.08,iron)
            for k in (range(-5,6) if m.detail else (-5,5)):
                u,v=x+k*.44,y+1.17
                m.quad((u+.03,v,z+.13),(u-.03,v,z+.13),
                           (u-.03,v,z+1),(u+.03,v,z+1),iron)
            if j:
                a=1 if j%2 else -1
                m.beam((x+a*1.94,y+.68,z),(x-a*1.94,y+.68,(7,11.8,16.3)[j-1]),.14,iron,4)


def roof(m):
    # CityGML upper planes translated into the footprint frame.
    z=25.78
    for s in (-1,1):
        m.box(s*18.71,0,z,.3,D,.48,"aa9987")
    pent=[(-18.878,-23.59),(-5.05,-23.59),(-5.05,-24.26),(-3.65,-24.26),
          (-3.65,-26.46),(-1.1,-26.46),(-1.1,-23.4),(11.65,-23.4),
          (11.65,-16.52),(9.94,-16.52),(9.94,-8.05),(-.97,-8.05),
          (-.97,-11.64),(-4.09,-11.64),(-4.09,-12.27),(-5.3,-12.27),
          (-5.3,-13.1),(-18.878,-13.1)]
    m.prism(pent,z,32.1,metal("808b90"),cap="bbc2bd")
    m.box(-2.53,-8.3,z,3.14,6.68,8.12,slate,top="989895")
    m.box(-7.1,17.76,z,6.06,10.13,3.92,metal("797c79"),top="929796")
    m.box(-5.8,28.99,z,3.3,3.18,3.22,brick("957769"))
    m.box(16.39,-10.8,z,4.96,3.22,4.82,brick("917565"))
    # Sink the glazing backs into each stepped wall by 4 cm.
    for x,w,wall in ((-12,11.9,pent[0][1]),(4.96,11.8,pent[6][1])):
        m.box(x,wall-.02,27,w,.12,3.94,glass("577986"))
        if m.detail:
            for j in range(9):
                m.box(x+(j-4)*w/8,wall-.12,27,.12,.16,4,zinc)
    m.box(-10,-18.18,32.1,13.6,1.3,.19,glass("83a7aa"))
    if m.detail:
        for j in range(7):
            m.box(-.15+j*1.45,-8.01,27,1.23,.12,3.86,glass("647582"))
        for j in range(28):
            x=-18.35+j*1.06
            end=-13.3 if x < -5.3 else -8.3
            start=-17.37 if x < -6.0 else -23.3
            if -4.2 < x < -.9:
                end=-12
            m.box(x,(start+end)/2,32.1,.07,end-start,.07,"d8dbcc")
        for j in range(18):
            m.box(-16.6+j*.77,-18.18,32.29,.07,1.38,.07,zinc)
    for x in (-10.5,3.5):
        for y in (-1.6,7.72):
            m.box(x,y,z,9,6.95,.5,slate)
            m.prism(rectangle(x,y,8.88,6.82),26.28,28.49,"dfd9c7",
                    roof=rectangle(x,y,2.3,.22))
            if m.detail:
                for a in (-1,1):
                    for b in (-1,1):
                        m.beam((x+a*4.44,y+b*3.41,26.28),(x+a*1.15,y,28.5),.065,zinc,4)
    # Elevated tank and banks of condensers.
    x,y=12.37,-5.54
    for a in (-1,1):
        for b in (-1,1):
            m.box(x+a*1.25,y+b*1.25,z,.25,.25,2.4,iron)
    m.column(x,y,28.1,2.11,4.22,"a37c57",16)
    m.column(x,y,32.32,2.29,1.17,"c09b70",16,upper=.14)
    if m.detail:
        for j in range(5):
            m.column(x,y,28.4+.85*j,2.16,.09,iron,16,cap=False)
    for x,y,n in [(-16,24,5),(-12,15,4),(2,23,5),(15,21,4),(15,-19,3)]:
        for j in range(n):
            t=y+j*1.49
            m.box(x,t,z,2.07,1.36,1.18,zinc)
            if m.detail:
                m.box(x,t,z+1.17,.94,.94,.06,slate,bottom=False)
    for x in (2,11):
        m.box(x,17,z,5.94,3.75,.65,"ada59a")
        m.box(x,17,26.43,5.3,3.1,.14,glass("73888c"))


def build(m):
    # NYC photogrammetric corners, including the slight skew of the party walls.
    footprint=[(-18.8923,-30.585),(18.8662,-30.5926),
               (18.8917,30.5851),(-18.8663,30.5922)]
    m.cap(footprint,25.78,"aea799")
    for i,j in ((1,2),(3,0)):
        a,b=footprint[i],footprint[j]
        m.quad((*a,0),(*b,0),(*b,25.78),(*a,25.78),brick("907465"))
    broadway(m)
    mercer(m)
    roof(m)
