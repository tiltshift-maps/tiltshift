from math import cos, sin, pi
from art import ashlar, brick, metal, room_window, glass

PLACE = dict(name="9–11 East 16th Street", group="building",
             at=[-73.99167201, 40.73716628], angle=-28.91,
             view=[0, -11.8, 12, 20.18, 30, 26], frame=398,
             replace=[[0, 0, 3, 3]])

F = -12.056
ivory = "eedbc1"
clay = "cd9e75"
umber = "916348"
iron = metal("473a36")
sash = "382f2e"
bays = (-5.52, -1.95, 1.95, 5.52)


def build(m):
    fine = m.detail
    box = m.box
    box(0, 0, 0, 15.65, 24.112, 25.8, brick("916858"), top="796760")
    box(0, F-.02, 0, 15.63, .08, 25.76, brick("d2c7b9"))
    front = F-.06

    def band(x, z, w, h, depth, color):
        assert min(w, h, depth) > 0
        box(x, front-depth/2, z, w, depth, h, color)

    def panel(x, z, w, h, color, out=.08, rear=False):
        assert min(w, h) > 0
        y = -F+out if rear else front-out
        l, r = x-w/2, x+w/2
        if rear:
            l, r = r, l
        m.quad((l,y,z), (r,y,z), (r,y,z+h), (l,y,z+h), color)

    def shaft(x, z, h, r, color, cap):
        if fine:
            m.column(x, front-.12, z, r, h, color, 10, cap=False)
            m.column(x, front-.12, z+h-.32, r*1.04, .32, cap, 10, upper=r*1.38)
            m.column(x, front-.12, z, r*1.18, .14, cap, 10)
        else:
            band(x,z,r*2,h,.26,color)

    # Dark metal shopfront, two side doors and three heavy piers.
    for x in (-7.18, 0, 7.18):
        band(x,0,1.23,3.24,.4,ashlar("c8b69f"))
        band(x,3.24,1.27,.79,.47,iron)
        if fine:
            band(x,3.14,1.29,.1,.46,ivory)
            for dx in (-.39,0,.39):
                m.ellipsoid(x+dx,front-.46,3.65,.19,.105,.24,"806759",8,4)
    for sign in (-1,1):
        shaft(sign*5.16,0,4.03,.19,ivory,iron)
        for x,w in ((sign*5.96,1.2),(sign*2.79,4.34)):
            band(x,0,w,4.03,.09,iron)
            panel(x,.42,w-.18,2.84,room_window("405358",x,F,.42),.12)
            if fine:
                for i in range(1,4):
                    panel(x,3.3+i*.15,w-.09,.045,"746c62",.13)
                for dx in ((-.82,.82) if w>2 else (.31,)):
                    band(x+dx,.42,.075,2.84,.155,sash)
                panel(x,2.65,w-.12,.09,sash,.17)

    # Twin framed windows with paired tripartite lights.
    band(0,4.03,15.62,4.42,.07,ashlar("ddc9ae"))
    for x in (-3.8,3.8):
        for side in (-1,1):
            u = x+side*1.59
            panel(u,4.73,2.96,2.97,room_window("56656a",u,F,4.73),.11)
            for dx in (-.68,.68):
                panel(u+dx,4.73,.085,2.97,iron,.15)
            panel(u,6.93,2.96,.098,iron,.17)
            band(x+side*3.39,4.47,.47,3.5,.32,ivory)
            if fine:
                band(x+side*3.39,4.47,.19,3.5,.36,clay)
        shaft(x,4.47,3.5,.15,iron,umber)
        for z in (4.23,7.97):
            band(x,z,7.25,.24,.34,ivory)
            if fine:
                band(x,z+.06,7.18,.11,.39,umber)
        for z in (4.47,7.7):
            band(x,z,6.31,.26,.28,ivory)

    # Paired sashes below the four high arcades, then the attic arcade.
    def arch(x,z,r,rise):
        count = 12 if fine else 6
        def point(i,scale,out):
            a = i*pi/count
            return x+r*scale*cos(a), front-out, z+rise*scale*sin(a)
        for i in range(count):
            m.tri((x,front-.1,z),point(i,.91,.1),point(i+1,.91,.1),pane)
            for inner,outer,d,col in ((.91,1,.13,iron),(1,1.15,.21,clay)):
                m.quad(point(i,inner,d),point(i,outer,d),point(i+1,outer,d),point(i+1,inner,d),col)
            if fine:
                m.quad(point(i,1.15,.21),point(i,1.15,0),point(i+1,1.15,0),point(i+1,1.15,.21),ivory)
                m.quad(point(i,1,.21),point(i+1,1,.21),point(i+1,1,.13),point(i,1,.13),umber)
                if i%2==0:
                    m.wire(point(i,1.08,.22),point(i+1,1.08,.22),.035,ivory)

    for i,x in enumerate(bays):
        for j,(z,h) in enumerate(((8.62,2.52),(12.38,2.36),(15.53,2.35),
                                  (18.68,1.24),(22.14,1.34))):
            pane = room_window(("576772","485866","637480")[(i+j)%3],x,F,z)
            for sign in (-1,1):
                u = x+.724*sign
                panel(u,z,1.32,h,pane,.1)
                panel(u,z+h*.51,1.32,.075,sash,.14)
                if j==4:
                    arch(u,z+h,.69,.65)
                if fine:
                    for dx in (-.64,.64):
                        panel(u+dx,z,.05,h,sash,.16)
            if j==3:
                arch(x,z+h,1.51,1.24)
            band(x,z,.135,h+(1.09 if j==3 else 0),.19,iron)
            if j in (1,2,3):
                band(x,z-.14,2.91,.14,.22,ivory)
                if fine and j!=3:
                    band(x,z+h,2.92,.14,.21,clay)
        for dx in (-1.54,0,1.54):
            shaft(x+dx,22.08,1.43,.124,clay,ivory)

    for x in (-7.3,-3.74,-.31,.31,3.74,7.3):
        shaft(x,8.55,2.66,.254,ivory,clay)
        shaft(x,12.27,9.53,.167,clay,ivory)
        if fine:
            for k in range(15):
                m.column(x,front-.12,12.61+k*.59,.18,.075,ivory,8)

    for z,h,d,col in ((8.31,.25,.46,ivory),(11.14,.23,.32,clay),
                      (11.37,.68,.22,ivory),(12.05,.22,.44,iron),
                      (21.8,.26,.49,ivory),(24.52,.14,.24,umber),
                      (24.66,.82,.19,metal("976e51")),(25.48,.22,.4,iron),
                      (25.7,.26,.66,metal("694737"))):
        band(0,z,15.64,h,d,col)
    if fine:
        for i in range(16):
            x = (i-7.5)*.93
            for z,r,d,col in ((11.71,.19,.24,clay),(25.07,.338,.21,umber)):
                m.beam((x,front-d+.03,z),(x,front-d-.04,z),r,col,10)
                for k in range(10):
                    a,b = k*pi/5,(k+1)*pi/5
                    def rim(angle, scale):
                        return x+r*scale*cos(angle), front-d-.04, z+r*scale*sin(angle)
                    m.quad(rim(a,.72),rim(a,1),rim(b,1),rim(b,.72),col)
                    m.tri((x,front-d-.06,z),rim(a,.72),rim(b,.72),ivory if z<12 else clay)
        for i in range(40):
            x = (i-19.5)*.38
            band(x,25.34,.18,.14,.29,clay)
            if i%2 and abs(x)>.6:
                band(x,21.46,.16,.34,.38,clay)

    rear(m,panel)
    rooftop(m)


