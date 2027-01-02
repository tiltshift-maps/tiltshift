from math import cos, sin, pi
from art import brick, metal, ashlar, glass, room_window

# X into the block, Y up Fifth. Keep the notch behind 125 and both returns.
W, S, N, J, E, T = -20.9074, -7.84, 5.6938, 9.6525, 17.2018, 13.7522
B, C, R = -9.9815, -6.1487, .6751
PLACE = dict(name="129–131 Fifth Avenue & 4 East 20th Street",
             at=[-73.99070269, 40.73934492], angle=-28.822976,
             group="building", frame=320, view=[-17, -1, 20, 19.55, 48, 148],
             replace=[[0, 0, 3, 3]])

lime = "dfcdb5"
buff = "c7ae92"
bronze = metal("52786c")
iron = metal("314c47")
shadow = "393635"
roof = "c9bdac"


def build(m):
    side = brick("976450")
    # Connected shell and two lower East 20th roofs.
    front = [(W,S),(R,S),(R,C),(J,C)]
    back = [(J,N),(W,N)]
    m.prism(front + [(J,B),(E,B),(E,T),(J,T)] + back,
            0,24.8,side,False)
    m.cap([(J,B),(E,B),(E,5.96),(13.52,5.96),(13.52,2.9),
           (12.2,2.9),(12.2,C),(J,C)],24.8,"a79b90")
    neck = [(12.2,C),(12.2,2.9),(J,2.9)]
    upper = front + neck + back
    m.prism(upper,24.8,38.1,side,roof)
    m.prism([(J,2.9),(13.52,2.9),(13.52,5.96),(E,5.96),(E,T),(J,T)],
            24.8,28.8,brick("a47763"),"918983")
    m.box(10.93,-4.77,24.8,2.5,4.15,4.1,"b1a897",top="a7ac9e")
    # Raised roof with a deep rectangular terrace and cut-out tank court.
    attic = [(-17.05,-2.96),(-11.56,-2.96),(-11.56,.79),(-8.92,.79),
             (-8.92,-3.02),(3.52,-3.02),(3.52,C),(12.2,C),(12.2,2.9),
             (J,2.9),(J,N),(6.42,N),(6.42,1.98),(3.83,1.98),(3.83,2.54),
             (2.76,2.54),(2.76,N),(-17.05,N)]
    m.prism(attic,38.1,40.7,"c0ac91","e0d2b9")
    # Roof hardware, paired skylights, water tank and terrace rail.
    for x,y,z,w,d,h in [(-14,4,40.7,1.3,1,.43),(-9.8,4.6,40.7,2,1,.7),
                        (-6.9,4.4,40.7,1.1,1.4,.83),(8,4.4,40.7,1.4,2,.48),
                        (15,6.8,28.8,2.4,1.3,.82),(15,-2,24.8,2,2,.47)]:
        m.box(x,y,z,w,d,h,"978c7e",top="c5c4ba")
        if m.detail:
            m.column(x,y,z+h,.37,.09,metal("575858"),8)
    for x in (-4.4,-1.9):
        m.box(x,4.34,40.7,2.29,1.49,.22,"9d9485",top=glass("adc1c0"))
    m.box(4.62,3.91,38.1,2.45,2.45,1.6,iron)
    m.column(4.62,3.91,39.7,1.35,3.05,"996645",12)
    m.column(4.62,3.91,42.75,1.53,.72,"866449",12,upper=.06)
    for z in [40,41.2,42.49]:
        m.column(4.62,3.91,z,1.38,.08,iron,12,cap=False)
    m.box(-10.2,S+.12,38.1,21.4,.23,.53,"b98b74")
    m.box(13.43,T-.13,28.8,7.54,.24,.45,buff)
    if m.detail:
        for i in range(17):
            m.box(-16+i,-7.5,38.6,.07,.07,.56,iron)
        m.box(-8,-7.5,39.14,16,.08,.08,iron)
        for x in [-14,-9,-6]:
            m.box(x,-6.25,38.1,1.85,.72,.55,"88644e",top="687848")
    fifth(m,m.wall((W,N),(W,S)))
    twentieth(m,m.wall((E,T),(J,T)))
    # Irregularly exposed brick elevations, above adjoining roofs.
    for wall, bays, levels in [
        (m.wall((W,S),(R,S)),[13.6,16.3,19], [19.1,24,28.6,33]),
        (m.wall((R,C),(J,C)),[2.13,6.44],[9.2,14.2,19.1,24,28.6,33]),
        (m.wall((E,B),(E,T)),[4.2,8,12.5,16,20],[11.4,16,20.5]),
        (m.wall((12.2,C),(12.2,2.9)),[2,4,6.7],[29.6,33.9])]:
        for z in levels:
            for i,s in enumerate(bays):
                if len(bays)==5 and (i+int(z))%4==0:
                    continue
                w = 2.68 if len(bays)==2 else 1.19
                wall.panel(s,z-.1,w+.22,2.68,shadow)
                wall.panel(s,z,w,2.45,room_window("56727c",*wall.pt(s,z)),.084)
                if m.detail:
                    wall.box(s,z-.17,w+.38,.21,.13,buff,.06)
                    wall.panel(s,z+1.2,w,.09,iron,.13)
                    if w>2:
                        for a in (-.46,.46):
                            wall.panel(s+a,z,.1,2.45,iron,.14)


