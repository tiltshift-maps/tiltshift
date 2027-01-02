"""The Beacon Tower. Local X follows York towards the bridge."""
from art import brick, metal, glass, room_window

PLACE = dict(name="The Beacon Tower", at=[-73.98827218, 40.70176848],
             angle=-2.62, group="building", replace=[[0, 0, 2, 2]],
             view=[-4.5, 0, 46.5, 18.33, 60, 32])

red = brick("ad5741")
silver = metal("b7b3ab")
frame = metal("e0dfd6")
seam = metal("756f6c")
deck = "c6bfb3"
bronze = metal("514e4c")


def build(m):
    # York podium, garden notch and skylit eastern annex
    W, E, N = -19.42, 10.06, 8.67
    S = -11.58
    outline = [(W,S), (E,S), (E,1.10), (26.62,1.10), (26.62,10.30),
               (E,10.30), (E,N), (W,N)]
    m.prism(outline, 0, 6.2, "afa699", cap=deck)

    def block(a,b,c,d,z,h,tint,roof=deck):
        assert b > a and d > c and h > z
        m.box((a+b)/2, (c+d)/2, z, b-a, d-c, h-z, tint, top=roof, bottom=False)

    # The west and east brick shoulders terminate two floors apart.
    L, A, B, D = -15.70, -7.64, 1.73, 3.80
    F, G, H = -7.41, -2.97, -8.85
    block(L,A,F,G,6.2,65.2,red)
    block(A,B,H,F,6.2,24.8,silver)
    block(A,B,F,G,6.2,83.4,silver)
    block(B,E,F,G,6.2,72.6,red)
    block(L,D,G,N,6.2,87.9,red)
    block(D,E,G,N,6.2,80,silver)

    def south(a,b,y):
        return m.wall((a,y),(b,y))

    def west(a,b,x):
        return m.wall((x,b),(x,a))

    def east(a,b,x):
        return m.wall((x,a),(x,b))

    # Windows arranged in double-storey frames with pale spandrels.
    def bays(w, layout, first, stop, top, masonry=False, start=6.2):
        for s,width in layout:
            assert width > .35 and width/2 < min(s,w.length-s)
            if masonry:
                w.panel(s,start,width+.12,top-start-1.32,silver,.042)
            for floor in range(first,stop):
                z=max(start+.40,6.75+floor*3.65)
                tint=room_window("507380",*w.pt(s,z))
                w.panel(s,z,width,2.32,tint,.092)
                if m.detail:
                    w.panel(s,z+1.81,width,.084,frame,.142)
                    w.panel(s,z-.095,width+.08,.135,frame,.128)
                    w.panel(s,z,.085,1.81,frame,.147)
                    for sign in (-1,1):
                        w.panel(s+sign*(width/2-.04),z,.08,2.32,frame,.14)
                    if floor%2==0:
                        for k in range(3):
                            w.panel(s,z+2.48+.28*k,width,.05,"908b86",.101)
        if not masonry:
            w.panel(w.length/2,start,w.length,top-start,silver,.035)
            for i in range(first+2,stop,2):
                w.panel(w.length/2,6.16+i*3.65,w.length,.12,seam,.105)
        for dz in (.15,.53):
            w.panel(w.length/2,top-dz,w.length,.095,seam,.11)

    left=[(2.10,1.38),(3.62,1.38),(6.02,1.37)]
    right=[(1.91,1.39),(4.59,1.4),(6.14,1.4)]
    centre=[(1.92,1.36),(3.49,1.36),(5.88,1.36),(7.45,1.36)]
    bays(south(L,A,F),left,0,16,65.2,True)
    bays(south(B,E,F),right,0,18,72.6,True)
    bays(south(A,B,H),centre,0,5,24.8)
    bays(south(A,B,F),centre,5,21,83.4,start=24.8)
    bays(south(L,A,G),left,16,22,87.9,start=65.2)
    bays(south(A,B,G),centre,21,22,87.9,start=83.4)
    bays(south(B,E,G),right,18,20,80,start=72.6)
    bays(south(B,D,G),[(1.02,1.36)],20,22,87.9,start=80)
    bays(west(F,G,L),[(2.19,1.46)],0,16,65.2,True)
    bays(west(.42,N,L),[(2.2,1.43),(3.78,1.43),(6.47,1.39)],0,22,87.9,True)
    bays(west(G,.42,L),[(1.68,1.45)],0,22,87.9)
    bays(west(F,G,A),[(2.21,1.35)],16,21,83.4,start=65.2)
    bays(east(F,G,B),[(2.21,1.35)],18,21,83.4,start=72.6)
    bays(east(F,G,E),[(2.22,1.45)],0,18,72.6,True)
    bays(east(G,N,E),[(1.82,1.44),(4.62,1.45),(6.19,1.45),(9.5,1.49)],0,20,80)
    bays(east(G,N,D),[(2.15,1.45),(6.1,1.48),(7.72,1.48)],20,22,87.9,start=80)

    # Street-level stone fascia, lobby, vehicle opening and York glazing
    adams=west(S,N,W)
    york=south(W,E,S)
    for w,sections in [(adams,[(.55,6.1,2),(6.7,13.4,3),(14,19.75,3)]),
                       (york,[(.56,8.32,4),(9,18.68,5),(19.3,28.88,5)]),
                       (south(E,26.62,1.1),[(.65,15.88,7)])]:
        w.panel(w.length/2,4.42,w.length,1.56,silver,.05)
        w.panel(w.length/2,5.99,w.length,.18,bronze,.09)
        for a,b,n in sections:
            width=(b-a)/n
            assert width>.18
            for i in range(n):
                x=a+(i+.5)*width
                garage=w is adams and a<1
                tint=bronze if garage else room_window("395764",*w.pt(x,.22))
                w.panel(x,.22,width-.1,3.96,tint,.06)
                if m.detail:
                    for j in range(1,10 if garage else 3):
                        w.panel(x,.21+j*(.39 if garage else 1.5),width-.1,.08,frame,.12)
        if m.detail:
            for i in range(1,round(w.length/2)):
                w.panel(i*2,4.43,.048,1.53,seam,.10)
    adams.box(10.05,3.49,7.6,2.08,.24,bronze,.94)
    for s in (8.84,10.04,11.24):
        adams.box(s,.06,.11,.25,3.43,frame,.1)
    # Roof light over the garden wing, and canopy glazing along York
    for x,y,w,d in [(18,5.6,6,2.7),(7,-9.52,4.8,3.5)]:
        m.box(x,y,6.2,w,d,.36,metal("858681"),top=glass("61828c"))
        for i in range(7):
            m.box(x+(i-3)*(w-.12)/6,y,6.56,.09,d,.09,frame)
    for x in (-9.6,2.75):
        m.box(x,-9.99,6.2,2.7,1.12,.55,"918a7e")

    # Shallow terrace curbs, inset to leave the exterior trim legible.
    for a,b,y,z in [(L,A,F,65.2),(B,E,F,72.6),(A,B,F,83.4),(D,E,G,80)]:
        m.box((a+b)/2,y+.10,z,b-a,.20,.47,seam,top=frame)
        for x in (a+.09,b-.09):
            m.box(x,y+2.16,z,.18,3.92,.47,seam,top=frame)

    # Pale gridded surfaces on the roof beside the screened plant.
    for a,b,c,d,n,k in [(L+.22,.12,G+.18,1.68,12,4),(.24,D-.18,G+.18,N-.22,3,9)]:
        block(a,b,c,d,87.9,88.06,seam,frame)
        if m.detail:
            dx,dy=(b-a)/n,(d-c)/k
            assert min(dx,dy)>.09
            for i in range(n):
                for j in range(k):
                    x,y=a+i*dx+.04,c+j*dy+.04
                    m.cap([(x,y),(x+dx-.08,y),(x+dx-.08,y+dy-.08),
                           (x,y+dy-.08)],88.11,metal("aeb8bb"))

    # Open-backed U screen around the tank, fans and lift bulkhead
    block(-12.76,-1.18,2.62,8.60,87.9,91.5,"93928a")
    rim=metal("d5d8d6")
    for a,b,c,d in [(-13.27,-.45,1.93,2.62),(-13.27,-12.76,2.62,N),
                    (-1.18,-.45,2.62,N)]:
        block(a,b,c,d,87.9,98.2,"acb2b1",rim)
    for w in (south(-13.27,-.45,1.93),west(1.93,N,-13.27),east(1.93,N,-.45)):
        for i in range(6):
            w.panel(w.length/2,88.15+i*1.65,w.length,.19,rim,.08)
            if m.detail:
                for j in range(1,6):
                    w.panel(w.length/2,88.16+i*1.65+j*.27,w.length,.08,"838989",.06)
    m.column(-4.35,5.64,91.5,2.29,5.54,"88705b",16)
    m.column(-4.35,5.64,97.04,2.38,.81,"ad9480",16,upper=.22)
    for x,y,z in [(-9.8,5.6,91.5),(6.55,5.28,80),(-10.3,-5.2,65.2),(7,-5.1,72.6)]:
        m.box(x,y,z,3.21,2.14,1.05,"878784",top=silver)
        if m.detail:
            for dx in (-.79,.79):
                m.column(x+dx,y,z+1.05,.58,.12,bronze,10)