def rear(m,panel):
    for level,z in enumerate((.6,4.69,8.64,12.4,15.56,18.7,22.17)):
        h = 2.68 if level<3 else 2.12
        for x in (-3.86,3.86):
            color = room_window("52646b",x,-F,z)
            for u in (x-.78,x+.78):
                panel(u,z,1.34,h,color,.05,True)
                panel(u,z+h*.5,1.34,.085,iron,.09,True)
                if m.detail:
                    m.box(u,-F+.07,z-.12,1.55,.21,.12,"b19986")
        if level:
            y = -F+1.09
            m.box(-3.86,-F+.56,z-.24,4.08,1.12,.14,iron)
            for i in range(9):
                x = -5.86+i*.5
                m.wire((x,y,z-.1),(x,y,z+.84),.032,sash)
            for x in (-5.86,-1.86):
                m.wire((x,y,z+.84),(x,-F,z+.84),.036,sash)
            m.wire((-5.86,y,z+.84),(-1.86,y,z+.84),.042,sash)
            if m.detail:
                top = (8.64,12.4,15.56,18.7,22.17,26.1)[level-1]-.1
                for v in (y-.81,y-.29):
                    m.wire((-5.32,v,z-.1),(-2.38,v,top),.066,sash)
                for i in range(12):
                    x = -5.32+2.94*i/12
                    m.box(x,y-.55,z-.1+(top-z+.1)*i/12,.25,.56,.055,iron)


