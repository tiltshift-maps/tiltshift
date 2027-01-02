"""Wythe at North Eighth. Local X follows the long street elevation."""
from art import brick, metal, glass, room_window

PLACE = dict(name="125 Wythe Avenue", at=[-73.95956153, 40.72005524],
             group="building", angle=-39.38, replace=[[0, 0, 2, 2]],
             view=[-3, -1.4, 5.6, 20.7, 60, 73])

iron = metal("303437")
stone = "dbc8aa"
cream = "eee2ca"
wood = "473731"
shade = "763e31"
red = "a33240"


def build(m):
    a, b = (-10.733, -3.926), (4.18, -3.921)
    c, d = (4.179, 3.925), (-10.738, 3.920)
    e, f = (10.707, -3.919), (10.732, 3.927)
    m.prism([a,b,c,d], 0, 11.32, brick("b85d43"), "a39e93")
    m.prism([b,e,f,c], 0, 3.8, brick("924e3d"), "d3d0be")
    wy, side, back, annex = (m.wall(*pair) for pair in
                            [(d,a), (a,b), (b,c), (b,e)])

    def bar(w, s, z, t, h, out, radius=.032, paint=iron):
        m.beam(w.pt(s,z,out), w.pt(t,h,out), radius, paint, 4)

    # Double-hung sash under a shallow segmental stone hood.
    def sash(w, s, z):
        w.panel(s,z,1.19,2.23,shade,.024)
        w.panel(s,z,1.05,2.17,wood,.052)
        w.panel(s,z+.09,.88,2,room_window("48606a", *w.pt(s,z)),.08)
        w.box(s,z-.09,1.29,.18,.13,stone,.065)
        if m.detail:
            w.box(s,z+1.03,.97,.07,.075,iron,.09)
            for offset in (-.49,.49):
                w.box(s+offset,z+.04,.06,.08,2.06,iron,.08)
            w.panel(s,z+1.88,.89,.2,"63767a",.11)
        for j in range(4):
            def point(k, lift):
                x = (k-2)*.35
                return w.pt(s+x,z+2.13+lift+.13*(1-(x/.7)**2),.12)
            m.quad(point(j,0),point(j+1,0),point(j+1,.23),point(j,.23),stone)
        if m.detail:
            w.box(s,z+2.2,.18,.18,.29,cream,.07)

    for wall, centers in [(wy,[1.32,3.93,6.53]), (side,[1.55,6.55,10.1,13.64]),
                          (back,[1.46,3.94,6.39])]:
        for z in (4.32,7.73):
            for s in centers:
                sash(wall,s,z)

    # Fold the two street cornices together with a single L shaped cap.
    for z, depth, height, color in [(10.38,.12,.13,stone),(10.51,.18,.54,"ad9177"),
                                    (11.05,.42,.16,stone),(11.21,.53,.15,cream),
                                    (11.36,.56,.075,iron)]:
        x,y=-10.72,-3.91
        m.prism([(x-depth,y-depth),(4.18,y-depth),(4.18,y),
                 (x,y),(x,3.90),(x-depth,3.90)],z,z+height,color,bottom=True)
    for w, spans in [(side,7),(wy,4)]:
        for j in range(spans+1):
            s=.29+j*(w.length-.58)/spans
            w.box(s,10.25,.23,.32,.8,stone,.18)
            if m.detail:
                w.box(s,10.64,.32,.43,.34,cream,.235)
                w.box(s,10.27,.33,.38,.12,cream,.18)
                bar(w,s,10.38,s,10.9,.36,.067,stone)
        if m.detail:
            for j in range(spans):
                for frac in (.25,.5,.75):
                    s=.29+(j+frac)*(w.length-.58)/spans
                    w.box(s,10.84,.21,.33,.22,stone,.17)

    # Return storefront with raised bases, fanlights and deep posts.
    def shop(w, start, end, count, door):
        step=(end-start)/count
        mid=(start+end)/2
        w.box(mid,0,end-start,.17,3.3,wood,.075)
        for j in range(count):
            s=start+(j+.5)*step
            base=.22 if door==j else .68
            w.panel(s,base,step-.18,2.48-base,glass("30464a"),.19)
            w.panel(s,2.64,step-.17,.53,glass("506066"),.19)
            if m.detail:
                w.box(s,2.48,step-.08,.12,.13,iron,.18)
                w.box(s,base-.085,step-.12,.12,.08,"796554",.19)
                if door==j:
                    w.box(s+.29,.86,.045,.13,.46,stone,.245)
                else:
                    w.panel(s,.14,step-.29,.32,"60483b",.18)
        for j in range(count+1):
            s=start+.06+j*(end-start-.12)/count
            w.box(s,.03,.14,.27,3.27,iron,.122)
            if m.detail:
                w.box(s,.03,.21,.35,.27,"736457",.14)
    shop(wy,2.16,wy.length,5,1)
    shop(side,0,2.43,2,None)
    shop(side,6.04,10.62,4,2)
    for w,l,r in [(wy,2.01,wy.length+.36),(side,0,2.56)]:
        for z,h,dep,col in [(3.29,.13,.29,stone),(3.42,.32,.32,"b49e84"),
                            (3.74,.14,.43,cream),(3.88,.06,.47,"897768")]:
            w.box((l+r)/2,z,r-l,dep,h,col,dep/2)
    for w,s in [(wy,1.05),(side,11.61),(annex,4.95)]:
        w.box(s,0,1.26,.12,2.98,wood,.05)
        w.panel(s,.14,1,2.18,iron,.14)
        w.panel(s,2.45,1,.41,glass("586264"),.14)
        w.box(s,2.95,1.45,.26,.15,stone,.11)
        if m.detail:
            w.panel(s,.78,.72,1.34,glass("35434a"),.17)
            w.box(s+.39,.88,.06,.12,.24,stone,.195)
    side.box(4.05,1.77,1.36,.15,1.23,"b6a397",.072)
    side.panel(13.62,.91,1.03,1.93,iron)
    annex.panel(1.85,.55,2.45,2.27,metal("645857"))
    if m.detail:
        for i in range(11):
            annex.panel(1.85,.65+i*.2,2.45,.04,iron,.08)

    # Retractable fabric and the smaller hood above the separate door.
    side.box(8.33,3.36,5.08,.27,.14,iron,.12)
    m.quad(side.pt(5.85,2.57,1.16),side.pt(10.81,2.57,1.16),
           side.pt(10.81,3.43,.15),side.pt(5.85,3.43,.15),red)
    side.box(8.33,2.23,4.96,.07,.35,red,1.16)
    side.box(8.33,2.55,5,.1,.076,cream,1.16)
    side.box(11.61,2.56,1.5,.84,.49,red,.42)
    if m.detail:
        for s in (5.91,10.75):
            m.beam(side.pt(s,1.77),side.pt(s,2.57,1.18),.033,stone)
        side.box(4.29,.97,3.42,.07,.07,iron,.69)
        for i in range(19):
            side.box(2.6+.188*i,0,.038,.05,1.08,iron,.69)

    # Front escape, alternating landings and diagonal iron stair.
    for s,z in [(4.72,4.18),(5.99,7.59)]:
        wy.box(s,z,2.77,.98,.105,iron,.48)
        wy.box(s,z+.98,2.77,.065,.069,iron,.93)
        n=14 if m.detail else 4
        for i in range(n+1):
            wy.box(s-1.34+2.68*i/n,z+.09,.045,.045,.91,iron,.93)
        for x in (s-1.34,s+1.34):
            wy.box(x,z+.98,.055,.94,.061,iron,.46)
            m.beam(wy.pt(x,z-.58),wy.pt(x,z+.03,.83),.04,iron,4)
    for out in (.22,.76):
        bar(wy,4.67,4.27,6.72,7.68,out,.056)
    if m.detail:
        for i in range(1,15):
            wy.box(4.67+i*2.05/15,4.25+i*3.41/15,.17,.62,.052,iron,.49)
    for s in (3.65,4.19):
        wy.box(s,4.22,.052,.06,2.22,iron,1)
    for i in range(8):
        wy.box(3.92,4.26+i*.3,.57,.072,.043,iron,1)

    # Parapets, paired flues along each edge and a small service hatch.
    for y in (-3.81,3.81):
        m.box(-3.27,y,11.32,14.89,.18,.16,"98877b")
        for x in (-7.52,1.29):
            m.box(x,y*.945,11.32,1.17,.62,.86,brick("905242"))
            m.box(x,y*.945,12.18,1.31,.75,.14 if m.detail else .21,stone)
            if m.detail:
                for dx in (-.29,.29):
                    m.box(x+dx,y*.945,12.32,.38,.39,.07,iron)
    m.box(-3.64,3.13,11.32,1.18,.97,.22,metal("777369"))
    m.box(-3.64,3.13,11.54,.96,.78,.09,"cccbbe")
    for y in (-3.78,3.78):
        m.box(7.43,y,3.8,6.46,.24,.22,"aa8b74")
