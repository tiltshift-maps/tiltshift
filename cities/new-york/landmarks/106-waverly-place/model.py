"""106 Waverly Place. Local negative Y faces Waverly."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window

# NYC outline in the street frame, omitting collinear points only.
F = -12.0807
RING = [(-3.4413,F), (3.5202,F), (3.5195,-3.4864),
        (2.3908,-1.9734), (2.3905,2.246), (3.519,3.4142),
        (3.5181,12.1907), (-3.4433,12.1908), (-3.4425,3.8847),
        (-1.2251,3.8848), (-1.225,2.3833), (-3.4425,2.3832),
        (-3.4422,-.2321), (-1.2242,-.2322), (-1.2242,-1.1217),
        (-3.4422,-1.1217)]
PLACE = dict(name="106 Waverly Place", at=[-73.99912678,40.73224497],
             angle=147.152, group="building", view=[0,-12,10,21.12,49,-153], frame=320,
             replace=[[0,0,2,2]], detail=52,
             buildingCut=[[(2.68,-11.96),(3.519,-11.96),(3.519,-3.487),(2.68,-2.363)],
                          [(2.68,2.547),(3.518,3.415),(3.518,12.19),(2.68,12.19)]])

IRON = metal("393237")
STONE = "d9b598"
EDGE = "af8566"
BASE = "805448"
LEVELS = [(4.96,2.37),(8.42,2.04),(11.69,1.87),(14.57,1.72)]


def build(m):
    m.prism(RING,0,4.72,BASE,cap=False)
    m.prism(RING,4.72,18.29,brick("a65340"),cap="777477")
    # All street courses are positioned from the face of the masonry.
    def trim(x,z,w,h,paint,depth=.13,out=.02):
        m.box(x,F-out,z,w,depth,h,paint)

    def arc(x,z,r,t,paint,out,rise=1):
        n = 16 if m.detail else 8
        def point(i,d):
            a = pi*i/n
            return x+d*cos(a), F-out, z+d*rise*sin(a)
        for i in range(n):
            m.quad(point(i,r),point(i,r+t),point(i+1,r+t),point(i+1,r),paint)

    w = m.wall(RING[0], RING[1])
    def panel(x,z,width,h,color,out):
        w.panel(x+3.4413,z,width,h,color,out)

    # Rusticated shoulders and fanlight above the recessed double door.
    for z,h,c in [(.42,.3,"69463e"),(.72,.1,"ac7f69"),(3.12,.09,"ad806d"),
                  (4.30,.1,"986d59"),(4.56,.21,BASE),(4.77,.12,EDGE)]:
        trim(.04,z,6.95,h,c,.31)
    for i,x in enumerate((-2.0,.49,2.31)):
        r = .83 if not i else .64
        z = .87 if not i else 1.04
        w.arch(x+3.4413,z,2*r,3.13+r-z,IRON,.19)
        pane = glass("485056") if not i else room_window("63717a",x,F,z)
        w.arch(x+3.4413,z+.08,2*r-.16,3.13+r-z-.16,pane,.22)
        arc(x,3.13,r,.13,"623c36",.24)
        arc(x,3.13,r+.13,.068,"a77966",.26)
        trim(x,3.13+r+.01,.21,.26,"bd917a",.15,.23)
        if i:
            if m.detail:
                for j in range(-2,3):
                    trim(x+j*.205,z,.029,2.14,IRON,.04,.27)
                trim(x,2.33,1.25,.045,IRON,.05,.27)
        else:
            panel(x,z,1.58,2.26,"261f23",.25)
            for s in (-1,1):
                panel(x+s*.26,z+.09,.47,2.02,"463737",.28)
                trim(x+s*.076,1.68,.031,.41,"cf9858",.05,.32)
                if m.detail:
                    panel(x+s*.26,1.31,.37,1.26,"31292b",.31)
                    trim(x+s*1.11,.85,.25,3.72,BASE,.36,.16)
                    trim(x+s*1.11,2.97,.16,.27,"f1d4aa",.15,.4)
                    trim(x+s*1.11,3.24,.23,.07,IRON,.22,.4)
            trim(x,3.12,1.68,.1,IRON,.07,.27)
    for i in range(5):
        m.box(-2,F-.68+i*.115,i*.174,2.48,1.38-i*.23,.174,"977568")
    for x in (-3.15,-.85):
        m.beam((x,F-1.36,.94),(x,F-.2,1.73),.058,IRON)
        for j in range(5):
            m.box(x,F-1.36+j*.29,.15+j*.16,.043,.043,.81+j*.04,IRON)

    # Relief bands, three successive types of lintel and the upper arcade.
    for z,h,c in [(7.19,.23,STONE),(8.33,.09,EDGE),(10.38,.16,STONE),
                  (11.59,.09,EDGE),(13.62,.17,STONE),(14.42,.12,EDGE)]:
        trim(.04,z,6.94,h,c)
    if m.detail:
        for i in range(25):
            x = -3.24+i*.273
            if min(abs(x-c) for c in (-2.01,.05,2.11)) < .73:
                continue
            trim(x,7.01,.14,.17,"cb7962",.092,.05)
            trim(x,10.29,.12,.09,EDGE,.08,.06)
            trim(x,13.46,.1,.16,"db886f",.08,.06)
        for i in range(12):
            panel(-3.04+i*.56,13.99,.34,.16,"803b31",.048)

    for b,x in enumerate((-2.01,.05,2.11)):
        for j,(z,h) in enumerate(LEVELS):
            pane = room_window(("50616a","657780","485966")[(j+b)%3],x,F,z)
            panel(x,z,1.13,h,"482f29",.051)
            panel(x,z+.07,.95,h-.14,pane,.085)
            panel(x,z+h*.49,1.04,.071,IRON,.106)
            trim(x,z-.07,1.28,.095,EDGE,.29,.08)
            if j==3:
                arc(x,z+h,.001,.553,STONE,.091,.72)
                arc(x,z+h,.56,.37,"bf6049",.119,.72)
                arc(x,z+h,.93,.065,EDGE,.135,.72)
                trim(x,z+h,1.12,.071,STONE,.21)
            else:
                trim(x,z+h,1.28,.18,STONE,.24,.06)
                if j<2:
                    trim(x,z+h+.19,1.51,.091,EDGE,.34,.09)
                    trim(x,z+h+.29,1.07,.47,STONE)
                    if m.detail:
                        panel(x,z+h+.345,.93,.35,EDGE,.11)
                        panel(x,z+h+.38,.86,.28,"e2c2a8",.124)
                        for k in (-1,0,1):
                            trim(x+.236*k,z+h+.46,.135,.13,EDGE,.063,.145)
                        for s in (-1,1):
                            trim(x+.626*s,z+h-.18,.143,.39,STONE,.24,.097)
                if j==1 and m.detail:
                    trim(x,z,.99,.14,IRON,.21,.215)
                    for k in range(5):
                        m.column(x-.38+k*.19,F-.25,z+.13,.134,.1+.047*((k+b)%3),
                                 ("486037","677844")[k%2],6,.09)
    for x in (-3.12,-.98,1.08,3.21):
        trim(x,16.19,.44,.12,STONE,.23,.06)
        trim(x,17.24,.21,.78,STONE,.35,.15)
        trim(x,17.83,.28,.18,EDGE,.45,.18)
    for z,h,d,c in [(17.07,.18,.24,STONE),(17.25,.08,.33,EDGE),
                    (17.92,.13,.57,"926754"),(18.05,.15,.72,STONE),(18.2,.09,.83,EDGE)]:
        trim(.04,z,6.96,h,c,d,d*.43)
    if m.detail:
        for i in range(35):
            trim(-3.29+i*.196,17.82,.09,.1,STONE,.21,.135)
        for x in (-2.13,-.67,.75,2.21):
            panel(x,17.41,1.2,.29,EDGE,.061)
            panel(x,17.45,1.12,.21,"e2bfa5",.092)

    # Service alley, rear and light wells. The two party-wall runs stay blind.
    for edge,bays in [(6,3),(7,3),(9,1),(11,1),(14,1),(15,4),(3,2)]:
        wall = m.wall(RING[edge],RING[(edge+1)%len(RING)])
        for j,(z,h) in enumerate([(1.18,2.06)]+LEVELS):
            for b in range(bays):
                s = wall.length*(b+.5)/bays
                width = .96 if bays>=3 else .69
                wall.panel(s,z,width,h*.83,room_window("586975",*wall.pt(s,z)))
                if m.detail:
                    wall.panel(s,z+h*.41,width,.063,IRON,.069)
                    wall.box(s,z-.09,width+.19,.18,.095,"ab8770",.04)

    for wall in m.walls(RING):
        wall.box(wall.length/2,18.29,wall.length,.135,.23,"916658",-.075)
    # Low service plant by the street, glass rooflights and rear enclosure.
    for x,y in [(-1.7,-8.7),(-1.7,-7.32),(1.44,-9.78)]:
        m.box(x,y,18.29,1.23,1.12,.66,"afafb0")
        m.column(x,y,18.95,.41,.09,IRON,10)
    for x,y,width,length in [(.66,-5.01,2.18,1.66),(.27,9.2,4.32,3.04)]:
        m.box(x,y,18.29,width,length,.36,"454448")
        m.box(x,y,18.65,width-.18,length-.18,.08,glass("8ca3af"))
        if m.detail:
            for i in (-1,0,1):
                m.box(x+i*width/4,y,18.73,.058,length,.058,IRON)
            m.box(x,y,18.73,width,.063,.058,IRON)
    m.box(.55,5.77,18.29,2.76,2.46,1.67,"665954")
    m.box(.55,5.77,19.96,2.96,2.66,.13,"928882")
