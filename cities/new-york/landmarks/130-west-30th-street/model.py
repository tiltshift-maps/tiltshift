"""The Cass Gilbert. Local north faces West 30th Street."""
from art import brick, metal, glass, room_window

PLACE = dict(name="The Cass Gilbert", at=[-73.99115341, 40.74769676],
             angle=-28.98, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 3, 41, 18.83, 33, -121])

buff = brick("b79575")
frame = metal("493b35")
clay = "d5b58e"
shade = "926b50"
rim = "efd2a6"
deck = "998f83"
W = 12.393


def opening(w, x, z, width, h, fine, divisions=3):
    pane = room_window("425563", *w.pt(x, z))
    w.panel(x, z, width, h, pane, .068)
    if fine:
        w.panel(x, z+h*.49, width, .075, frame, .105)
        for i in range(1, divisions):
            w.panel(x+width*(i/divisions-.5), z, .054, h, frame, .11)
        w.box(x, z-.08, width+.13, .22, .095, shade, .075)


def street(m):
    wall = m.wall((W, 13.205), (-W, 13.205))
    for side in [-1, 1]:
        x = W+side*10.16
        wall.box(x, 0, 4.36, .21, 7.36, "ead5b9", .08)
        wall.panel(x, 0, 2.96, 4.84, frame, .2)
        wall.panel(x, 2.91, 2.66, 1.66, glass("443d35"), .23)
        for j in [-1, 0, 1]:
            wall.panel(x+j*.88, .08, .81, 2.44,
                       glass("52606a") if side==1 else metal("695548"), .24)
        wall.box(x, 2.55, 2.84, .31, .32, metal("bd9060"), .26)
        wall.panel(x, 5.43, 2.99, 1.61, shade, .21)
        for sign in [-1, 1]:
            wall.box(x+sign*1.77, 5.16, .38, .33, 1.86, clay, .26)
            wall.box(x+sign*1.77, 6.59, .5, .48, .49, rim, .34)
        s = W+side*3.94
        wall.panel(s, .05, 7.76, 5.76, frame)
        wall.panel(s, .53, 7.52, 5.16, glass("354852"), .08)
        wall.box(s, 3.98, 7.66, .14, .13, frame, .14)
        for j in range(-3, 4):
            wall.panel(s+j*1.02, .53, .078, 5.15, frame, .14)
        if m.detail:
            for j in range(-17, 18):
                if side==1 or abs(j)>5:
                    wall.panel(s+j*.21, .57, .034, 2.55, "af9066", .17)
    door = W-3.94
    wall.box(door, 3.36, 2.58, 1.15, .16, frame, .59)
    for dx in [-.49, .49]:
        wall.panel(door+dx, .04, .92, 3.19, glass("293340"), .21)


