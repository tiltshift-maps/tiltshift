"""Former wagon shop, facing north onto Vestry. East is viewer's left."""
from art import glass, metal, room_window, lit

W, F, B = 3.0183, 10.173, -10.172
STEP = F - 3.09
PLACE = dict(name="17 Vestry Street", at=[-74.00747519, 40.72239322],
             group="building", angle=-7.31472, replace=[[0, 0, 2, 3]],
             frame=320, view=[0, 9.45, 6.15, 21.6, 48, -170])

stucco = "966f5d"
iron = metal("302e31")
zinc = metal("686366")


def build(m):
    def span(x1, x2, y1, y2, z1, z2, paint):
        m.box((x1+x2)/2, (y1+y2)/2, z1, x2-x1, y2-y1, z2-z1, paint)

    # Two roof planes and a recessed skin behind the pierced street wall.
    skin = F - .22
    span(-W, W, B, STEP, 0, 12.44, "896755")
    span(-W, W, STEP, skin, 0, 7.55, "775449")
    span(-W, W, STEP, skin, 7.55, 7.6, "a39a8b")
    for a, b in [(-W, -2.65), (-1.65, -1.29), (1.48, 1.89), (2.79, W)]:
        span(a, b, skin, F, 0, 4.05, stucco)
    span(-2.65, -1.65, skin, F, 0, 1.55, stucco)
    span(1.89, 2.79, skin, F, 2.34, 2.49, stucco)
    span(-W, W, skin, F, 4.05, 4.9, stucco)
    for a,b in [(-W,-2.32),(2.32,W)]:
        span(a,b,skin,F,4.9,7.15,stucco)
    span(-W,W,skin,F,7.15,8.61,stucco)
    span(-W,W,skin-.03,F+.04,8.61,8.68,iron)
    for x, h in [(-W+.08,8.36),(W-.08,8.05)]:
        m.box(x,(STEP+skin)/2,7.6,.16,skin-STEP,h-7.6,stucco,top=zinc)

    # Closed sectional door, three pairs of inset round-corner lights.
    m.box(.095,skin+.035,0,2.77,.07,4.05,metal("48494a"))
    m.box(2.34,10.05,.02,.86,.04,2.26,metal("251f24"))
    for row in range(3):
        for x in (-.51,.70):
            z = 1.57 + row*.63
            for y,w,h,c in [(10.035,.65,.25,iron),(10.055,.58,.18,glass("80959a"))]:
                if m.detail:
                    ring = [(-w/2+.06,0),(w/2-.06,0),(w/2,.06),(w/2,h-.06),
                            (w/2-.06,h),(-w/2+.06,h),(-w/2,h-.06),(-w/2,.06)]
                    for p,q in zip(ring[1:-1],ring[2:]):
                        m.tri(*[(x+u,y,z+v) for u,v in (ring[0],q,p)],c)
                else:
                    m.box(x,y,z,w,.018,h,c)
    if m.detail:
        for i in range(1,7):
            m.box(.095,10.033,.63*i,2.75,.018,.025,iron)
        m.box(2.04,10.1,1,.055,.07,.33,zinc)
        m.box(1.69,F+.026,1.53,.15,.06,.24,zinc)
        m.box(1.69,F+.07,2.01,.17,.15,.24,lit("ffe2a0"))
        m.box(1.69,F+.07,2.25,.19,.17,.055,iron)
    for x,w,z,n in [(-2.15,1,1.55,3),(2.34,.9,2.49,2)]:
        m.box(x,10,z,w,.07,4.05-z,glass("a29e8e"))
        for i in range(n+1):
            m.box(x,10.06,z+i*(4.05-z)/n,w,.06,.04,iron)

    # Nine lights across, five high. Two awning sashes kicked open.
    for x in (-1.53,0,1.53):
        pane = room_window("76929f", x, 10, 4.9)
        m.box(x,10,4.9,1.53,.07,2.25,pane)
        if m.detail:
            for dx in (-.255,.255):
                m.box(x+dx,10.06,4.9,.032,.05,2.25,iron)
            if x <= 0:
                for i in range(3):
                    a = x-.765+i*.51
                    m.quad((a+.51,10.5,5.48),(a,10.5,5.48),
                           (a,10.11,6.25),(a+.51,10.11,6.25),pane)
                for i in range(4):
                    u=x-.765+i*.51
                    m.beam((u,10.51,5.48),(u,10.12,6.25),.037,iron)
                for y,z in [(10.51,5.48),(10.315,5.865)]:
                    m.box(x,y,z,1.55,.05,.04,iron)
    for i in range(4):
        m.box((i-1.5)*1.53,10.09,4.9,.078,.1,2.25,iron)
    for i in range(6):
        m.box(0,10.07,4.9+.45*i,4.64,.055,.04,iron)
    m.box(0,F+.04,7.15,4.78,.18,.05,zinc)
    m.box(-.47,10.32,4.91,.52,.54,.41,metal("94877a"))
    if m.detail:
        for i in range(6):
            m.box(-.47,10.6,4.97+.05*i,.42,.03,.022,iron)

    # Set-back studio and shaded roof. Keep parapet height at both scales.
    for side,y,zs in [(1,STEP,[8.4]),(-1,B,[1.4,5,8.75])]:
        for z in zs:
            for x in (-1.78,0,1.78):
                m.box(x,y+side*.04,z,1.46,.09,2.14,iron)
                m.box(x,y+side*.1,z+.08,1.31,.05,1.98,room_window("536b75",x,y,z))
                if m.detail:
                    m.box(x,y+side*.14,z+1.42,1.36,.045,.05,iron)
                    m.box(x,y+side*.14,z,.045,.045,2.1,iron)
    span(-W,W,B,STEP,12.44,12.49,"918c82")
    for x in (-W+.09,W-.09):
        span(x-.09,x+.09,B,STEP,12.49,12.8,"73554a")
    for y in (B+.09,STEP-.09):
        m.box(0,y,12.49,2*W-.36,.18,.31,stucco,top=zinc)
    for x,y in [(-2.15,4.6),(-2.15,-7.6),(1.91,-8.4)]:
        m.column(x,y,12.49,.16,.24,zinc,8)
        m.column(x,y,12.73,.21,.07,iron,8)
