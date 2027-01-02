"""Joralemon Street, positive y towards the street, east to the viewer's left."""
from math import pi, cos, sin
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="184 Joralemon Street", at=[-73.99194558, 40.6924611],
             angle=-11.46136, group="building", replace=[[0, 0, 2, 2]],
             view=[.14, 11, 25, 20.09, 35, 168], frame=340)

# Walk from the street down the west wall. The two courts have unequal depths.
plan = [(3.92,15.18), (-3.626,15.18), (-3.61,13.6), (-3.61,4.764),
        (-2.357,4.763), (-2.359,-5.403), (-3.61,-5.402), (-3.61,-15.804),
        (2.927,-15.807), (2.928,-11.517), (3.721,-11.517), (3.722,-5.378),
        (2.304,-5.377), (2.306,5.269), (3.918,5.269)]
stone, pale, shade = ashlar("d8c7b1"), "f2dfc3", "aa927c"
sash, iron = "803936", metal("343038")
roof = "b5b1a7"


def build(m):
    near = m.detail
    m.prism(plan, 0, 44.5, brick("985d50"), roof)
    m.prism(plan[5:13], 44.5, 44.9, brick("985d50"), roof)
    # CityGML headhouse, registered to the waist.
    m.box(-.026,-.1,44.5,4.665,4.14,4.1,brick("865449"),top="928d83")
    m.box(-.03,-.1,48.4,4.77,4.26,.2,"ccc5b7")
    for side in (-1,1):
        m.box(1.28*side,1.99,45.4,.84,.09,1.5,iron)
        if near:
            for i in range(6):
                m.box(1.28*side,2.05,45.5+i*.23,.8,.06,.07,"878179")
    walls = m.walls(plan)
    for i,w in enumerate(walls):
        if i in (0,5,11,12): continue
        h = 44.9 if 6 <= i <= 10 else 44.5
        w.box(w.length/2,h,w.length,.18,.32,"c4b9ab",-.09)
    for x,y,z in [(-1.9,6.5,44.5),(.8,12.5,44.5),(-1.6,-9,44.9)]:
        m.box(x,y,z,1.24,1.64,.23,"736961")
        m.box(x,y,z+.23,1,1.4,.67,"b5aca0")
        m.column(x,y,z+.9,.39,.06,iron,10)
        if near:
            m.column(x,y,z+.96,.14,.08,"948d85",8)
            for d in (-.34,.34):
                m.box(x+d,y-.735,z+.32,.2,.1,.46,"625f5b")

    floors = [0,5.1,9.5]+[13.5+3.4*i for i in range(9)]
    for k,z in enumerate(floors):
        # Narrow punched openings on the common brick elevations.
        for i,n in [(7,3),(4,4),(12,4),(2,2),(6,2)]:
            if i in (2,6) and k < 6: continue
            w = walls[i]
            for j in range(n):
                s = (j+.5)*w.length/n
                sill = z+.73
                pane = room_window("49525b",*w.pt(s,sill))
                width = 1.17 if i==7 else .98
                w.panel(s,sill,width,1.97,pane,.045)
                if near:
                    w.panel(s,sill-.1,width+.23,.12,"c7ab91",.07)
                    w.panel(s,sill+1,width,.09,iron,.09)

    f = walls[0]
    c = f.length/2

    def block(s,z,w,h,out,tint,back=-.02):
        assert min(w,h,out-back)>0
        f.box(s,z,w,out-back,h,tint,(out+back)/2)

    def strip(z,h,out,tint):
        block(c,z,7.54,h,out,tint)

    strip(0,13.5,.085,stone)
    strip(13.5,20.4,.085,brick("aa493b"))
    strip(33.9,3.4,.085,brick("aa493b"))
    strip(37.3,7.2,.085,stone)
    for sign in (-1,1):
        s = c+sign*3.48
        block(s,13.5,.53,23.8,.145,stone)
        if near:
            for j in range(34):
                f.panel(s-sign*.115,13.55+j*.69,.71,.34,pale,.19)
        block(s,37.3,.47,6.56,.24,pale)
    for z in floors[3:10]:
        strip(z+.32,.15,.135,pale)
    if near:
        for j in range(1,24):
            f.panel(c,j*.54,7.54,.045,shade,.12)
    # Eaves, scroll supports, dentil runs and the two balcony ledges.
    for z,d in [(5.1,.58),(13.5,.8),(33.9,.85),(44.5,.68)]:
        strip(z-.47,.19,d*.67,shade)
        strip(z-.28,.21,d,stone)
        strip(z-.07,.12,d+.07,pale)
        for ds in (-3.39,-.36,.36,3.39):
            block(c+ds,z-1.07,.33,.61,d*.52,stone)
            if near:
                block(c+ds,z-.85,.41,.36,d*.83,pale)
                block(c+ds,z-.64,.51,.17,d*.91,stone)
        if near:
            for i in range(22):
                f.panel(.31+i*.33,z-.49,.17,.18,pale,d*.79)
    for z in (13.55,33.95):
        for j in range(17 if near else 5):
            block(c-3.45+j*6.9/(16 if near else 4),z,.055,.55,.73,iron,.66)
        block(c,z+.51,7,.068,.76,iron,.64)

    for s in (c-1.79,c+1.79):
        # Arched grille on the east, glazed double doors on the west.
        door = s>c
        f.arch(s,.16,2.61,4.21,iron,.16,14)
        f.arch(s,.24,2.34,3.98,glass("484853"),.2,14)
        for dx in (-.57,0,.57):
            block(s+dx,.24,.08,3.02,.26,iron if door else sash)
        for z in (.3,1.52,2.72,3.19):
            block(s,z,2.34,.09,.27,iron if door else sash)
        if near:
            for j in range(13):
                def wedge(t,r):
                    return f.pt(s+r*cos(t),3.065+r*sin(t),.24)
                a,b = pi*j/13,pi*(j+1)/13
                r = 1.68 if j==6 else 1.58
                m.quad(wedge(a,1.31),wedge(a,r),wedge(b,r),wedge(b,1.31),
                       pale if j%2==0 else stone)
        if door:
            # Barrel canopy with curved end, railings flanking the entry.
            for j in range(12):
                def hood(i,out):
                    return f.pt(s+1.42*cos(i*pi/12),3.06+sin(i*pi/12),out)
                m.quad(hood(j,.08),hood(j,2.47),hood(j+1,2.47),hood(j+1,.08),iron)
                m.tri(f.pt(s,3.06,2.47),hood(j,2.47),hood(j+1,2.47),iron)
            block(s,2.82,2.84,.24,2.47,iron,.1)
            block(s,0,2.72,.16,2.42,shade)
            for side in (-1,1):
                x = s+side*1.26
                block(x,1.05,.08,.08,2.33,iron,.13)
                for t in (.3,1.29,2.24):
                    block(x,.16,.07,2.69 if t>2 else .91,t+.08,iron,t)

        for k,z in enumerate(floors[1:],1):
            sill = z+(.52 if k==1 else .67)
            h = 3.08 if k==1 else 2.35 if k==2 else 1.97
            pane = room_window("415465",*f.pt(s,sill))
            # Three facets of each oriel share one occupied room.
            points = [f.xy(s+u,d) for u,d in
                      [(-1.14,.14),(-.67,.49),(.67,.49),(1.14,.14)]]
            m.prism(points,sill,sill+h,sash)
            for j,(a,b) in enumerate(zip(points,points[1:])):
                w=m.wall(a,b)
                span=w.length-.13
                assert span>.3
                w.panel(w.length/2,sill+.1,span,h-.2,pane,.035)
                if near:
                    w.panel(w.length/2,sill+h*.47,span,.09,sash,.074)
                    w.panel(w.length/2,sill+h*.74,span,.055,sash,.074)
                    if j==1:
                        for dx in (-.29,.29):
                            w.panel(w.length/2+dx,sill+h*.5,.05,h*.48,sash,.107)
            block(s,sill-.15,2.46,.15,.55,pale)
            head=sill+h
            block(s,head,2.38,.11,.51,shade)
            if near or 3<=k<=9:
                for j in range(5 if near else 1):
                    def lintel(t,top):
                        return f.pt(s+t*(1.4 if top else 1.14),
                                    head+.12+top*.41,.39)
                    a=2*j/5-1 if near else -1
                    b=a+.4 if near else 1
                    m.quad(lintel(a,0),lintel(b,0),lintel(b,1),lintel(a,1),
                           pale if j%2==0 else stone)
                block(s,head+.04,.36,.59,.53,stone)
