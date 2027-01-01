"""Hanan & Son. X runs along Front, Y up Bridge toward Water."""
from art import brick, glass, metal, rectangle, room_window

outline = [(-35.304,-30.477),(31.36,-30.477),(31.357,30.521),(-35.307,30.521),
           (-35.242,15.347),(-26.711,15.319),(-26.816,-14.94),(-35.357,-14.902)]
PLACE = dict(name="220 Water Street", at=[-73.98516879,40.70272749],
             angle=-2.7, group="building", view=[3,4,11,18.59,39,-126], frame=420,
             replace=[[0,0,6,6]],
             buildingCut=[[outline[4],(-34.98,15.35),(-34.98,30.48),outline[3]]])

red = brick("ae6149")
iron = metal("303637")
stone = "c6ad94"
roof = "d6d2c6"


def opening(m, wall, s, z, width, height, arch, index):
    pane = room_window(("49616b","526b74","41555f")[index % 3], *wall.pt(s,z))
    if not m.detail:
        wall.panel(s,z,width,height,pane,.06)
        if not arch:
            wall.panel(s,z+height,width+.18,.26,stone,.08)
        return
    # Shallow segment above the squared metal sash
    wall.panel(s,z,width,height,iron,.065)
    if arch:
        r = width/2
        p = wall.pt
        for i in range(4):
            a,b = i*.5-1,i*.5-.5
            h,k = .21*(1-a*a),.21*(1-b*b)
            m.quad(p(s+r*a,z+height,.07),p(s+r*b,z+height,.07),
                   p(s+r*b,z+height+k,.07),p(s+r*a,z+height+h,.07),iron)
            m.quad(p(s+r*a,z+height+h,.08),p(s+r*b,z+height+k,.08),
                   p(s+r*b,z+height+k+.18,.08),p(s+r*a,z+height+h+.18,.08),"934938")
    else:
        wall.panel(s,z+height,width+.24,.33,stone,.11)
    wall.panel(s,z+.09,width-.18,height-.18,pane,.105)
    wall.panel(s,z-.11,width+.12,.14,"837669" if arch else stone,.14)
    wall.panel(s,z,.095,height,iron,.15)
    for j in (1,2):
        wall.panel(s,z+height*j/3,width,.065,iron,.15)
    if arch and width>1.8:
        for side in (-1,1):
            wall.panel(s+side*width*.25,z,.044,height,iron,.15)


def streets(m, w, face):
    bridge = face==1
    front = face==0
    # Distances on the long elevations counted from the Bridge corner.
    def place(d):
        return w.length-d if front else d

    for i in range(19 if bridge else 23):
        arch = bridge or i<9
        if bridge:
            d = 1.52 if i==0 else w.length-1.52 if i==18 else 3.84+(i-1)*3.33
            width = 1.09 if i in (0,18) else 2.3
        elif arch:
            d,width = 2.18+3.35*i,2.32
        else:
            j=i-9
            d,width = 32.15+j*2.52+(.17 if j%2 else -.17),1.81
        s=place(d)
        if arch and m.detail:
            if bridge and i<18:
                edge = 2.44 if i==0 else 58.55 if i==17 else d+1.665
            else:
                edge = d+1.675
            if not bridge or i<18:
                w.box(place(edge),0,.62,.19,20.7,red,.095)
                for k in range(4):
                    w.panel(place(edge),6.57+4.48*k,.135,.135,"573b32",.23)
        for floor in range(5):
            z,h = (3.72+4.48*(floor-1),3.14) if floor else (.38,2.04)
            if not floor:
                if front and i<2:
                    continue
                if not bridge and i in (8,9):
                    z,h=.08,3.08
                elif face==2 and i in (10,11):
                    if i==10:
                        w.panel(s+1.1,.04,4.42,3.1,iron,.12)
                        if m.detail:
                            for k in range(9):
                                w.panel(s+1.1,.2+k*.32,4.4,.075,"676459",.18)
                    continue
                elif bridge:
                    h+=.65*d/w.length
                elif face==2:
                    h+=.62
            if floor==1 and front and i<2:
                z,h=2.12,4.74
            opening(m,w,s,z,width,h,arch,i+floor*2)
    if not bridge:
        s=place(30.5)
        w.box(s,3.36,7.9,2.58,.22,metal("83776a"),1.26)
        if m.detail:
            for dx in (-3.55,0,3.55):
                m.beam(w.pt(s+dx,3.56,2.44),w.pt(s+dx,7.32,.1),.045,iron)
            w.box(s,3.29,7.98,.14,.17,stone,2.52)
    mid=w.length/2
    w.box(mid,20.86,w.length,.38,.47,brick("944f3c"))
    w.box(mid,21.39,w.length,.58,.31,red)
    w.box(mid,21.7,w.length,.64,.1,iron)
    if m.detail:
        for i in range(round(w.length/.53)):
            w.panel(.28+i*.53,20.55,.19,.35,"703c31",.21)