def build(m):
    street(m)
    # The rear terraces start independently of the stepped street piers.
    top = [0, 5.85] + [5.85+i*(40.4-5.85)/9 for i in range(1, 10)]
    top += [44.45, 48.5, 52.6, 56.6, 60.6, 64.2, 67.8]
    base = [(12.395,-13.205),(12.394,-4.336),(12.391,13.205),
            (-12.391,13.206),(-12.394,-13.204),(6.513,-13.204)]
    for floor in range(1,18):
        z, h = top[floor-1], top[floor]-top[floor-1]
        back = -13.205 if floor<=11 else -12.47 if floor<=13 else -11 if floor<=15 else -9.73
        if floor<=10:
            front = wing = 13.205
            ring = base
        else:
            front = 12.08 if floor<=12 else 10.57 if floor<=14 else 9.05
            wing = 10.84 if floor==11 else 8.88 if floor<=14 else 7.4 if floor==15 else 6.6
            ring = [(-W,back),(W,back),(W,wing),(7.9,wing),(7.9,front),
                    (-7.9,front),(-7.9,wing),(-W,wing)]
        if floor>=10:
            m.prism(ring, 0 if floor==10 else z, z+h, buff, deck)
        if floor==1:
            continue
        field = m.wall((7.9,front),(-7.9,front))
        bay = 15.8/8
        apron = h*.385
        field.panel(7.9,z,15.8,h,shade,.03)
        for j in range(8):
            x = (j+.5)*bay
            opening(field,x,z+apron,bay-.18,h-apron-.16,m.detail)
            field.panel(x,z+.06,bay-.2,apron-.17,clay,.1)
            if m.detail:
                # Abstract relief, raised borders and a central lozenge.
                field.panel(x,z+.2,bay-.47,apron-.45,shade,.13)
                field.panel(x,z+.28,bay-.61,apron-.61,clay,.16)
                c = z+apron*.48
                m.quad(*(field.pt(x+u,c+v,.19) for u,v in
                         [(-.33,0),(0,-.28),(.33,0),(0,.28)]),shade)
                for off in [-.53,.53]:
                    field.panel(x+off,c-.12,.14,.24,rim,.2)
        for j in range(9):
            if not m.detail:
                field.panel(j*bay,z,.155,h,frame,.15)
                continue
            field.box(j*bay,z,.155,.27,h,frame,.13)
            if m.detail:
                field.panel(j*bay,z,.082,h,clay,.28)
        shoulder = m.wall((W,wing),(-W,wing))
        for sign in [-1,1]:
            opening(shoulder,W+sign*10.1,z+apron,1.71,h-apron-.16,m.detail)
            if floor>=6:
                side = m.wall((sign*W,-sign*14),(sign*W,sign*14))
                for y in (wing-2.04, -.94, back+2.35, back+4.42):
                    opening(side,14+sign*y,z+.84,1.29,h-.99,m.detail,2)
        rear = m.wall((-W,back),(W,back))
        for i in range(9):
            opening(rear,2.19+i*2.55,z+1,1.93,h-1.35,m.detail)
        if floor in (10,11,14,15,17):
            for a,b in zip(ring,ring[1:]+ring[:1]):
                if a[1]<0 and b[1]<0 and abs(a[0]-b[0])>1:
                    continue
                if floor in (11,15) and a[1]==b[1]==front:
                    continue
                w = m.wall(a,b)
                w.box(w.length/2,z+h-.51,w.length,.32,.51,clay,.13)
                if m.detail:
                    w.panel(w.length/2,z+h-.41,w.length,.28,shade,.31)
                    count = max(1,round(w.length/.72))
                    for j in range(count):
                        w.panel((j+.5)*w.length/count,z+h-.39,.21,.24,rim,.335)
            if floor in (10,14,17):
                for j in range(9):
                    field.box(j*bay,z+h-.44,.24,.62,.5,clay,.37)

    # Two blind stair towers embrace the recessed duplex and service roof.
    def block(x1,x2,y1,y2,z,t,paint=buff):
        m.box((x1+x2)/2,(y1+y2)/2,z,x2-x1,y2-y1,t-z,paint,top=deck,bottom=False)

    block(-W,W,-9.73,6.59,67.8,68.5)
    for sign,t in [(-1,75.2),(1,72.5)]:
        x = sign*9.34
        block(x-3.05,x+3.05,-.64,6.59,68.5,t-.56)
        block(x-3.08,x+3.08,-.67,6.62,t-.56,t,clay)
        block(x-2.78,x+2.78,-.33,6.28,t,t+.16,frame)
        for k in [-1,1]:
            u = x+k*1.28
            block(u-.82,u+.82,1.23,4.79,t+.16,t+.9,"c2bcb2")
            if m.detail:
                for y in (2.1,3.9):
                    m.column(u,y,t+.9,.61,.09,frame,10)
        block(x+sign*1.56-1.37,x+sign*1.56+1.37,-6.45,-.64,68.5,71.2)
    block(-6.29,6.29,-8.12,1.9,68.5,77.8)
    for sign,y in [(1,1.9),(-1,-8.12)]:
        w = m.wall((sign*6.29,y),(-sign*6.29,y))
        for z in [68.5,72.95]:
            for i in range(6):
                opening(w,1.14+i*2.06,z+.68,1.81,3.12,m.detail)
    block(-4.35,1.2,-2.3,.1,77.8,80.1,metal("848381"))
    if m.detail:
        for x in [-1.65,3.85]:
            block(x-.49,x+.49,-6.6,-5.62,77.8,78.29,frame)
        for y in [.1,-8.01]:
            m.box(0,y if y<0 else 1.79,77.8,12.57,.2,.29,clay)
        for x in [-6.19,6.19]:
            m.box(x,-3.12,77.8,.2,9.67,.29,clay)
