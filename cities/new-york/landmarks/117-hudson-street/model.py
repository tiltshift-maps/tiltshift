"""Jackson's corner warehouse. In plan Hudson is right, North Moore up."""
from math import pi, sin, cos
from art import brick, glass, metal, room_window, pavers

X, Y = 15.089, 7.671
PLACE = dict(name="117–119 Hudson Street", group="building",
             at=[-74.00895216, 40.71983925], angle=-6.906236,
             view=[2, 1, 13, 19.42, 59, -128],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[-X+.16, 0, .32, 2*Y]])

red = brick("b55640")
clay, oxblood = "c36850", "853831"
iron, rim = metal("38363a"), metal("676260")
stone, shade = "c9bbae", "332e32"
rust = "663b33"


def loft(m, w, s, i, east):
    # The broad piers run through two separate orders.
    for j, (z, h) in enumerate([(5.52, 2.98), (9.53, 2.95), (14.22, 2.52),
                                (17.88, 2.54), (21.57, 2.32)]):
        pane = room_window(("435362", "617280", "4b6072")[(j+2*i)%3], *w.pt(s,z))
        if j == 4:
            n = 12 if m.detail else 6
            w.arch(s,z-.06,1.61,h+.16,shade,.05,n)
            w.arch(s,z,1.4,h,pane,.084,n)
            if m.detail:
                def arc(k, r):
                    a = k*pi/n
                    return w.pt(s+r*cos(a),23.19+r*sin(a),.128)
                for k in range(n):
                    m.quad(arc(k,.85),arc(k,1.07),arc(k+1,1.07),arc(k+1,.85),
                           clay if k%3 else "af4b38")
                    m.wire(arc(k,1.09),arc(k+1,1.09),.038,oxblood)
        else:
            w.panel(s,z-.07,1.62,h+.14,shade,.05)
            w.panel(s,z,1.41,h,pane,.084)
            if j != 1:
                if m.detail:
                    w.box(s,z+h+.07,1.7,.21,.27,stone,.07)
                else:
                    w.panel(s,z+h+.07,1.7,.27,stone,.11)
        if m.detail:
            w.box(s,z-.17,1.73,.28,.12,stone,.095)
            w.panel(s,z+(1.42 if j==4 else .51*h),1.48,.092,shade,.118)
            w.panel(s,z,.045,h,iron,.14)
            if j in (0,2,3):
                w.panel(s,z+h+.37,1.56,.56,oxblood,.052)
                w.panel(s,z+h+.41,1.44,.48,"aa4937",.083)
                if east:
                    c = z+h+.65
                    for dx in (-.44,0,.44):
                        m.quad(w.pt(s+dx-.22,c,.12),w.pt(s+dx,c-.18,.12),
                               w.pt(s+dx+.22,c,.12),w.pt(s+dx,c+.18,.12),clay)
    if m.detail and (i+int(east))%4==1:
        w.box(s+.24,9.5,.71,.45,.46,"99948c",.19)
        w.panel(s+.24,9.57,.58,.3,iron,.43)


def store(m,w,count):
    step = w.length/count
    for i in range(count):
        s = (i+.5)*step
        width = step-.36
        w.panel(s,.28,width,4.37,shade,.052)
        w.panel(s,.43,width-.19,3.01,room_window("374957",*w.pt(s,.43)),.092)
        w.panel(s,3.65,width-.15,.88,glass("28323a"),.095)
        w.box(s,3.46,width,.23,.15,rim,.105)
        if m.detail:
            w.panel(s,.43,.062,3.01,rim,.13)
            for k in range(-4,5):
                w.panel(s+k*.18,3.65,.038,.88,rim,.145)
            if i in (0,count-1):
                for d in [-.12,.12]:
                    w.box(s+d,1.32,.036,.11,.86,"b7aea0",.14)
    for i in range(count+1):
        s = max(.205,min(w.length-.205,i*step))
        w.box(s,0,.38,.36,4.71,iron,.15)
        if m.detail:
            for z,a,h in [(0,.58,.52),(.52,.53,.15),(.67,.47,.71),
                          (1.38,.51,.1),(4.22,.47,.32),(4.54,.56,.14)]:
                w.box(s,z,a,a,h,rim if h<.2 else iron,.145)
            w.panel(s,1.62,.23,2.44,rim,.35)


def escapes(m,w,c,sign):
    for i,z in enumerate([5.32,9.32,13.99,17.68,21.36]):
        def wire(a,b,r=.03):
            m.wire(w.pt(*a),w.pt(*b),r,rust)
        w.box(c,z,5.34,1.24,.115,rust,.61)
        wire((c-2.63,z+1.1,1.2),(c+2.63,z+1.1,1.2),.047)
        for d in [-2.63,2.63]:
            wire((c+d,z+1.1,0),(c+d,z+1.1,1.2))
            wire((c+d,z-.79,0),(c+d,z,1.17),.052)
        posts = 24 if m.detail else 4
        for p in range(posts+1):
            x = c-2.63+5.26*p/posts
            wire((x,z+.1,1.2),(x,z+1.1,1.2),.022)
        if i:
            low = [5.435,9.435,14.105,17.795][i-1]
            for depth in (.25,.94):
                wire((c-sign*1.17,z,depth),(c+sign*1.17,low,depth),.065)
            if m.detail:
                for k in range(1,14):
                    x = c+sign*1.17*(1-k/7)
                    h = low+(z-low)*k/14
                    wire((x,h,.25),(x,h,.94),.055)