def fifth(m,f):
    mid = f.length/2
    f.panel(mid,0,f.length,38.1,brick("ceb69c"))
    f.panel(mid,0,f.length,7.78,ashlar("dacdbb"),.07)
    f.panel(mid,0,12.33,6.27,iron,.11)
    for i in range(6):
        x = mid+(i-2.5)*2
        f.panel(x,.32,1.84,3.21,glass("39515b"),.16)
        f.panel(x,3.94,1.84,2.06,glass("a5b7b4"),.16)
        if i in (0,3):
            f.box(x,0,1.89,.22,3.6,shadow,.2)
            for j in (-.43,.43):
                f.panel(x+j,.08,.77,3.18,glass("324049"),.34)
                if m.detail:
                    f.box(x+j*.39,.85,.055,.08,1.09,buff,.39)
        else:
            f.box(x,0,1.98,.31,.32,iron,.17)
    for z,h,d,c in [(6.24,.29,.49,lime),(7.35,.22,.52,shadow),
                    (7.57,.23,.72,lime),(17.15,.22,.42,buff),
                    (25.36,.23,.43,lime),(32.8,.27,.57,lime),
                    (36.23,.19,.54,buff),(36.48,.65,.64,iron),
                    (37.14,.34,1.1,"87877b"),(37.5,.27,1.42,lime),
                    (37.8,.31,1.57,"bfb4a1")]:
        f.box(mid,z,f.length,d,h,c,d*.46)
    if m.detail:
        for i in range(27):
            f.box(mid+(i-13)*.49,36.47,.23,.85,.79,"b7ac98",.44)
            for z in (7.15,16.97,25.18,32.62,36.04):
                f.box(mid+(i-13)*.49,z,.21,.21,.17,lime,.21)
    for i in range(6):
        x = mid+(i-2.5)*2.04
        f.arch(x,33.22,1.48,2.74,lime,.09,8)
        f.arch(x,33.24,1.17,2.55,shadow,.13,8)
        f.arch(x,33.29,.95,2.36,room_window("597787",*f.pt(x,33.29)),.17,8)
        f.panel(x,34.42,1,.11,shadow,.21)

    for tier,(base,split,spring) in enumerate([(7.86,11.93,15.16),
                                                (17.44,20.68,23.66),
                                                (25.66,28.42,31.14)]):
        for s in (mid-3.08,mid+3.08):
            f.panel(s,base,4.62,spring-base,shadow,.08)
            # A shallow curve across the four sash lights, keyed in stone.
            def archpoint(i,r,out):
                t = (i-4)/4
                return f.pt(s+t*(2.31+r*.16),spring+.57*(1-t*t)+r,out)
            for i in range(8):
                m.tri(f.pt(s,spring,.1),archpoint(i,0,.1),archpoint(i+1,0,.1),iron)
                for r,h,out,c in [(0,.16,.24,iron),(.16,.26,.21,lime)]:
                    m.quad(archpoint(i,r,out),archpoint(i+1,r,out),
                           archpoint(i+1,r+h,out),archpoint(i,r+h,out),c)
                if m.detail:
                    m.quad(archpoint(i+.17,.41,.23),archpoint(i+.83,.41,.23),
                           archpoint(i+.83,.73,.23),archpoint(i+.17,.73,.23),buff)
            for i in range(4):
                x = s+(i-1.5)*1.09
                for z,end in [(base+.13,split-.12),(split+1.08,spring)]:
                    pane = room_window("607e86",*f.pt(s+[ -1.6,0,0,1.6][i],z))
                    f.panel(x,z,1.01,end-z,pane,.15)
                    if end==spring:
                        def head(u):
                            return f.pt(u,spring+.5*(1-((u-s)/2.23)**2),.15)
                        m.quad(f.pt(x-.505,end,.15),f.pt(x+.505,end,.15),
                               head(x+.505),head(x-.505),pane)
                    if m.detail:
                        f.panel(x,z+(end-z)*.49,1.03,.08,iron,.19)
                        if end-z>2.4:
                            f.panel(x,end-.63,1.03,.1,iron,.19)
            for k in (-1,1):
                x = s+k*2.47
                f.box(x,base,.28,.25,spring-base,buff,.13)
                f.box(s+k*1.09,base,.15,.27,spring-base+.36,bronze,.18)
                if m.detail:
                    count = [11,7,5][tier]
                    for j in range(count):
                        f.box(x,base+.34+j*(spring-base-.5)/count,
                              .52 if not tier else .36,.29,.26,lime,.24)
            f.box(s,split,4.53,.29,.98,bronze,.21)
            if m.detail:
                for dx,width in [(-1.63,.72),(0,1.79),(1.63,.72)]:
                    f.panel(s+dx,split+.12,width,.74,iron,.38)
                    f.panel(s+dx,split+.21,width-.15,.56,metal("729585"),.43)
                for z in (split-.09,split+.94):
                    f.box(s,z,4.58,.45,.12,iron,.25)
            f.box(s,spring+.36,.58,.51,.7,buff,.33)
            f.box(s,spring+.89,.81,.63,.2,lime,.36)
            if m.detail:
                f.box(s,spring+.46,.35,.25,.41,"a78d73",.57)


