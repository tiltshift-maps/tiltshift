from math import pi
from art import brick, metal, glass, room_window

PLACE = dict(name="100 Crosby Street (560 Broadway)", at=[-73.99749886,40.72387287],
             group="building", angle=-32.514707, replace=[[0,0,2,2]],
             frame=420, view=[-7,1,14,18.53,44,156])

# Clockwise court within the CCW shell. Local X runs from Broadway to Crosby.
lot = [(-31.2408,-15.9856),(29.9162,-15.9856),(29.9093,17.6373),(-31.2471,13.8004)]
well = [(5.1359,.259),(5.546,-5.2772),(-7.6997,-6.2559),(-8.1098,-.7196)]
red, side = brick("ac5240"), brick("984633")
ivory, sand, shadow = "efdfc5","cfa983","785348"
sash, iron = metal("573137"), metal("393a40")
deck, zinc = "b7b3a8", metal("777c7a")
floors = [0,5.95,11.15,15.72,19.9,23.76,27.18]


def build(m):
    for j,w in enumerate(m.walls(lot)):
        w.panel(w.length/2,0,w.length,27.18,red if j else brick("844a40"),0)
    m.sides(well,0,well,27.18,side)
    m.cap(lot,27.18,deck,[well])
    party, crosby, prince, avenue = m.walls(lot)


    def opening(w,x,i,width,ornate=False,door=False):
        z=floors[i]+(.18 if not i else .24 if ornate else .65)
        h=floors[i+1]-z-(1.13 if not i and ornate else .85 if ornate else .7)
        arch=i>=2 and (ornate or i<5)
        paint=room_window(("35404a","495561","52616a","394957")[int(x*3+i)%4],*w.pt(x,z))
        r=width/2
        trim=ivory if ornate else "863c32"
        if ornate:
            w.panel(x,z-.1,width+.29,h+.48,sash,.083)
        if arch and (m.detail or ornate):
            rise=.32 if ornate else .23
            spring=z+h-rise
            w.panel(x,z,width,h-rise,paint,.139)
            n=4 if m.detail else 2
            for j in range(n):
                def curve(k,dy):
                    t=2*k/n-1
                    return w.pt(x+r*t,spring+rise*(1-t*t)+dy,.139)
                a,b=curve(j,0),curve(j+1,0)
                m.tri(w.pt(x,spring,.139),b,a,paint)
                m.quad(a,b,curve(j+1,.34),curve(j,.34),trim)
            if m.detail:
                w.panel(x,z+h-.03,.22,.4,sand,.19)
        else:
            w.panel(x,z,width,h,paint,.139)
            if ornate or m.detail:
                w.panel(x,z+h,width+.2,.22,trim,.17)
        if m.detail:
            w.panel(x,z+h*(.63 if not i else .48),width,.095,sash,.2)
            if not ornate:
                w.box(x,z-.12,width+.27,.28,.13,shadow,.12)
                for dx in (-r,r):
                    w.panel(x+dx,z,.095,h-.25,iron,.18)
        if door:
            for dx in (-r+.06,0,r-.06):
                w.panel(x+dx,z,.115,h*.67,iron,.23)
            w.panel(x,z+.03,width,.22,iron,.24)
        return z,h

    def arcade(w,start,stop,counts):
        pier=1.26
        step=(stop-start-(len(counts)+1)*pier)/sum(counts)
        left=start
        for group,count in enumerate(counts+[0]):
            center=left+pier/2
            w.box(center,0,pier,.42,29.48,side,.14)
            for z in (.05,1.75,3.08,4.47,6.32,7.9,9.28,11.57,13.26,14.5,
                      16.3,18.17,20.43,22.6,24.23,25.48,26.6):
                if m.detail or z in (1.75,4.47,7.9,13.26,18.17,24.23):
                    w.panel(center,z,pier,.84 if z==.05 else .28,sand,.393)
            for z in (5.39,10.64,19.44,27.38):
                if m.detail:
                    w.box(center,z,pier+.14,.55,.39,shadow,.23)
                else:
                    w.panel(center,z,pier,.39,shadow,.42)
            w.box(center,29.48,pier+.19,.64,.24,ivory,.22)
            for j in range(4):
                t=j/2-1
                u=t+.5
                m.tri(w.pt(center,29.72,.52),w.pt(center+.71*u,30.13-.41*u*u,.52),
                      w.pt(center+.71*t,30.13-.41*t*t,.52),ivory)
            if not count:
                break
            left+=pier
            width=count*step
            mid=left+width/2
            for i in range(6):
                for j in range(count):
                    x=left+(j+.5)*step
                    z,h=opening(w,x,i,step-.42,True,i==0 and (group==1 or j==1))
                    if i==1 or (i==0 and group==0):
                        lip=z+h-(1.82 if i else 1.05)
                        def edge(d,y):
                            return [w.pt(x+t*(step-.46),y,d) for t in (-.5,.5)]
                        a,b=edge(1.59,lip)
                        c,d=edge(.16,z+h-.09)
                        m.quad(a,b,d,c,"ead5a7")
                        w.panel(x,lip-.22,step-.46,.22,"c6aa80",1.59)
                for j in range(1,count):
                    x=left+j*step
                    if m.detail:
                        w.box(x,z-.13,.33,.33,h+.4,ivory,.145)
                        for y in (z+.05,z+h-.43):
                            w.box(x,y,.45,.41,.2,sand,.19)
                    else:
                        w.panel(x,z-.13,.36,h+.4,ivory,.22)
                w.box(mid,floors[i+1]-.21,width,.48,.21,
                      sand if i in (0,2,4) else shadow,.18)
                if m.detail:
                    w.panel(mid,floors[i+1]-.49,width,.095,ivory,.22)
            w.box(mid,27.18,width,.56,1.41,side if count==2 else sand,.12)
            w.box(mid,28.59,width,.98,.32,ivory,.26)
            if count==2:
                m.tri(w.pt(left,28.91,.42),w.pt(left+width,28.91,.42),
                      w.pt(mid,30.02,.42),ivory)
            if m.detail:
                for j in range(count*2):
                    x=left+width*(j+.5)/(count*2)
                    w.box(x,27.62,.32,.54,.94,ivory,.38)
                    w.panel(x,27.73,.17,.47,shadow,.69)
            left+=width

    arcade(avenue,0,avenue.length,[4,2,4])
    arcade(prince,prince.length-10.17,prince.length,[3])
    for w,length,count in [(prince,prince.length-10.17,12),(crosby,crosby.length,10)]:
        for i in range(6):
            for j in range(count):
                x=length*(j+.5)/count
                entry=w is crosby and i==0 and 3<=j<=6
                opening(w,x,i,2.82 if entry else 1.48 if w is prince else 1.53,door=entry)
            if i>=2:
                if m.detail:
                    w.box(length/2,floors[i]-.08,length,.23,.15,shadow,.075)
                else:
                    w.panel(length/2,floors[i]-.08,length,.15,shadow,.08)
        w.box(length/2,27.18,length,.41,1.36,red)
        w.box(length/2,28.54,length,.92,.37,ivory,.19)
        if m.detail:
            for j in range(count*3):
                w.box(length*(j+.5)/(count*3),27.91,.43,.62,.61,sand,.19)
    crosby.box(16.8,4.63,13.44,2.1,.22,iron,.96)
    if m.detail:
        for j in range(14):
            crosby.box(10.69+.94*j,4.85,.81,1.75,.06,glass("96aaa9"),1)
    for w in m.walls(well):
        for i in range(1,6):
            for j in range(round(w.length/3)):
                opening(w,(j+.5)*w.length/round(w.length/3),i,1.3)

    party.box(30.57,27.18,61.14,.36,.73,side,-.18)
    for w in m.walls(well):
        w.box(w.length/2,27.18,w.length,.22,.42,zinc,-.11)
    rooftop(m)


