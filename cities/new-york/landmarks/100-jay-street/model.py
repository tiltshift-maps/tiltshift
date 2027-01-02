"""J Condominium. Local Y follows Jay toward Front Street."""
from art import brick, metal, glass, pavers, room_window, standing_seam, window

PLACE = dict(name="J Condominium", at=[-73.98704249, 40.70198965],
             angle=-2.622, group="building", view=[0, 12, 46, 17.88, 47, 141],
             frame=358, detail=52, replace=[[0, 0, 6, 6]])

BASE = [(-7.214,-41.034),(16.66,-41.036),(16.663,29.043),
        (11.207,29.044),(11.208,34.908),(7.181,34.908),(7.181,42.178),
        (-12.529,42.18),(-16.847,30.748),(-16.848,-17.809),(-18.657,-18.984)]
COPPER = brick("ad6044")
PLUM = brick("885f58")
RIM = metal("decdb5")
STEEL = metal("757f82")
DECK = pavers("c9bca8")
BLUE = glass("466578")
LEVEL = [round(9.3+3.112*i,3) for i in range(25)] + [87.1,90.5,93.9,97.4,100.1]


def panes(m, w, s, z, width, h, paint):
    assert width > .35 and h > .6 and s-width/2 >= -.001 and s+width/2 <= w.length+.001
    w.panel(s,z,width,h,paint,.055)
    if m.detail:
        w.panel(s,z+h*.74,width,.065,RIM,.103)
        if width > 1.2:
            w.panel(s+width*.12,z,.075,h,RIM,.115)


def podium(m):
    m.prism(BASE,0,9.3,PLUM,DECK)
    south,east,entry,lobby,doors,side,front = m.walls(BASE)[:7]
    for w,n in [(front,4),(east,14),(south,4)]:
        bay = w.length/n
        for i in range(n):
            s = (i+.5)*bay
            garage = (w is east and i in (4,5)) or (w is south and i==1)
            if garage:
                w.panel(s,.02,bay-.14,3.7,metal("424346"))
                if m.detail:
                    for j in range(7):
                        w.panel(s,.42+j*.45,bay-.24,.07,STEEL,.09)
            else:
                panes(m,w,s,.23,bay-.59,3.94,BLUE)
                if m.detail:
                    w.box(s,4.2,bay-.28,.23,.55,STEEL,.07)
                    for t in (-1,1):
                        w.panel(s+t*bay*.28,.23,.08,3.94,RIM,.14)
            if w is east and i<7 or w is south and i>=2:
                panes(m,w,s,4.98,bay-.78,4.05,glass("72919c"))
            else:
                w.panel(s,5.77,.55,3.1,BLUE)
    for w in (entry,lobby,doors):
        panes(m,w,w.length/2,.1,w.length-.25,8.6,BLUE)
        if m.detail:
            for j in range(1,6):
                w.panel(w.length/2,1.4*j,w.length-.22,.085,STEEL,.15)
    for s in (1.34,2.65):
        doors.panel(s,.09,1.26,2.78,window("9c9278"),.21)
    m.prism([(7.16,34.75),(11.26,34.75),(12.42,36.8),(13.12,40.6),
             (7.16,40.6)],3.25,3.72,STEEL,metal("a1b3b6"),bottom=True)
    for y in (36,39.8):
        m.wire((7.16,y,6.25),(12,y,3.66),.055,"888783")
    # York health club, with a raised clerestory and falling metal roof.
    m.box(9.84,-22.44,9.3,13.62,13.12,3.4,STEEL,top=DECK,bottom=False)
    m.box(9.84,-35.02,9.3,13.62,12.04,3.4,STEEL,top=False,bottom=False)
    for a,b in [((3.03,-41.04),(16.65,-41.04)),((16.65,-41.04),(16.65,-15.88))]:
        w=m.wall(a,b)
        if m.detail:
            for j in range(11):
                w.panel(w.length/2,9.56+j*.285,w.length,.065,"515c61",.032)
        panes(m,w,5.45,10.45,10.6,1.35,BLUE)
    roof=[(3.03,-41.04,14.38),(16.65,-41.04,14.38),
          (16.65,-29,12.7),(3.03,-29,12.7)]
    for a,b in zip(roof,roof[1:]+roof[:1]):
        if a[2]>12.7 or b[2]>12.7:
            m.quad((*a[:2],12.7),(*b[:2],12.7),b,a,STEEL)
    m.quad(*roof,standing_seam("89877f"))
    # Low deck planters and trellis on the bridge side.
    for y in (-26,-21,-15,38.8):
        m.box(-4,y,9.3,6,1,.6,"968168",top="777f52",bottom=False)
    if m.detail:
        for x in (-7,-1):
            m.box(x,-23.5,11.61,.21,3.33,.18,STEEL)
            for y in (-25,-22):
                m.box(x,y,9.3,.16,.16,2.5,STEEL)
        for j in range(6):
            m.box(-4,-25+j*.6,11.78,6.4,.13,.18,RIM)


