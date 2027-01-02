"""Gramercy Towers. X points out to Third Avenue, Y to East 20th."""
from art import brick, glass, metal, room_window, window


PLACE = dict(name="Gramercy Towers · 32 Gramercy Park South",
             at=[-73.98494839, 40.73684446], angle=-28.56737,
             group="building", replace=[[0, 0, 2, 2]],
             view=[1, 2, 25, 18.68, 48, -102])

X, Y = 10.246, 21.31
base = [(-X,-Y), (X,-Y), (X,Y), (-X,Y)]
middle = [(-8.79,-Y),(6.44,-Y),(6.44,-18.62),(7.28,-18.62),
          (7.28,-1.27),(8.8,-1.27),(X,.03),(X,14.3),(7.69,14.3),
          (7.69,18.16),(.99,18.16),(.99,19.25),(-.99,Y),
          (-4.48,Y),(-6.37,19.3),(-8.79,19.3)]
upper = [(-7.53,-17.87),(5.28,-17.87),(5.36,-1.27),(8.8,-1.27),
         (X,.03),(X,9.14),(9,10.39),(5.59,10.39),(5.59,15.85),
         (.99,15.85),(.99,19.25),(-.99,Y),(-4.48,Y),(-6.37,19.3),
         (-6.37,15.94),(-7.32,15.94)]

clay = brick("b86b50")
stone = "d8c6af"
alloy = metal("c1bdb1")
vent = metal("52443f")
deck = "b8ada0"