def roof(m):
    # Register the CityGML roof to the surveyed west and south party lines.
    ring = [(-X,-Y),(4.46,-Y),(4.46,-5.05),(10.9,-5.05),(10.9,-1.1),
            (3.28,0),(3.28,-1),(-6.41,-1),(-6.41,.46),(-12.57,.46),
            (-12.57,3.55),(-X,3.55)]
    m.prism(ring,25.3,28.6,brick("965342"),"92877d")
    for j in (3,4,6,8):
        w = m.wall(ring[j],ring[j+1])
        n = round(w.length/1.7)
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s,25.62,w.length/n-.2,2.35,room_window("455864",*w.pt(s,25.62)))
            if m.detail:
                w.panel(s,27.49,w.length/n-.2,.08,iron,.08)
    for i in range(7):
        x = 12.66-i*3.08
        m.box(x,3.65,25.3,1.62,2.47,.21,rim,top=glass("3f5262"))
        if m.detail:
            m.box(x,3.65,25.51,.07,2.43,.06,iron)
    for x,y,d in [(-10,-2.1,3.5),(-10,-5.9,3.5),(-1,-4,2.3),(7,-3.3,2.55)]:
        m.box(x,y,28.6,d,1.28,.78,"aca79d",top=rim)
        if m.detail:
            for side in [-.24,.24]:
                m.column(x+side*d,y,29.38,.46,.09,iron,10)
    for x in (-5.1,2.6):
        m.box(x,-7,28.6,.9,.88,1.31,red)
        m.box(x,-7,29.91,1.08,1.06,.16,stone)
    m.box(13.04,-5.91,25.3,2.9,2.86,1.75,brick("894739"),top=rim)
    for x,y,a,b in [(0,7.54,30.178,.25),(14.96,-.125,.25,15.09),
                    (-14.96,5.48,.25,3.86),(9.77,-7.54,10.62,.25)]:
        m.box(x,y,25.3,a,b,.57,"9e5847",top=stone)


def build(m):
    m.box(0,0,0,2*X,2*Y,25.3,red,top=pavers("b9aa99"),bottom=False)
    e = m.wall((X,-Y),(X,Y))
    n = m.wall((X,Y),(-X,Y))
    store(m,e,6)
    store(m,m.wall((X,Y),(X-3.02,Y)),1)
    store(m,m.wall((X-21.13,Y),(-X,Y)),3)
    for i in range(1,7):
        s = (i+.5)*3.018
        n.panel(s,.26,1.75,.86,iron)
        n.panel(s,1.56,1.51,3.04,glass("435463"))
        if m.detail:
            n.panel(s,1.56,.087,3.04,stone,.092)
            n.panel(s,3.24,1.51,.08,stone,.118)
    n.box(12.075,1.14,18.09,.26,.39,stone,.08)
    n.box(23.86,4.04,12.3,1.91,.18,rim,.91)
    n.box(25.5,0,9.08,1.3,.42,"77716a",.98)
    for s in (18.1,21.2,24.3,27.4,29.8):
        m.wire(n.pt(s,4.2,1.76),n.pt(s,5.21),.041,iron)
    for z,d,h,color in [(4.7,.28,.38,iron),(5.08,.44,.19,rim),(5.27,.22,.12,stone),
                        (12.55,.15,.33,stone),(13.79,.19,.26,stone),
                        (24.46,.16,.14,oxblood),(25.08,.33,.23,rim),(25.68,.39,.2,stone)]:
        m.prism([(-X,Y-.09),(X-.09,Y-.09),(X-.09,-Y),(X+d,-Y),
                 (X+d,Y+d),(-X,Y+d)],z,z+h,color,bottom=True)
    for w,count in [(e,6),(n,10)]:
        pitch = w.length/count
        for i in range(count):
            loft(m,w,pitch*(i+.5),i,w is e)
        if m.detail:
            for i in range(1,count):
                s = pitch*i
                w.box(s,22.61,pitch-1.71,.22,.53,clay,.075)
                w.box(s,23.14,pitch-1.55,.32,.12,oxblood,.11)
                for dx in (-.22,0,.22):
                    w.panel(s+dx,22.69,.106,.32,oxblood,.213)
            for i in range(count*3):
                s = (i+.5)*pitch/3
                w.box(s,24.63,.45,.24,.45,clay,.086)
                w.box(s,24.86,.55,.32,.22,"a74834",.11)
    for c,sign in [(6.036,1),(18.108,-1)]:
        escapes(m,n,c,sign)
    roof(m)
