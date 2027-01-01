"""The Charlotte, Christopher Street. Local projected metres, north up."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="The Charlotte at 100 Christopher Street",
             at=[-74.00483373, 40.73316242], angle=0, group="building",
             view=[-2.96, 8.95, 12, 20.18, 46, 144], frame=420, detail=52,
             replace=[[0, 0, 2, 2]])

# Start at the Bleecker end of the shopfront and walk west.
PLAN = [(7.2037, 11.0052), (-13.1189, 6.8914), (-11.1992, 2.5357),
        (-10.8668, 1.7818), (-9.3437, -1.6742), (-4.903, .2832),
        (-3.3735, -3.1871), (-5.3259, -4.0478), (-3.7402, -7.6456),
        (-7.4404, -9.2767), (-7.4669, -9.2884), (-5.5006, -13.7496),
        (-1.3648, -11.9264), (12.0074, -6.0318), (10.1034, -1.7117),
        (5.9512, -3.5421), (4.1268, .5974), (4.734, .865), (10.544, 3.4262)]
IRON = metal("214339")
STONE = "d7c5a6"
SASH = "544e49"
FLOORS = [4.72, 8, 11.28, 14.56, 17.84]


def escape(m, w, center, sign):
    # Outer two rooms share a grated landing with a narrow return.
    for k, sill in enumerate(FLOORS):
        z = sill - .27
        w.box(center, z, 4.03, 1.04, .105, IRON, .58)
        w.box(center, z+.98, 4.03, .065, .065, IRON, 1.08)
        for i in range(21 if m.detail else 5):
            u = center - 1.98 + i * (3.96 / (20 if m.detail else 4))
            w.box(u, z+.1, .038, .048, .88, IRON, 1.08)
        for side in (-1, 1):
            u = center + side*1.98
            w.box(u, z+.98, .06, 1, .065, IRON, .57)
            if m.detail:
                for t in (.26, .53, .8):
                    w.box(u, z+.1, .04, .04, .88, IRON, t)
                m.beam(w.pt(u, z-.55), w.pt(u, z, .88), .047, IRON, 4)
        if k:
            a, b = center-sign*.94, center+sign*1.43
            for d in (.24, .88):
                m.beam(w.pt(a, z-3.22, d), w.pt(b, z+.05, d), .077, IRON, 4)
            if m.detail:
                for i in range(1, 15):
                    w.box(a+(b-a)*i/15, z-3.22+3.27*i/15, .19, .69, .045, IRON, .56)
        if m.detail:
            w.box(center, z+.22, 4, .05, .047, IRON, 1.09)
    if m.detail:
        u = center + sign*1.58
        for d in (-.3, .3):
            w.box(u+d, 3.38, .055, .06, 2.4, IRON, 1.16)
        for i in range(8):
            w.box(u, 3.46+i*.3, .6, .05, .04, IRON, 1.16)


def shops(m, w):
    frame = metal("292d30")
    mid = w.length/2
    w.box(mid, 0, w.length, .12, 4.25, frame, .05)
    w.box(mid, 4.13, w.length, .47, .17, "444345", .21)
    for j, u in enumerate((1.24, 3.55, 5.81, 8.1, mid, 12.64, 14.92, 17.2, 19.48)):
        door = j in (1, 4, 7)
        width = 1.37 if j == 4 else 2.07
        z = .13 if door else .59
        color = "574338" if j < 4 else "35414a"
        w.panel(u, z, width, 2.84-z, (window if j in (2, 4, 6) else glass)(color), .14)
        w.panel(u, 2.97, width, .57, glass("716957"), .14)
        if m.detail:
            w.box(u, 2.84, width+.14, .16, .12, frame, .2)
            w.box(u, .04, .075, .13, 3.55, frame, .19)
            w.box(u, 3.61, width+.1, .19, .09, "514b44", .19)
            if door:
                w.box(u+.14, 1, .047, .085, .51, metal("bd9864"), .29)
            else:
                w.box(u, .49, width+.08, .23, .1, "756255", .21)
            for side in (-1, 1):
                x = u+side*(width/2+.034)
                w.box(x, 0, .09, .15, 3.64, frame, .18)
                w.box(x, 3.44, .17, .24, .17, "454141", .21)


def facade(m, w):
    w.panel(w.length/2, 4.25, w.length, 17.48, brick("ebdbbb"), .024)
    shops(m, w)
    for k, z in enumerate(FLOORS):
        for j, (u, width) in enumerate(((1.25,.94), (3.18,.94), (5.69,1.83),
                                         (8.12,.96), (10.37,1.4), (12.62,.96),
                                         (15.05,1.83), (17.56,.94), (19.49,.94))):
            h = 1.68 if k == 4 else 1.94
            pane = room_window(("50616c", "445461", "68737a")[(j+2*k)%3], *w.pt(u,z))
            w.panel(u, z, width+.11, h+.09, SASH, .062)
            w.panel(u, z+.05, width-.075, h-.07, pane, .096)
            if width > 1:
                w.box(u, z, .105, .12, h, "827870", .11)
            if not m.detail:
                continue
            w.box(u, z-.08, width+.28, .27, .11, STONE, .11)
            w.box(u, z+h*.47, width, .075, .063, SASH, .14)
            for s in (-1,1):
                w.box(u+s*width/2, z, .065, .12, h, "847b70", .1)
            if k < 4:
                # Splayed jack arch with a pale central voussoir.
                t = z+h+.09
                for r, spread, depth, tint in ((width/2+.04,.21,.104,"dfcfb1"),
                                               (.115,.055,.14,"f4e3c4")):
                    m.quad(w.pt(u-r,t,depth), w.pt(u+r,t,depth),
                           w.pt(u+r+spread,t+.47,depth), w.pt(u-r-spread,t+.47,depth), tint)
            if (j,k) in ((0,3),(2,1),(4,0),(5,2),(6,4),(7,3),(8,0)):
                x = u-.28 if width>1 else u
                w.box(x, z+.03, .58, .42, .36, "c2bfb1", .24)
                w.panel(x, z+.1, .46, .19, "676660", .47)
    mid = w.length/2
    for z, d, h, tint in ((17.62,.26,.14,STONE),(19.63,.32,.15,"aaa399"),
                          (21.06,.31,.15,STONE),(21.65,.77,.31,"9c978c"),
                          (21.96,.93,.24,"d4cbb9")):
        w.box(mid,z,w.length,d,h,tint,d*.47)
    for i in range(22):
        u = .29 + i*.96
        long = i in (0,3,9,12,18,21)
        w.box(u, 19.78 if long else 21.21, .32 if long else .23,
              .38, 1.87 if long else .44, "c9bfae", .2)
        if m.detail:
            w.box(u,21.41,.33,.64,.24,"e8ddca",.34)
            w.box(u,21.26,.22,.48,.15,"b5aa9b",.27)
    if m.detail:
        for u in (1.72,4.61,7.47,10.37,13.27,16.13,19.02):
            for r,d,col in ((.34,.09,"b4a184"),(.26,.13,"f7e8cc")):
                m.quad(w.pt(u,20.42-r,d),w.pt(u+r,20.42,d),
                       w.pt(u,20.42+r,d),w.pt(u-r,20.42,d),col)
        for i in range(80):
            w.box(.16+i*.258,20.91,.13,.22,.15,"ded2be",.14)
    escape(m,w,2.27,-1)
    escape(m,w,18.47,1)


def build(m):
    common = brick("a96550")
    m.prism(PLAN, 0, 21.73, common, cap="d9d6cb")
    front = m.wall(*PLAN[:2])
    facade(m,front)
    for a,b,n in ((4,5,2),(5,6,2),(7,8,2),(8,10,2),(11,13,10),
                  (14,15,2),(15,16,2),(16,18,3)):
        w = m.wall(PLAN[a],PLAN[b])
        for z in FLOORS:
            for j in range(n):
                u = (j+.5)*w.length/n
                w.panel(u,z,.91,1.8,room_window("46535a",*w.pt(u,z)))
                if m.detail:
                    w.box(u,z-.09,1.1,.21,.1,"c5a88d",.08)
                    w.panel(u,z+.88,.92,.073,"403c38",.07)
    for a,b in ((1,4),(4,5),(5,6),(6,7),(7,8),(8,10),(10,11),(11,13),
                (13,14),(14,15),(15,16),(16,18),(18,0)):
        w = m.wall(PLAN[a],PLAN[b])
        w.box(w.length/2,21.73,w.length,.18,.47,common,-.09,top="c2b9ab")
    # Registered stair head, with two short edges snapped to the court.
    head = [(2.33,-2.62),(1.08,.13),(-2.1,-1.3),(-2.29,-.87),
            (-4.053,-1.645),PLAN[6],(-2.73,-4.8)]
    m.prism(head,21.73,24.9,brick("996452"),cap="9a938a")
    w = m.wall(head[-1],head[0])
    w.panel(1.05,21.76,1,2.1,metal("655e57"))
    if m.detail:
        for w in m.walls(head):
            w.box(w.length/2,24.76,w.length,.18,.14,"cdc4b6")
        for x,y,s in ((-6,4,1.4),(2.4,5,.88),(1,-7,1.07),(-1,-9,.7),(4,-5,.6)):
            m.box(x,y,21.73,s,1.42*s,.23,metal("afa99e"),.415)
            m.box(x,y,21.96,s*.86,1.27*s,.09,glass("82898a"),.415)
        for x,y in ((-8,1),(3,2),(-3,-10),(7,-5)):
            m.column(x,y,21.73,.14,.7,metal("807b73"),8)
