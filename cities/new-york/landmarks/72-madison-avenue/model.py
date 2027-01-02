"""72 Madison. Local +X runs out to Madison, +Y toward 28th Street."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="72 Madison Avenue", at=[-73.98614411, 40.74387759],
             angle=-29.3975, group="building", view=[6, 0, 23, 19.94, 34, -51], frame=320,
             detail=60, replace=[[0, 0, 3, 3]])

ivory = "eadfc9"
shade = "aa947b"
stone = ashlar("cdb89d")
enamel = metal("716e5d")
edge = metal("a69f84")
copper = metal("50796c")
dark = "403f38"
deck = "d6d3c8"
wall = brick("96705c")


def build(m):
    # 41 m back apron and 46.3 m deck with a recessed window plane.
    # The rear neighbor rises to 44 m except at its 9.4 m south wing.
    # Follow its registered bends, regaining the surveyed south bay above
    # that wing. Keep the north party line for the adjoining custom loft.
    rear = [(-12.45, -7.46), (-12.45, 7.45), (-14.399, 7.45),
            (-14.40042, 6.72965), (-14.348, -5.07744)]
    m.prism(rear + [(-14.3602, -7.46)], 0, 9.4, wall, cap=False)
    m.prism(rear + [(-14.93, -5.07785), (-14.93, -7.46)], 9.4, 41, wall, cap=deck)
    m.box(1.02, -.005, 0, 26.94, 14.91, 46.3, wall, top=deck)

    def band(y, z, width, h, paint, reach=14.93, start=14.48):
        if (h <= .16 or width <= .1) and reach < 15:
            pane(y,z,width,h,paint,reach)
        else:
            m.box((start+reach)/2, y, z, reach-start, width, h, paint)

    def pane(y, z, w, h, paint, x=14.56):
        a, b = y-w/2, y+w/2
        m.quad((x,a,z), (x,b,z), (x,b,z+h), (x,a,z+h), paint)

    def ribbon(y, z, end, top, h, paint, x):
        m.quad((x,y,z), (x,end,top), (x,end,top+h), (x,y,z+h), paint)

    # Restaurant entrance, three picture windows and separate north lobby.
    band(0, 0, 14.9, 8.4, stone, 14.53)
    for y,w in [(-5.31,1.6), (-3.2,2.08), (-.45,2.48), (2.4,2.16), (5.02,1.77)]:
        band(y, .06, w+.2, 3.98, dark, 14.65)
        pane(y, .21, w, 3.61, glass("628486" if y>4 else "364954"), 14.7)
        if m.detail:
            band(y, 3, w, .12, edge, 14.78)
            band(y, .14, w, .16, enamel, 14.78)
            if abs(y)>4:
                band(y, .28, .085, 2.72, edge, 14.78)
                band(y+.18, .91, .055, .85, ivory, 14.81)
    band(0, 4, 12.32, .92, "d1c9ba", 14.86)
    band(-.69, 4.02, 10.92, .24, enamel, 15.39)
    band(-.69, 4.48, 5.35, .58, dark, 15.04)
    band(5.02, 3.86, 2.07, .19, edge, 15.11)
    for side in (-1,1):
        y = side*6.81
        band(y, 0, 1.28, 8.34, stone)
        if m.detail:
            for j in range(15):
                band(y, .45+j*.5, 1.29, .44, "c3ad91", 15)
            band(y, 1.57, .64, .84, enamel, 15.12)
        for i in range(4):
            u = side*(.83+1.5*i)
            pane(u, 5.15, 1.24, 2.34, room_window("52616b",14.56,u,5.15))
            if m.detail:
                band(u, 6.97, 1.26, .08, enamel, 14.67)
    band(0, 7.58, 12.37, .78, "b9a288")
    if m.detail:
        for i in range(-15,16):
            y = i*.39
            ribbon(y-.045, 7.58, y+.045, 7.58, .77, shade, 14.97)
    band(0, 8.04, 1.24, .83, shade, 15.27)
    band(0, 8.34, 14.9, .28, ivory, 15.38)
    band(0, 8.62, 14.9, 3.55, stone, 14.54)

    # Twin loft bays. The middle light in each triplet is wider.
    for center in (-3.43,3.43):
        band(center, 12.36, 5.64, 24.62, enamel, 14.55)
        sills = [8.98]+[12.74+3.5*k for k in range(7)]+[38,41.29]
        for j,sill in enumerate(sills):
            high = 2.56 if j<8 else (2.08 if j==8 else 1.75)
            for i in (-1,0,1):
                y = center+1.91*i
                w = 1.48 if i else 2.02
                paint = room_window(["546875","78868a","485c68"][(i+j)%3],14.6,y,sill)
                pane(y, sill, w, high, paint, 14.62)
                if m.detail:
                    band(y, sill+high-.7, w, .082, dark, 14.71)
                    band(y, sill-.09, w, .09, edge, 14.75)
                if j==9:
                    for k in range(-3,3):
                        a,b = k/3,(k+1)/3
                        l,r = y+w*a/2,y+w*b/2
                        p,q = 43.46-.39*a*a,43.46-.39*b*b
                        m.quad((14.62,l,43.04),(14.62,r,43.04),(14.62,r,q),(14.62,l,p),paint)
                        ribbon(l,p,r,q,.14,ivory,14.85)
            for offset in (-1.12,1.12):
                u = center+offset
                band(u, sill-.27, .22, high+.69, stone if j in (0,8,9) else edge,14.88)
                if m.detail:
                    band(u, sill-.23, .095, high+.54, ivory,14.94)
                    band(u, sill+high, .34, .16, ivory,14.99)
            if 1<=j<=7:
                band(center, sill+high, 5.65, .21, dark,14.9)
                band(center, sill+high+.19, 5.65, .12, edge,15)
                if m.detail:
                    for k in range(-4,5):
                        pane(center+k*.61, sill+high+.38, .52, .34, "a69e84",14.65)
        # Segmental outer hoods and projecting keys.
        for k in range(-6,6):
            a,b = k/6,(k+1)/6
            for rise,h,col in [(0,.21,shade),(.21,.18,ivory)]:
                ribbon(center+a*2.93,43.92+rise-.68*a*a,
                       center+b*2.93,43.92+rise-.68*b*b,h,col,15.02)
        band(center,43.4,.52,1.04,ivory,15.31)
        band(center,44.06,.83,.25,shade,15.39)

    band(0,37.42,14.9,7.79,stone,14.54)
    for y in (-6.84,0,6.84):
        band(y,8.56,1.2,36.67,"dfd2bb")
        band(y,12.3,1.22,1.04,ivory,15.04)
        for z,w,h in [(35.63,.84,.82),(36.45,1.17,.5),(36.95,1.27,.25)]:
            band(y,z,w,h,ivory,15.21)
        if m.detail:
            for s in (-1,1):
                band(y+s*.47,13.34,.09,22.54,ivory,15.06)
            for i in range(16):
                z = 13.39+i*1.39
                for sign in (-1,1):
                    ribbon(y-.37,z+.66,y,z+.66+sign*.65,.08,shade,14.99)
                    ribbon(y,z+.66+sign*.65,y+.37,z+.66,.08,shade,14.99)
            for i in range(5):
                band(y,38.15+i*.98,.62,.72,shade,15.04)
                band(y,38.24+i*.98,.41,.51,ivory,15.13)
    for z,h,x,col in [(11.97,.18,15.12,shade),(12.15,.32,15.4,ivory),
                      (37.09,.25,15.19,shade),(37.34,.38,15.62,ivory),
                      (40.27,.49,14.96,shade),(40.76,.24,15.16,ivory),
                      (44.55,.26,15.29,ivory),(44.81,.99,15.13,copper),
                      (45.8,.32,16.39,copper),(46.12,.18,16.55,"829989")]:
        band(0,z,14.9,h,col,x)
    for k in range(-7,8):
        y = k*.99
        band(y,45.48,.28,.32,copper,16.22)
        band(y,45.05,.26,.43,copper,15.69)
        if m.detail:
            band(y,45.33,.29,.19,"85a390",15.94)
            band(y,45.53,.19,.18,"afbaa0",16.29)

    # Yard lights and a short last storey above the back roof.
    # Only the south opening clears the adjoining wall below the step.
    # Keep original room keys even for the sill crossing the low roof.
    for j in range(2,12):
        x = -14.93 if j<11 else -12.45
        z = 1.2+3.62*j if j<11 else 42.08
        for i in range(1 if j<11 else 6):
            y = (i-2.5)*2.32
            paint = room_window("556470",x,y,z)
            sill = max(z, 9.4)
            m.quad((x-.06,y+.69,sill),(x-.06,y-.69,sill),
                   (x-.06,y-.69,z+2.39),(x-.06,y+.69,z+2.39),paint)
            if m.detail:
                for w,b,h,col in [(.82,z-.14,.14,shade),(.69,z+1.45,.08,dark)]:
                    if b < 9.4:
                        continue
                    w = min(w, .715) if j<11 else w
                    m.quad((x-.12,y+w,b),(x-.12,y-w,b),
                           (x-.12,y-w,b+h),(x-.12,y+w,b+h),col)

    # Back-of-house headhouse and elevated cistern.
    m.box(-4.21,2.69,46.3,5.14,9.52,3.9,wall,top="98958a")
    m.box(-4.21,4.43,50.2,3.08,3.08,.62,enamel)
    n = 20 if m.detail else 12
    m.column(-4.21,4.43,50.82,2.04,3.35,"957861",n)
    if m.detail:
        for z in (51.1,51.87,52.74,53.83):
            m.column(-4.21,4.43,z,2.09,.1,dark,n)
    m.column(-4.21,4.43,54.17,2.27,.82,metal("969a93"),n,.14)
    for x,y,w,d in [(3.02,5.55,8.5,1.74),(.73,1.45,2.22,3.06)]:
        m.box(x,y,46.3,w,d,.34,enamel)
        m.box(x,y,46.64,w-.15,d-.15,.16,glass("819295"))
        if m.detail:
            for k in range(1,round(w)):
                m.box(x-w/2+k,y,46.8,.075,d,.09,ivory)
    for y in (-7.31,7.3):
        for a,b in ([(-12.44,-6.78),(-1.64,14.48)] if y>0 else [(-12.44,14.48)]):
            m.box((a+b)/2,y,46.3,b-a,.28,.38,"b7a897")
    for x in (-10,-6,3.7,12):
        m.column(x,-5.91,46.3,.21,1.15,enamel,8)
        m.column(x,-5.91,47.45,.32,.18,edge,8)
