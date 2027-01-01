"""The Wythe Confectionery. Local +x faces Wythe, +y faces South Fourth."""
from art import brick, metal, room_window

PLACE = dict(name="The Wythe Confectionery", at=[-73.96612849, 40.7127233],
             angle=-19.43, group="building", replace=[[0, 0, 3, 3]],
             view=[1, 1, 16, 19.55, 58, -110], detail=60)

W, E, S, N = -13.89, 13.23, -16.27, 15.50
iron = metal("373436")
copper = metal("726355")
clay = brick("a95d41")
sand = "c9b598"
deck = "c8bca9"
tar = "605958"


def build(m):
    # The southwest return drops to the courtyard slab.
    base = [(-9.34,S),(E,S),(E,N),(W,N),(W,-10.91),(-9.34,-10.91)]
    court = [(W,-5.22),(-4.2,-5.22),(-4.2,-6.16),(-2.75,-6.16),(-2.75,S)]
    loft = court + [(E,S),(E,N),(W,N)]
    seven = court + [(8.78,S),(8.78,10.50),(W,10.50)]
    eight = court + [(8.78,S),(8.78,-10.1),(3.3,-10.1),(3.3,4.65),
                     (-8.49,4.65),(-8.49,5.62),(W,5.62)]
    plant = [(-6.38,-2.8),(-4.2,-2.8),(-4.2,-6.16),(1.76,-6.16),
             (1.76,3.6),(-1.41,3.6),(-1.41,2.3),(-6.38,2.3)]
    m.prism(base, -.35, 2.1, brick("81432e"), tar)
    m.prism(loft, 2.1, 25.6, clay, deck)
    m.prism(seven, 25.6, 30.2, sand, "dfd5c3")
    m.prism(eight, 30.2, 34.1, "bca88b", tar)
    m.prism(plant, 34.1, 37.2, "a58d75", "786968")
    m.box(-9.97,-1.19,34.1,3.72,4.4,3.4,sand,top="c0b7ab")
    m.column(E-.22,N-.22,-.15,.42,26.22,brick("b46c4d"),12)
    m.column(E-.22,N-.22,26.07,.46,.16,copper,12)

    def rail(w,z):
        mid = w.length/2
        w.box(mid,z,w.length,.16,.35,"68514a",-.1)
        w.box(mid,z+.98,w.length,.09,.08,iron,-.1)
        count = int(w.length/(.55 if m.detail else 2))
        for i in range(count+1):
            w.panel(i*w.length/count,z+.34,.055,.65,iron,-.1)

    def street(w,n,avenue):
        mid = w.length/2
        step = (w.length-.82)/n
        w.box(mid,0,w.length,.15,.61,"543b35")
        for z,d,h,col in [(24.67,.22,.14,"7c402e"),(24.83,.34,.42,clay),
                          (25.25,.48,.17,"bc7957"),(25.42,.54,.18,copper)]:
            w.box(mid,z,w.length,d,h,col)
        rail(w,25.6)
        if m.detail:
            teeth = round(w.length/.59)
            for j in range(teeth):
                s = (j+.5)*w.length/teeth
                w.arch(s,24.1,.46,.62,"7f402e",.04,5)
                w.arch(s,24.08,.35,.51,clay,.09,5)
        width = 3.32 if avenue else 2.22
        for i in range(n):
            s = .41+(i+.5)*step
            def pane(z):
                return room_window(("526573","445667","667780")[(i+int(z))%3],*w.pt(s,z))
            entry = avenue and i==2
            low = .12 if entry else .88
            w.arch(s,low,width+.18,4.54-low,iron,.045,10 if m.detail else 6)
            w.arch(s,low+.08,width,4.33-low,pane(low),.095,10 if m.detail else 6)
            if m.detail:
                w.panel(s,2.68,width,.12,iron,.16)
                for off in (-.17,.17):
                    w.panel(s+width*off,low,.1,4.2-low,iron,.16)
                if entry:
                    w.box(s,2.92,width+.34,1.22,.15,iron,.52)
                    w.panel(s,.1,.09,2.59,iron,.16)
                    w.box(s,.01,width+.15,.58,.1,copper,.25)
                else:
                    w.box(s,low-.11,width+.25,.34,.12,"ad8867")
            if m.detail and not entry:
                w.box(s,.97,step-.06,.08,.085,iron,.53)
                for picket in range(16):
                    w.panel(s+step*(picket-7.5)/16,0,.045,1,iron,.53)
            if i:
                x = s-step/2
                w.box(x,4.86,step-width-.42,.24,18.98,brick("a25940"))
                if m.detail:
                    for j in range(5):
                        z=4.93+3.93*j
                        w.panel(x,z-.59,.095,1.18,iron,.17)
                        w.panel(x,z-.07,.51,.14,iron,.18)
                        for dy in (-.33,.33):
                            w.panel(x,z+dy,.23,.09,iron,.19)
            for j in range(4):
                z=5.85+j*3.93
                # Shallow segmental head, with four lights on the avenue.
                w.panel(s,z,width+.18,2.42,iron,.045)
                tint=pane(z)
                w.panel(s,z+.08,width,2.26,tint,.095)
                if m.detail:
                    for k in range(4):
                        def edge(a,b):
                            return w.pt(s+width*a,z+2.34+(.29*(1-4*a*a))+b,.095)
                        a=k*.25-.5
                        b=a+.25
                        def crest(t):
                            return w.pt(s+width*t,z+2.34,.095)
                        m.quad(crest(a),crest(b),edge(b,0),edge(a,0),tint)
                        m.quad(edge(a,0),edge(b,0),edge(b,.12),edge(a,.12),iron)
                    w.panel(s,z+1.37,width,.08,iron,.16)
                    for t in ((-.25,0,.25) if avenue else (0,)):
                        w.panel(s+t*width,z,.105,2.61-t*t,iron,.16)
                    for k in range(10):
                        w.panel(s+width*(k-4.5)/10,z-.46,.15,.3,"783e30",.05)
                    w.box(s,z-.09,width+.24,.32,.13,"b98965")
            tint=pane(21.46)
            lights=3 if avenue else 2
            for k in range(lights):
                a=s+width*((k+.5)/lights-.5)
                d=width/lights-.14
                w.arch(a,21.46,d,2.43,iron,.05,6 if m.detail else 4)
                if m.detail:
                    w.arch(a,21.53,d-.15,2.23,tint,.11,6)
                    w.panel(a,22.66,d,.08,iron,.17)
                else:
                    w.panel(a,21.56,d-.12,1.9,tint,.11)
            w.box(s,21.34,width+.15,.33,.12,"ae805b")

    street(m.wall((E,S),(E,N)),6,True)
    street(m.wall((E,N),(W,N)),7,False)

    def openings(a,b,count,z,width,height):
        w=m.wall(a,b)
        for i in range(count):
            x=w.length*(i+.5)/count
            tint=room_window("50616a",*w.pt(x,z))
            w.panel(x,z,width,height,tint,.065)
            if m.detail:
                w.panel(x,z+height*.58,width,.09,iron,.13)
                w.panel(x,z,.075,height,iron,.13)
                w.box(x,z-.11,width+.18,.23,.12,copper)

    for j in range(5):
        z=5.96+3.93*j
        openings((W,N),(W,-5.22),5,z,2.05,2.32)
        openings((W,-5.22),(-4.2,-5.22),3,z,1.62,2.32)
        openings((-2.75,-6.16),(-2.75,S),3,z,1.45,2.32)
        if j:
            openings((-2.75,S),(E,S),4,z,1.57,2.32)
    for level,ring in [(25.6,seven),(30.2,eight)]:
        for a,b in zip(ring,ring[1:]+ring[:1]):
            w=m.wall(a,b)
            if w.length>4:
                openings(a,b,round(w.length/3.56),level+.24,1.67,2.68)
                w.box(w.length/2,level+(4.4 if level==25.6 else 3.7),w.length,.24,.16,copper)
    for a,b in [(seven[5],seven[6]),(seven[6],seven[7])]:
        rail(m.wall(a,b),30.2)
    for x,y,r in [(4.8,-13,.98),(7,-14,.5),(-5,1,.39),(-2.4,1,.39),(-1,-4,.38)]:
        z=34.1 if x>0 else 37.2
        m.box(x,y,z,2.4*r,2.4*r,.16,"b3ada3")
        m.column(x,y,z+.16,r,.12,iron,10)
        if m.detail:
            for j in range(4):
                m.box(x,y,z+.28,r*1.9,.09,.04,"bfb8a9",angle=j*.7854)
    if m.detail:
        for x in (-11.7,-8.2,-5.1):
            m.column(x,3.45,34.1,.22,1.68,copper,8)
            m.column(x,3.45,35.78,.33,.24,"b5ada4",8)
        for y in (-5,4):
            m.box(11,y,25.6,4.1,.18,1.9,"968473")
        for x,y in [(11,12),(11,-12),(-10,12.7)]:
            m.box(x,y,25.6,.9,1.64,.4,"aa8666")
            m.box(x,y,26,.96,1.73,.09,"dbcfb5")
