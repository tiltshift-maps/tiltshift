"""Bridgefront at Main and Front. Local x follows Front toward Main."""
from art import ashlar, glass, metal, room_window

PLACE = dict(name="Bridgefront", at=[-73.99092811, 40.70271209], angle=-2.558,
             group="building", view=[1,-1,17,19.32,23,-33], frame=390, detail=58,
             replace=[[0,0,3,3]])

W, N = -11.808, 6.85
# All intermediate surveyed arc vertices retained on the street wall.
ROUND = [(6.374,-7.062),(6.952,-7.083),(7.529,-7.042),(8.098,-6.939),
         (8.652,-6.775),(9.186,-6.553),(9.693,-6.273),(10.166,-5.942),
         (10.601,-5.56),(10.993,-5.134),(11.336,-4.669),(11.627,-4.169),
         (11.863,-3.641),(12.04,-3.09),(12.157,-2.523),(12.212,-1.947),
         (12.205,-1.369)]
CROWN = [(4.58,-2.54),(5.55,-2.38),(6.38,-1.98),(6.94,-1.45),
         (7.33,-.93),(7.72,-.18),(7.81,.9)]
STONE, EDGE, IRON = "e3c9a4", "f8e4c1", "343639"
COPPER = metal("b75735")


def opening(m, w, s, z, width, height, divisions, shop=False):
    assert width > .46 and height > .6 and divisions >= 1
    color = ("648390","769397","577383")[round(s*4+z)%3]
    paint = glass("42616a") if shop else room_window(color, *w.pt(s,z+height/2))
    out = .107 if shop else .074
    w.panel(s,z,width,height,IRON,out)
    w.panel(s,z+.09,width-.16,height-.18,paint,out+.035)
    if m.detail:
        for j in range(1,divisions):
            w.panel(s+width*(j/divisions-.5),z+.07,.065,height-.14,IRON,out+.075)
        for f in ((.19,.72,.87) if shop else (.34,.69)):
            w.panel(s,z+height*f,width-.1,.058,IRON,out+.095)
        if not shop:
            w.box(s,z-.07,width+.05,.21,.085,"be9979",.06)


def balcony(m,w,s,z,width):
    w.box(s,z,width,1.13,.17,"98816b",.52)
    ends = [s-width/2+.07,s+width/2-.07]
    def line(a,b,r=.031):
        m.wire(a,b,r,IRON)
    for h in ([.27,1.12,1.24] if m.detail else [1.24]):
        line(*(w.pt(x,z+h,1) for x in ends),.04)
        for x in ends:
            line(w.pt(x,z+h,.05),w.pt(x,z+h,1))
    count = 20 if m.detail else 4
    for j in range(count+1):
        x = ends[0]+j*(width-.14)/count
        line(w.pt(x,z+.15,1),w.pt(x,z+1.24,1),.036 if j%5==0 else .017)
    if m.detail:
        for x in ends:
            for d in (.22,.4,.6,.8):
                line(w.pt(x,z+.16,d),w.pt(x,z+1.21,d),.018)


def flute(m,p,z,top):
    # Slender oxide shafts open into bells above the last window head.
    n = 10 if m.detail else 6
    m.column(*p,z,.122,top-z-1.32,COPPER,n,cap=False)
    m.column(*p,top-1.32,.122,1.32,COPPER,n,upper=.66,cap="813f30")
    if m.detail:
        m.column(*p,top-.08,.67,.09,metal("8f422e"),n)


