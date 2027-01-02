"""Waverly Mews. Local X follows Waverly from Greene towards Mercer."""
from math import pi, cos, sin
from art import brick, metal, glass, room_window

PLACE = dict(name="Waverly Mews", at=[-73.99436132, 40.73042198],
             angle=-32.77913, group="building", replace=[[0, 0, 4, 4]],
             view=[-7, -15, 12, 19.23, 33, 49], frame=340, detail=86)

buff = "e6cfaa"
stone = "c9b697"
iron = metal("323439")
edge = "715144"
sills = [5.65, 10, 14.02, 18.04, 22.13]


def opening(w, x, z, b, h, arch, end, detail):
    tone = room_window("526777", *w.pt(x, z))
    if arch:
        w.arch(x, z, b, h, tone, .084, 8 if detail else 4)
        if detail:
            w.arch(x, z-.12, b+.49, h+.37, stone, .036, 10)
            w.arch(x, z-.05, b+.22, h+.16, edge, .059, 10)
            w.box(x, z+h+.06, .23, .24, .28, buff, .12)
            for sign in (-1, 1):
                w.box(x+sign*(b/2+.14), z+h-b/2-.08, .37, .26, .15, buff, .13)
    else:
        w.panel(x, z, b, h, tone, .084)
        if detail:
            w.panel(x, z-.09, b+.26, h+.23, buff if end else stone, .042)
    if detail:
        w.panel(x, z, .085, h, buff, .115)
        w.panel(x, z+h*.56, b, .074, buff, .118)
        w.box(x, z-.13, b+.35, .24, .13, buff, .11)


def escape(m, w, a, b):
    # Bowed landings with iron rails and a straight ladder well at one end.
    def rod(p, q, r=.033):
        m.wire(w.pt(*p), w.pt(*q), r, "292b31")

    for i, sill in enumerate(sills):
        z = sill-.32
        bow = 0 if i in (0, 4) else .34
        rim = [(a, 0), (a, .78), (a+.7, 1.02+bow), (b-.7, 1.02+bow),
               (b, .78), (b, 0)]
        m.prism([w.xy(x, d) for x, d in rim], z-.14, z, iron, bottom=True)
        for x,d in rim:
            rod((x,z,d), (x,z+.96,d), .046)
        for (x,d),(u,e) in zip(rim, rim[1:]):
            rod((x,z+.96,d), (u,z+.96,e), .048)
            if m.detail:
                n = max(2, round((u-x)/.32))
                for j in range(1,n):
                    s, t = x+(u-x)*j/n, d+(e-d)*j/n
                    rod((s,z,t), (s,z+.96,t), .022)
        if i:
            low = sills[i-1]-.32
            for x in (b-1.05, b-.35):
                rod((x,low,1), (x,z,.38), .067)
            for k in range(1, 12 if m.detail else 6):
                f = k/(12 if m.detail else 6)
                y = 1-.62*f
                rod((b-1.05,low+(z-low)*f,y), (b-.35,low+(z-low)*f,y), .05)


