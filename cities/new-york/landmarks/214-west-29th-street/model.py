"""East building of Henry Oser's paired loft towers. Street is local north."""
from art import brick, glass, metal, room_window

PLACE = dict(name="29th Street Towers — 214 West 29th Street",
             at=[-73.99400116, 40.74808234], angle=-28.97968,
             group="building", replace=[[0, 0, 4, 4]],
             view=[1, 5, 35, 18.76, 41, -137])

L, R, F = -13.612, 16.024, 13.827
buff = brick("bf9e80")
rib = brick("d4b594")
clay = "edd1ac"
rose = "c58c72"
iron = metal("39363a")
deck = "837972"
# Use the adjacent tower's tiled fire wall at the two stepped returns.
plan = [(-21.075,-12.795), (-7.378,-12.795), (16.021,-12.795),
        (R,F), (-.967,F), (L,F), (-13.60,-6.32), (-18.52,-6.33),
        (-18.52,-10.47), (-21.075,-10.47)]


def shops(m, w):
    # Dark shop fronts with marble piers, cresting and a glazed terra cotta screen.
    mid = w.length/2
    w.box(mid, 4.38, w.length, .36, .86, clay, .12)
    w.box(mid, 5.21, w.length, .56, .16, rose, .18)
    for i in (0, 1, 4, 5):
        s = (i+.5)*w.length/6
        w.panel(s, .13, 4.65, 4.23, iron)
        for j in (-1, 0, 1):
            w.panel(s+j*1.46, .31, 1.34, 3.69, glass("394553"), .08)
        if m.detail:
            w.box(s, 3.05, 4.65, .19, .15, iron, .13)
            w.box(s, 4.06, 4.78, .32, .24, iron, .17)
            w.box(s, 0, 4.65, .35, .24, "87756e", .15)
            for j in range(-4, 5):
                w.panel(s+j*.49, 4.53, .24, .47, rose, .33)
    for i in (1, 5):
        w.box(i*w.length/6, 0, .39, .37, 4.38, "794841", .12)
    for j in (-1, 0, 1):
        s = mid+3.03*j
        w.panel(s, 0, 2.75, 3.52, iron)
        for x in (-.63, .63):
            w.panel(s+x, .12, 1.14, 2.55, glass("303944"), .08)
        # Shallow pointed archivolts and fanlights.
        for k in range(-4, 4):
            x = k*.34
            h = lambda t: 4.22-.24*abs(t)-.21*t*t
            a, b = w.pt(s+x,h(x),.14), w.pt(s+x+.34,h(x+.34),.14)
            m.quad(w.pt(s+x,2.87,.14), w.pt(s+x+.34,2.87,.14), b,a,glass("50433e"))
            if m.detail:
                m.beam(a,b,.16,clay if k%3 else rose,5)
        if m.detail:
            w.box(s,2.68,2.66,.36,.16,iron,.17)
            if not j:
                m.column(*w.xy(s,.16),0,1.14,2.68,glass("36404a"),12)
                m.column(*w.xy(s,.16),2.68,1.19,.2,iron,12)
    for j in (-1.5,-.5,.5,1.5):
        s = mid+3.03*j
        w.box(s,0,.54,.68,4.52,clay,.23)
        if m.detail:
            w.box(s,0,.62,.76,.59,"978980",.22)
            for k in range(4):
                w.panel(s,.88+k*.58,.53,.18,rose,.59)
            w.box(s,2.84,.73,.91,.42,rose,.28)
            w.box(s,3.26,.85,.97,.13,clay,.29)


def front(m, right, left, y, bays, bottom, top, rows):
    w = m.wall((right,y),(left,y))
    d = w.length/bays
    for i in range(bays):
        s = (i+.5)*d
        for z in rows:
            if z < 6:
                w.panel(s,z,d-.91,2.43,glass("39424b"))
                if m.detail:
                    for k in (-1,0,1):
                        w.panel(s+k*.98,z,.08,2.43,iron,.09)
                    w.box(s,z+2.43,d-.76,.36,.26,clay,.1)
                continue
            for k in (-1,0,1):
                t = s+k*d*.26
                p = room_window("495664",*w.pt(t,z))
                if m.detail:
                    w.panel(t,z-.08,d*.235,2.56,"574641")
                    w.panel(t,z,d*.204,2.36,p,.08)
                    w.panel(t,z+1.2,d*.215,.1,iron,.13)
                    w.box(t,z-.17,d*.248,.36,.14,clay,.11)
                else:
                    w.panel(t,z,d*.222,2.39,p,.08)
        if m.detail:
            for sign in (-1,1):
                t = s+sign*d*.13
                base = max(9.12,bottom)
                w.box(t,base,.19,.32,top-base-.5,rib,.08)
                w.box(t,top-1.23,.27,.47,.86,clay,.16)
                w.box(t,base-.13,.34,.42,.29,rose,.14)
            # Faceted terra cotta tracery beneath the coping.
            for k in (-1,0,1):
                t = s+k*d*.26
                w.panel(t,top-.93,.94,.78,rose,.08)
                for a in (-1,1):
                    m.tri(w.pt(t,top-.88,.14),w.pt(t+a*.41,top-.4,.14),
                          w.pt(t,top-.21,.14),clay)
    w.box(w.length/2,top-.34,w.length,.52,.34,clay,.14)
    for i in range(bays+1):
        s = min(w.length-.34,max(.34,i*d))
        w.box(s,bottom,.68,.46,top-bottom,rib,.09)
        w.box(s,top-.47,.82,.64,.83,clay,.16)
        if m.detail:
            w.box(s,top-1.58,.72,.58,1.08,rose,.17)
            w.panel(s,top-1.52,.41,.86,"805f50",.5)
            w.box(s,top+.36,.56,.47,.39,rose,.16)
            w.box(s,top+.75,.42,.39,.32,clay,.16)


