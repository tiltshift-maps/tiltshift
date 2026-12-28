"""Greene Street elevation runs from 78 towards 70 in local +X."""
from art import brick, glass, metal, room_window

PLACE = dict(name="King of Greene Street (72–76 Greene Street)",
             at=[-74.00053284, 40.72326647], angle=-122.73, group="building",
             replace=[[0, 0, 4, 4]], view=[0, -5, 14, 19.92, 42, 99])

IRON, EDGE, SHADE = "e6dac4", "fff2db", "ae9982"
F = -13.08


def build(m):
    box = m.box
    fine = m.detail
    plan = [(-11.326,-13.082),(-.83,-13.081),(11.322,-13.08),(11.323,-9.526),
            (11.325,13.083),(-5.809,13.081),(-11.323,13.08),(-11.323,9.786)]
    m.prism(plan, 0, 23.7, brick("957063"), "bab8ae")

    def front(x, z, w, h, depth, color, outset=0):
        box(x, F-outset-depth/2, z, w, depth, h, color)

    def panel(x, z, w, h, out, color):
        y = F-out
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),color)

    def cord(x,z,u,v,out,r=.025):
        m.wire((x,F-out,z),(u,F-out,v),r,IRON)

    front(0,0,22.64,23.61,.12,IRON)
    # Paired portico and repeated freestanding orders
    for floor,(base,top) in enumerate([(0,4.72),(5.54,9.56),(10.25,13.88),
                                       (14.55,17.89),(18.55,21.78)]):
        for x in (-2.38,-.42,.42,2.38):
            y = F-.78
            pl = .51 if not floor else .23
            if floor:
                foot = (5.10,9.94,14.26,18.27)[floor-1]
                box(x,y,foot,.49,.56,base-foot,IRON)
            box(x,y,base,.55,.58,pl,IRON)
            if fine:
                z = base+pl
                m.lathe(x,y,[(.26,z),(.26,z+.08),(.202,z+.16),(.202,z+.72),
                             (.175,z+.79),(.155,top-.35),(.23,top-.12),
                             (.28,top-.07)],EDGE,8)
                box(x,y,top-.07,.56,.56,.07,IRON)
                for dx in (-.16,0,.16):
                    front(x+dx,top-.21,.082,.15,.1,EDGE,.953)
            else:
                m.column(x,y,base+pl,.205,top-base-pl,EDGE,6)
        front(0,top,22.64,.34,.45,IRON)
        front(0,top-.025,5.65,.42,1.21,IRON)
        if fine:
            front(0,top+.23,22.64,.093,.57,EDGE)
            front(0,top+.36,5.85,.108,1.32,EDGE)
            front(0,top+.04,5.7,.07,1.24,SHADE)

        for side in (-1,1):
            for pos in (8.78,11.02):
                x = side*pos
                front(x,base,.54,top-base,.41,IRON)
                if fine:
                    for j in range(int((top-base)/.43)):
                        front(x,base+.43*j,.565,.36,.07,EDGE,.41)
            for pos in (4.46,6.56):
                if floor:
                    front(side*pos,base,.30,top-base-.42,.32,IRON)
                    if fine:
                        front(side*pos,top-.62,.44,.18,.41,EDGE)
                else:
                    m.column(side*pos,F-.49,.36,.19,4.36,IRON,8)
            for i,pos in enumerate((1.39,3.44,5.51,7.61,9.89)):
                x = side*pos
                z = base+.22 if floor else (.22 if i==4 else .91)
                w = 1.45 if i in (0,4) else 1.59
                h = top-z-.37
                paint = room_window("495864" if i!=4 else "35424b",x,F,z)
                panel(x,z-.07,w+.16,h+.15,.148,SHADE)
                if floor and i==3:
                    panel(x,z,w,h,.18,"cebea6")
                    panel(x,z+.35,.77,h*.49,.21,paint)
                else:
                    panel(x,z,w,h,.18,paint)
                    if fine:
                        if i!=4 or floor:
                            panel(x,z,.052,h,.225,IRON)
                        panel(x,z+h*(.51 if floor else .74),w,.068,.23,IRON)
                        if i==4 and floor:
                            for k in (-1,1):
                                panel(x+k*.36,z,.032,h,.222,IRON)
                        if not floor:
                            for k in (-1,1):
                                panel(x+k*w*.25,z-.31,w*.42,.25,.2,SHADE)
                                panel(x+k*w*.25,z-.26,w*.35,.16,.215,IRON)
                if fine:
                    front(x,z-.13,w+.31,.11,.39,EDGE)
                    if floor:
                        # Three-piece hood with clipped round shoulders
                        a = w/2+.126
                        for k in (-1,1):
                            front(x+k*a,z,.119,h-.124,.285,IRON)
                            cord(x+k*a,z+h-.124,x+k*(a-.24),z+h+.116,.29,.081)
                        front(x,z+h+.06,2*a-.46,.125,.34,EDGE)
        if floor:
            for side in (-1,1):
                # Lower landing runs out to the shaftway, upper ones turn back.
                outer = 11.23 if floor==1 else 8.83
                inner = 4.92
                front(side*(outer+inner)/2,base,outer-inner,.093,1.38,IRON)
                cord(side*inner,base+.89,side*outer,base+.89,1.36,.039)
                if fine:
                    n = round((outer-inner)/.235)
                    for j in range(n+1):
                        x = side*(inner+j*(outer-inner)/n)
                        cord(x,base,x,base+.9,1.36,.021)
                    for x in (side*inner,side*outer):
                        m.wire((x,F-.18,base+.89),(x,F-1.36,base+.89),.03,IRON)
                if floor<4:
                    rise = (10.25,14.55,18.55)[floor-1]-base
                    for out in (.66,1.29):
                        cord(side*5.66,base,side*8.52,base+rise,out,.064)
                    cord(side*5.66,base+.81,side*8.52,base+rise+.81,1.29)
                    if fine:
                        for j in range(1,16):
                            front(side*(5.66+2.86*j/16),base+rise*j/16,.216,.06,.73,EDGE,.61)
    for j in range(3):
        front(0,j*.16,17.07,.16,1.26-.29*j,"393633")
    # Bracketed crown and two scales of pediment
    front(0,22.12,22.63,1.41,.51,IRON)
    front(0,22.45,22.64,.46,.54,SHADE)
    front(0,23.29,22.64,.41,1.03,EDGE)
    for i in range(-15,16):
        x = i*.724
        front(x,22.24,.225,1.05,.92,IRON)
        if fine:
            front(x,23.03,.362,.23,1.07,EDGE)
            if i<15:
                panel(x+.362,22.52,.32,.31,.57,IRON)
    for z,h,w,out in [(5.18,.79,2.94,1.36),(23.53,1.23,3.18,1.53)]:
        y = F-out
        m.tri((-w,y,z),(w,y,z),(0,y,z+h),IRON)
        m.tri((w,F,z),(-w,F,z),(0,F,z+h),SHADE)
        for s in (-1,1):
            a,b = (s*w,y,z),(0,y,z+h)
            m.quad(a,b,(0,F,z+h),(s*w,F,z),EDGE)
            m.beam(a,b,.13,EDGE,5)
            if fine:
                cord(s*(w-.57),z+.04,0,z+h-.17,out+.02,.051)
        front(0,z-.12,2*w,.17,out+.07,EDGE)
    m.column(0,F-1.33,5.18,.15,.95,IRON,8)
    m.ellipsoid(0,F-1.33,6.07,.23,.23,.21,EDGE,8,4)

    # Party parapets, south shaft, long central rooftop structure
    for s in (-1,1):
        box(s*11.21,0,23.7,.21,26.15,.26,"968478")
    box(0,12.96,23.7,22.2,.21,.26,"97887c")
    for x,y,w,d,top,color in [(9.9,-11.5,2.84,3.15,27.4,brick("70504a")),
                               (-1.61,-4.25,3.4,10,28.3,"827d75")]:
        box(x,y,23.7,w,d,top-23.83,color)
        box(x,y,top-.13,w+.02,d+.02,.06 if d==10 and fine else .13,"c2bdb2")
    for x,y in [(-5.67,1.3),(5.22,.63)]:
        box(x,y,23.7,3.34,4.07,.28,"eee7d9")
        box(x,y,23.98,2.9,3.61,.14,glass("58656a"))
        if fine:
            for j in range(-2,3):
                box(x+j*.56,y,24.12,.046,3.61,.064,"c9c5b6")
            box(x,y,24.12,2.92,.062,.065,"dad9cf")
    for x,y in [(-7,8),(-4.6,8),(0,6.5),(1.9,7),(7.5,11),(9.55,10.1)]:
        box(x,y,23.7,1.76,2.41,1.03,metal("898988"))
        if fine:
            m.column(x,y,24.73,.63,.09,"454b4d",10)
            m.column(x,y,24.82,.19,.06,"999994",8)
    if fine:
        # Recessed dark roof panels beneath transverse ribs
        for j in range(5):
            y = -8.24+j*2
            box(-1.61,y,28.21,3.08,1.81,.09,"676766")
            for x in (-3.33,.11):
                box(x,y,26.64,.09,1.58,1.15,"55504a")
                for k in range(3):
                    box(x,y,26.84+k*.31,.13,1.61,.07,"a6a196")
    for i in range(5):
        for j in range(9):
            x,z = (j-4)*2.41,1.32+4.43*i
            p = room_window("535b60",x,13.08,z)
            m.quad((x+.68,13.13,z),(x-.68,13.13,z),(x-.68,13.13,z+2.57),(x+.68,13.13,z+2.57),p)
            if fine:
                box(x,13.18,z-.13,1.61,.26,.13,"c5b7a0")
                box(x,13.17,z+1.35,1.39,.07,.062,"988e80")
