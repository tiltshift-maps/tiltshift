"""One University Place. X follows Waverly, Y runs uptown."""
from art import ashlar, brick, glass, metal, rectangle, room_window, standing_seam

PLACE = dict(name="1 University Place", at=[-73.99506229, 40.7307081],
             angle=-32.73, group="building", replace=[[0, 0, 3, 3]],
             view=[-5, -2, 36, 18.42, 56, 107], detail=50)

W, S, E, N = -22.899, -13.59, 19.776, 17.969
court = [(3.054,10.94),(3.054,1.639),(-7.847,1.639),(-7.847,10.867)]
brickwork = brick("897568")
roof = "b6ab9b"
stone = ashlar("d7c5a6")
iron = metal("383c40")
edge = "ad9478"


def build(m):
    # Successive contours retain the small eastern shelf and the reentrant court.
    rear = [(-.268,N),(-.268,10.94)] + court
    def tier(front, back, z, top, color=brickwork, cap=roof):
        m.prism(front + back, z, top, color, cap=cap)

    low = [(W,S),(E,S),(E,N)]
    tier(low, rear+[(W,10.867)], 0, 4.5, ashlar("ae9070"), False)
    tier(low, rear+[(W,10.867)], 4.5, 24.2)
    back = rear+[(W,10.867)]
    tier([(W,S),(E,S),(E,2.45),(16.06,2.45),(16.06,N)], back,24.2,47.2)
    tier([(W,S),(E,S),(E,2.45),(16.06,2.45),(16.06,5.26),(14.8,5.26),(14.8,N)],
         back,47.2,47.4)
    shoulders = [(11.52,-11.03),(11.52,S),(E,S),(E,.66),(14.8,.66),(14.8,N)]
    tier([(W,S),(-14.92,S),(-14.92,-11.03)]+shoulders,back,47.4,48.3)
    tier([(W,S),(-14.92,S),(-14.92,-11.03)]+shoulders,
         rear+[(W,10.867),(W,6.8),(-22,6.8),(-22,-7.78),(W,-7.78)],48.3,53.8)
    upper = [(E,.66),(14.8,.66),(14.8,N)]
    tier([(-21.04,-8.92),(-19.42,-8.92),(-19.42,-10.05),(-7.66,-10.05),
          (-7.66,-11.03),(4.22,-11.03),(4.22,-10.38),(E,-10.38)]+upper,
         rear+[(-21.04,10.867)],53.8,59.8)
    high = [(-21.04,-5.57),(-19.92,-5.57),(-19.92,-7.68),(-18.52,-8.71),
            (-10.22,-8.71),(-10.22,-10.05),(-7.66,-10.05),(-7.66,-11.03),
            (4.22,-11.03),(4.22,-10.38),(6.89,-10.38),(6.89,-8.93),(E,-8.93)]+upper
    tier(high,rear+[(-21.04,10.867)],59.8,60.5)
    tier(high,rear+[(-19.92,10.867),(-19.92,3.77),(-21.04,3.77)],60.5,62.9)
    tier(high,rear[:-1]+[(-9.64,1.66),(-9.64,10.867),
                         (-19.92,10.867),(-19.92,3.77),(-21.04,3.77)],62.9,63.4)
    tier([(-18.56,-7.9),(-8.3,-7.9),(-8.3,-9.35),(5.24,-9.35),(5.24,-7.41),
          (14.63,-7.41),(14.63,-6.18),(E,-6.18),(E,.66),(13.54,.66),(13.54,N)],
         [(3.054,N),(3.054,1.639),(-9.64,1.639),(-9.64,10.867),(-18.56,10.867)],63.4,66.9)

    # L-shaped service rooms on the eastern roof and the enclosed tank belfry.
    m.prism([(-1.44,-3.47),(6.5,-3.47),(6.5,-5.21),(9.58,-5.21),(9.58,.04),
             (6.27,.04),(6.27,1.61),(-1.44,1.61)],66.9,71.4,brick("78685e"),cap="787878")
    m.prism([(10.74,-3.8),(12.52,-3.8),(12.52,-2.07),(13.53,-2.07),
             (13.53,5.34),(10.74,5.34)],66.9,69.8,brickwork,cap="908780")
    m.box(7.6,11.8,66.9,.8,3.1,.85,"958e88")
    if m.detail:
        for x in (0,2,4):
            m.box(x,-1,71.4,1.52,2.3,.44,metal("989997"))
            m.column(x,-1,71.84,.54,.12,iron,8)
        for x in (11.5,12.7):
            m.box(x,2,69.8,.76,1.4,.5,"74695e")

    tower = rectangle(-13.43,-3.12,10.26,9.56)
    m.prism(tower,66.9,79.65,brick("988474"),cap=False)
    m.box(-13.43,-3.12,79.65,10.67,9.97,.4,edge)
    m.prism(rectangle(-13.43,-3.12,10.69,10),80.05,81.5,standing_seam("585958"),
            roof=rectangle(-13.43,-3.12,.48,.48))
    for w in m.walls(tower):
        L = w.length
        for s in (L*.29,L*.71):
            pane_width = 2.27
            w.panel(s,68.05,pane_width,2.61,"665952",.056)
            if m.detail:
                for j in range(6):
                    w.panel(s,68.24+j*.4,pane_width,.12,edge,.12)
        w.box(L/2,72.34,L,.36,.34,stone)
        for k in (-1,0,1):
            s = L/2+2.38*k
            if m.detail:
                w.arch(s,72.7,2.18,4.88,stone,.055)
            w.arch(s,72.7,1.72,4.61,"29262a",.12,8 if m.detail else 4)
            if m.detail:
                w.panel(s,72.72,1.5,.64,iron,.15)
        if m.detail:
            for k in (-1,1):
                w.box(L/2+k*1.19,72.68,.41,.44,3.81,stone)
                w.box(L/2+k*1.19,76.49,.64,.56,.25,edge)
            w.panel(L/2,78.94,L,.29,edge,.07)

    # Narrow coping lips stop short of party lines.
    for x,y,length,z in [(-1.72,-11.03,26.4,53.8),(-13.54,-10.05,11.76,59.8),
                         (12,-10.38,15.2,59.8),(-1.72,-11.03,11.88,63.4),
                         (-1.53,-9.35,13.54,66.9),(9.93,-7.41,9.38,66.9)]:
        m.box(x,y,z-.25,length,.43,.31,edge)
    if m.detail:
        for x,y,length,z in [(-22,-.49,14.58,53.8),(-21.04,2.6,16.4,60.5),
                             (-18.56,6.26,9.16,66.9)]:
            m.box(x,y,z-.31,.44,length,.37,stone)

    def pane(w,s,z,b,h,accent=False):
        assert b>.35 and h>.45 and b/2 < s < w.length-b/2
        tint = room_window("435764" if int(3*s+z)%3 else "536773",*w.pt(s,z))
        if m.detail:
            w.panel(s,z-.09,b+.18,h+.21,"443e3a",.04)
        w.panel(s,z,b,h,tint,.092)
        if m.detail and accent:
            w.panel(s,z+h*.66,b,.08,iron,.15)
            w.panel(s,z-.13,b+.26,.11,edge,.155)
            if b>1.7:
                for k in (-1,1):
                    w.panel(s+k*b*.19,z,.095,h,iron,.19)
            elif int(s*7+z*3)%7==0:
                w.box(s,z,.79,.52,.44,"c4bdad",.24)
                w.panel(s,z+.08,.6,.27,"706d67",.55)

    def balcony(w,s,z):
        # Bowed slab with a continuous folded iron guard at map scale.
        arc = [(-1.99,0),(-1.73,.78),(0,1.17),(1.73,.78),(1.99,0)]
        m.prism([w.xy(s+x,d) for x,d in arc],z-.18,z,edge,bottom=True)
        for (x,d),(y,e) in zip(arc,arc[1:]):
            rail = m.wall(w.xy(s+x,d),w.xy(s+y,e))
            L = rail.length
            rail.panel(L/2,z,L,1,iron,0)
            if m.detail:
                rail.box(L/2,z+.96,L,.095,.1,"726957")
                for k in range(3):
                    rail.panel(L*(k+.5)/3,z,.066,.96,"968775",.055)
        if m.detail:
            for k in (-1,1):
                w.box(s+k*1.24,z-.52,.24,.72,.34,edge,.33)

    south = m.wall((W,S),(E,S))
    west = m.wall((W,10.867),(W,S))
    for w in (south,west):
        long = w is south
        L = w.length
        centers = [5.5,16.65,26.02,37.17] if long else [6.12,15.96]
        singles = ([1.7,8.7,10.6,12.5,19.84,22.83,30.17,32.07,33.97,40.97]
                   if long else [1.66,3.22,9.24,11.14,12.99,19.06,20.94,22.84])
        for f in range(15):
            z = 5.06+2.84*f
            for s in singles:
                pane(w,s,z,1.16,1.88,True)
            for s in centers:
                pane(w,s,z-.14,3.24,2.1,True)
                if f in (2,4,6,8,10):
                    balcony(w,s,z-.31)
        for z,h,d,col in [(4.32,.18,.4,stone),(7.25,.24,.32,edge),
                          (38.43,.14,.28,edge),(46.76,.42,.97,stone),(47.18,.22,1.34,edge)]:
            w.box(L/2,z,L,d,h,col)
        if m.detail:
            for i in range(int(L)):
                w.box(i+.5,46.31,.39,.84,.45,edge)
                w.panel(i+.5,6.88,.35,.29,stone,.07)
        # Paired stone surrounds over the two outer bays of each elevation.
        for s in ([2.24,6.1,L-6.1,L-2.24] if long else [1.99,L-2.24]):
            for z in (47.87,50.58):
                pane(w,s,z,1.83,1.76,True)
            for k in (-1,1):
                w.box(s+1.32*k,47.4,.39,.52,5.35,stone)
                if m.detail:
                    w.box(s+1.32*k,52.75,.64,.68,.26,edge)
            w.box(s,53.12,3.42,.77,.37,stone)
            if m.detail:
                w.panel(s,52.49,1.83,.42,edge,.12)
        # Separate glazed shop bays under sloping cloth awnings.
        count = 10 if long else 6
        step = L/count
        for i in range(count):
            s = (i+.5)*step
            lobby = not long and i==2
            b = step-.54
            pane(w,s,.18,b,3.83)
            col = ("232932" if i<3 else "733541" if i<6 else "414247") if long else (
                "257255" if lobby else "963f38" if i<2 else "252831")
            if lobby:
                w.box(s,3.02,b+.36,3.9,.47,col,1.88)
                for k in (-1,1):
                    w.box(s+k*(b/2-.1),0,.1,.1,3.02,iron,3.6)
                    w.box(s+k*(b/2+.09),0,.26,.54,4.23,stone)
            else:
                m.quad(w.pt(s-b/2,3.07,1),w.pt(s+b/2,3.07,1),
                       w.pt(s+b/2,4.18),w.pt(s-b/2,4.18),col)
                w.panel(s,2.87,b,.2,col,1)
            if m.detail:
                for k in (-1,1):
                    w.panel(s+k*b*.23,.18,.12,2.61,iron,.18)
                w.panel(s,2.41,b,.18,iron,.22)

    # Windows follow the returns, stopping above adjoining survey roofs.
    def rows(a,b,n,base,count,pitch=2.84,width=1.24):
        wall = m.wall(a,b)
        step = wall.length/n
        for i in range(n):
            for f in range(count):
                pane(wall,(i+.5)*step,base+f*pitch,min(width,step-.52),1.83)

    rows((-14.92,-11.03),(11.52,-11.03),10,47.96,2,3)
    rows((-7.66,-11.03),(4.22,-11.03),5,54.46,3)
    rows((-19.42,-10.05),(-7.66,-10.05),4,54.46,2)
    rows((4.22,-10.38),(E,-10.38),6,54.46,2)
    rows((-21.04,10.867),(-21.04,-5.57),6,54.46,2)
    rows((-22,6.8),(-22,-7.78),6,48.84,2)
    rows((-8.3,-9.35),(5.24,-9.35),5,64.15,1)
    rows((5.24,-7.41),(14.63,-7.41),3,64.15,1)
    rows((-18.56,10.867),(-18.56,1.66),3,64.15,1)
    rows((-7.847,10.867),(W,10.867),6,31,8)
    rows((-7.847,1.639),(-7.847,10.867),3,5,20)
    rows((3.054,1.639),(-7.847,1.639),4,5,20)
    rows((3.054,10.94),(3.054,1.639),3,5,21)
    rows((14.8,N),(-.268,N),6,31,11)
    rows((16.06,2.45),(16.06,N),5,25,8)
    rows((14.8,.66),(14.8,N),6,48,5)
    rows((13.54,.66),(13.54,N),5,64,1)
    rows((E,S),(E,.66),5,41,4)
    rows((E,-10.38),(E,.66),4,54.46,2)
    rows((E,-8.93),(E,.66),3,60.49,1)
    rows((E,-6.18),(E,.66),2,64.15,1)
