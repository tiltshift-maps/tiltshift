"""104 Hicks, looking along the return on Pineapple Street."""
from art import brick, metal, glass, room_window

PLACE = dict(name="104 Hicks Street", at=[-73.99455622, 40.69850495],
             angle=-19.672266, group="building", replace=[[0, 0, 2, 2]],
             view=[4, 0, 8.2, 20.45, 46, -107], frame=320, detail=58)

iron = metal("333439")
trim = "eee3ce"
sand = "bcaa95"
slate = metal("444342")
roof = "c8c5bb"


def sash(w, s, z, width, h, detail, formal=False):
    pane = room_window("405565", *w.pt(s, z))
    w.panel(s, z, width, h, trim, .045)
    w.panel(s, z+.07, width-.15, h-.14, pane, .08)
    if formal or detail:
        w.box(s, z+h, width+.26, .17, .21 if formal else .12, sand, .045)
        w.box(s, z-.09, width+.19, .25, .1, trim, .065)
    if detail:
        w.panel(s, z+h*.49, width, .066, trim, .115)
        for offset in (-1, 1):
            w.panel(s+offset*width*.15, z+.055, .031, h-.11, trim, .115)
        if formal:
            for u in (.25, .75):
                w.panel(s, z+h*u, width-.1, .032, trim, .115)


def escape(m, w, s, z, width):
    w.box(s, z-.12, width, .91, .12, iron, .45)
    w.box(s, z+.85, width, .065, .065, iron, .89)
    n = round(width/.19) if m.detail else 4
    for i in range(n+1):
        w.box(s-width/2+width*i/n, z, .039, .05, .86, iron, .89)
    for end in (s-width/2, s+width/2):
        w.box(end, z+.85, .055, .9, .065, iron, .45)
        if m.detail:
            m.beam(w.pt(end, z-.62), w.pt(end, z-.1, .84), .04, iron, 4)


def build(m):
    # The main roof breaks 4.24 m in from the garden end.
    a, b = (9.5845, -3.791), (9.5816, 3.79194)
    c, d = (-9.584, 3.79194), (-9.5811, -3.791)
    e, f = (-5.34, 3.79194), (-5.34, -3.791)
    front, side, back = m.wall(a, b), m.wall(b, c), m.wall(c, d)
    high = m.wall(e, f)
    masonry = brick("9a5341")
    m.prism([a,b,c,d], -.45, 2.64, "706761", cap=False)
    m.prism([a,b,c,d], 2.64, 10.8, masonry, cap=False)
    m.cap([e,c,d,f], 10.8, "aba9a3")
    m.prism([a,b,e,f], 10.8, 16.48, masonry, cap=roof)
    for w in (front, side, back):
        w.box(w.length/2, 2.57, w.length, .14, .12, sand, .04)

    # Garden-level opening and paired barred lights.
    for u in (3.98, 6.47):
        sash(front, u, .47, 1.27, 1.61, m.detail)
        if m.detail:
            for i in range(-4, 5):
                front.box(u+i*.148, .4, .038, .05, 1.76, iron, .16)
    front.panel(1.49, 0, 1.78, 2.29, "30241f")
    front.panel(1.49, .24, 1.02, 1.56, "58392d", .08)
    front.panel(1.49, 1.81, 1.29, .37, glass("35404b"), .08)
    for u in (.56, 2.42):
        front.box(u, 0, .38, .39, 2.32, trim, .16)
        front.box(u, 2.14, .48, .49, .16, sand, .19)
    front.box(1.49, 2.3, 2.35, .54, .22, trim, .19)
    front.box(1.49, 2.52, 2.5, .62, .09, sand, .22)
    m.tri(front.pt(.29,2.61,.4), front.pt(2.69,2.61,.4), front.pt(1.49,2.97,.4), sand)
    for u in (.29, 2.69):
        m.beam(front.pt(u,2.61,.42), front.pt(1.49,2.98,.42), .085, trim, 4)

    for level, (z, h) in enumerate(((2.98,2.55),(6.63,2.36),(10.23,1.86),(13.24,1.49))):
        top = level == 3
        bays = (1.14,2.99,4.49,6.34) if top else (1.49,3.98,6.47)
        for u in bays:
            sash(front, u, z, .92 if top and 2<u<5 else 1.19, h, m.detail, True)
        for u in (1.94, 7.04, 8.83, 13.18):
            sash(side, u, z+.06, 1.02, h-.12, m.detail)
        for u in (1.27,3.75,6.18):
            sash(high if level>=2 else back, u, max(z,11.14) if level==2 else z,
                 1.09, 1.33 if level==2 else h-.2, m.detail)
        ledge = z-.17
        escape(m, front, 3.76 if top else 5.17, ledge, 2.47 if top else 3.92)
        if level < 3:
            rise = (3.65,3.6,3.01)[level]
            for out in (.23,.79):
                m.beam(front.pt(6,ledge,out), front.pt(3.46,ledge+rise,out), .068, iron, 4)
            if m.detail:
                for i in range(1,15):
                    front.box(6-2.54*i/15, ledge+rise*i/15, .22, .63, .055, iron, .51)
    for u in (2.4,5.64,7.48,11.6,14.1,16.8):
        sash(side,u,.58,.82,1.35,m.detail)
    for u in (15.96,18.02):
        for z in (3.12,6.72):
            sash(side,u,z,.98,2.04,m.detail)
    for u in (1.34,3.84,6.24):
        sash(back,u,.53,1.02,1.41,m.detail)
    for z in (2.86,6.48):
        escape(m,side,14.89,z,2.35)
    for u in (14.48,15.17):
        side.box(u, .65, .06, .06, 6.8, iron, .88)
    if m.detail:
        for i in range(20):
            side.box(14.825,.86+i*.34,.7,.055,.043,iron,.88)
        for u in (.24, 12.26):
            side.box(u,0,.11,.12,16.4,slate,.1)

    # Recessed frieze, paired corbels and deep projecting crown.
    for z, depth, h, color in ((15.17,.24,.12,sand),(15.29,.19,.69,slate),
                               (15.98,.56,.17,iron),(16.15,.77,.14,slate),
                               (16.29,.89,.09,"77736b")):
        front.box(3.79,z,7.58,depth,h,color,depth/2-.045)
    if m.detail:
        for i in range(10):
            u = .42+i*.746
            front.panel(u,15.4,.57,.43,"615951",.18)
            front.box(u,15.78,.21,.45,.21,slate,.29)
            front.box(u,15.54,.16,.29,.24,iron,.22)
    for y in (-3.68,3.68):
        m.box(2.12,y,16.48,14.91,.2,.32,sand)
        m.box(-7.46,y,10.8,4.24,.2,.2,sand)
    m.box(9.46,0,16.48,.23,7.17,.32,"ada59b")
    m.box(-5.22,0,16.48,.23,7.17,.22,sand)
    m.box(-9.46,0,10.8,.21,7.17,.2,sand)
    m.box(3.7,-3.05,16.48,1.41,.93,1.11,masonry,top=slate)
    m.box(.98,-2.72,16.48,2.04,1.02,.31,slate,top=glass("73838a"))
    if m.detail:
        for x in (.2,.72,1.24,1.76):
            m.box(x,-2.72,16.79,.055,1.05,.05,iron)
        for x in (3.33,4.07):
            m.column(x,-3.05,17.59,.18,.29,"976655",8,cap=iron)
    else:
        for x in (3.33,4.07):
            m.box(x,-3.05,17.59,.32,.32,.29,"976655")
