"""The Tate. Local x runs east along West 23rd."""
from art import brick, glass, metal, room_window

# Survey ring in the pack projection. Keep the slight skew at the party walls.
LOT = [(-28.82882,-28.89196),(32.46367,-28.87844),(32.46092,.86938),
       (24.71828,.86768),(24.71558,30.90741),(-18.0093,30.89813),
       (-28.83463,30.89573)]
PLACE = dict(name="The Tate", group="building", at=[-74.00527748,40.74862027],
             angle=-28.91718, view=[1,-10,20,18.60,40,5],
             replace=[[0,0,2,2]], anchor=[2,-13,51.6],
             buildingCut=[[(-28.828,-28.89),(-28.25,-28.89),
                           (-28.25,30.17),(-28.833,30.17)]])

ochre = brick("cb9469")
buff = brick("dbab7d")
trim = metal("a6aeac")
steel = metal("485056")
iron = metal("34383c")
rib = metal("924537")
slate = "787779"
blue = glass("376375")
W, E, N = -28.828, 32.46, 24.715
F, B = -28.88, 30.90
S0, S1 = -26.12, -9.55
N0, N1 = 11.10, 26.64


def build(m):
    def slab(a,b,c,d,z,t,color,roof=slate):
        m.prism([(a,c),(b,c),(b,d),(a,d)],z,t,color,roof)

    def face(a,b,y,n,lo,hi,rows,north=False,style="brick",start=0):
        wall = m.wall((b,y),(a,y)) if north else m.wall((a,y),(b,y))
        pitch = (b-a)/n
        step = (hi-lo)/rows
        curtain = style == "glass"
        if curtain:
            for i in range(n+1):
                wall.panel(i*pitch,.02+lo,.10,hi-lo,trim,.075)
        for j in range(rows):
            z = lo+j*step
            if curtain:
                wall.panel((b-a)/2,z+.14,b-a,.16,trim,.09)
            for i in range(n):
                x = (i+.5)*pitch
                if y == S1 and i == 8:
                    continue
                bay = start+i
                screen = (style=="west" and bay>=6 and j<4 or
                          style=="east" and bay<2 and j>=6)
                ribbon = curtain or screen
                width = pitch-(.16 if ribbon else 1.13 if bay%5 in (0,1,2) else .84)
                h = step-(.72 if ribbon else 1.12)
                sill = z+(.52 if ribbon else .77)
                pane = room_window("44778a" if ribbon else "506474",*wall.pt(x,sill))
                if screen:
                    wall.panel(x,z,pitch,step,steel,.04)
                wall.panel(x,sill,width,h,pane,.105)
                if not m.detail:
                    continue
                if not ribbon:
                    wall.panel(x,sill-.08,width+.18,h+.17,iron,.055)
                    wall.panel(x,sill-.47,.94,.32,"76503d",.06)
                else:
                    wall.panel(x,z+.16,pitch,.13,trim,.12)
                for frac in ((-.25,.25) if width>2.5 else (0,)):
                    wall.panel(x+frac*width,sill,.068,h,trim if ribbon else iron,.15)
                if ribbon:
                    wall.panel(x,sill+.47,width,.07,trim,.16)
        if style in ("west","east"):
            x = pitch*(7 if style=="west" else 1)
            bottom = lo if style=="west" else lo+5*step
            wall.box(x,bottom,.17,.29,5*step,rib,.23)
            wall.box(x+.5*pitch,bottom+3*step,2.95*pitch,.26,.14,iron,.23)

    # Continuous gallery podium and garden between the two residential wings.
    m.prism(LOT,0,5.1,steel,"88837a")
    for a,b,y,n,back in [(W,E,F,16,False),(W,N,B,14,True)]:
        w = m.wall((b,y),(a,y)) if back else m.wall((a,y),(b,y))
        p = (b-a)/n
        for i in range(n):
            x = (i+.5)*p
            door = not back and i==9
            w.panel(x,.09 if door else .33,p-.25,3.62 if door else 3.38,
                    glass("293b41" if door else "739199" if i%4 else "526970"),.06)
            if m.detail:
                w.box(i*p+.11,0,.21,.23,4.3,trim,.11)
                w.panel(x,.1,.085,3.68,iron,.13)
                w.panel(x,3,p-.18,.09,steel,.12)
        w.box((b-a)/2,3.77,b-a,.23,.22,trim,.13)
        if m.detail:
            for j in range(4):
                w.panel((b-a)/2,4.19+.16*j,b-a,.06,trim,.17)

    # 23rd Street canopy with open fins and two suspension rods.
    m.box(7.55,-30.41,3.48,4,3.2,.46,iron)
    if m.detail:
        for i in range(7):
            m.box(10.85,-29.04-i*.45,3.58,2.66,.105,.2,iron)
        for x in (5.7,12.1):
            m.beam((x,-31.85,3.82),(7.4,-29.31,10.6),.055,steel)
        for x in (2.2,4.4,13.45):
            m.box(x,-29.37,0,1.75,.76,.52,trim)
            m.box(x,-29.37,.52,1.6,.67,.57,"506640")

    # South street wall, deep glass reveal and offset upper curtain wall.
    slab(W,E,S0,S1,5.1,39.7,ochre)
    m.prism([(W,S0),(14.6,S0),(14.6,-22.42),(20.47,-22.42),
             (20.47,S0),(E,S0),(E,S1),(W,S1)],39.7,42.7,steel,slate)
    slab(W,-24.32,F,S0,5.1,6.1,buff)
    slab(-24.32,13.81,F,S0,5.1,31.5,buff)
    slab(13.81,20.47,F,S0,5.1,21.6,steel)
    slab(20.47,E,F,S0,5.1,31.5,buff)
    face(-24.32,13.81,F,9,5.1,31.5,9,style="west")
    face(20.47,E,F,3,5.1,31.5,9,style="east")
    face(13.81,20.47,F,2,5.1,21.6,6,style="glass")
    face(W,-24.32,S0,1,6.1,31.5,9)
    face(W,E,S0,16,31.5,39.7,3,style="glass")
    for a,b,y,n in [(W,14.6,S0,11),(14.6,20.47,-22.42,2),(20.47,E,S0,3)]:
        face(a,b,y,n,39.7,42.7,1,style="glass")
    face(13.81,20.47,S0,2,21.6,31.5,3,style="glass")
    face(W,E,S1,17,5.1,42.7,13,True)
    for a,b in [(W,13.81),(20.47,E)]:
        m.box((a+b)/2,F,31.36,b-a,.35,.14,trim)
    for i in range(1,16):
        x = W+i*(E-W)/16
        m.box(x,S0-.13,31.5,.13,.3,8.2 if 14.6<x<20.47 else 11.32,rib)
    if m.detail:
        for i in range(1,7):
            m.box(-24.32+i*38.13/9,F-.18,5.1,.12,.32,6,rib)
        for x in (13.81,20.47):
            side = m.wall((x,F),(x,S0)) if x<15 else m.wall((x,S0),(x,F))
            for i in range(3):
                side.panel(1.38,22+i*3.27,2.7,2.76,blue)
        for i in range(5):
            m.wall((E,S0),(E,S1)).panel(9,14.6+i*5.6,14,.12,"996646")

    # 24th Street has two low notches separating three taller bays.
    slab(W,N,N0,N1,5.1,34.9,ochre)
    face(W,N,N0,15,5.1,34.9,10)
    edges = [W,-20.34,-11.28,7.78,17.06,N]
    for i,(a,b,t) in enumerate(zip(edges,edges[1:],(25.8,17.5,26,17.4,26.2))):
        low = i%2
        slab(a,b,N1,B,5.1,t,steel if low else buff)
        face(a,b,B,5 if i==2 else 2,5.1,t,4 if low else 7,True,
             "glass" if low else "brick")
        face(a,b,N1,5 if i==2 else 2,t,34.9,6 if low else 3,True,"glass")
        m.box((a+b)/2,B,t-.16,b-a,.36,.16,trim)
    # Roof copings, central mechanical penthouses and exposed wood tank.
    for a,b,c,d,z in [(W,E,S0,S1,42.7),(W,N,N0,N1,34.9)]:
        for y in ((d-.1,) if b==E else (c+.1,d-.1)):
            m.box((a+b)/2,y,z,b-a,.2,.34,trim)
        for x in (a+.1,b-.1):
            m.box(x,(c+d)/2,z,.2,d-c,.34,trim)
        if m.detail:
            for i in range(14):
                x = a+3+i*(b-a-6)/13
                if abs(x)<8:
                    continue
                y = (c+d)/2+(i*3%7-3)*.98
                m.column(x,y,z,.29,.76,steel,6)
                m.column(x,y,z+.76,.42,.13,trim,6)
    slab(-8.22,-1.38,14.87,19.71,34.9,40.1,brick("99674f"))
    slab(-4.98,1.16,N0,14.87,34.9,40.1,brick("99674f"))
    slab(-1.38,1.16,14.87,17.54,34.9,40.1,brick("99674f"))
    slab(1.15,4.72,20,22,34.9,36.6,trim)
    slab(-4.04,-1.66,-13.75,S1,42.7,45.8,trim)
    slab(-1.66,5.04,-16.18,S1,42.7,46,brick("a16c51"))
    slab(3.1,5.04,-16.18,S1,46,51.6,ochre)
    slab(-.6,1.27,S1,-8.22,5.1,51.6,ochre)
    slab(-1.66,1.03,-18.02,-16.18,42.7,46,trim)
    slab(1.03,7.6,-18.02,-16.18,42.7,51.6,ochre)
    slab(5.04,7.6,-16.18,-15.17,42.7,51.6,ochre)
    m.column(.77,-12.84,46,2.15,4.81,"b8926a",14)
    m.column(.77,-12.84,50.81,2.28,.79,steel,14,upper=.17)
    if m.detail:
        for z in (46.6,48.4,50.3):
            m.column(.77,-12.84,z,2.19,.09,iron,14,cap=False)
    # Paved service terrace beside the tank and short parapet rails.
    slab(-10.2,-1.69,-21,-13.85,42.7,42.82,trim,"ab9684")
    for x in (-10.12,-1.78):
        m.box(x,-17.42,42.82,.14,7.15,.72,steel)
    if m.detail:
        for x in (-8.6,-6.8,-5):
            m.box(x,-18,42.82,.95,2.2,.28,"deccb2")
        for x in (2.1,3.85,5.6):
            m.box(x,-18.06,47.8,1.32,.16,2,steel)
            for j in range(4):
                m.box(x,-18.18,48+j*.4,1.32,.12,.07,trim)
        for x in (-23,-16,-9,-2,5,12,19):
            m.box(x,.5,5.1,4,2,.32,"646d49")
            m.box(x,5.1,5.1,4,1.5,.38,glass("576b71"))