def balcony(m,w,s,z,width):
    w.box(s,z,width,1.6,.17,STEEL,.74)
    for side in (-1,1):
        u=s+side*(width/2-.06)
        m.wire(w.pt(u,z+.16,1.47),w.pt(u,z+1.15,1.47),.054,"d4c7b0")
        m.wire(w.pt(u,z+1.15),w.pt(u,z+1.15,1.47),.052,"d4c7b0")
    w.panel(s,z+.16,width-.12,.93,glass("75858c"),1.47)
    w.panel(s,z+1.09,width,.085,RIM,1.5)
    if m.detail:
        for k in range(-3,4):
            w.panel(s+k*width/8,z+.16,.045,.94,RIM,1.51)


def apartments(m,a,b,first,last,bays,bal=None):
    w=m.wall(a,b)
    for i in range(first,last):
        z,h=LEVEL[i],LEVEL[i+1]-LEVEL[i]
        if m.detail:
            w.panel(w.length/2,z,w.length,.126,RIM,.09)
        for s,width in bays:
            high=width>=2.55
            sill=.21 if high else .71
            panes(m,w,s,z+sill,width,h-sill-.21,
                  room_window("668697" if high else "4e697c",*w.pt(s,z)))
        if bal and 3<=i<last-1:
            balcony(m,w,bal[0],z,bal[1])


