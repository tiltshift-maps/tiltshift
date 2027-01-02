"""Traffic Building, north side of West 23rd. Local south faces the street."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="Traffic Building", at=[-73.99488576, 40.7440966],
             angle=-28.9845, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -12, 12.6, 20.22, 63, 39], frame=340)

W, D = 4.0624, 15.12
clay = brick("bd825e")
stone = "db9970"
iron = metal("413938")
shadow = "7d4737"
coping = "cb8762"


def build(m):
    m.box(0, 0, 0, 2*W, 2*D, 22.39, brick("806159"), top="dbd7cc", bottom=False)

    def face(x, z, w, h, paint, out=.06):
        assert min(w, h) > 0
        y = -D-out
        a, b = x-w/2, x+w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    def ledge(x, z, w, h, paint, depth=.15):
        m.box(x, -D-depth/2, z, w, depth, h, paint)

    def strip(a, b, width, paint, out):
        x,z = a
        u,v = b
        r = width/2/((u-x)**2+(v-z)**2)**.5
        dx,dz = (z-v)*r,(u-x)*r
        y = -D-out
        m.quad((x-dx,y,z-dz),(u-dx,y,v-dz),(u+dx,y,v+dz),(x+dx,y,z+dz),paint)

    # Storefront with separate office vestibule and shop entry.
    face(0, 0, 2*W, 4.32, "c3915f", .018)
    for x,w,h in [(-3.28,1.43,3.72),(2.71,1.48,2.99),(-.25,4.47,2.34)]:
        z = .66 if x == -.25 else 0
        ledge(x,z,w,h,iron,.075)
        face(x,z+.09,w-.16,h-.18,glass("486068"),.102)
        if x == -.25:
            for dx in (-.74,.74):
                ledge(x+dx,z+.02,.07,h-.04,iron,.13)
        else:
            face(x,2.57,w-.08,.09,iron,.14)
            if m.detail:
                ledge(x-.49,1,.05,.55,metal("d1b892"),.16)
    ledge(2.71,2.99,1.5,.12,"78523c",.39)
    if m.detail:
        face(-.55,.14,.48,.39,"6f6051",.049)
        for j in range(4):
            face(-.55,.18+j*.09,.43,.035,"cab699",.085)

    face(0,4.32,2*W,18.07,clay,.021)
    ledge(0,4.29,8.08,.13,shadow,.19)
    ledge(0,7.65,8.02,1.04,shadow,.115)
    ledge(0,7.72,3.22,.89,"e1ab87",.18)
    ledge(0,8.69,8.1,.21,iron,.33)
    ledge(0,8.9,8.12,.095,stone,.25)
    for side in (-1,1):
        ledge(side*3.82,4.43,.37,3.2,shadow,.12)
        ledge(side*1.2,9,.155,13.27,shadow,.145)
        ledge(side*1.2,9.01,.074,13.24,stone,.2)
        if m.detail:
            for i in range(9):
                x = side*3.82
                z = 4.47+i*.344
                strip((x-.15,z),(x+.15,z+.3),.055,stone,.17)
                strip((x+.15,z),(x-.15,z+.3),.055,coping,.19)
            for j in range(6):
                x = side*(1.85+j*.37)
                for k in (-1,1):
                    strip((x,7.83),(x+k*.155,8.16),.065,stone,.153)
                    strip((x+k*.155,8.16),(x,8.49),.065,stone,.153)

    # Three paired loft bays per floor. Both sash halves share occupancy.
    for floor,z in enumerate([5.19,9.11,12.44,15.77,19.10]):
        h = 2.38 if floor == 0 else 2.25
        for bay,x in enumerate((-2.4,0,2.4)):
            ledge(x,z,2.22,h,iron,.099)
            pane = room_window(["537381","637c86","536b78"][(bay+floor)%3],x,-D,z)
            for side in (-1,1):
                face(x+side*.54,z+.09,.96,h-.18,pane,.122)
            face(x,z+h*.49,2.12,.074,iron,.15)
            ledge(x,z-.08,2.26,.095,stone,.215)
            if m.detail:
                ledge(x,z+.01,.103,h-.02,iron,.187)
                for j in range(10):
                    dx = x+(j-4.5)*.217
                    face(dx,z+h+.01,.16,.15,"a36547",.045)
                if floor in (0,2,3,4):
                    for j in range(8):
                        dx = x+(j-3.5)*.257
                        for k in range(3):
                            t = z-.8+k*.219
                            s = (-1)**j*.112
                            strip((dx-s,t),(dx+s,t+.22),.082,
                                  ("d49a6f","98593d","dca97f")[(k+j)%3],.055)
    ledge(0,21.83,8.1,.12,shadow,.15)
    ledge(0,21.95,8.12,.09,stone,.225)

    # Shallow gable with a rising arcade of blind recesses.
    peak = 24.31
    for s in (-1,1):
        a,b = sorted((0,s*W))
        za,zb = peak-abs(a)*.4,peak-abs(b)*.4
        for y in (-D,-D+.36):
            points = [(a,y,22.39),(b,y,22.39),(b,y,zb),(a,y,za)]
            m.quad(*(points if y == -D else points[::-1]),clay)
        m.quad((a,-D,za),(b,-D,zb),(b,-D+.36,zb),(a,-D+.36,za),stone)
        m.beam((a,-D+.12,za),(b,-D+.12,zb),.17,coping,6)
        x = s*W
        m.quad((x,-D,22.39),(x,-D+.36,22.39),(x,-D+.36,22.685),(x,-D,22.685),clay)
        ledge(s*1.2,22.27,.27,.38,stone,.24)
    for i in range(-6,7):
        x = .573*i
        top = peak-abs(x)*.4-.62
        face(x,22.08,.47,top-22.08,shadow,.053)
        face(x,22.08,.386,top-22.08,clay,.069)
        n = 8 if m.detail else 4
        for j in range(n):
            def arc(k,r):
                return (x+r*cos(pi*k/n),-D-.081,top+r*sin(pi*k/n))
            m.quad(arc(j,.17),arc(j,.24),arc(j+1,.24),arc(j+1,.17),shadow)

    # Service elevation and roof. Side walls are party masonry.
    rear = m.wall((W,D),(-W,D))
    for z in (1.2,5.38,9.24,12.57,15.9,19.23):
        for i in range(4):
            u = W+(i-1.5)*1.8
            rear.panel(u,z,1.18,1.93,room_window("506470",W-u,D,z),.046)
            if m.detail:
                rear.box(u,z-.08,1.34,.21,.1,"b29d87",.064)
                rear.panel(u,z+.88,1.2,.071,iron,.08)
    for s in (-1,1):
        m.box(s*(W-.1),.09,22.39,.2,29.7,.32,"afa89d")
    m.box(0,15.025,22.39,2*W,.19,.35,"afa89d")
    m.box(-1.14,-8.54,22.39,4.38,4.25,2.16,"ae9d8c")
    m.box(-1.14,-8.54,24.55,4.61,4.48,.15,"e2ddd3")
    m.box(-.6,-8.8,24.7,1.3,1.52,.23,metal("716e66"))
    for y in (4.6,10.24):
        m.box(-1.35,y,22.39,3.94,3.21,.43,"988f83")
        m.box(-1.35,y,22.82,3.82,3.11,.16,glass("a4b3b1"))
        for j in range(5):
            m.box(-3.22+j*.934,y,22.84,.078,3.16,.19,"eee5d5")
    for i in range(4):
        x = -2.76+1.45*i
        m.box(x,-2.4,22.39,1.08,2.12,.86,metal("999b94"))
        m.box(x,-2.4,23.25,1.14,2.18,.11,"d2cdc1")
        if m.detail:
            for y in (-2.92,-1.88):
                m.column(x,y,23.36,.415,.052,iron,12)
                m.column(x,y,23.412,.14,.046,"aaa89e",8)