def street(m, w, greene):
    L = w.length
    n = 7 if greene else 8
    step = (L-15)/n
    for z, d, h, paint in [(4.86,.36,.38,stone), (9.23,.38,.41,buff),
                            (21.62,.25,.19,stone), (24.73,.31,.16,edge),
                            (25.89,.65,.35,iron), (26.24,.84,.33,edge)]:
        w.box(L/2,z,L,d,h,paint,d*.41)
    if m.detail:
        for j in range(int(L)):
            x = (j+.5)*L/int(L)
            w.box(x,25.58,.28,.46,.31,iron,.23)
            w.panel(x,25.02,.65,.38,edge,.055)
            w.panel(x,25.1,.44,.22,"bc846d",.09)
    for x in (.52, 7.42, L-7.42, L-.52):
        w.panel(x,9.65,.68,11.96,stone,.05)
        if m.detail:
            for i in range(26):
                w.panel(x,9.69+i*.46,.94 if i%2 else .75,.39,buff,.09)
    for side in (3.96,L-3.96):
        for i,z in enumerate(sills):
            for j in (-1,0,1):
                opening(w,side+j*1.8,z,1.48,2.99 if not i else 2.43,
                        i==0,True,m.detail)
            if i and m.detail:
                w.box(side,z+2.56,5.68,.26,.18,stone,.13)
                for dx in (-.9,.9):
                    w.box(side+dx,z,.19,.21,2.56,stone,.11)
    for j in range(n):
        x = 7.5+(j+.5)*step
        for i,z in enumerate(sills):
            if i==4:
                for dx in (-.77,.77):
                    opening(w,x+dx,z,.98,2.18,False,False,m.detail)
            else:
                opening(w,x,z,1.95,3.02 if i in (0,3) else 2.44,
                        i==3,False,m.detail)
                if m.detail and i!=3:
                    w.box(x,z+(3.16 if i==0 else 2.58),2.32,.27,.22,
                          edge if i==0 else stone,.13)
        if m.detail and j:
            w.panel(x-step/2,10,.39,10.12,"bf8066",.049)
            w.box(x-step/2,19.97,.73,.36,.21,stone,.15)
            m.column(*w.xy(x-step/2,.12),21,.12,.2,stone,6)
    # Glass shops, black transoms, rusticated piers and the Greene gate.
    w.panel(L/2,0,L,4.86,stone,.034)
    span = L/6
    for j in range(6):
        x = (j+.5)*span
        if greene and j==2:
            w.arch(x,.04,3.57,4.56,buff,.088)
            w.arch(x,.05,2.98,4.25,iron,.13)
            w.arch(x,.13,2.69,4.02,glass("403533"),.17)
            for k in range(-6,7):
                w.panel(x+k*.2,.14,.054,2.62,iron,.21)
            for k in range(1,10):
                t = k*pi/10
                m.wire(w.pt(x,2.8,.22),w.pt(x+1.34*cos(t),2.8+1.34*sin(t),.22),.04,"292522")
            continue
        width = span-1.06
        w.panel(x,.06,width,4.6,iron,.08)
        for k in (-1,0,1):
            s = x+k*width/3
            w.panel(s,.51,width/3-.17,2.62,glass("374852"),.132)
            if m.detail:
                w.panel(s,.2,width/3-.22,.2,edge,.14)
                w.panel(s,2.71,width/3-.14,.1,iron,.17)
        corner = (greene and j>=4) or (not greene and j<2)
        if corner:
            w.box(x,3.42,span-.08,.24,1.06,"ad8650",.18)
            w.panel(x,3.49,span-.23,.92,iron,.33)
        elif m.detail:
            for k in range(6):
                w.panel(x,3.49+.16*k,width-.11,.063,"76685c",.15)
    if not greene:
        w.box(L-2,3.07,2.72,1.28,.66,"a38777",.62)
        w.panel(L-2,.1,2.32,2.95,glass("897967"),.21)
        w.panel(L-2,.1,.092,2.95,buff,.25)
        w.box(L-8.4,3.32,5.9,2,.21,iron,.96)
    if m.detail:
        for j in range(7):
            for k in range(10):
                w.panel(max(.25,min(L-.25,j*span)),.74+.4*k,
                        .49 if j in (0,6) else .98,.35,buff,.1)
    for a,b in ((2,12),(19,31)) if greene else ((14.8,25.9),(30,40.7)):
        escape(m,w,a,b)


def build(m):
    ring = [(-21.148,-17.821),(22.055,-17.821),(22.052,10.757),
            (22.051,18.985),(7.292,18.985),(7.293,9.222),
            (-6.754,9.223),(-6.756,21.64),(-21.153,21.68)]
    m.prism(ring,0,26.5,brick("ac6651"),cap="595254")
    walls = list(m.walls(ring))
    street(m,walls[0],False)
    street(m,walls[-1],True)
    for w in walls[2:7]:
        count = int(w.length/2.65)
        for j in range(count):
            x = (j+.5)*w.length/count
            for z in sills:
                w.panel(x,z,1.32,2.27,room_window("56626a",*w.pt(x,z)),.06)
                if m.detail:
                    w.panel(x,z-.12,1.61,.13,stone,.1)
                    w.panel(x,z+1.2,1.32,.09,buff,.105)
    for w in walls[1:-1]:
        w.box(w.length/2,26.5,w.length,.22,.37,edge,-.12)
    core = [(-6.97,-.23),(5.06,-.21),(5.13,1.76),(6.67,1.79),
            (6.65,2.97),(-2.17,2.94),(-2.14,5.19),(-7.02,5.16)]
    m.prism(core,26.5,29,brick("8b5848"),cap="a3988a")
    m.box(.4,-9,26.5,13.8,14.1,.22,"b89a78")
    for x in (-6,6.8):
        m.box(x,-9,26.72,.72,13,.54,"714838")
        for j in range(6):
            m.box(x,-14+j*2,27.26,.84,1.68,.53+.19*(j%3),"627349")
    for x in (-3,1,4):
        for y in (-6,-11):
            m.box(x,y,26.72,1.48,.94,.53,"69584b")
            if m.detail:
                for dy in (-1,1):
                    m.box(x,y+dy,26.72,1.44,.42,.38,stone)
    for x,y in [(-15,16),(-12,12),(-17,-6),(14,9),(17,11),(12,-4)]:
        m.box(x,y,26.5,2.32,1.63,.87,"908982")
        if m.detail:
            for dx in (-.55,.55):
                m.column(x+dx,y,27.37,.44,.14,iron,8)
