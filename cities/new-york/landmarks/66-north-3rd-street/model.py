"""The Rowan, Wythe end. Coordinates run from the lobby towards 62, then inland."""
from art import brick, metal, glass, window, pavers

PLACE = dict(name="The Rowan at 66 North 3rd Street", group="building",
             at=[-73.96329337, 40.71730457], angle=0, replace=[[0, 0, 2, 2]],
             frame=350, view=[3.6, 4.9, 10.5, 20.05, 44, -157])

W, D = 11.2, 26.6
clay = brick("a35c49")
steel = metal("29333c")
zinc = metal("53616b")
deck = pavers("c5b398")
sill = "d3c3ab"


def pt(s, d):
    # Interpolate the four city corners, retaining both different lot depths.
    u, v = s/W, d/D
    return tuple((a+(b-a)*u)*(1-v)+(c+(e-c)*u)*v for a,b,c,e in (
        (12.33924, 3.49265, -3.56826, -12.28611),
        (7.25399, 14.12656, -14.20507, -7.15558)))


def build(m):
    def block(a,b,c,d,z,t,color,cap=None,under=False):
        m.prism([pt(a,c),pt(b,c),pt(b,d),pt(a,d)], z,t,color,cap=cap,bottom=under)

    def wall(a,b,d):
        return m.wall(pt(a,d),pt(b,d))

    # The lobby is under the recessed outer bay. The store extends under the yard.
    block(0,W,0,D,0,4.3,clay,"847d72")
    ring = [(0,.86),(3.32,.86),(3.32,0),(W,0),(W,21.6),(0,21.6)]
    m.prism([pt(*p) for p in ring],4.3,17.86,clay,cap=deck)
    block(3.32,W,1.55,19.8,17.86,21.34,zinc,deck)
    block(0,3.32,5.1,19.8,17.86,21.34,clay,deck)
    block(.04,3.29,6.1,12.4,21.34,24.18,clay,"b6b2aa")
    block(.01,3.32,6.06,12.44,24.18,24.32,steel,"d4d2c8")

    def pane(f,x,z,w,h,kind=0, occupied=False):
        paint = (window if occupied else glass)(("587688","648593","527080")[kind])
        f.panel(x,z,w,h,steel,.04)
        f.panel(x,z+.09,w-.18,h-.18,paint,.085)
        if m.detail:
            f.box(x,z-.07,w+.1,.19,.075,sill,.055)
            f.box(x,z+h-.055,w,.16,.085,steel,.05)
        for dx in (-w*.31,0,w*.31):
            f.panel(x+dx,z+.08,.072,h-.16,steel,.131)
        f.panel(x,z+.72,w-.12,.075,steel,.14)
        for sign in (-1,1):
            for y in (1.22,1.73,2.24):
                if y<h-.12:
                    f.panel(x+sign*w*.405,z+y,w*.16,.055,steel,.137)
        if m.detail:
            for i in range(13 if z<17 else 0):
                f.panel(x+(i-6)*w/13,z+h+.045,w/13-.024,.205,"934d40",.032)

    def rail(a,b,c,d,z,back=False):
        # Posts, top rail and thin horizontal bars on three sides.
        y, end = (d,c) if back else (c,d)
        for i in range(1,8):
            h=z+i*.143
            block(a,b,y-.04,y+.04,h,h+.066,steel,under=True)
            for x in (a,b-.08):
                block(x,x+.08,min(y,end),max(y,end),h-.008,h+.058,steel,under=True)
        for x in (a+.05,(a+b)*.5,b-.05):
            block(x-.043,x+.043,y-.052,y+.052,z,z+1.04,steel)
        for x in (a+.05,b-.05):
            block(x-.045,x+.045,end-.045,end+.045,z,z+1.04,steel)

    outer, street, garden = wall(0,3.32,.86),wall(3.32,W,0),wall(W,0,21.6)
    for i in range(4):
        z=4.3+3.32*i
        pane(outer,1.7,z+.39,2.67,2.54,2,i==1)
        pane(street,1.91,z+.39,2.98,2.54,1)
        pane(street,5.76,z+.39,3.01,2.54,0,i==3)
        for j in range(3):
            pane(garden,1.89+3.7*j,z+.42,2.58,2.47,j,(i,j) in ((0,1),(2,0),(3,2)))
        if i:
            block(.12,6.04,-1.19,.93,z-.23,z,steel,"aaa69b",True)
            rail(.19,5.96,-1.11,.79,z)
            if m.detail:
                block(.21,5.96,-1.12,.81,z-.267,z-.22,"bfb6a7",under=True)
    for j in range(2):
        pane(wall(3.32,W,1.55),1.92+3.84*j,17.99,3.31,2.73,j,j==0)
    for j in range(3):
        pane(wall(W,0,19.8),1.9+3.69*j,18.09,2.72,2.54,j)
    pane(wall(0,3.32,5.1),1.64,18,1.36,2.31,2)
    rail(.09,3.21,.96,5.03,17.86)
    rail(3.44,11.09,.09,1.49,17.86)
    rail(.12,11.07,19.87,21.48,17.86,True)

    # Bronze-black lobby doors, blue shop mullions and framed transoms.
    front=wall(0,W,0)
    blue=metal("203e79")
    for x,w,color in ((1.8,2.46,steel),(7.27,6.87,blue)):
        front.panel(x,.02,w,3.83,color,.048)
        for dx,width in ((0,2.13),) if x<3 else ((-2.22,2.07),(0,2.03),(2.22,2.07)):
            front.panel(x+dx,.12,width,2.54,glass("364958" if x<3 else "508297"),.102)
            front.panel(x+dx,2.8,width,.85,glass("405560"),.101)
            if dx:
                for k in range(5):
                    front.panel(x+dx,3.25+k*.083,width,.048,color,.15)
            else:
                front.box(x,.08,.104,.18,2.62,color,.10)
                if m.detail:
                    for sign in (-1,1):
                        front.box(x+sign*.14,.72,.046,.13,.86,sill,.15)
        if m.detail:
            for sign in (-1,1):
                front.box(x+sign*(w/2-.05),.03,.12,.23,3.8,color,.085)
    front.box(7.27,3.34,2.31,.36,.49,blue,.17)
    front.box(10.33,3.05,.14,1.17,.72,blue,.55)
    front.box(1.76,3.56,3.02,1.84,.17,steel,.89)
    if m.detail:
        for x in (.49,3.02):
            front.box(x,3.39,.105,1.71,.17,zinc,.83)
        front.box(3.28,1.1,.24,.12,.55,steel,.05)
        front.panel(3.28,1.79,.15,.34,"efcb86",.08)
        for a,b in ((0,.48),(3.09,3.79),(10.8,W)):
            front.panel((a+b)/2,0,b-a,.47,zinc,.05)

    # Paved terrace with parapets, stair plant and grouped condenser housings.
    for a,b in ((0,.14),(W-.14,W)):
        block(a,b,5.1 if a==0 else 1.62,19.73,21.34,21.75,zinc,sill)
    for c in (1.55,19.66):
        block(3.32 if c<2 else .15,W-.15,c,c+.14,21.34,21.76,zinc,sill)
    block(7.28,W,9.1,11.42,21.34,22.02,"928d85","d2cfc5")
    for i in range(3):
        d=6.62+1.82*i
        block(.34,1.69,d,d+1.54,24.32,24.98,zinc,"dddcd0")
        block(1.85,2.97,d,d+1.3,24.32,24.79,"afa99c")
        m.column(*pt(1.01,d+.77),24.98,.49,.065,steel,12)
        m.column(*pt(1.01,d+.77),25.045,.15,.04,zinc,8)
        if m.detail:
            for k in range(4):
                block(1.97,2.85,d+.19+.26*k,d+.28+.26*k,24.79,24.84,steel)
    for i in range(6):
        block(7.51,10.88,9.29+i*.34,9.34+i*.34,22.02,22.07,zinc)
    for i in range(3):
        block(4.7,6.46,4+i*.72,4.58+i*.72,21.34,21.58,"d7cfc0")