def build(m):
    m.prism(plan,0,30.7,buff,deck)
    shops(m,m.wall((R,F),(L,F)))
    # Roof contours registered to the footprint. The narrow western return
    # belongs to the rear fire tower. Leave the adjoining link in the city tile.
    west = -13.56
    back = [(-21.03,-11.75),(4.44,-11.75),(4.44,-12.795),(R,-12.795)]
    step = [(west,-6.32),(-18.47,-6.33),(-18.47,-10.47),(-21.03,-10.47)]
    corners = [(R,F),(10.9,F),(9.6,12.85),(9.6,11.52),(7.67,11.52),
               (6.26,12.38),(-4.73,12.38),(-5.8,11.2),(-8.2,11.2),
               (-8.2,13.15),(-8.96,F),(west,F)]
    m.prism(back+corners+step,30.7,33.8,buff,deck)
    back = [(-21.03,-11.75),(R,-11.75)]
    m.prism(back+corners+step,33.8,35.9,buff,deck)
    m.prism(back+[(R,10.62),(7.4,10.62),(5.7,10.78),(-4.77,10.78),
                  (-6.07,9.76),(-6.07,10.55),(west,10.55)]+step,35.9,39.7,buff,deck)
    middle = [(R,8.08),(7.34,8.08),(7.34,9.27),(5.72,10.78),
              (-4.77,10.78),(-6.07,9.76),(-6.07,8.36),(west,8.36)]
    m.prism(back+middle+step,39.7,44.6,buff,deck)
    back = [(-13.48,-9.39),(1.56,-9.39),(1.56,-11.75),(R,-11.75)]
    step = [(west,-6.32),(-18.47,-6.33),(-18.47,-9.72),(-13.48,-9.72)]
    m.prism(back+middle+step,44.6,47,buff,deck)
    high = [(R,6),(10.45,6),(8.87,4.33),(8.87,5.97),(7.32,5.97),
            (7.32,7.25),(5.79,8.48),(-4.79,8.48),(-5.91,7.14),(-5.91,5.99),(west,5.99)]
    lip = [(R,7.27),(7.32,7.27)] + high[6:]
    m.prism(back+lip+step,47,49.2,buff,deck)
    back = [(-13.48,-9.39),(1.56,-9.39),(1.56,-11.75),(4.44,-11.75),(4.44,-9.39),(R,-9.39)]
    m.prism(back+lip+step,49.2,51.1,buff,deck)
    m.prism(back+high+step,51.1,54,buff,deck)
    crown = [(R,6),(10.45,6),(8.87,4.33),(-6.65,4.6),(-8.96,5.99),(west,5.99)]
    m.prism(back+crown+step,54,56.2,buff,deck)
    m.prism([(-13.48,-7),(R,-7)]+crown+step,56.2,57,buff,deck)
    m.box(3,-10.37,56.2,2.86,2.4,2.6,buff,bottom=False)
    m.prism([(-18.47,-7),(R,-7),(R,6),(10.45,6),(8.87,4.33),(8.87,2.1),
             (-6.65,2.1),(-6.65,4.6),(-8.96,5.99),(west,5.99),(west,-6.32),
             (-18.47,-6.33)],57,60.2,buff,deck)
    m.box(-15.97,-8.36,57,4.98,2.72,3.2,buff,bottom=False)
    m.box(-15.97,-8,60.2,4.98,3.44,3.2,buff,top=deck,bottom=False)
    m.box(-9.24,-1.59,60.2,8.64,7.38,3.6,buff,top="bcb6a9",bottom=False)
    m.box(11.04,-1,60.2,9.94,6.2,4.7,buff,top="c8bfb4",bottom=False)
    m.box(.57,.2,57,10.94,6.92,15.12,buff,top="c5bdac",bottom=False)
    m.box(.57,.2,72.12,11.08,7.08,.38,clay,bottom=False)
    front(m,R,L,F,6,5.35,30.7,[5.65,9.6,13.2,16.8,20.4,24,27.6])
    for a,b in [(R,10.9),(-8.96,west)]:
        front(m,a,b,F,1,30.7,35.9,[31.7])
    front(m,6.26,-4.73,12.38,2,30.7,39.7,[31.7,35.9])
    for a,b in [(R,7.4),(-6.07,west)]:
        front(m,a,b,10.62 if a==R else 10.55,2,35.9,39.7,[36.1])
        front(m,a,b,8.08 if a==R else 8.36,2,39.7,47,[40.15,43.8])
    front(m,5.72,-4.77,10.78,2,39.7,47,[40.15,43.8])
    front(m,5.79,-4.79,8.48,2,47,54,[47.3,50.8])
    front(m,R,10.45,7.27,1,47,51.1,[47.6])
    front(m,R,10.45,6,1,51.1,60.2,[51.35,54.4,57.6])
    front(m,-8.96,west,5.99,1,47,60.2,[47.3,50.8,54.4,57.6])
    bevel = m.wall((8.87,4.33),(-6.65,4.6))
    for i in range(9):
        t = (i+.5)*bevel.length/9
        bevel.panel(t,54.25,1.08,2.24,room_window("495664",*bevel.pt(t,54.25)),.08)
        if m.detail:
            bevel.panel(t,55.4,1.08,.1,iron,.14)
            bevel.box(t,54.15,1.26,.35,.12,clay,.09)
    bevel.box(7.76,56.76,15.52,.42,.24,clay,.11)
    front(m,6.04,-4.9,3.66,2,57,63.7,[57.6])
    returns(m)


