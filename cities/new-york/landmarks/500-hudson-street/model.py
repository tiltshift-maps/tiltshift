"""Hudson at Christopher. Local metres, north up."""
from art import brick, glass, metal, room_window
from math import cos, sin, pi

PLACE = dict(name="500 Hudson Street", group="building",
             at=[-74.00613188, 40.733006], angle=0,
             replace=[[0, 0, 3, 3]], view=[-2, .6, 6.8, 20.45, 61, 139])

A = (-10.0654, -2.9672)
B = (8.7310, -5.3508)
C = (6.7562, 5.9098)
D = (-9.3496, 2.6791)
# Re-register the internal roof break with the outer survey edges.
E = (3.43, -4.6786)
F = (4.18, 1.38)
G = (7.62, .984)
cream, shade, trim = "ffe4b0", "bc936a", "fff1cf"
iron, shop, edge = metal("292731"), "34343a", "56515a"


def sash(w, x, z, h, arch=False):
    pane = room_window("425462", *w.pt(x, z))
    if arch:
        w.arch(x, z-.04, 1.13, h+.14, cream, .035)
        w.arch(x, z, .92, h, pane, .065)
        h -= .46
        for i in range(12):
            def point(j, r):
                a = j*pi/12
                return w.pt(x+r*cos(a), z+h+r*sin(a), .15)
            w.model.quad(point(i,.53), point(i,.74), point(i+1,.74), point(i+1,.53), trim)
    else:
        w.panel(x, z-.04, 1.1, h+.1, cream, .035)
        w.panel(x, z, .94, h, pane, .064)
        w.box(x, z+h, 1.26, .18, .16, cream, .07)
        if w.model.detail:
            w.box(x, z+h+.16, 1.44, .27, .07, trim, .11)
            w.panel(x, z+h-.055, 1.12, .055, shade, .09)
    w.box(x, z-.11, 1.2, .23, .11, trim, .08)
    w.panel(x, z+h*.5, .98, .055, cream, .09)
    if w.model.detail:
        for d in (-.36,.36):
            w.box(x+d, z-.24, .105, .145, .13, cream, .065)
        for d in (-.157,.157):
            w.panel(x+d, z, .024, h+(.35 if arch else 0), cream, .088)
        for f in (.25,.75,1):
            w.panel(x, z+h*f, .94, .026, cream, .092)


def storefront(w, x, width, openings):
    w.box(x, 0, width, .15, 3.62, shop, .045)
    w.box(x, 3.56, width+.12, .42, .14, edge, .14)
    w.box(x, .05, width, .21, .73, "ac8276", .06)
    for s, b, entry in openings:
        w.panel(s, .08 if entry else .78, b, 2.82 if entry else 2.12, "1f2028", .14)
        w.panel(s, .28 if entry else .85, b-.17, 2.46 if entry else 1.9,
                glass("37434a" if entry else "56636a"), .17)
        for d in (-1,1):
            w.box(s+d*b/2, .04, .13, .24, 3.46, shop, .105)
        if w.model.detail:
            w.box(s, 3, b-.23, .055, .38, edge, .16)
            w.panel(s, 3.045, b-.32, .29, shop, .2)
            w.box(s, .75, b-.12, .18, .08, shop, .16)
            if entry:
                w.box(s+.32, 1, .04, .06, .4, cream, .21)
    if w.model.detail:
        w.box(x, 3.7, width+.17, .47, .045, "a9a09c", .15)


