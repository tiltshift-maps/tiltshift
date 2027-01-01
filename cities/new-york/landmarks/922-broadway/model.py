"""Broadway and East 21st Street. Distances along the long front run east."""
from art import brick, glass, metal, room_window, shingle

PLACE = dict(name="922 Broadway (Former Bancroft Hotel)", group="building",
             at=[-73.9892637, 40.73986605], angle=0, replace=[[0, 0, 2, 2]],
             view=[-1, 0, 10.6, 19.96, 45, 94], frame=400)

SW, SE, NE, NW = (-13.9598, 4.1021), (11.5405, -10.2885), (14.7399, -4.6193), (-12.3711, 10.6804)
PLAN = [SW, SE, NE, NW]
IRON = metal("303237")
EDGE = metal("55545a")
CLAY = brick("a45943")
SASH = "e2d8bf"


def shop(m, w, left, right, panes, door, fabric):
    mid = (left + right) / 2
    width = right - left
    step = width / panes
    w.box(mid, .08, width, .12, .51, IRON, .06)
    for i in range(panes):
        s = left + (i + .5) * step
        z = .18 if i == door else .62
        w.panel(s, z, step - .13, 3.74-z, room_window("365057", *w.pt(s, z)), .09)
        if m.detail:
            w.box(s-step/2, 0, .11, .21, 3.8, IRON, .1)
            if i == door:
                w.box(s, 2.62, step, .14, .14, EDGE, .14)
                w.box(s+.32, .94, .05, .09, .65, "c0aa81", .2)
    if fabric:
        a, b = left+.03, right-.03
        m.quad(w.pt(a, 3.05, 1.04), w.pt(b, 3.05, 1.04),
               w.pt(b, 3.87, .16), w.pt(a, 3.87, .16), fabric)
        w.box(mid, 2.85, width-.06, .07, .2, fabric, 1.04)
        for s in (a,b):
            m.tri(w.pt(s,3.05,.16), w.pt(s,3.05,1.04), w.pt(s,3.87,.16), fabric)


def sash(m, w, s, z, h, dormer=False):
    out = .17 if dormer else .04
    w.panel(s, z-.06, 1.11, h+.12, SASH, out)
    w.panel(s, z, .93, h, room_window("496172", *w.pt(s,z)), out+.035)
    if m.detail:
        w.panel(s, z+h*.47, .98, .075, SASH, out+.07)
        w.box(s, z-.13, 1.24, .26, .11, EDGE, out+.03)
        if not dormer:
            w.box(s, z+h+.06, 1.24, .23, .17, IRON, .08)
            w.box(s, z+h+.22, 1.39, .29, .07, EDGE, .11)


def dormers(m, w, positions):
    for s in positions:
        w.box(s, 16, 1.44, .82, 2.48, IRON, -.27)
        sash(m,w,s,16.28,1.96,True)
        w.box(s,18.43,1.82,.97,.13,EDGE,-.18)
        for d in (.31, -.64):
            m.tri(w.pt(s-.94,18.55,d), w.pt(s+.94,18.55,d), w.pt(s,19.03,d), IRON)
        for x in (-.94,.94):
            m.quad(w.pt(s+x,18.55,.31),w.pt(s,19.03,.31),
                   w.pt(s,19.03,-.64),w.pt(s+x,18.55,-.64),EDGE)
            if m.detail:
                m.beam(w.pt(s+x,18.55,.32), w.pt(s,19.03,.32), .057, EDGE, 4)


def escape(m, w, start, end, run):
    mid, span = (start+end)/2, end-start
    levels = (4.49, 8.35, 12.17, 16.07)
    for i, z in enumerate(levels):
        # Embed the deck and rail returns past the slope of the mansard.
        inset = .36 if i == len(levels)-1 else .05
        w.box(mid, z, span, 1.16+inset, .105, IRON, (1.16-inset)/2)
        w.box(mid, z+1.02, span, .07, .07, IRON, 1.13)
        count = round(span / (.25 if m.detail else .94))
        for k in range(count+1):
            w.box(start+span*k/count, z+.09, .042, .05, .94, IRON, 1.13)
        for x in (start, end):
            w.box(x, z+1.02, .07, 1.15+inset, .07, IRON, (1.15-inset)/2)
        # Triangular stays and a projecting landing under both stringers.
        x = start+.36 + (i%2)*run
        for support in (start, x, mid, end):
            m.beam(w.pt(support, z-.78, -.04), w.pt(support, z+.04, 1.11), .045, IRON, 4)
        w.box(x, z-.01, .58, .82, .125, IRON, 1.46)
        if i == len(levels)-1:
            break
        rise = levels[i+1]-z
        dx = run if i%2 == 0 else -run
        for d in (1.19, 1.79):
            m.beam(w.pt(x, z+.05, d), w.pt(x+dx, z+.05+rise, d), .077, IRON, 4)
        steps = 14 if m.detail else 5
        for k in range(1, steps):
            t = k/steps
            w.box(x+dx*t, z+.05+rise*t, .21, .63, .052, IRON, 1.49)