def twentieth(m,f):
    red = metal("813f36")
    pale = "c7c5b7"
    mid = f.length/2
    f.panel(mid,0,f.length,28.76,red,.06)
    for j,(z,top) in enumerate(zip([0,6.3,11.8,17.1,22.3],[6.3,11.8,17.1,22.3,27.51])):
        f.box(mid,top-.32,f.length,.57,.32,red,.27)
        for i in range(4):
            s=mid+(i-1.5)*2.22
            if i in (1,2):
                m.column(*f.xy(s,.22),z+.56,.155,top-z-1.49,pale,8)
            else:
                f.box(s,z,.57,.38,top-z-.35,red,.21)
            for a in (z,top-.94):
                f.box(s,a,.58,.51,.55,red,.26)
        for i in range(3):
            x=mid+(i-1)*2.22
            sill=z+(.1 if j==0 and i==2 else 1.02)
            f.panel(x,sill,1.81,top-sill-.56,room_window("4f6872",*f.pt(x,sill)),.14)
            f.panel(x,top-1.73,1.84,.14,red,.2)
            if m.detail:
                f.panel(x,sill,.1,top-sill-.56,red,.21)
                if sill>z+.5:
                    f.panel(x,z+.14,1.64,.67,"552f2d",.17)
                    f.panel(x,z+.24,1.43,.46,red,.21)
    f.box(mid,28.48,f.length,1,.35,red,.47)
    for i in range(11):
        f.box(mid+(i-5)*.66,27.56,.27,.62,.91,pale,.36)
