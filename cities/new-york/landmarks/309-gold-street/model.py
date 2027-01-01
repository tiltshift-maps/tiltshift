"""BKLYN AIR. Local X follows the long glass spine toward Prince Street."""
from art import glass, metal, room_window, water

PLACE = dict(name="BKLYN AIR", at=[-73.982804, 40.69502799], angle=-3.45,
             group="building", replace=[[0, 0, 4, 4]],
             view=[-4, 0, 58, 17.84, 61, 42])

# NYC BUILDING, starting at the SE corner and going counterclockwise
BASE = [(23.791,-16.077),(22.494,15.232),(-29.212,14.107),(-29.135,3.853),
        (-20.306,4.305),(-20.308,-10.121),(-19.911,-11.88),(-18.825,-13.778),
        (-17.54,-14.973),(-16.375,-15.694),(-15.247,-16.117),(-11.71,-15.974)]
SOUTH = [(-15.36,-3.91),(-15.38,-9.60),(-15.21,-10.28),(-14.54,-11.13),
         (-13.51,-11.49),(6.59,-11.49),(7.39,-11.31),(8.41,-10.55),
         (8.92,-9.39),(8.92,-3.91)]
NORTH = [(1,4.29),(1,9.92),(.55,10.89),(-.04,11.36),(-.75,11.56),
         (-12.21,11.56),(-13,11.20),(-14.01,10.33),(-14.4,9.55),(-14.4,4.29)]
SPINE = [(-20.306,-3.91),(9.71,-3.91),(9.71,4.29),(-20.306,4.29)]

cream = "e8dec9"
frame = metal("33434f")
blue = glass("527789")
deck = "c9c2b3"
shop = glass("354f59")


def podium(m):
    m.prism(BASE, -.6, 9, "ddd7ca", cap=deck)
    for i, w in enumerate(m.walls(BASE)):
        L = w.length
        if 5 <= i <= 9:
            # Continuous curved storefront
            w.panel(L/2, .25, L, 7.7, shop)
            w.panel(L/2, 3.54, L, .87, frame, .08)
            if m.detail:
                w.panel(.06, .2, .12, 7.8, frame, .1)
            continue
        if i == 4:
            door = 4.1
            w.panel(door, 0, 8.18, 9, frame)
            w.panel(door, .05, 6.55, 8.32, shop, .10)
            w.box(door, 3.38, 6.55, 2.24, .23, metal("9fadb2"), .99)
            for k in range(-2, 3):
                w.panel(door+1.27*k, 0, .13, 8.38, frame, .16)
            w.panel(door, 0, 2.39, 3.15, glass("836b53"), .19)
            if m.detail:
                w.panel(door, 0, .12, 3.15, frame, .24)
                for x in (-3,3):
                    w.box(door+x, 0, .3, .34, 8.72, frame, .24)
            start, n = 8.2, 2
        else:
            start, n = 0, {0:7, 1:12, 2:2, 3:2, 10:1, 11:8}[i]
        step = (L-start)/n
        for k in range(n):
            x = start+(k+.5)*step
            garage = (i,k) in [(11,5),(0,1)]
            width = step*(.96 if garage else .67)
            w.panel(x, .08, width, 3.48, "23303a" if garage else shop)
            w.panel(x, 4.23, step*.62, 3.66, shop)
            if m.detail:
                w.panel(x, 4.25, .09, 3.62, frame, .09)
                if not garage:
                    w.panel(x, .1, .11, 3.45, frame, .09)
                    w.panel(x, 2.77, width, .13, frame, .1)
    # Garden terrace on the Prince Street side
    if m.detail:
        for i in (0,1,2,11):
            w = m.walls(BASE)[i]
            w.box(w.length/2, 9, w.length, .19, .58, cream, -.13)
        for y in (-12,-6,0,6,12):
            m.box(21.25,y,9,1.4,4,.52,"968772")
            m.box(21.25,y,9.52,1.21,3.85,.47,"658064")
        for i in range(6):
            for j in range(6):
                if (i+j)%2:
                    m.box(16+i,-12+j,9,1,1,.06,"797c7c",bottom=False)
        for y in (-3,2,7):
            m.box(17,y,9,2,.83,.41,"f1ebd9")
        m.box(11.6,1,9,3.2,10,2.1,"968f81",top="afa99f")