def rooftop(m):
    box = m.box
    box(0,0,25.8,15.64,24.1,.35,"79645c",top="69554f")
    for x,start,end in ((-7.69,-8.95,-1.59),(7.69,-6.79,-1.87)):
        for lo,hi in ((-11.8,start),(end,11.8)):
            box(x,(lo+hi)/2,26.15,.26,hi-lo,.43,"ae9783")
    for y in (-11.92,11.92):
        box(0,y,26.15,15.64,.24,.43,"bfa891")
    # Registered survey tiers. Keep the western shoulder.
    m.prism([(-7.825,-8.95),(-5.5,-8.95),(-5.5,-6.32),(-4.67,-6.32),
             (-4.67,-1.59),(-7.825,-1.59)],26.15,28.4,"886f63",cap="b3aaa1")
    box(5.895,-4.33,26.15,3.86,4.92,1.85,"8d7462",top="b4aea5")
    box(-.22,-7.77,26.15,7.54,5.91,.75,"a19586",top="e3d9c6")
    box(-.25,-2.35,26.15,8.04,3.94,.42,"584c48",top=glass("706a69"))
    if m.detail:
        for i in range(7):
            box(-3.43+i*1.07,-7.77,26.9,.07,5.91,.085,ivory)
        for i in range(9):
            box(-.25,-4.2+i*.46,26.57,8.04,.08,.075,iron)
    for x,y,z in ((-6,-4,28.4),(5.8,-4,28),(2.85,5.3,26.15),(2.85,7.4,26.15)):
        box(x,y,z,1.73,1.51,.59,metal("978e81"),top="c7c2b0")
        if m.detail:
            m.column(x,y,z+.59,.54,.1,iron,10)
            m.column(x,y,z+.69,.19,.045,"948574",8)
    # Round rear roof feature interpreted as a timber tank.
    x,y = -5.34,9.44
    n = 16 if m.detail else 10
    box(x,y,26.15,3.88,3.88,1.33,"70554b")
    m.column(x,y,27.48,1.86,.18,iron,n)
    m.column(x,y,27.66,1.73,2.98,"aa7858",n,cap=False)
    if m.detail:
        for z in (27.9,28.7,29.5,30.38):
            m.column(x,y,z,1.76,.08,iron,n)
    m.cap([(x+1.84*cos(i*2*pi/n),y+1.84*sin(i*2*pi/n)) for i in range(n)],30.64,"795440")
    m.column(x,y,30.64,1.84,.64,"bf9671",n,upper=.09)
