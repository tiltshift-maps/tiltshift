"""Decker Building. Local +X looks out on Union Square West."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Decker Building", at=[-73.990935315141, 40.736853419716],
             angle=-28.905743, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 0, 19.5, 19.08, 61, -73], detail=52)

stone = ashlar("d6c4a8")
ivory = "f1dfbf"
clay = "b39a7c"
shadow = "806e60"
frame = metal("393439")
slate = metal("424247")
D, W = 20.303, 4.575


def build(m):
    # Leave a recess for the two entrances and the showroom picture window.
    m.box(-.41, 0, 0, D*2-.82, W*2, 47.8, brick("93594a"), top="898481")
    m.box(D-.41, 0, 11.4, .82, W*2, 34.9, stone)
    f = m.wall((D, 0), (D, W))

    def belt(z, h, depth, tint, width=9.15, s=0):
        f.box(s, z, width, depth+.04, h, tint, depth/2-.02)

    def teeth(z, n, span, out, h):
        if m.detail:
            for i in range(n):
                f.box((i-(n-1)/2)*span/(n-1), z, .16, out, h, ivory, out/2)

    def lozenges(s, z, count, step, out):
        if m.detail:
            for i in range(count):
                x = s+(i-(count-1)/2)*step
                for r, tint, offset in ((step*.46, ivory, out), (step*.26, shadow, out+.035)):
                    m.quad(f.pt(x-r,z,offset), f.pt(x,z-r,offset),
                           f.pt(x+r,z,offset), f.pt(x,z+r,offset), tint)

    def opening(s, z, w, h, split=False, arch=False, out=.08):
        pane = room_window("405364", *f.pt(s,z))
        draw = f.arch if arch else f.panel
        draw(s,z-.10,w+.22,h+.24,clay,out)
        draw(s,z-.04,w+.10,h+.09,frame,out+.04)
        draw(s,z+.04,w-.08,h-.12,pane,out+.08)
        if m.detail:
            f.panel(s,z+h*.65,w,.105,frame,out+.12)
            if split:
                f.panel(s,z,.105,h,frame,out+.13)
            f.box(s,z-.15,w+.24,.26,.12,ivory,out+.07)
            if arch:
                for k in range(11):
                    def arc(j, r):
                        a = pi*j/11
                        return f.pt(s+cos(a)*r,z+h-w/2+sin(a)*r,out+.15)
                    m.quad(arc(k,w/2),arc(k,w/2+.17),arc(k+1,w/2+.17),
                           arc(k+1,w/2),ivory if k%2 else clay)

    def balcony(s, z, w):
        belt(z,.17,.77,ivory,w,s)
        f.box(s,z+.87,w,.15,.11,ivory,.71)
        for end in (-1,1):
            x = s+end*(w/2-.09)
            f.box(x,z+.17,.18,.73,.7,clay,.36)
            f.box(x,z-.42,.21,.46,.42,shadow,.23)
        n = round(w/.38)
        if m.detail:
            lozenges(s,z+.52,n,w/n,.735)
            for i in range(n+1):
                f.box(s-w/2+i*w/n,z+.17,.064,.09,.7,clay,.69)
        else:
            f.panel(s,z+.17,w,.7,shadow,.68)

    for sign in (-1,1):
        x = sign*4.03
        f.box(x,0,1.09,.82,11.4,stone,-.41)
        f.box(x,3.84,1.16,1.05,1.1,clay,-.3)
        s = sign*2.64
        f.panel(s,0,1.7,5.65,frame,-.76)
        f.panel(s,.22,1.44,3.12,glass("493d34" if sign<0 else "334451"),-.68)
        f.panel(s,3.74,1.44,1.43,glass("354150"),-.68)
        f.panel(s,6.18,1.7,4.1,glass("51606a"),-.69)
        if m.detail:
            f.panel(s,0,.085,3.4,clay,-.62)
            f.panel(s+.14,1,.065,.6,ivory,-.56)
            lozenges(x,4.4,2,.46,.26)
        for z,h in ((0,5.62),(6.12,4.19)):
            m.column(D-.1,sign*1.79,z,.154,h,ivory,8)
            f.box(sign*1.79,z+h-.53,.48,.52,.54,stone,-.1)
    f.box(0,0,3.46,.63,5.62,frame,-.47)
    f.panel(0,.42,3.31,3.05,glass("476373"),-.11)
    f.panel(0,3.74,3.31,1.45,glass("293441"),-.11)
    belt(3.53,.16,.08,clay,7.1)
    f.box(0,5.26,7.02,.82,.99,stone,-.41)
    f.box(0,10.12,7.02,.82,1.28,stone,-.41)
    f.panel(0,6.25,3.59,3.87,room_window("596779",D,0,6.25),-.65)
    f.panel(0,6.25,.11,3.87,frame,-.6)
    for z in (5.75,10.46,15.28):
        f.panel(0,z-.25,8.9,.5,clay,.05)
        lozenges(0,z,18,.48,.095)
    for z in (11,15.58,37.65,41.15,46):
        teeth(z-.27,20,8.7,.33,.27)
        belt(z,.15,.43,ivory)
        belt(z+.15,.14,.29,clay)

    # Alternating balcony positions and two distinct central window surrounds.
    for i,z in enumerate((11.4,15.8,20.2,24.6,29,33.4)):
        if i and m.detail:
            for dz in (.27,3.29):
                f.panel(0,z+dz,9.14,.21,ivory,.035)
            for side in (-1,1):
                for dz in (.3,1.52,2.74):
                    f.panel(side*4.28,z+dz,.58,.61,ivory,.07)
        for s in (-2.91,2.91):
            opening(s,z+.59,1.18,2.92,i>0)
        if i>=4:
            for s in (-.55,.55):
                opening(s,z+.59,.93,2.92)
        else:
            opening(0,z+.48,2.16,3.49 if i==2 else 3.01,True,i==2)
        if i in (1,4):
            lozenges(0,z+3.96,5,.43,.14)
    for z in (16,33.45):
        for s in (-1.28,1.28):
            f.box(s,z,.14,.2,8.3,ivory,.14)
    balcony(0,24.76,3.03)
    for s in (-2.91,2.91):
        balcony(s,29.15,1.88)
    balcony(0,33.55,2.69)

    # Eight lights beneath the projecting gallery, then three pairs.
    f.panel(0,38.05,8.65,2.72,shadow,.04)
    for i in range(8):
        opening((i-3.5)*.94,38.49,.68,2.09,arch=True)
    belt(41.44,.16,.61,ivory)
    for s in (-3.57,-2.54,2.54,3.57):
        opening(s,41.68,.84,3.13,arch=True)
    f.box(0,41.6,3.83,.32,4.7,stone,.16)
    f.arch(0,41.61,2.25,4.03,clay,.36)
    for s in (-.49,.49):
        opening(s,41.71,.83,3.06,arch=True,out=.4)
    lozenges(0,45.14,1,.58,.44)

    # Sloping shoulders and the surviving square crown.
    for y in (-W,1.91):
        section = [(D,46.3),(D-.82,46.3),(D-.82,47.8)]
        m.quad((D,y,46.3),(D,y+2.665,46.3),(D-.82,y+2.665,47.8),(D-.82,y,47.8),slate)
        for edge in (y,y+2.665):
            pts = [(x,edge,z) for x,z in section]
            m.tri(*(pts if edge>y else pts[::-1]),stone)
    m.box(D-1.92,0,46.3,4.48,3.82,4.26,stone)
    for s in (-.81,0,.81):
        opening(s,46.73,.58,1.7,arch=True,out=.36)
        for r,tint,out in ((.36,ivory,.4),(.25,frame,.45)):
            for i in range(10):
                def point(j):
                    return f.pt(s+r*cos(j*pi/5),49.16+r*sin(j*pi/5),out)
                m.tri(f.pt(s,49.16,out),point(i),point(i+1),tint)
    balcony(0,46.51,2.58)
    m.box(D-1.92,0,50.56,4.86,4.26,.354,slate)

    # Exposed brick return above 35, then the yard elevation.
    for wall,bays,first in (
        (m.wall((D,W),(-D,W)),(2.6,5.8,8.5,10.6,15,17.1,21.5,23.6,28,30.1,34.5,36.6),4),
        (m.wall((-D,W),(-D,-W)),(1.49,3.51,5.64,7.66),0)):
        for i in range(first,11):
            z = (1,6.7,12,16.4,20.8,25.2,29.6,34,38.5,42.2,45.3)[i]
            for s in bays:
                h = 1.65 if i==10 else 2.37
                wall.panel(s,z,1.01,h,room_window("46515b",*wall.pt(s,z)),.07)
                if m.detail:
                    wall.panel(s,z-.1,1.23,h+.26,"573f39",.03)
                    wall.panel(s,z+h*.57,1.02,.11,frame,.11)
                    wall.box(s,z-.14,1.28,.22,.14,"c19578",.06)

    for y in (-4.47,4.47):
        m.box(-.41,y,47.8,39.786,.21,.45,"987563")
    m.box(-20.2,0,47.8,.205,8.73,.45,"987563")
    m.box(10.55,-3.055,47.8,7.17,3.04,2,brick("955e4d"),top="b5afa3")
    for x,y,w,d in ((-11,1,4,1.65),(-4,1,2.8,1.65),(6,1,2,1.4),(15.3,-1.5,1.4,1.6)):
        m.box(x,y,47.8,w,d,.47,"676465",top="bcb9ae")
        if m.detail:
            m.box(x,y,48.27,w-.29,d-.28,.13,metal("70808a"))
            for i in (-1,0,1):
                m.box(x+i*w*.26,y,48.4,.07,d-.27,.07,"d3cfc4")
