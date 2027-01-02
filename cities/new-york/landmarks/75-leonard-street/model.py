from art import brick, glass, metal, room_window

PLACE = dict(name="75–77 Leonard Street", at=[-74.00507396, 40.71759722],
             angle=-30.854, group="building", replace=[[0, 0, 2, 2]],
             view=[.2, -14.2, 11.3, 20.18, 33, 37], frame=340)

stone = "cfb291"
edge = "efdbc0"
shade = "a68970"
iron = metal("283038")
bronze = metal("51423b")
zinc = metal("8c9291")
roof = "b3ada1"
F = -14.637
C = .275


def build(m):
    # Registration of the existing west party wall varies slightly with depth.
    for y, end, x, left, height, paint in [
        (F, 4.38, -7.10, -7.087, 24.3, roof),
        (4.38, 11.77, -7.087, -7.082, 26.4, "bdb6a9"),
        (11.77, 14.638, -7.082, -7.08, 7.6, "747371")]:
        m.prism([(x,y),(7.65,y),(7.65,end),(left,end)], 0, height,
                brick("997365"), cap=paint)
        for side in (x+.15, 7.5):
            m.box(side,(y+end)/2,height,.26,end-y,.29,shade,top=edge)
    m.box(C,F+.18,24.3,14.72,.36,1.02,bronze)
    m.box(C,11.61,26.4,14.17,.27,.29,shade,top=edge)
    m.box(C,14.5,7.6,14.17,.25,.29,shade,top=edge)

    def band(x,z,w,h,d,color):
        assert min(w,h,d)>0
        m.box(x,F-d/2,z,w,d,h,color)

    def pane(x,z,w,h,color,d):
        assert min(w,h)>0
        y=F-d
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),color)

    band(C,5.68,14.69,17.98,.09,stone)
    band(C,0,14.65,5.68,.11,iron)
    for z in (5.68,11.18,15.96,20.11):
        if m.detail:
            band(C,z,14.69,.19,.34,shade)
        band(C,z+.19,14.72,.13,.45,edge)
    for side in (-6.78,7.33):
        if m.detail:
            for i in range(47):
                band(side,.5*i,.55 if i%2 else .61,.46,.26,stone)
        else:
            band(side,0,.58,23.5,.25,stone)

    for i in range(6):
        x=C+(i-2.5)*2.23
        # Raised shop, freight opening at west and loft entrance at east.
        sill=(1.83,1.44,1.44,.83,1.44,.94)[i]
        pane(x,sill,1.89,(3.55 if i==5 else 4.97)-sill,
             room_window("425158",x,F,sill),.148)
        band(x,3.31 if i==5 else 3.59,1.96,.11,.19,iron)
        if i in (3,5):
            band(x,.48,.085,2.85,.2,iron)
            for k in range(3 if i==3 else 2):
                m.box(x,F-.67,.17*k,1.76-k*.04,1.34-k*.24,.17,"999087")
        if m.detail:
            if i==0:
                for j in range(-3,4):
                    band(x+j*.24,1.83,.048,3.14,.17,iron)
                for j in range(1,6):
                    band(x,1.83+j*.51,1.9,.045,.18,iron)
            if i in (1,2,4):
                for j in (-1,1):
                    band(x+j*.46,.73,.81,.52,.15,bronze)
            if i==3:
                for j in (-.85,.85):
                    m.beam((x+j,F-1.3,0),(x+j,F-1.3,1),.037,iron)
                    m.beam((x+j,F-1.3,1),(x+j,F,1.55),.045,iron)
        for level,(z,h) in enumerate(((6.99,3.29),(11.81,3.04),(16.56,2.52),(20.66,2.18))):
            if m.detail:
                pane(x,z-.07,1.47,h+.14,bronze,.121)
            pane(x,z,1.29,h,room_window("394853",x,F,z),.147)
            if m.detail:
                band(x,z-.14,1.69,.14,.33,edge)
            else:
                pane(x,z-.14,1.69,.14,edge,.136)
            if m.detail:
                band(x,z+h+.1,1.81,.18,.35,stone)
            else:
                pane(x,z+h+.1,1.81,.18,edge,.137)
            if m.detail:
                for a in (-.77,.77):
                    band(x+a,z,.12,h+.10,.215,edge)
                band(x,z+h+.28,1.95,.095,.425,edge)
                band(x,z+h+.015,1.6,.085,.225,shade)
                band(x,z+h*.47,1.36,.077,.19,iron)
                pane(x,z,.043,h,iron,.169)
                for f in (.24,.74):
                    pane(x,z+h*f,1.29,.035,iron,.174)
                if not level:
                    pane(x,6.08,1.48,.72,bronze,.12)
                    for k in range(-2,3):
                        m.lathe(x+k*.277,F-.225,[(.096,6),(.069,6.31),(.112,6.45),
                                (.061,6.64),(.1,6.85)],stone,6)
                if (i,level) in ((1,0),(4,0),(1,1),(5,1),(1,3),(4,3)):
                    band(x,z+.04,.72,.46,.56,"ddd9ca")
                    pane(x,z+.11,.58,.31,iron,.584)
    for i in range(7):
        x=C+(i-3)*2.23
        band(x,0,.48,.64,.47,bronze)
        m.column(x,F-.23,.64,.177,4.17,iron,12 if m.detail else 6)
        m.column(x,F-.23,4.81,.18,.34 if m.detail else .52,iron,8 if m.detail else 4,upper=.32)
        if m.detail:
            band(x,5.15,.61,.18,.54,iron)
        if m.detail:
            for z in (.68,.79,4.76,5.03):
                m.column(x,F-.23,z,.225,.073,metal("525557"),12)

    band(C,23.66,14.69,.36,.36,bronze)
    band(C,24.02,14.69,1.18,.235,iron)
    band(C,25.2,14.73,.32,.86,bronze)
    if m.detail:
        for j in range(18):
            x=C+(j-8.5)*.83
            band(x,24.08,.14,1.12,.55,bronze)
            band(x,24.79,.23,.41,.77,bronze)
        for j in range(38):
            band(C+(j-18.5)*.38,5.43,.19,.25,.385,shade)
        band(C,25.33,14.74,.085,.91,metal("736054"))

    escape(m)
    rooftop(m)
    for y,levels in [(11.77,[8.75,12.84,16.93,21.02]),(14.638,[1.53])]:
        wall=m.wall((7.65,y),(-7.08,y))
        for z in levels:
            for i in range(6):
                s=1.8+i*2.22
                wall.panel(s,z,1.35,2.66,room_window("47545a",*wall.pt(s,z)))
                if m.detail:
                    wall.box(s,z-.14,1.55,.34,.14,stone)
                    wall.box(s,z+1.25,1.4,.14,.085,iron)
                    wall.box(s,z+2.66,1.56,.21,.21,shade)