def build(m):
    for upper,arc,indices,lines,levels,z,top in [
        (False,ROUND,[0,3,6,8,10,13,16],[W,-8.45,-4.1,.25,3.33,6.374],6,4.55,25.7),
        (True,CROWN,[0,2,4,6],[W,-8,-4,-.9,1.85,4.58],3,25.7,37.1)]:
        east = 7.81 if upper else 12.204
        outline = [arc[i] for i in indices] if upper else arc
        ring = [(W,arc[0][1])]+outline+[(east,N),(W,N)]
        if not upper:
            # Extend below the downhill grade (-.307 m) at both detail levels.
            m.prism(ring,-.40,4.55,ashlar("cfb493"),cap=False)
        m.prism(ring,z,top,STONE,cap="9e988e" if upper else "b8a893")
        front = m.wall(ring[0],arc[0])
        main = m.wall(arc[-1],ring[-2])
        bays = []
        for wall,breaks,bal in [(front,[x-W for x in lines],(1,2)),
                                (main,[0,3.45,main.length],(1,))]:
            for i,(a,b) in enumerate(zip(breaks,breaks[1:])):
                bays.append((wall,(a+b)/2,b-a,False,i in bal and not upper))
            for a in breaks[1:]:
                x = min(a,wall.length-.2)
                wall.box(x,z,.36,.24,top-z+.16,EDGE,.035)
                wall.box(x,top-.39,.53,.37,.56,"edd3af",.055)
            wall.box(wall.length/2,top-.22,wall.length,.24,.24,EDGE,.01)
        for a,b in zip(indices,indices[1:]):
            wall = m.wall(arc[a],arc[b])
            bays.append((wall,wall.length/2,wall.length,True,False))
        for i in indices:
            flute(m,arc[i],z,top+.24)
        for wall,s,width,curve,deck in bays:
            if not upper:
                entry = wall is main and deck
                opening(m,wall,s,.14,width-(.18 if curve else .47),3.56,
                        1 if curve else 4,True)
                wall.box(s,3.86,width,.36,.65,"dab78d",.09)
                if not curve:
                    wall.box(s-width/2+.19,0,.33,.34,3.85,ashlar("e7c89e"),.065)
                if entry:
                    wall.box(s,3.52,width-.22,1.05,.17,metal("564e46"),.48)
                    for k in (-1,1):
                        wall.box(s+k*.14,1.05,.055,.12,.84,"d0bf98",.21)
            step = (top-z-(1.05 if upper else .82))/levels
            for j in range(levels):
                floor = z+j*step
                opening(m,wall,s,floor+(.23 if deck else .43),
                        width-(.20 if curve else .57),step-(.71 if deck else .99),
                        1 if curve else 4 if deck else 3)
                if deck:
                    balcony(m,wall,s,floor,width-.36)
        # Party faces below adjacent roofs remain blind.
        back = m.wall(ring[-2],ring[-1])
        west = m.wall(ring[-1],ring[0])
        for wall,count,limit in [(back,6,20.2),(west,3,14.3)]:
            for j in range(levels):
                h = z+j*step+.65
                if h < limit:
                    continue
                for i in range(count):
                    if wall is back and i in (1,2):
                        continue
                    opening(m,wall,(i+.5)*wall.length/count,h,1.64,1.87,2)
        if upper:
            continue
        guard = [(W+.14,-6.77)] + [(x-.28*(x-6.37)/5.84,y+.27*(-1.37-y)/5.69)
                                    for x,y in ROUND] + [(11.92,N-.14)]
        for a,b in zip(guard,guard[1:]):
            wall = m.wall(a,b)
            n = int(wall.length/1.5)+1
            for j in range(n+1):
                x = wall.length*j/n
                m.wire(wall.pt(x,top),wall.pt(x,top+1),.032,IRON)
            m.wire(wall.pt(0,top+1),wall.pt(wall.length,top+1),.04,IRON)
        if m.detail:
            for x in (-9,-4,1):
                m.box(x,-5.85,top,2.2,.58,.42,"896d58",top="56694a",bottom=False)
            for y in (1.5,4.5):
                m.box(10.95,y,top,.65,1.95,.47,"896d58",top="657752",bottom=False)
            for i in range(7):
                m.box(-10.35+i*1.42,1.03,37.1,1.36,6.7,.042,"b5ada1",bottom=False)

    # Recessed service court with a high metal screen along the north edge.
    m.box(1.39,5.25,37.1,12.84,3.18,2.89,metal("888984"),top="565858",bottom=False)
    for x in (-4.94,7.72):
        m.box(x,5.25,39.99,.16,3.18,.51,"bdbbb0",bottom=False)
    for y in (3.74,6.76):
        m.box(1.39,y,39.99,12.5,.16,.51,"bdbbb0",bottom=False)
    for x in (-3.6,-1.3,1.0,3.3,5.6):
        m.box(x,5.25,39.99,1.74,1.46,.38,"a5a7a3",bottom=False)
        if m.detail:
            for j in range(5):
                m.box(x,3.63,38+j*.29,1.75,.12,.105,metal("515557"))
    for x in (-8.9,-6.9):
        m.box(x,4.65,37.1,1.45,1.65,.72,metal("aeb1a9"),bottom=False)
        if m.detail:
            m.column(x,4.65,37.82,.52,.09,"454849",10)