def build(m):
    podium(m)
    m.prism(SPINE,9,114.9,blue,cap="52585b")
    m.prism(SOUTH,9,109.6,blue,cap="e1d9c8")
    m.prism(NORTH,9,110.4,blue,cap=deck)
    pitch = (109.6-9)/33

    def facade(a,b,count,stone=False,corner=False):
        w = m.wall(a,b)
        length = w.length
        if stone:
            w.panel(length/2,9,length,pitch*29,cream,.038)
        for floor in range(33):
            z = 9+floor*pitch
            solid = stone and floor < 29
            if not solid and (m.detail or (not corner and length > 2.1)):
                w.panel(length/2,z,length,.39,frame,.095)
            bays = count if solid or corner else max(count, round(length/2.45))
            step = length/bays
            for k in range(bays):
                s = (k+.5)*step
                pane = room_window("648499" if solid else "6892a6",*w.pt(s,z))
                if solid:
                    w.panel(s,z+.68,step*.69,1.94,pane,.093)
                    if m.detail:
                        w.panel(s,z+.24,step*.34,.27,"8b857c",.1)
                        w.panel(s,z+.69,.085,1.92,frame,.16)
                elif m.detail or pane.kind == 67:
                    w.panel(s,z+.43,step-.23,pitch-.49,pane,.072)
        if m.detail:
            bottom = 9+pitch*29 if stone else 9
            divisions = bays*(2 if step>2.1 else 1)
            for k in range(divisions):
                w.panel((k+.5)*length/divisions,bottom,.088,109.6-bottom,frame,.137)

    for wing in (SOUTH,NORTH):
        for i,(a,b) in enumerate(zip(wing,wing[1:])):
            if i == 4:
                facade(a,b,4 if wing is SOUTH else 2,True)
            elif i in (0,8):
                if wing is SOUTH:
                    # Glazing turns the corner before the pale return.
                    mid = m.wall(a,b).xy(3.45 if i == 0 else 2.02)
                    facade(a,mid,1,i == 0)
                    facade(mid,b,1,i == 8)
                else:
                    facade(a,b,2)
            else:
                facade(a,b,1,corner=True)
    for a,b,n in [(SPINE[0],SOUTH[0],2),(SOUTH[-1],SPINE[1],1),
                  (SPINE[1],SPINE[2],3),(SPINE[2],NORTH[0],3),
                  (NORTH[-1],SPINE[3],2),(SPINE[3],SPINE[0],3)]:
        facade(a,b,n)

    # Two-storey amenity pavilion, oblique glass screen high at Gold
    for w in m.walls(SPINE):
        L = w.length
        def peak(s):
            return 121.2-(w.xy(s)[0]+20.306)*2.9/30.016
        def strip(lo,hi,paint,out):
            m.quad(w.pt(0,lo(0),out), w.pt(L,lo(L),out),
                   w.pt(L,hi(L),out), w.pt(0,hi(0),out),paint)
        strip(lambda s:114.9,peak,glass("547b90"),0)
        strip(lambda s:peak(s)-.22,peak,frame,.06)
        for z in (109.6,112.45,115.39):
            w.panel(L/2,z,L,.21,frame,.08)
        n = round(L/1.45)
        for i in range(n):
            x = (i+.5)*L/n
            w.panel(x,109.6,.105,peak(x)-109.8,frame,.11)
    m.box(-6.52,.2,114.9,9.2,6.3,5.2,"8d9192",top="b7b7b2")
    for x,y,r in [(-17,-.42,1.5),(-14.3,1,1.42)]:
        m.column(x,y,114.9,r,4.62,"927760",12)
        m.column(x,y,119.52,r+.08,.68,"ba9e79",12,upper=.15)
    for x in (1,5.8):
        m.box(x,.5,114.9,3,4,1.72,"bcbdb9")
        if m.detail:
            for y in (-.48,1.48):
                m.column(x,y,116.62,.73,.16,frame,10)
    m.box(-5.8,-7.7,109.6,15.9,4.65,.31,"f9f4e6")
    m.box(-5.8,-7.7,109.91,15.2,4,.055,water("52b6c9"))
    for w in m.walls(SOUTH)[:-1]:
        w.panel(w.length/2,109.6,w.length,.84,glass("87aab3"))
        w.panel(w.length/2,110.44,w.length,.095,frame)
