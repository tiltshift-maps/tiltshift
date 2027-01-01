"""498 Hudson. X runs back from the storefront, Y toward Christopher."""
from art import brick, glass, metal, room_window, window

F, S, N = -10.0152, -3.3698, 3.3261
B, J = 3.57, .4145
PLACE = dict(name="498 Hudson Street", group="building",
             at=[-74.00613837, 40.73293822], angle=-7.227417,
             view=[-7.8, 0, 7.1, 20.55, 58, 108],
             replace=[[-.024, -.017, 1.3, 1.3]],
             buildingCut=[[(-9.82, 2.36), (9.23, 2.36),
                           (9.23, 3.326), (-9.82, 3.326)]])

teal, edge, deep = "22615b", "49877a", "153e40"
iron, pale = metal("635853"), metal("998779")
wall, tar = brick("b06651"), "45464a"


def build(m):
    # Split the two garden returns at their surveyed change in storey count.
    for x, y, u, v, h, roof in [
        (F, S, B, N, 13.5, tar), (B, S, 9.7836, J, 4.4, "746860"),
        (B, J, 10.3105, N, 7, "60615d")
    ]:
        m.prism([(x,y),(u,y),(u,v),(x,v)], 0, h, wall, cap=roof)
    front = m.wall((F,N),(F,S))
    back = m.wall((B,S),(B,N))
    for w, bays, floors in [
        (front, [1.16,3.35,5.54], [4.32,7.55,10.66]),
        (back, [1.02,2.98,5.38], [4.97,7.67,10.67]),
        (m.wall((9.7836,S),(9.7836,J)), [1,2.72], [1.13]),
        (m.wall((10.3105,J),(10.3105,N)), [1.45], [1.13,4.43])
    ]:
        for i,z in enumerate(floors):
            for k,s in enumerate(bays):
                if w is back and i == 0 and k == 2:
                    continue
                h = [2.01,1.87,1.65][i] if w is front else 1.68
                colour = teal if w is front else "634d44"
                tint = ["455963","536876","364758"][(i+k)%3]
                if w is front:
                    pane = window(tint) if (i,k) in {(1,0),(2,2)} else glass(tint)
                else:
                    pane = room_window(tint, *w.pt(s,z))
                w.panel(s,z-.06,1.17,h+.14,colour)
                w.panel(s,z,1.01,h,pane,.062)
                w.box(s,z-.14,1.32,.19,.12,colour,.06)
                if w is front:
                    w.box(s,z+h+.02,1.35,.2,.19,teal,.07)
                    w.box(s,z+h+.21,1.53,.29,.09,edge,.1)
                if m.detail:
                    w.panel(s,z+h/2,1.05,.065,colour,.092)
                    if w is front:
                        for ds in (-.17,.17):
                            w.panel(s+ds,z,.026,h,"9bada0",.09)
                        for f in (.25,.75):
                            w.panel(s,z+h*f,1.01,.03,"9bada0",.093)
                        w.box(s,z+h+.14,1.43,.25,.05,deep,.09)
    for z,d,h,c in [(12.75,.23,.12,edge),(12.87,.18,.48,teal),
                    (13.35,.42,.12,deep),(13.47,.54,.13,edge)]:
        front.box(3.35,z,6.69,d,h,c,d/2)
    for s in (.24,2.29,4.41,6.45):
        front.box(s,12.87,.22,.33,.5,deep,.19)
        if m.detail:
            front.box(s,13.18,.29,.43,.13,teal,.22)
            front.box(s,12.93,.14,.37,.21,edge,.21)
    shop(m,front)
    escape(m,front)
    for y in (S+.09,N-.09):
        m.box(-3.2,y,13.5,13.55,.17,.19,"786361")
        m.box(-3.2,y,13.69,13.55,.18,.055,"aaa098")
    for x,y in [(-7.2,S+.34),(-.9,S+.34),(-5,N-.34)]:
        m.box(x,y,13.5,1.1,.63,.79,brick("8d5343"))
        m.box(x,y,14.29,1.21,.68,.09,"beb1a0")
        for dx in (-.26,.26):
            m.column(x+dx,y,14.38,.13,.32,"874b3b",8)
    for x,y,z in [(-7.95,.55,13.5),(1.97,.13,13.5),(7.55,-1.85,4.4)]:
        m.box(x,y,z,.94,.9,.25,"aaa499")
        m.box(x,y,z+.25,.77,.73,.07,glass("82909a"))
    for x,y,z in [(-3.32,-.57,13.5),(5.06,2.12,7)]:
        m.box(x,y,z,.76,.89,.54,"858684")
        m.column(x,y,z+.54,.29,.09,metal("454950"),10)
    if m.detail:
        for x in (-8.6,-2.3,.65):
            m.column(x,1.7,13.5,.085,.41,iron,7)
        for i in range(7):
            m.box(6.68,-3+i*.46,4.4,6.15,.032,.04,"a18b73")


