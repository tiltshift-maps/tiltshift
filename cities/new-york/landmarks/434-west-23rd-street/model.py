"""434 W 23rd. North in the house frame looks out over the front garden."""
from art import brick, glass, metal, room_window, leaf, lit

W, F = 7.27, 8.338
PLACE = dict(name="434 West 23rd Street", group="building",
             at=[-74.00276638, 40.74686183], angle=-29.06434,
             replace=[[0, 0, 3, 5]],
             view=[0, 5.3, 10.9, 20.73, 52, -147], frame=320, detail=52)

iron = metal("29262a")
bronze = metal("4b3934")
stone = "e7cfaf"
cream = brick("eedcc4")
shadow = "837263"


def build(m):
    box = m.box
    # Follow command 408 up to its front corner, then return to the
    # surveyed street width. The west wall kinks slightly at each roof step.
    west = [(-3.0706,-F), (-3.0925,-6.4691), (-3.1052,-3.616),
            (-3.0941,2.5395), (-3.1192,7.6024), (-W/2,7.601), (-W/2,F)]
    m.prism([(W/2,-F),(W/2,F),*reversed(west)], 0,18.4,
            brick("ac8067"), cap="847a72")
    m.prism([(W/2,-2.85),(W/2,3.31),(-3.0979,3.31),west[3],(-3.1038,-2.85)],
            18.4,21.13,brick("a06550"), cap="99958e")

    def pane(x, y, z, w, h, paint):
        assert w > 0 and h > 0
        a, b = x+w/2, x-w/2
        if y < 0:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    def rail(x, y, z, w, h, ornate=False):
        for dz in (.07,h):
            box(x,y,z+dz,w,.065,.055,iron)
        n = round(w/(.155 if m.detail else .46))
        for i in range(n+1):
            u = x+w*(i/n-.5)
            m.wire((u,y,z),(u,y,z+h),.021,iron)
            if ornate and m.detail and i%2 and i<n:
                for a,b in [(-1,1),(1,-1)]:
                    m.wire((u+a*.12,y,z+.16),(u+b*.12,y,z+h-.09),.015,iron)

    pane(0,F+.012,3.56,W,14.04,cream)
    box(0,F+.025,0,W,.05,3.56,shadow)
    for i in range(6):
        box(0,F+.068,i*.59,W,.067,.56,"dcc7b0")
    box(0,F+.09,3.52,W,.17,.09,stone)

    bays = (2.36,0,-2.36)
    for j,x in enumerate(bays):
        # Shallow segmental heads over the door and barred garden windows.
        w = 1.39 if j else 1.48
        z = .47 if j else .14
        box(x,F+.125,z,w,.065,2.83-z,iron)
        for i in range(8):
            a,b = i/4-1,(i+1)/4-1
            m.quad((x+b*w/2,F+.158,2.82),(x+a*w/2,F+.158,2.82),
                   (x+a*w/2,F+.158,2.84+.156*(1-a*a)),
                   (x+b*w/2,F+.158,2.84+.156*(1-b*b)),iron)
        if j:
            pane(x,F+.18,.55,1.18,2.23,room_window("59646a",x,F,.55))
            box(x,F+.19,1.54,1.24,.055,.07,iron)
            box(x,F+.14,.37,1.55,.27,.11,stone)
            if m.detail:
                for i in range(-4,5):
                    u=x+i*.134
                    m.wire((u,F+.24,.49),(u,F+.24,2.8),.024,iron)
        else:
            box(x,F+.17,.15,1.19,.06,2.42,bronze)
            pane(x,F+.21,.91,.91,1.51,glass("364047"))
            box(x,F+.218,.29,.91,.05,.46,iron)
            box(x,F+.26,.15,1.11,.04,.14,metal("c0955a"))
            box(x-.47,F+.27,1.02,.05,.08,.38,metal("d4a65e"))
            box(x,F+.38,.02,1.66,.65,.13,shadow)
            for u in (x-.98,x+.98):
                box(u,F+.2,2.36,.18,.2,.31,lit("ffe2a4"))
                box(u,F+.2,2.67,.25,.26,.09,iron)

        for k,(s,h) in enumerate([(4.03,3.12),(8.5,2.52),(12.18,2.06),(15.18,1.64)]):
            w = (1.31,1.24,1.18,1.13)[k]
            box(x,F+.06,s,w,.1,h,iron)
            pane(x,F+.13,s+.09,w-.16,h-.18,room_window("506573",x,F,s))
            box(x,F+.093,s-.115,w+.23,.26,.12,stone)
            box(x,F+.085,s+h,w+.25,.17,.22 if not k else .14,"d3b998")
            box(x,F+.14,s+h+(.21 if not k else .13),w+.38,.29,.09,stone)
            if m.detail:
                box(x,F+.154,s+h*.51,w,.045,.075,iron)
                if k<2:
                    box(x,F+.16,s,.048,.05,h,iron)
                if not k:
                    box(x,F+.155,s+2.51,w,.05,.105,iron)
                    box(x,F+.16,s+h+.31,w+.45,.34,.055,"fff0d4")
            if not k:
                box(x,F+.24,s,1.45,.45,.08,iron)
                rail(x,F+.43,s,1.43,1.06,True)
                for u in (x-.69,x+.69):
                    box(u,F+.26,s+1.05,.05,.36,.06,iron)

    # Chocolate painted cornice with deep paired end brackets and narrow bed moulds.
    for z,d,h,c in [(17.47,.18,.12,bronze),(17.59,.29,.46,iron),
                    (18.05,.46,.17,bronze),(18.22,.56,.18,iron)]:
        box(0,F+d/2,z,W,d,h,c)
    for x in (-3.47,-1.18,1.18,3.47):
        box(x,F+.29,17.35,.24,.49,.82,bronze)
        if m.detail:
            box(x,F+.29,17.31,.28,.35,.14,iron)
            box(x,F+.38,17.86,.32,.4,.16,"685044")
    if m.detail:
        for i in range(32):
            box((i-15.5)*.22,F+.34,17.91,.106,.15,.14,"69534a")

    # Private forecourt with a break in the fence at the left entrance.
    rail(-1.05,F+3.1,.08,4.98,1.08,True)
    for x in (1.42,3.42):
        box(x,F+3.1,0,.13,.13,1.29,iron)
        box(x,F+1.7,1.16,.06,2.8,.06,iron)
        if m.detail:
            for i in range(16):
                y=F+.34+i*.175
                m.wire((x,y,.07),(x,y,1.16),.02,iron)
    m.column(1.42,F+3.1,1.21,.06,1.84,iron,8)
    m.column(1.42,F+3.1,3.05,.13,.43,lit("ffedc9"),8,upper=.205)
    m.column(1.42,F+3.1,3.48,.24,.21,iron,8,upper=.035)
    for x in (-2.98,-1.62,-.29,1.05,3.29):
        m.column(x,F+1.3,.07,.24,.46,"a1674b",8,upper=.33)
        m.dome(x,F+1.3,.48,.42,.78,leaf("577046"),8,3)

    # Garden elevation. Keep the large openings below the terrace.
    for k,s in enumerate((.61,4.21,8.46,12.13,15.1)):
        # Retain the original occupancy keys and glass widths. The broad
        # fourth-floor openings need closer spacing at the west reveal.
        for bay,x in zip(bays, (2.36,.19,-1.98) if k==3 else (2.36,0,-2.30)):
            h=2.44 if k in (1,2) else 1.98
            w=1.97 if k==3 else 1.22
            box(x,-F-.04,s,w,.08,h,bronze)
            pane(x,-F-.11,s+.07,w-.14,h-.14,room_window("52646b",bay,-F,s))
            if m.detail:
                box(x,-F-.14,s+h/2,w,.05,.07,bronze)
                box(x,-F-.12,s-.1,w+(.13 if k==3 else .19),.25,.12,"c6ac95")

    for sign,wall in ((1,3.31),(-1,-2.85)):
        y=(sign*F+wall)/2
        depth=F-abs(wall)
        box(.285,y,18.4,6.29,depth-.29,.09,"ae8060")
        rail(.285,sign*8.09,18.49,6.38,1.02)
        for x in (-2.92,3.49):
            box(x,y,18.4,.18,depth,.54,brick("925f4d"))
            box(x,y,18.94,.21,depth,.08,"c5b5a2")
        for x in (-1.18,1.18):
            pane(x,wall+sign*.04,18.53,2.26,2.22,room_window("435963",x,wall,18.53))
            box(x,wall+sign*.07,18.53,.084,.09,2.22,iron)
        for x in (-2.22,2.8):
            py = 7.0 if x < 0 and sign > 0 else y
            box(x,py,18.49,.62,1.72,.43,"734f3d")
            box(x,py,18.92,.65,1.69,.4,leaf("596942"))
        if m.detail:
            for i in range(-9,11):
                box(i*.314,y,18.49,.019,depth-.33,.025,"805943")
    box(-2.62,5.1,18.4,.84,1.41,2.09,brick("985f45"))
    box(-2.62,5.1,20.49,.89,1.45,.12,"c89976")
    box(2.98,-4.33,18.4,1.07,.87,1.29,metal("aca69e"))
    # Set the roof fittings within the surveyed upper envelope.
    for x in (-3.00,3.54):
        box(x,.23,21.13,.18,6.16,.17,"c2b6ae")
    for y in (-2.76,3.22):
        box(.27,y,21.13,6.36,.18,.17,"c2b6ae")
    box(-.82,.72,21.13,1.78,1.38,.13,iron)
    box(-.82,.72,21.26,1.61,1.21,.04,glass("6b8288"))
    for x in (1.68,2.49):
        m.column(x,-1.63,21.13,.23,.17,metal("cbc6bf"),8)