def escape(m):
    def rail(a,b,r=.031):
        m.wire(a,b,r,iron)

    decks=[(-1.68,6.85,5.06),(.89,4.68,6.89),(.28,5.52,11.68),
           (.28,5.52,16.43),(.28,5.52,20.53)]
    for i,(x,w,z) in enumerate(decks):
        y=F-1.38
        m.box(x,F-.75,z-.105,w,1.5,.105,iron)
        a,b=x-w/2+.06,x+w/2-.06
        for h in ([.54,1.04] if m.detail else [1.04]):
            rail((a,y,z+h),(b,y,z+h))
            for end in (a,b):
                rail((end,y,z+h),(end,F-.14,z+h))
        count=(20 if i else 5) if m.detail else 4
        for j in range(count+1):
            u=a+(b-a)*j/count
            rail((u,y,z),(u,y,z+1.04),.022)
        for u in (a,b):
            rail((u,F-.14,z),(u,F-.14,z+1.04))
            rail((u,y,z-.07),(u,F,z-.93),.046)
        if i<2:
            continue
        low=decks[i-1][2]
        for out in (.42,1.23):
            rail((-1.84,F-out,z),(2.45,F-out,low),.084)
            rail((-1.84,F-out,z+1),(2.45,F-out,low+1))
            for j in range(11 if m.detail else 3):
                f=j/(10 if m.detail else 2)
                u=-1.84+4.29*f
                v=z+(low-z)*f
                rail((u,F-out,v),(u,F-out,v+1),.023)
        if m.detail:
            for j in range(1,18):
                m.box(-1.84+4.29*j/18,F-.825,z+(low-z)*j/18,.25,.89,.064,iron)
    for d in (.37,1.14):
        rail((-1.95,F-d,5.06),(-.52,F-d,6.89),.08)
    if m.detail:
        for j in range(1,7):
            m.box(-1.95+1.43*j/7,F-.755,5.06+1.83*j/7,.23,.82,.06,iron)


def rooftop(m):
    for x in (-3.13,3.48):
        m.box(x,-6.5,24.3,1.75,3.8,.29,bronze)
        m.box(x,-6.5,24.59,1.56,3.61,.135,glass("526169"))
        if m.detail:
            for j in range(-2,3):
                m.box(x,-6.5+j*.67,24.725,1.6,.06,.065,zinc)
    for x in (1.12,3.36):
        m.box(x,-12,24.3,1.14,.9,.4,zinc,top=iron)
    m.box(6.67,-10.3,24.3,1.11,2.55,1.23,brick("976b57"),top=zinc)
    m.box(4.91,3.67,24.3,2.65,1.42,1.16,bronze,top=zinc)
    m.box(-5.28,1.93,24.3,3.01,3.01,1.01,iron)
    m.column(-5.28,1.93,25.31,1.44,2.54,"84614b",16)
    m.column(-5.28,1.93,27.85,1.44,.86,bronze,16,upper=.08)
    if m.detail:
        for z in (25.43,26.15,26.9,27.72):
            m.column(-5.28,1.93,z,1.47,.075,iron,16)
        for x in (-6.41,6.91):
            for y in (-8,-3,7):
                z=24.3 if y<0 else 26.4
                m.column(x,y,z,.126,.76,zinc,8)
                m.column(x,y,z+.76,.19,.105,iron,8)