def build(m):
    side, back, party, front = [m.wall(a,b) for a,b in zip(PLAN,PLAN[1:]+PLAN[:1])]
    m.prism(PLAN,0,4.18,"413c3b",cap=False)
    m.prism(PLAN,4.18,15.82,CLAY,cap=False)
    # Sloping street faces, vertical party wall and rear return.
    upper = [side.xy(.53,-.68), side.xy(side.length,-.68), NE, party.xy(party.length-.72)]
    for i in range(4):
        j = (i+1)%4
        m.quad((*PLAN[i],15.82), (*PLAN[j],15.82), (*upper[j],19.36),
               (*upper[i],19.36), shingle("747984") if i in (0,3) else CLAY)
    m.cap(upper,19.36,"8b8984")
    for i in (0,3):
        rim = m.wall(upper[i],upper[(i+1)%4])
        rim.box(rim.length/2,19.12,rim.length,.42,.24,IRON,.12)

    shop(m,front,.14,6.64,5,2,"26554f")
    shop(m,side,.12,5.44,4,0,"26554f")
    shop(m,side,8.06,10.2,2,1,None)
    for i in range(5):
        shop(m,side,11.9+i*3.42,15.24+i*3.42,3,1 if i==1 else -1,"d9cbb6")
    side.box(9.13,3.14,2.6,1.34,.19,IRON,.65)
    for w in (front,side):
        for z,d,h,c in ((3.85,.32,.38,IRON),(4.23,.54,.16,EDGE),
                        (15.03,.27,.34,IRON),(15.37,.49,.41,EDGE),(15.78,.7,.24,IRON)):
            w.box(w.length/2,z,w.length,d,h,c,d*.43)
        if m.detail:
            for i in range(int(w.length/.56)):
                w.box(.29+i*.56,15.47,.16,.23,.24,IRON,.48)
    for level, (z,h) in enumerate(((4.81,2.79),(8.64,2.48),(12.43,2.12))):
        for w,bays in ((front,(1.26,3.4,5.55)),
                       (side,(1.42,3.57,7.7,10.78,13.3,15.83,18.35,20.87,23.39,25.91,28.1))):
            for s in bays:
                sash(m,w,s,z,h)
                if m.detail and (level,s) in ((0,3.57),(1,1.26),(2,7.7),(2,23.39),(1,25.91)):
                    w.box(s,z,.73,.46,.4,"aaa79c",.28)
                    w.panel(s,z+.08,.59,.24,EDGE,.53)
    dormers(m,front,(1.26,3.4,5.55))
    dormers(m,side,(2.7,7.7,12.72,17.74,22.76,27.56))
    for s in (5.2,10.22,15.24,20.26,25.28):
        side.box(s,15.94,1.35,.91,3.48,CLAY,-.31)
        side.box(s,19.42,1.56,1.08,.17,EDGE,-.31)
        if m.detail:
            side.box(s,16.55,.94,.13,2.48,brick("904633"),.17)
            side.box(s,16.31,1.57,.31,.22,EDGE,.15)
    escape(m,front,.49,6.27,2.31)
    escape(m,side,11.51,22.04,2.81)
    # Low service enclosure and vents on the flat central strip.
    side.box(15.8,19.36,3.08,2.14,1.13,"938579",-4.36)
    side.box(15.8,20.49,3.27,2.33,.13,"b0aea6",-4.36)
    for s in (5.7,19.2,25.55):
        side.box(s,19.36,1.02,1.12,.45,EDGE,-3.33)
        if m.detail:
            m.column(*side.xy(s,-3.33),19.81,.38,.11,IRON,8)