def build(m):
    podium(m)
    # Bottom to top, each terrace drops a piece of the south and east sides.
    A=(-8.82,37.39)
    B=(-1.56,35.91)
    C=(-1.56,37.23)
    D=(6.58,37.23)
    E=(6.58,34.9)
    F=(11.2,34.9)
    G=(11.2,29.02)
    H=(10.34,29.02)
    I=(10.34,17.62)
    J=(11.84,17.62)
    K=(11.84,7.15)
    L=(13.52,7.15)
    M=(13.52,-12.39)
    N=(3.04,-12.39)
    O=(3.04,-11.36)
    P=(-5.09,-11.36)
    curve=[A,(-9.65,30.85),(-9.6,25.85),(-9.07,20.93),(-7.91,16.1),
           (-6.89,12.96),(-5.56,9.89)]
    foot=[(-6.02,-3.4),(-8.98,5.77),(-10.19,10.05),(-10.19,16.83)]
    # A continuous recessed red backing behind the three glass leaves.
    back=[A,(-9.65,30.85),(-9.6,25.85),(-9.07,20.93),(-8.55,16.83),
          (-8.45,10.05),(-8.2,5.77),foot[0]]
    rings=[back+[P,O,N,M,L,K,J,I,H,G,F,E,D,C,B],
           back+[(11.84,-3.4),J,I,H,G,F,E,D,C,B],
           curve+[(-4.52,2.17),(8.75,2.17),(8.75,8.46),(10.34,8.46),H,G,F,E,D,C,B],
           curve+[(6.58,9.89),(6.58,8.46),(10.34,8.46),H,G,F,E,D,C,B],
           curve+[(6.58,9.89),D,C,B]]
    for r,i,j in zip(rings,[0,25,26,27,28],[25,26,27,28,29]):
        m.prism(r,LEVEL[i],LEVEL[j],COPPER,DECK)
    apartments(m,M,L,0,25,[(1.55,2.96),(5.32,1.74),(9.6,2.1),(13.1,2.0),(17.85,3.2)])
    apartments(m,K,J,0,26,[(1.85,2.93),(5.1,1.05),(8.9,2.85)],(1.85,3.65))
    apartments(m,I,H,0,28,[(1.69,2.8),(6.1,2.12),(9.78,2.23)])
    apartments(m,G,F,0,28,[(1.12,.81),(3.94,3.73)])
    apartments(m,F,E,0,28,[(2.3,3.98)],(2.31,4.52))
    apartments(m,D,C,0,29,[(1.55,2.66),(6.5,2.91)])
    apartments(m,B,A,0,29,[(1.18,1.02),(5.66,3.14)])
    apartments(m,N,M,1,25,[(2,1.95),(5.5,1.23),(8.9,2.98)])
    apartments(m,P,O,0,25,[(1.64,3.13),(6.86,1.53)])
    apartments(m,A,back[1],0,29,[(1.56,3.0)])
    apartments(m,foot[0],P,0,7,[(2,1.45),(5.89,1.53)])
    for a,b in zip(back[1:],back[2:]):
        w=m.wall(a,b)
        count=round(w.length/2.9)
        apartments(m,a,b,0,9 if a[1]>17 else 8,
                   [((k+.5)*w.length/count,1.46) for k in range(count)])
    # Stepped bay windows, listed north to south. Returns are glass too.
    leaves=[
        ([(-10.93,32.8),(-11.23,25.77),(-10.53,18.73),(-10.15,16.86)],
         [(-7.8,16.86),(-7.8,32.8)],9,27),
        ([(-11.89,16.86),(-10.44,10.95),(-9.05,5.76)],
         [(-7.55,5.76),(-7.45,16.86)],8,26),
        ([(-10.94,5.76),(-8.48,-2.94),P],
         [(-4.1,-10.78),(-7.55,5.76)],7,25)]
    for path,tail,start,end in leaves:
        m.prism(path+tail,LEVEL[start],LEVEL[end],glass("7595a6"),DECK,bottom=True)
        for a,b in zip(path,path[1:]):
            w=m.wall(a,b)
            n=round(w.length/3.25)
            step=w.length/n
            for i in range(start,end):
                z=LEVEL[i]
                h=LEVEL[i+1]-z
                w.panel(w.length/2,z,w.length,.19,RIM,.04)
                for j in range(n):
                    s=(j+.5)*step
                    panes(m,w,s,z+.22,step-.11,h-.28,room_window("89aebd",*w.pt(s,z)))
                    if m.detail:
                        w.panel(s-step*.5+.03,z+.2,.075,h-.21,RIM,.09)
                        w.panel(s,z+.64,step-.12,.064,RIM,.111)
    # Recessed penthouses above the glass and the south terraces.
    for a,b in zip(curve[1:],curve[2:]):
        w=m.wall(a,b)
        apartments(m,a,b,27,29,[(w.length/2,w.length-.98)])
    for a,b,i,j,n in [
        ((-6.02,-3.4),(11.84,-3.4),25,26,5),
        ((-4.52,2.17),(8.75,2.17),26,27,4),
        (curve[-1],(6.58,9.89),27,29,3),
        ((6.58,9.89),D,28,29,7),
        ((10.34,8.46),I,26,28,2),
        ((11.84,-3.4),K,25,26,3)]:
        step=m.wall(a,b).length/n
        apartments(m,a,b,i,j,[((k+.5)*step,step*.69) for k in range(n)])
    for a,b,z in [(N,M,87.1),(P,O,87.1),((-6.02,-3.4),(11.84,-3.4),90.5),
                  ((-4.52,2.17),(8.75,2.17),93.9),((10.34,8.46),H,97.4),
                  ((16.52,-6.5),(16.52,28.9),9.3)]:
        w=m.wall(a,b)
        m.wire((*a,z+.94),(*b,z+.94),.059,"b7b8b1")
        count=round(w.length/2)
        for k in range(count+1):
            u=k*w.length/count
            m.wire(w.pt(u,z),w.pt(u,z+.94),.044,"969793")
    plant(m)


def plant(m):
    m.box(1.51,20.68,100.1,5.76,8.44,4.05,metal("999388"),bottom=False)
    m.column(1.51,20.68,104.15,2.47,3.25,"bf966e",16,cap="ad805e")
    if m.detail:
        for i in range(5):
            m.column(1.51,20.68,104.33+i*.69,2.51,.078,STEEL,16,cap=False)
    m.box(.2,12.55,100.1,3,4.1,2.8,STEEL,bottom=False)
    for x,y,z in [(-6,20,100.1),(-5,25,100.1),(3.5,31,100.1),(3.5,27.6,100.1),
                  (3.7,5.2,93.9),(-2,-1,90.5)]:
        m.box(x,y,z,3,2.5,1.4,"98948d",top="d7d3bf",bottom=False)
        if m.detail:
            for dx in (-.71,.71):
                m.column(x+dx,y,z+1.4,.53,.18,STEEL,8,cap="404852")