def lightwell(m):
    court=rectangle(4.1,.3,11.8,29.8)[::-1]
    m.cap(outline,21.4,roof,[court])
    m.cap(court[::-1],12,"837b70")
    m.sides(court,12,court,21.4,brick("944f40"))
    for w in m.walls(court):
        n=9 if w.length>15 else 3
        for i in range(n):
            for z in (12.68,17.16):
                opening(m,w,(i+.5)*w.length/n,z,2.02,3.14,w.a[0]>5,i)
    # Ridge glazing down into lobby
    m.box(4.1,.3,12,5.5,22,.49,iron)
    for side in (-1,1):
        x=4.1+side*2.75
        line=[(4.1,-10.7,13.55),(x,-10.7,12.49),(x,11.3,12.49),(4.1,11.3,13.55)]
        m.quad(*(line if side==1 else line[::-1]),glass("67818a"))
        if m.detail:
            for i in range(13):
                y=-10.7+22*i/12
                m.beam((4.1,y,13.6),(x,y,12.54),.072,stone,4)
    for y in (-10.7,11.3):
        m.tri((1.35,y,12.49),(6.85,y,12.49),(4.1,y,13.55),iron)
    m.box(4.1,.3,13.55,.17,22,.11,stone)


def rooftop(m):
    for x,y,b,d,h in [(1.33,-21.7,8.05,9.88,26.4),(15.6,-16.3,6,3.45,24.3),
                      (-8.1,12.66,8.14,5.56,24.8),(-10.65,16.87,2.93,2.86,24.8),
                      (-8.8,12.66,3,5.56,27.1),(-33.12,22.94,4,3.08,25.4)]:
        base = 24.8 if h==27.1 else 21.4
        m.box(x,y,base,b,d,h-base,red,top="b6b2a9",bottom=False)
        if m.detail:
            m.box(x,y,h-.14,b+.18,d+.18,.16,iron,top=roof)
            m.box(x,y-d/2,h-1.85,b*.48,.12,1.18,iron)
    # Banded brick stack just inside the south end of the court
    m.box(.04,-13.4,12,2.5,2.4,13,red)
    m.column(.04,-13.4,25,1.06,10.3,brick("ae7355"),16,upper=.89,cap="473c32")
    if m.detail:
        for i in range(5):
            m.column(.04,-13.4,26.8+i*2,1.07-i*.03,.09,iron,16)
    for x,y,n,k in [(-30,-26,8,3),(-24,-20,4,3),(-24,-9,3,11),(-1,17,4,7)]:
        m.box(x+n-1,y+k-1,21.41,n*2,k*2,.62,metal("887f77"),top="696965")
        if m.detail:
            for i in range(n):
                for j in range(k):
                    a,b=x+2*i,y+2*j
                    m.box(a,b,22.03,1.78,1.74,.46,"b2aea4",bottom=False)
                    m.cap(rectangle(a,b,1.19,1.21),22.51,iron)
    if m.detail:
        for i in range(3):
            m.column(-1+i*1.25,-24.5,26.42,.22,.87,iron,8)
            m.column(-1+i*1.25,-24.5,27.29,.32,.14,stone,8)
        for x in (-1.55,9.75):
            m.box(x,.3,21.41,.08,29.8,.86,"88847c",bottom=False)
            m.box(x,.3,22.27,.16,29.8,.08,iron)
        for i in range(8):
            m.box(20.9,18-i*3.77,21.41,1.85,.18,.13,"aea99f")
    for i in range(7):
        m.box(15,-12+i*5,21.41,1.62,1.64,.47,"aaa393",top=glass("647077"))
    m.box(-19,24.91,21.42,26,9,.12,"c2aa8f")
    if m.detail:
        for i in range(6):
            x=-30+3.8*i
            m.box(x,27,21.55,1.55,1.52,.72,"766457",top="e4d7b9")
            for dy in (-1.18,1.18):
                m.box(x,27+dy,21.55,1.64,.49,.45,"a05c44")
        for x,y,b,d in [(25,2,.36,50),(13,26,24,.36),(16,-23,18,.36),
                        (20,5,.28,34),(13,22,14,.28),(-14,-16,20,.28),
                        (-12,-5,.28,29),(-3,0,.32,30)]:
            m.box(x,y,21.41,b,d,.17,"888580")


def build(m):
    m.sides(outline,0,outline,21.4,red)
    for i,w in enumerate(m.walls(outline)):
        if i<3:
            streets(m,w,i)
        elif 4<=i<=6:
            n=11 if i==5 else 3
            for j in range(n):
                for k in range(5):
                    opening(m,w,(j+.5)*w.length/n,.5 if k==0 else 3.72+(k-1)*4.48,
                            1.72,2.1 if k==0 else 3.14,False,j+k)
    lightwell(m)
    rooftop(m)