def returns(m):
    def panes(w, s, z, width=1.22):
        p = room_window("475361", *w.pt(s,z))
        w.panel(s,z,width,2.25,p,.08)
        if m.detail:
            w.panel(s,z-.1,width+.17,2.46,"58463e",.04)
            w.panel(s,z+1.12,width,.09,iron,.13)
            w.panel(s,z-.16,width+.25,.14,clay,.11)

    # Chimney breaks the rhythm of the east wall above the low adjoining roof.
    east = m.wall((R,0),(R,14))
    m.box(16.14,-4.2,16.5,.62,1.2,48.4,brick("aa8065"),bottom=False)
    m.box(16.14,-4.2,64.9,.8,1.35,.35,clay,bottom=False)
    west = m.wall((-13.56,0),(-13.56,-1))
    for z in [16.8,20.4,24,27.6,31.7,35.9,40.15,43.8,47.3,50.8,54.4,57.6]:
        end = 13 if z<35 else 10 if z<40 else 7.8 if z<47 else 5.7
        for t in [-10.35,-8.53,-6.55,-2.48,-.84,.8,3.33,5,6.65,9,10.7]:
            if t < end-.73 and (z<47 or t>-9) and (z<54 or t>-7):
                panes(east,t,z)
            if z>=35 and t>-5 and t<end-.73:
                panes(west,-t,z)
    for t in [-2.5,-.85,.8]:
        panes(east,t,61.1)
        panes(west,-t,61.1)
    fire = m.wall((-18.46,0),(-18.46,-1))
    for z in (51,54.5,58,61):
        panes(fire,8.15,z,1.12)
    for z in [5.65,9.6,13.2,16.8,20.4,24,27.6,31.7,35.9,40.15,43.8,47.3,50.8,54.4,57.6]:
        for i in range(14):
            x = -12.4+2*i
            y = -12.795 if z<30 or (z<33 and x>5) else -11.75
            if z>=47 or (z>=43 and x<1.56):
                y = -9.39
            if z>56:
                y = -7
            if z==43.8 and x<2 or z>47 and 1<x<5:
                continue
            panes(m.wall((0,y),(1,y)),x,z,1.32)
    for y,sign in [(3.66,-1),(-3.26,1)]:
        w = m.wall((0,y),(sign,y))
        for x in [-3.4,-1.98,3.1,4.52]:
            panes(w,sign*x,65.8,1.01)
        for x in [-4.45,.58,5.56]:
            w.box(sign*x,64,.51,.33,8.5,rib,.1)
        if m.detail:
            w.box(sign*.57,71.61,10.94,.34,.29,rose,.09)
            for x in [-3.4,-1.98,3.1,4.52]:
                w.panel(sign*x,69.4,1.02,.94,iron,.11)
                for k in range(3):
                    w.panel(sign*x,69.51+.3*k,1.02,.08,"918577",.16)
    if m.detail:
        for i in range(4):
            y = -4.28+i*1.65
            m.box(-9.43,y,63.8,6.19,1.18,.47,metal("676463"),bottom=False)
            for j in range(4):
                m.box(-11.68+j*1.5,y,64.27,1.29,.97,.23,metal("aca9a0"),bottom=False)
                m.column(-11.68+j*1.5,y,64.5,.37,.08,iron,8)
        for x in [6.34,15.7]:
            m.box(x,-1,64.9,.22,6.2,.45,clay,bottom=False)