def escape(w):
    def rod(x, z, y, u, v, t, r=.025):
        w.model.beam(w.pt(x,z,y), w.pt(u,v,t), r, iron, 4)
    for i in range(3):
        z = 4.14+i*3.02
        w.box(2.85, z, 4.22, 1.04, .105, iron, .54)
        w.box(2.85, z+.98, 4.22, .055, .055, iron, 1.04)
        for x in (.77,4.93):
            w.box(x, z+.98, .055, 1, .055, iron, .54)
            rod(x,z-.53,.04,x,z,1,.046)
        n = 26 if w.model.detail else 6
        for j in range(n+1):
            x = .77+4.16*j/n
            w.box(x,z+.1,.033,.04,.88,iron,1.04)
        if i:
            for y in (.25,.88):
                rod(1.37,z,y,3.57,z-2.93,y,.072)
            if w.model.detail:
                for j in range(1,14):
                    w.box(1.37+2.2*j/14,z-2.93*j/14,.2,.65,.046,iron,.56)
        elif w.model.detail:
            for x in (1.76,2.24):
                w.box(x,2.76,.04,.04,2.31,iron,1.12)
            for j in range(9):
                w.box(2,2.76+j*.27,.5,.04,.035,iron,1.12)


def build(m):
    body = brick("a45640")
    m.prism([A,B,G,C,D], 0, 3.8, body, cap="897a70")
    ring = [A,E,F,G,C,D]
    m.prism(ring, 3.8, 13.41, body, cap="e2dbca")
    hud, side = m.wall(D,A), m.wall(C,D)
    for a,b in zip(ring,ring[1:]+ring[:1]):
        w = m.wall(a,b)
        w.box(w.length/2,13.41,w.length,.16,.19,"c6b8a6",-.08)
    for i in range(3):
        z = 4.43+3.02*i
        h = (1.99,1.79,1.69)[i]
        for s in (1.67,4.03):
            sash(hud,s,z,h)
        for j,s in enumerate((1.34,4.19,9.4,14.26)):
            sash(side,s+(-.76 if i==2 and j==2 else 0),z,h,i==2 and j==2)
        for w, bays in ((m.wall(G,C),(1.3,3.63)),(m.wall(E,F),(1.45,4.46))):
            for s in bays:
                w.panel(s,z,.94,h,room_window("394651",*w.pt(s,z)))
                if m.detail:
                    w.panel(s,z+h/2,.95,.06,cream,.08)
                    w.box(s,z-.1,1.13,.18,.1,shade,.06)
    for w in (hud,side):
        w.box(w.length/2,13.04,w.length,.38,.33,cream,.105)
        w.box(w.length/2,13.37,w.length+.08,.48,.1,trim,.15)
    for z,d,h,c in [(12.62,.2,.11,shade),(12.73,.32,.1,trim),(12.83,.28,.21,cream)]:
        hud.box(2.85,z,5.69,d,h,c,.09)
    for s in (.29,2.85,5.4):
        hud.box(s,12.59,.24,.46,.74,cream,.18)
        hud.box(s,12.53,.33,.39,.1,trim,.16)
    storefront(hud,2.845,5.69,[(.86,1.36,False),(2.61,1.48,True),(4.53,1.8,False)])
    storefront(side,14.06,4.74,[(12.8,1.83,False),(15.08,2.22,False)])
    storefront(side,4.16,2.8,[(4.16,2.37,False)])
    for x in (1.34,10.61):
        side.arch(x,.04,1.28,3.09,shop,.07)
        side.panel(x,.13,1.03,2.31,"26222c",.102)
        side.panel(x+.33,1,.052,.29,cream,.13)
        if m.detail:
            side.arch(x,2.51,.91,.49,glass("82786a"),.115)
            side.box(x,2.44,1.26,.16,.07,edge,.1)
    escape(hud)
    # Roof hatches, flashing and small flues.
    for x,y,w,d in [(-6.8,-1.32,1.75,1.41),(1.92,2.62,1.32,2.02),(-2,-1.73,1.5,.69)]:
        m.box(x,y,13.41,w,d,.24,"91867b",-.126)
        m.box(x,y,13.65,w-.2,d-.2,.055,"b9b5aa",-.126)
    for x,y in [(-4.8,-2.69),(-3.7,-2.82),(.28,-3.35),(2.76,-2.87)]:
        m.box(x,y,13.41,.54,.55,.59,"867467",-.126)
        m.box(x,y,14,.64,.65,.1,"514e49",-.126)
    m.box(5.88,-.6,3.8,1.92,1.65,.52,"796e62",-.126)
    m.box(5.88,-.6,4.32,2,1.72,.11,"c0ae91",-.126)
