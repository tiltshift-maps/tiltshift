"""Fouchaux loft, street to local north. The easternmost opening is on the left."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass

PLACE = dict(name="18–20 West 21st Street", group="building",
             at=[-73.99189086, 40.74062026], angle=-28.94,
             replace=[[0, 0, 2, 2]], view=[0, 12, 24, 19.55, 23, -148], frame=350)

BUFF = brick("c4aa8c")
LIME = "ddc9ad"
SHADE = "aa9178"
IRON = metal("453e39")
F = 12.717


def build(m):
    fine = m.detail
    plan = [(-7.68,-F), (7.684,-12.715), (7.68,-6.143),
            (7.68,F), (-7.684,F)]
    m.prism(plan, 0, 45.2, brick("905c49"), cap="686363")

    def face(x, z, w, h, paint, offset, back=False):
        assert min(w,h) > 0
        s = -1 if back else 1
        y = s*(F+offset)
        a,b = x+s*w/2, x-s*w/2
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),paint)

    def ledge(x,z,w,h,out,paint):
        m.box(x,F+out/2,z,w,out,h,paint)

    def opening(x,z,w,h,split=False,back=False):
        color = room_window("415360" if not back else "414c54",
                            x, -F if back else F, z)
        face(x,z,w,h,color,.038 if back else .115,back)
        if fine:
            face(x,z+h*.51,w,.074,IRON,.072 if back else .15,back)
            if split:
                face(x,z,.093,h,IRON,.171,back)
            if not back:
                for side in (-1,1):
                    face(x+side*w/2,z,.085,h,IRON,.159)
                ledge(x,z-.095,w+.18,.105,.245,LIME)
        return color

    # Two articulated storeys below the paired casement gallery.
    face(0,0,15.34,8.86,SHADE,.03)
    face(0,8.86,15.34,36.34,BUFF,.03)
    for i,x in enumerate([-5.56,-2.78,0,2.78,5.56]):
        door = i in (0,4)
        for z,h in [(.1 if door else .46,4.16 if door else 3.8),(5.16,2.82)]:
            face(x,z,2.38,h,room_window("344450",x,F,z),.105)
            face(x,z+h-.83,2.39,.12,IRON,.17)
            if fine:
                for dx in ((0,) if door and z<1 else (-.41,.41)):
                    face(x+dx,z,.09,h,IRON,.205)
                if door and z<1:
                    for dx in (-.14,.14):
                        ledge(x+dx,1.12,.054,.51,.24,"b99563")
        if fine:
            face(x,4.5,2.26,.36,"877161",.12)
    for x in [-6.95,-4.17,-1.39,1.39,4.17,6.95]:
        edge = abs(x)>6
        w = 1.18 if edge else .41
        ledge(x,0,w,8.1,.27,LIME)
        if fine:
            ledge(x,0,w+.09,.68,.32,"85786d")
            for z in (4.13,4.93,7.74):
                ledge(x,z,w+.14,.19,.36,"e5d5ba")
            if edge:
                for j in range(1,10):
                    face(x,.76+j*.69,w,.055,SHADE,.30)
                for dx in (-.39,.39):
                    ledge(x+dx,7.07,.17,.58,.4,SHADE)
    for z,h,d,c in [(4.3,.16,.38,IRON),(8.08,.2,.36,LIME),
                    (8.65,.25,.53,LIME),(12.1,.31,.49,LIME),
                    (12.41,.11,.56,SHADE),(37.23,.25,.43,LIME)]:
        ledge(0,z,15.29,h,d,c)
    for x in (-5.49,-1.83,1.83,5.49):
        opening(x,9.18,2.84,2.77,True)
        if fine:
            for s in (-1,1):
                ledge(x+s*1.54,9,.2,2.95,.26,LIME)
    for x in (-7.3,-3.66,0,3.66,7.3):
        ledge(x,8.93,.49,3.13,.32,LIME)
        if fine:
            ledge(x,11.55,.68,.31,.44,"ead9be")

    # Seven shaft rows. Continuous channelled quoins frame the single end bays.
    bays = [(-6.22,1.31),(-4.03,1.35),(-1.63,2.53),
            (1.63,2.53),(4.03,1.35),(6.22,1.31)]
    for x in (-7.27,-5.14,5.14,7.27):
        ledge(x,12.55,.52,24.64,.156,BUFF)
        if fine:
            for j in range(42):
                face(x,12.74+j*.58,.52,.048,"937c68",.19)
    for row in range(7):
        z = 12.92+3.515*row
        for x,w in bays:
            if abs(x)>6:
                face(x,z-.18,w+.39,2.88,LIME,.078)
            opening(x,z,w,2.52,w>2)
            if fine and abs(x)<6:
                for i in range(-1,2):
                    a,b=i-.49,i+.49
                    m.quad((x+b*.22,F+.19,z+2.52),(x+a*.22,F+.19,z+2.52),
                           (x+a*.39,F+.19,z+2.95),(x+b*.39,F+.19,z+2.95),
                           LIME if i else "ecdcc1")

    # Two orders under a deep metal cornice. Rise varies between the
    # shallow segmental heads and the pair of full round heads.
    for x,w in bays:
        end = abs(x)>6
        for level,z in enumerate((37.82,41.31)):
            rise = (w/2 if w>2 else .24) if level else .23
            h = 2.67-rise
            paint = opening(x,z,w,h,w>2)
            count = 12 if fine else 6
            def pt(i,r,y):
                a = i*pi/count
                return (x+(w/2+r)*cos(a),F+y,z+h+(rise+r)*sin(a))
            for i in range(count):
                m.tri((x,F+.115,z+h),pt(i+1,0,.115),pt(i,0,.115),paint)
                m.quad(pt(i,0,.18),pt(i+1,0,.18),pt(i+1,.15,.18),pt(i,.15,.18),LIME)
            if fine and w>2:
                face(x,z+h,.09,rise,IRON,.156)
        if w>2:
            for side in (-1,1):
                m.beam((x+side*1.4,F+.26,40.68),(x,F+.26,41.17),.123,LIME,5)
            ledge(x,40.29,.33,.51,.34,LIME)
        if end:
            ledge(x,40.62,1.52,.5,.21,LIME)
            if fine:
                m.ellipsoid(x,F+.24,40.87,.25,.11,.22,SHADE,8,4)
    for x in (-7.32,-5.16,-3.17,0,3.17,5.16,7.32):
        ledge(x,37.5,.44,6.68,.23,"ceb899")
        ledge(x,43.66,.64,.45,.34,LIME)
        if fine:
            for dx in (-.14,.14):
                ledge(x+dx,43.36,.11,.39,.32,LIME)
    for z,h,d,c in [(44.15,.24,.43,LIME),(44.39,.47,.34,IRON),
                    (44.86,.18,.75,IRON),(45.04,.16,.84,metal("574f47"))]:
        ledge(0,z,15.32,h,d,c)
    if fine:
        for j in range(37):
            ledge((j-18)*.407,44.5,.185,.33,.59,"796b5c")

    for row in range(12):
        for x in (-6.18,-4.19,-2.48,-.77,1.14,2.91,5.84):
            z = 1.18+row*3.63
            opening(x,z,1.18,2.28,back=True)
            if fine:
                m.box(x,-F-.105,z-.14,1.39,.22,.14,"b69378")

    # Registered roof faces shifted back onto the building line.
    for x1,x2,y1,y2,top in [
            (3.95,7.68,-12.71,-8.86,48.9),(3.12,7.68,-7.56,-2.24,51.2),
            (4.38,7.68,-2.24,5.25,49.3),(-7.68,-4.05,-7.2,-1.72,49.3)]:
        m.box((x1+x2)/2,(y1+y2)/2,45.2,x2-x1,y2-y1,top-45.2,
              brick("815648"),top="605b57",bottom=False)
    m.prism([(-7.68,-1.72),(.89,-1.72),(.89,2.12),(-4.99,2.12),
             (-4.99,5.13),(-7.68,5.13)],45.2,49.1,brick("895e50"),cap="595756")
    m.box(0,8.48,45.2,14.93,7.8,.08,"bf9d82")
    for s in (-1,1):
        m.box(s*7.55,8.92,45.2,.22,7.52,.74,"aa9280")
    m.box(0,12.55,45.2,15.32,.25,.65,"b69e89")
    if fine:
        for j in range(11):
            m.box(0,5.05+j*.69,45.28,14.91,.048,.026,"9f816a")
        for j in range(3):
            m.box(5.44,-7.58,48.32+j*.78,2.84,.12,.54,glass("465054"))
        for j in range(2):
            m.box(-5.92,-5.79+j*2.09,49.3,2.17,1.54,.22,metal("908b80"))
    for x,y in [(-2.36,7.8),(1.68,8.62)]:
        m.box(x,y,45.28,1.96,.79,.8,metal("686461"))
    # Timber tank carried on a solid curb under the bottom hoop.
    n = 16 if fine else 10
    x,y=-5.15,-10.02
    m.column(x,y,45.2,1.78,.89,IRON,n)
    m.column(x,y,46.09,1.76,4.31,"997258",n)
    if fine:
        for j in range(6):
            m.column(x,y,46.22+j*.77,1.81,.081,IRON,n,cap=False)
    m.column(x,y,50.4,1.88,.8,"bc9470",n,upper=.11)