def build(m):
    def bay(w, s, z, width, panes, seed):
        assert width > .5 and width/2 <= min(s,w.length-s)
        shade = ("486173","587385","6e8490","405566","8c999a")[seed%5]
        paint = room_window(shade, *w.pt(s,z))
        w.panel(s,z,width,1.58,paint,.055)
        if m.detail:
            w.panel(s,z-.07,width+.14,1.74,"433738",.025)
            w.panel(s,z-.045,width+.06,.07,alloy,.085)
            for i in range(1,panes):
                w.panel(s+width*(i/panes-.5),z+.025,.065,1.555,alloy,.087)
            # The central picture lights stay undivided on triple sashes.
            side = width/panes
            for i in ([0,2] if panes==3 else [0]):
                span = side if panes==3 else width
                w.panel(s+(i-1)*side if panes==3 else s,z+.79,span,.05,alloy,.105)
            if panes>1:
                w.panel(s+.19,z-.62,.74,.53,vent,.06)

    # Each run is ordered counterclockwise, in metres from its first corner.
    avenue = [(2,2.7,3),(5.94,3,3),(9.1,1.7,2),(12.42,2.73,3),
              (16.45,3.08,3),(20,1.85,2),(23.48,2.82,3),
              (27.7,3.23,3),(32.2,3.65,4),(36.5,2.96,3),(40.47,3,3)]
    park = [(2.48,1.03,1),(7.21,4.48,4),(13.52,4.48,4),(18.03,1.1,1)]
    def tier(ring, low, high, floors, layout):
        m.prism(ring,low,high,clay,cap=deck)
        for k,w in enumerate(m.walls(ring)):
            pattern = layout[k]
            if isinstance(pattern,int):
                pitch = w.length/max(pattern,1)
                width = min(3.1,pitch*.68)
                pattern = [(pitch*(i+.5),width,3 if width>2.25 else 1)
                           for i in range(pattern)]
            for j in range(floors):
                z = low + (high-low)/floors*j+.64
                for i,(s,width,count) in enumerate(pattern):
                    if ring is base and k==0 and s+width/2>13.2 and j<8:
                        continue
                    bay(w,s,z,width,count,37*k+13*i+17*j+i*j)
            if m.detail:
                w.panel(w.length/2,high-.165,w.length,.165,"e6d9c5",.025)

    m.prism(base,0,3.55,stone,cap=False)
    tier(base,3.55,37.9,12,[4,avenue,park,10])
    tier(middle,37.9,46.35,3,[4,1,0,5,0,1,3,0,1,2,0,1,1,1,1,10])
    tier(upper,46.35,52,2,[3,4,1,1,2,1,1,1,1,1,1,1,1,1,0,8])

    east = m.wall(base[1],base[2])
    north = m.wall(base[2],base[3])
    def shop(w,start,end,color,depth):
        span=end-start
        n=round(span/1.55)
        step=span/n
        assert n>=2 and step>.24
        for i in range(n):
            s=start+step*(i+.5)
            w.panel(s,.23,step-.12,2.37,(window if i==1 else glass)("39505b"),.04)
            if m.detail:
                w.panel(s,2.13,step-.12,.065,vent,.075)
                if i==1:
                    w.box(s+.39,1,.045,.12,.56,alloy,.11)
        w.box((start+end)/2,2.64,span,depth,.81,color,depth/2-.01)
        if m.detail:
            w.box((start+end)/2,2.59,span,.12,.05,vent,depth-.07)

    for a,b,color,d in [(0,6,"244c43",.64),(6.17,12,"86373c",.87),
                        (12.18,18.6,"335148",.66),(18.78,25,"a33040",.94),
                        (25.16,31.8,"6d766c",.85),(32,37,"28282c",.23),
                        (37.18,42.6,"ece6da",.27)]:
        shop(east,a+.03,b,color,d)
    shop(north,.06,5.75,"ece6da",.27)
    north.panel(12.36,.04,6.75,3.03,vent,.03)
    for i in range(5):
        north.panel(9.8+i*1.28,.09,1.19,2.82,glass("344348"),.07)
    north.panel(18.1,.12,1.16,2.56,glass("51626a"))
    north.box(12.36,2.94,4.74,4.03,.26,metal("715451"),1.99)
    north.box(12.36,2.9,4.65,3.95,.04,"eedfc7",1.99)
    for s in [10.15,14.57]:
        m.column(*north.xy(s,3.84),0,.08,2.9,vent,8)
    m.column(*north.xy(12.36,.41),0,.31,2.9,vent)
    for s in [7.7,16.8]:
        north.box(s,0,1.22,.83,.68,stone,.55)
        north.box(s,.68,1.08,.7,.52,"546343",.55)

    # Roof garden, dogleg stair enclosure and screened water tank.
    m.prism([(.06,3.34),(2.18,3.34),(2.18,1.2),(3.74,1.2),
             (3.74,9),(.06,9)],52,54.3,clay,cap="948e83")
    m.box(-.81,.34,52,5.96,5.97,5.5,clay)
    m.box(-.81,.34,57.5,5.96,5.97,4.1,metal("59646a"),top="383d40")
    m.column(-.81,.34,61.6,2.45,.15,"84684f",24)
    m.column(-.81,.34,61.75,2.45,.86,"b49978",24,upper=.14)
    if m.detail:
        for i in range(12):
            m.box(-3.58+i*.5,-2.65,57.54,.065,.08,4,vent)
            m.box(2.17,-2.4+i*.49,57.54,.09,.07,4,vent)
        for a,b in zip(upper,upper[1:]+upper[:1]):
            w=m.wall(a,b)
            w.box(w.length/2,52,w.length,.14,.68,clay,-.08)
            w.box(w.length/2,52.68,w.length,.18,.09,stone,-.08)
        for y in [-13,-9,-5,1,5,9]:
            m.box(-4.94,y,52,1.21,3.2,.62,"906551")
            m.box(-4.94,y,52.62,1,3,.38,"62714b")
        for x in [-2.8,.74]:
            for y in [10.8,13.3]:
                m.box(x,y,52,.12,.12,2.13,vent)
            m.box(x,12.05,54.13,.14,2.86,.15,vent)
        for i in range(8):
            m.box(-1,10.7+i*.39,54.28,4.3,.17,.12,"865e46")
    for x,y in [(-2,-15),(1.6,-13),(7.5,2),(7.5,7),(-3,16.9)]:
        m.box(x,y,52,1.34,1.53,.76,alloy)
        if m.detail:
            m.column(x,y,52.76,.49,.08,vent,10)