def shop(m,w):
    w.box(1.07,.1,1.74,.16,3.16,teal,.08)
    w.box(1.07,3.26,1.91,.27,.27,"b8a490",.11)
    w.panel(1.07,.21,1.25,2.5,deep,.17)
    w.panel(1.07,.25,1.12,2.34,"35746c",.19)
    w.arch(1.07,1.59,.8,.91,glass("849694"),.22)
    w.box(4.23,.1,4.55,.17,2.82,deep,.085)
    w.box(3.52,.1,2.99,.25,.6,teal,.14)
    w.panel(3.52,.7,2.89,1.95,glass("738989"),.19)
    w.panel(5.73,.22,1.26,2.31,teal,.19)
    w.panel(5.73,.48,.98,1.9,glass("354551"),.22)
    for s,b in [(1.07,1.79),(5.73,1.59)]:
        w.box(s,0,b,.52,.19,"ad9682",.26)
    cloth = "292833"
    a,b = 1.92,6.55
    m.quad(w.pt(a,3.61),w.pt(a,2.74,1.06),w.pt(b,2.74,1.06),w.pt(b,3.61),cloth)
    w.box(4.235,2.51,4.63,.06,.23,cloth,1.04)
    for s in (a,b):
        m.tri(w.pt(s,3.61),w.pt(s,2.74),w.pt(s,2.74,1.06),cloth)
    w.box(2.51,3.48,.07,.75,1.11,cloth,1.09)
    if m.detail:
        for s in (.54,1.6):
            w.box(s,2.86,.14,.18,.21,"ad9472",.21)
        for s in (.82,1.32):
            w.panel(s,.53,.42,.92,deep,.21)
            w.panel(s,.57,.35,.84,teal,.24)
        for s in (1.49,5.33):
            w.box(s,1.04,.055,.07,.29,"d0a465",.25)
        w.box(3.52,.67,3,.28,.065,iron,.18)
        w.box(4.235,2.72,4.64,.07,.031,"c6bbac",1.06)


def escape(m,w):
    def rod(s,z,t,h,d,r=.025):
        m.beam(w.pt(s,z,d),w.pt(t,h,d),r,iron,4)
    for i,z in enumerate((4.02,7.27,10.38)):
        a,b = (.45 if i == 0 else 2.52),6.33
        w.box((a+b)/2,z,b-a,1.04,.089,pale,.55)
        w.box((a+b)/2,z+.98,b-a,.052,.06,iron,1.07)
        n = round((b-a)/(.23 if m.detail else .62))
        for j in range(n+1):
            w.box(a+(b-a)*j/n,z+.08,.033,.038,.91,pale,1.07)
        for s in (a,b):
            w.box(s,z+.98,.052,1.05,.06,iron,.55)
            if m.detail:
                for d in (.25,.5,.75):
                    w.box(s,z+.08,.035,.04,.91,pale,d)
                m.beam(w.pt(s,z-.47),w.pt(s,z,.94),.04,iron,4)
        if i:
            low = (4.11,7.36)[i-1]
            start,end = (5.79,3.06) if i == 1 else (3.06,5.79)
            for d in (.22,.85):
                rod(start,low,end,z,d,.056)
                rod(start,low+.8,end,z+.8,d)
            for j in range(1,13):
                s,h = start+(end-start)*j/13,low+(z-low)*j/13
                w.box(s,h,.244,.69,.046,iron,.54)
                if m.detail and j%2:
                    rod(s,h,s,h+.8,.85,.018)
    for s in (5.65,6.23):
        w.box(s,2.98,.055,.06,2.02,iron,1.15)
    for j in range(6):
        w.box(5.94,3.13+j*.315,.58,.052,.04,pale,1.15)
