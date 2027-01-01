"""Park front, penthouse and stepped studio wing, in the City's tile frame."""
from art import brick, glass, metal, room_window

PLACE = dict(name="22 Gramercy Park South", at=[-73.98590995, 40.73731999],
             angle=-28.566254, group="building", replace=[[0, 0, 2, 2]],
             view=[.55, 8, 9.5, 20.23, 51, 176])

# Shared vertices of the four roof polygons in command 67.
A, B = (4.6092, 11.357), (-3.5014, 11.3533)
C, D = (-3.491, 5.4524), (4.5647, 5.4263)
E, F, G = (-3.4879, -3.4412), (-.6347, -3.4534), (4.5678, -3.4674)
H, I = (-.6073, -6.6408), (.9041, -6.6719)
J, K = (.9157, -11.0065), (-3.5037, -10.9931)
L, M = (-3.4951, -12.8387), (4.6154, -12.835)
red = brick("b95e49")
stone, lip = "895f4c", "ab8067"
iron, sash = metal("242932"), "303539"
olive, edge = metal("515543"), "85856a"


def build(m):
    # Cap each tier once and close only the exposed changes of elevation.
    for ring, z, roof in [([A,B,C,D],18.4,"837e72"), ([D,C,E,F,G],20.81,"938e82"),
                          ([F,E,K,J,I,H],14.1,"b59a80"), ([G,F,H,I,J,K,L,M],10.5,"89867c")]:
        m.cap(ring, z, roof)
    for path, top in [([D,A,B,C],18.4), ([C,E],20.81), ([G,D],20.81),
                      ([E,K],14.1), ([K,L,M,G],10.5)]:
        for a,b in zip(path,path[1:]):
            m.quad((*a,0),(*b,0),(*b,top),(*a,top),red)
    for path, low, high in [([D,C],18.4,20.81), ([E,F],14.1,20.81),
                            ([F,G],10.5,20.81), ([K,J,I,H,F],10.5,14.1)]:
        for a,b in zip(path,path[1:]):
            m.quad((*a,low),(*b,low),(*b,high),(*a,high),red)

    def light(w, s, z, width, height, trim=False):
        pane = room_window("638194", *w.pt(s,z + (.75*height if trim else 0)))
        w.panel(s,z-.08,width+.16,height+.16,sash,.055)
        w.panel(s,z,width,height,pane,.095)
        if m.detail:
            w.panel(s,z,.045,height,sash,.14)
            w.panel(s,z+height*.49,width,.08,sash,.15)
        if trim:
            w.box(s,z-.17,width+.31,.22,.14,stone,.10)
            if z+height < 16.45:
                w.box(s,z+height+.07,width+.32,.20,.21,stone,.09)
                if m.detail:
                    w.box(s,z+height+.27,width+.46,.27,.065,lip,.12)

    w = m.wall(A,B)
    w.box(4.05,0,8.08,.10,2.12,stone)
    for s in (1.33,3.82,6.43):
        if s < 6:
            light(w,s,.32,1.13,1.36)
            light(w,s,2.46,1.21,3.11,True)
        light(w,s,6.98,1.27,2.91,True)
        light(w,s,11.16,1.24,2.48,True)
        light(w,s,14.95,1.22,1.53 if s>6 else 2.86,True)

    # Two high windows break the console frieze. The last has a full hood.
    for left,right in ((.03,.62),(2.05,3.10),(4.55,8.06)):
        s = (left+right)/2
        w.box(s,16.98,right-left,.22,1.06,olive,.10)
        w.box(s,16.94,right-left,.30,.09,edge,.14)
        if m.detail and left>4:
            for x,width in ((5.35,.47),(6.88,1.26)):
                w.panel(x,17.22,width,.53,edge,.245)
                w.panel(x,17.28,width-.12,.41,olive,.28)
    for s in (.34,2.25,2.91,4.77,5.91,7.79):
        for z,d,h in ((16.78,.32,.28),(17.06,.44,.19),(17.25,.34,.32),(17.57,.61,.44)):
            w.box(s,z,.245,d,h,olive,d/2)
        if m.detail:
            for z,d in ((17.04,.49),(17.81,.67)):
                w.box(s,z,.31,d,.085,edge,d/2)
    for z,d,h,t in ((18,.62,.19,olive),(18.19,.76,.08,edge),(18.27,.81,.13,olive)):
        w.box(4.05,z,8.12,d,h,t,d/2)

    # Stoop and recessed-panel double door.
    x = 6.43
    w.panel(x,2.10,1.89,3.87,"281c1a",.06)
    w.panel(x,5.16,1.50,.55,glass("45535b"),.10)
    for side in (-1,1):
        s = x+side*1.05
        w.box(s,2.10,.29,.39,3.83,stone,.18)
        w.box(s,5.65,.35,.46,.21,lip,.21)
        if m.detail:
            for z,h in ((2.32,.77),(3.28,1.66)):
                w.panel(x+side*.39,z,.65,h,"70432a",.11)
                w.panel(x+side*.39,z+.08,.51,h-.16,"48291d",.15)
    for z,width,d,h,t in ((5.88,2.58,.5,.14,lip),(6.02,2.49,.44,.27,stone),
                          (6.29,2.75,.63,.13,lip),(6.42,2.56,.51,.26,stone)):
        w.box(x,z,width,d,h,t,d/2)
    w.box(x,0,2.39,1.15,2.1,stone,.575)
    w.box(2.65,1.99,5.16,.96,.13,iron,.48)
    for i in range(11):
        out = 1.15+(10.5-i)*.27
        h = (i+1)*.175
        w.box(x,0,2.39,.27,h,stone,out)
        if m.detail:
            w.box(x,h-.05,2.45,.32,.05,lip,out+.02)
    for s in (5.35,7.51):
        m.beam(w.pt(s,1.10,4),w.pt(s,3.05,1.08),.055,iron,6)
        w.box(s,3.01,.09,1.12,.09,iron,.56)
        w.box(s,.16,.14,.14,1.13,iron,4)
        if m.detail:
            m.column(*w.xy(s,4),1.29,.12,.18,iron,8,upper=.045)
            for i in range(12):
                w.box(s,.175*(i+1),.05,.05,.99,iron,3.98-i*.263)
    for z in (2.24,2.89,3.05):
        w.box(2.69,z,5.23,.07,.06,iron,.94)
    for i in range(33 if m.detail else 9):
        w.box(.11+i*(.16 if m.detail else .64),2.12,.045,.05,.95,iron,.94)
    if m.detail:
        w.box(.095,0,.105,.16,17,iron,.12)
        for s in (1.33,3.82):
            w.box(s,2.13,1.12,.38,.26,"37352e",.61)
            w.box(s,2.39,1.17,.42,.28,"475b36",.61)

    # Rear garden openings and the tall glazed face below the roof grid.
    for s in (1.48,4.04,6.61):
        for z in (.65,3.86,7.16):
            light(m.wall(L,M),s,z,1.68,2.47)
        light(m.wall(D,C),s,18.61,1.87,2.05)
    for s in (.78,2.21):
        light(m.wall(E,F),s,15.1,.87,3.92)
    for s in (.69,1.96,3.23,4.5):
        for z,h in ((10.98,2.66),(14.45,5.68)):
            light(m.wall(F,G),s,z,1.05,h)
    for s in (.81,2.2,3.59):
        light(m.wall(K,J),s,10.96,1.11,2.61)

    # A dark gridded roof surface, pale edging, narrow front strip and plant.
    def grid(x,y,z,width,depth,n):
        m.box(x,y,z,width,depth,.12,metal("515c61"),top=glass("4d6573"))
        if m.detail:
            for i in range(n+1):
                m.box(x-width/2+i*width/n,y,z+.12,.045,depth,.05,"aab1ae")
            for i in range(3):
                m.box(x,y-depth/2+i*depth/2,z+.12,width,.05,.04,"aab1ae")
    for s in (-3.39,4.46):
        m.box(s,1,20.81,.16,8.81,.19,"bab4a5")
    grid(.54,-1.35,20.81,7.53,3.64,8)
    grid(-1.24,8.38,18.4,3.52,4.78,4)
    for s in (-3.36,4.44):
        m.box(s,8.39,18.4,.14,5.77,.31,"ada698")
    for x,y,z in ((2.22,-5.1,10.5),(3.72,-5.1,10.5),(-2.37,-4.73,14.1)):
        m.box(x,y,z,1.22,1.42,.82,metal("bab6a6"))
        if m.detail:
            m.column(x,y,z+.82,.45,.085,iron,12)
            m.column(x,y,z+.905,.17,.05,"888779",8)