def rooftop(m):
    # Western stair and tank base, registered to the corrected roof.
    m.prism([(-22.309,-.751),(-27.568,-.99),(-27.252,-6.718),(-21.994,-6.479)],
            27.18,32.9,side,zinc)
    m.prism([(-15.006,-3.953),(-20.337,-4.311),(-19.543,-14.626),(-14.246,-14.215)],
            27.18,32.6,shadow,deck)
    if m.detail:
        # Sheet metal work and vents above the western roof housings.
        for x,y,z in [(-24.7,-3.7,32.9),(-17.64,-6.35,32.6)]:
            m.box(x,y,z,2.5,1.15,.61,zinc,bottom=False)
            for j in range(6):
                m.box(x-1+j*.4,y,z+.61,.21,.9,.065,iron,bottom=False)
        for x in (-5,0,5):
            m.box(x,5.03,27.18,.54,1.36,.62,zinc,bottom=False)
        m.box(0,5.5,27.8,10.6,.49,.24,sand)
    x,y=-17.2,-11.55
    n=16 if m.detail else 10
    m.column(x,y,32.6,2.37,4.82,"997458",n,cap=False)
    m.column(x,y,37.42,2.37,.97,zinc,n,upper=.19)
    for z in (32.61,34.1,35.62,37.23):
        m.column(x,y,z,2.416,.12,iron,n,cap=False)
    m.box(19,0,27.18,8.2,5.4,3.7,red)
    m.prism([(14.75,-2.84),(23.25,-2.84),(23.25,2.84),(14.75,2.84)],
            30.88,32.8,metal("789891"),roof=[(17.4,-.1),(20.6,-.1),(20.6,.1),(17.4,.1)],bottom=True)
    for x,y,w,d in [(-12,9,30,4.3),(14,10.5,19,5.4),(16,-11,18,6.7),(-6,-12,8,3.6)]:
        m.box(x,y,27.18,w,d,.34,zinc,angle=.06,top=glass("515960"),bottom=False)
        if m.detail:
            for j in range(1,round(w/2)):
                dx=w*(j/round(w/2)-.5)
                m.box(x+dx*.9982,y+dx*.06,27.52,.095,d,.067,"aaa9a1",angle=.06,bottom=False)
            m.box(x,y,27.52,w,.11,.09,"aaa9a1",angle=.06,bottom=False)
    for x,y in [(-5,3),(0,3),(5,3),(-15,1),(-19,2),(26,-5),(25,5),(2,-9)]:
        m.box(x,y,27.18,3.3,2.8,1.37,zinc,top="d1cfc3")
        m.column(x,y,28.55,.96,.19,iron,10 if m.detail else 5)
        if m.detail:
            m.column(x,y,28.74,.38,.11,zinc,8)
