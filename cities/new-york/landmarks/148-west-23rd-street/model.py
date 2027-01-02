"""Chelsea Mews. Street is local north, with the lobby at the east end."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="Chelsea Mews", at=[-73.99486766, 40.74348331],
             angle=-28.975, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 6, 22, 19.12, 36, -175], frame=365)

stone = ashlar("eee5d5")
base = ashlar("c7b499")
shadow = "94806b"
cream = "fff0d5"
iron = metal("453f39")
roof = "ddd9ce"
outline = [(-15.60,-13.23),(15.78,-13.23),(15.78,-4.21),(14.13,-4.21),
           (14.13,-1.23),(15.78,-1.23),(15.78,13.21),(-15.60,13.21)]


def build(m):
    m.prism(outline, 0, 47.9, brick("ab8065"), cap=roof)
    # Positive s runs west as seen from across 23rd.
    f = m.wall((.09,13.21),(-15.60,13.21))
    f.panel(0,0,31.38,8.75,base)
    f.panel(0,8.75,31.38,39.15,stone)
    for z,w,d,h,c in [(8.5,31.36,.55,.31,shadow),(8.81,31.36,.69,.19,cream),
                      (37.95,31.35,.52,.23,shadow),(38.18,31.35,.62,.24,cream),
                      (45.66,31.36,.52,.22,shadow),(46.99,31.36,.62,.36,base),
                      (47.35,31.36,.77,.27,cream)]:
        f.box(0,z,w,d,h,c,d/2-.01)
    for s in [-15.05,-9.56,-3.12,3.12,9.56,15.05]:
        w = 1.24 if abs(s)>8 else 1.04
        f.box(s,0,w,.28,8.5,base,.13)
        f.box(s,0,w+.03,.34,.89,shadow,.16)
        f.box(s,9,w,.31,28.95,stone,.14)
        f.box(s,38.42,w*.77,.34,8.57,stone,.16)
        if m.detail:
            for a in [-1,1]:
                f.box(s+a*w*.39,9,.105,.17,28.95,cream,.32)
            f.box(s,37.53,.66,.47,.42,base,.29)
            f.box(s,4.29,.5,.47,4.21,cream,.24)
            f.box(s,4.12,.64,.56,.28,base,.27)
        f.box(s,47.62,.63,.57,.64,stone,.24)
        m.column(.09-s,13.45,48.26,.41,.88,cream,4,upper=.045)

    for b,(s,n) in enumerate([(-12.32,2),(-6.31,3),(0,3),(6.31,3),(12.32,2)]):
        w = n*1.64
        # Low screened windows, tripartite loft glazing and two vaulted portals.
        if n == 3:
            f.panel(s,2.4,w,1.68,glass("514c45"),.09)
            f.panel(s,.2,2,.85,iron,.1)
            if m.detail:
                for j in range(-9,10):
                    f.panel(s+j*.245,2.4,.045,1.68,base,.13)
                for a in (-1,1):
                    f.panel(s+a*.81,2.4,.15,1.68,shadow,.16)
        else:
            for i,c in enumerate([shadow,cream,iron]):
                f.arch(s,0,3.49-i*.31,4.22-.14*i,c,.08+i*.05,n=10)
            f.panel(s,0,2.53,3.03,cream if b==0 else shadow,.23)
            for j in [-1,1]:
                f.panel(s+j*.57,.07,1.06,2.37,glass("33414a"),.27)
            f.panel(s,2.58,2.25,.32,glass("544d43"),.27)
            if m.detail:
                for j in [-1,1]:
                    f.box(s+j*.13,.94,.052,.13,.73,cream,.32)
                    f.panel(s+j*.62,3.03,.08,.54,base,.23)
            f.box(s,47.62,3.57,.4,.66,stone,.18)
            m.tri(f.pt(s-1.785,48.28,.38),f.pt(s+1.785,48.28,.38),
                  f.pt(s,48.86,.38),cream)
        f.panel(s,4.48,w+.18,2.88,iron,.083)
        for j in range(n):
            p=s+(j-(n-1)/2)*1.64
            f.panel(p,4.6,1.51,2.64,room_window("69777a",*f.pt(p,4.6)),.12)
        f.panel(s,6.25,w,.14,iron,.16)
        f.box(s,4.28,w+.22,.33,.21,shadow,.15)
        for i in range(10):
            z=9.12+i*3.65
            f.panel(s,z,w,2.64,iron,.078)
            if i:
                f.panel(s,z-.88,w,.71,base,.077)
                if m.detail:
                    f.box(s,z-.19,w+.1,.29,.15,cream,.14)
            for j in range(n):
                p=s+(j-(n-1)/2)*1.64
                pane=room_window(("5d737f","53636b","78878a")[(b+j+i)%3],*f.pt(p,z))
                f.panel(p,z+.12,1.38,2.39,pane,.119)
                if m.detail:
                    f.panel(p,z+1.55,1.4,.1,iron,.16)
                    if j:
                        f.box(p-.82,z-.1,.14,.23,2.88,cream,.12)
                    if i:
                        f.panel(p,z-.79,1.38,.5,shadow,.128)
                        f.panel(p,z-.735,1.29,.39,stone,.166)
                        # Raised lozenge in the terracotta spandrel.
                        f.model.quad(*[f.pt(p+x,z+y,.21) for x,y in
                                     [(-.31,-.54),(0,-.71),(.31,-.54),(0,-.37)]],base)
                    if (i*5+j*3+b)%7<2:
                        f.box(p,z+.1,.76,.46,.49,"c6bba5",.23)
                        f.panel(p,z+.17,.62,.33,iron,.48)
        for j in range(n):
            p=s+(j-(n-1)/2)*1.64
            f.box(p,47.62,.93,.47,.43,base,.175)
            if m.detail:
                for a in [-.4,.4]:
                    f.arch(p+a,46.02,.53,.83,shadow,.11)
                    f.arch(p+a,46.02,.4,.67,base,.17)
                    f.box(p+a,46.91,.32,.52,.29,cream,.32)

    rear=m.wall((.09,-13.23),(15.78,-13.23))
    for i in range(12):
        z=1.03+3.65*i
        for j in range(12):
            s=(j-5.5)*2.48
            rear.panel(s,z,1.55,2.39,room_window("52616a",*rear.pt(s,z)))
            if m.detail:
                rear.panel(s,z+1.34,1.56,.11,iron,.082)
                rear.box(s,z-.14,1.84,.24,.14,base,.09)
    penthouse(m)


def penthouse(m):
    # Registered survey plateaux, including the two deep returns on the deck.
    tiers=[
        (50.6,[(-15.6,-8.4),(15.78,-8.4),(15.78,-4.21),(14.13,-4.21),
               (14.13,-1.23),(5.22,-1.23),(5.22,2.04),(-5.75,2.04),
               (-5.75,-1.52),(-10.62,-1.52),(-10.62,2.64),(-15.6,2.64)]),
        (50.6,[(2.98,2.04),(10.06,2.04),(10.06,5.79),(11.46,5.79),
               (11.46,13.21),(5.5,13.21),(5.5,8.36),(2.98,8.36)]),
        (51.6,[(11.65,-1.23),(15.78,-1.23),(15.78,8.31),(11.46,8.31),
               (11.46,5.79),(10.06,5.79),(10.06,2.04),(11.65,2.04)])]
    for h,ring in tiers:
        m.prism(ring,47.9,h,"b5a795",cap="f6f1e7")
    for x,y,w,d in [(0,12.94,31,.18),(0,-13,31,.18),(-15.4,0,.18,26),(15.58,-10.75,.18,4.59)]:
        m.box(x,y,47.9,w,d,.72,base)
    for x,r,h in [(-2.11,1.39,3.43),(1.44,1.96,4.1)]:
        n=16 if m.detail else 10
        m.box(x,-.48,50.6,2*r,2*r,1.02,iron)
        m.column(x,-.48,51.62,r,h,"997454",n,cap=False)
        m.column(x,-.48,51.62+h,r+.03,.64,"776457",n,upper=.15)
        if m.detail:
            for a in [.07,.28,.67,.94]:
                m.column(x,-.48,51.62+h*a,r+.05,.079,iron,n,cap=False)
    for x in [-12,-7,5,10,13]:
        m.box(x,-10.74,47.9,2.38,2.41,.4,"887e77")
        m.box(x,-10.74,48.3,1.86,1.41,.91,"b7b3aa")
        if m.detail:
            m.column(x,-10.74,49.21,.52,.1,iron)
    m.box(-8.22,.04,47.9,4.06,2.69,1.55,base)
    m.box(-8.22,.04,49.45,2.85,1.08,.29,glass("596369"))
