"""111 Kent, with local X running up Kent toward North 8th."""
from art import brick, clear_glass, glass, metal, room_window

# NYC ring in frontage coordinates, clockwise from North 8th.
# Keep the projecting Kent corner. Follow tile 5_-4 walls 1 and 2
# behind it, snapping inward to the mesh's 5 mm grid.
site = [(31.713,19.213),(31.72,18.57),(31.11,18.56),(31.43,-1.055),
        (27.37,-1.18),(23.06,-1.25),(23.06,-1.31),
        (7.574,-1.451),(7.959,-24.918),(7.925,-25.628),(6.15,-25.662),
        (-3.282,-25.818),(-21.851,-26.126),(-21.872,-24.85),
        (-22.496,13.495),(-22.287,19.215)]

PLACE = dict(name="111 Kent Avenue", group="building", angle=49.8,
             at=[-73.96121286,40.72038345], view=[-2,3,10,19.15,57,105],
             frame=410, detail=52, replace=[[0,0,3,3]])

clay = brick('c7926a')
sill = metal('ded8ca')
frame = metal('b7c2bf')
vent = metal('394751')
deck = 'c9bda9'
rail = clear_glass('80b7bd')
bays = [-11, -1, 9, 19]


def build(m):
    def pane(w, s, z, width, height, cols=2, tint=None):
        assert width > 0 and height > 0 and cols > 0
        tint = tint or room_window('487383', *w.pt(s,z))
        w.panel(s,z,width,height,tint,.048)
        if m.detail:
            for i in range(cols+1):
                w.panel(s+width*(i/cols-.5),z,.065,height,frame,.09)
            for h in (.06,height*.72,height-.06):
                w.panel(s,z+h-.035,width,.07,frame,.12)

    def guard(a,b,z):
        w = m.wall(a,b)
        d = w.length
        assert d > 0
        w.panel(d/2,z,d,.96,rail,0)
        w.panel(d/2,z+.96,d,.065,frame,0)
        n = int(d/(1.55 if m.detail else 3))+1
        for i in range(n+1):
            w.panel(d*i/n,z,.06,.96,frame,.025)

    def balcony(w,s,z,hand):
        # A folded, full-height glazed windbreak at one end of the slab.
        ring = [w.xy(s+u,zoff) for u,zoff in
                [(-2.45,0),(-2.45,1.72),(2.45,1.72),(2.45,0)]]
        m.prism(ring,z,z+.19,sill,bottom=True)
        a,b,c,d = ring
        if hand < 0:
            a,b,c,d = d,c,b,a
        end = w.xy(s-hand*.64,1.72)
        for p,q in [(a,b),(b,end)]:
            guard(p,q,z+.19)
        tip = w.xy(s+hand*1.12,0)
        inner = w.xy(s-hand*.64,0)
        m.cap([end,c,tip,inner],z+3,sill)
        shade = room_window('426d80', *w.pt(s+hand*2,z))
        for p,q in [(end,c),(c,tip),(inner,end)]:
            face = m.wall(*((p,q) if hand>0 else (q,p)))
            pane(face,face.length/2,z+.19,face.length,2.81,1,shade)
            if m.detail:
                face.panel(face.length/2,z+1.2,face.length,.07,frame,.12)

    m.prism(site[::-1],0,3.34,clay,deck)
    kent = m.wall(site[0],site[-1])
    seventh = m.wall(site[-1],site[-2])
    for i in range(10):
        pane(kent,2.7+5.4*i,.36,4.52,2.78,4,glass('365460'))
    pane(seventh,.76,.33,1.05,2.8,1,glass('426373'))
    pane(seventh,3.51,.04,2.87,3.12,4,glass('243d48'))
    if m.detail:
        seventh.box(3.51,2.74,3.08,.32,.12,sill,.13)
        for x in (3.39,3.63):
            seventh.box(x,.86,.055,.14,.94,frame,.16)
    side = m.wall(site[-2],site[-3])
    for i in range(5):
        pane(side,4+i*6,.37,5,2.69,4,glass('3e616b'))
    pane(side,34.9,.04,5.3,3,5,vent)
    if m.detail:
        for j in range(11):
            side.panel(34.9,.22+j*.24,5.3,.045,frame,.1)

    # Paved courtyard and open trellis on the low podium.
    for x in (-4,1):
        for y in (-14,-8):
            m.box(x,y,3.34,.18,.18,2.6,vent)
        m.box(x,-11,5.94,.22,6.3,.17,vent)
    n = 14 if m.detail else 6
    for j in range(n):
        m.box(-1.5,-14+6*j/(n-1),6.11,5.45,.16,.13,vent)
    for y in (-21,-17,-6):
        m.box(5.5,y,3.34,2.4,3.25,.53,frame,top='687954')
    for x in (3,7,11,15,19):
        m.box(x,.1,3.34,3.7,1.18,.63,sill,top='78845a')

    # Street corner wraps five levels. Floor plates recede down North 7th.
    for i in range(5):
        z = 3.34+3*i
        back = [-25.55,-25.55,-20.5,-15,-9.5][i]
        # Preserve original bay stations and room seeds on both long faces.
        right = 31.7413 if i < 3 else 24
        rear = 31.994 if i < 3 else 24
        end_x = 31.125 if i < 3 else right
        back_x = 31.38 if i < 3 else rear
        ring = [(-22.25,19.2),(-22.25,12.4),(-20.55,12.4),
                (-20.55,back),(-7,back),(-7,-3),(0,2),(back_x,2),
                (end_x,17.48),(-15.45,17.48),(-15.45,19.2)]
        m.prism(ring,z,z+3,clay,deck)
        for a,b in [(ring[0],ring[1]),(ring[-1],ring[0])]:
            w = m.wall(a,b)
            pane(w,3.4,z+.19,6.7,2.76,8)
            l = 5.42 if a==ring[0] else 1.38
            w.panel(l,z+.19,.74,2.76,vent,.155)
            if m.detail:
                for j in range(10):
                    w.panel(l,z+.32+j*.26,.74,.05,frame,.2)
            w.box(3.4,z,6.8,.21,.18,sill,.07)
            guard(w.xy(3.4-1.28,.23),w.xy(3.4+1.28,.23),z+.18)
        for wall,count in [(m.wall(ring[8],ring[9]),4),
                           (m.wall(ring[2],ring[3]),[4,4,4,3,2][i])]:
            wall.panel(wall.length/2,z,wall.length,.135,sill,.045)
            for j in range(count):
                s = end_x-bays[3-j] if wall.a==ring[8] else 4.1+8.28*j
                pane(wall,s,z+.22,3.84,2.65,3)
                balcony(wall,s,z,(-1)**(i+j))
                if wall.a==ring[8]:
                    for dx in (-3.52,3.52):
                        pane(wall,s+dx,z+.61,1.58,2.25)
                elif s+5.3<wall.length:
                    pane(wall,s+4.14,z+.63,2.18,2.13)
        if i < 2:
            pane(m.wall(ring[2],ring[3]),34.8,z+.38,4.25,2.42,4)
        if right>25:
            pane(m.wall(ring[8],ring[9]),4+end_x-right,z+.24,5.1,2.54,4)
        for k,n in [(4, max(1,int((-3-back)/4))), (5,2),(6,round(right/4)),(7,4)]:
            if k == 7 and i < 3:
                continue
            w = m.wall(ring[k], (rear,2) if k == 6 else ring[k+1])
            for j in range(n):
                pane(w,(j+.5)*w.length/n,z+.55,2.42,2.31)
        if i>1:
            w = m.wall(ring[3],ring[4])
            for j in range(3):
                pane(w,2.3+4.4*j,z+.3,3.25,2.52,3)
        if i>=1:
            guard(ring[3],ring[4],z+3)
    for a,b in [(ring[-1],ring[0]),(ring[0],ring[1]),(ring[2],ring[3]),
                (ring[8],ring[9])]:
        guard(a,b,18.34)

    # Four Kent pavilions on a continuous setback apartment floor.
    crown = [(-17,-6),(-9,-6),(-9,4),(22,4),(22,13)]
    for x in reversed(bays):
        crown.extend([(x+2.88,13),(x+2.88,17.4),(x-2.88,17.4),(x-2.88,13)])
    crown += [(-17,13)]
    m.prism(crown,18.34,21.34,clay,'d4cbbc')
    for a,b in zip(crown,crown[1:]+crown[:1]):
        w = m.wall(a,b)
        n = max(1,round(w.length/4))
        width = w.length/n-.72
        # The 0.12 m return stays brick beneath the continuous sill.
        if width > 0:
            for j in range(n):
                pane(w,(j+.5)*w.length/n,18.48,width,2.18,3)
        w.panel(w.length/2,21.19,w.length,.15,sill,.06)
    if m.detail:
        for x in bays:
            for y in (14.5,15.8):
                m.box(x,y,21.42,2.18,.61,.25,vent,top='939a89')
        for y in (-4,4):
            m.box(-13,y,21.42,2.2,1,.3,vent,top='939a89')
    for x in bays:
        m.box(x,15.1,21.34,5,3.8,.08,'627961')
    m.box(-13,1,21.34,6,12,.08,'758268')
    m.box(3,6.2,21.34,24,2.6,.68,vent)
    for j in range(9):
        x = -7.5+j*2.63
        m.box(x,6.2,22.02,2.28,2,.48,frame)
        if m.detail:
            m.column(x,6.2,22.5,.71,.07,vent,10)
    m.box(-10.6,9.6,21.34,4.25,3,1.97,clay,top=frame)
    m.box(18.4,7.8,21.34,4.6,5.4,1.4,vent,top=frame)
    # Pool terrace above lower end of the northern wing.
    m.box(27.85,10,12.34,3.7,9,.12,sill,top=glass('3a98a5'))
    guard((30.99,2),(30.99,17.48),12.34)
    guard((30.99,17.48),(24,17.48),12.34)
    if m.detail:
        for j in range(4):
            m.box(25,6+j*2.4,12.34,1.36,.74,.26,'b26848')
