"""Lefcourt Clothing Center. Local west faces Seventh Avenue."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Lefcourt Clothing Center", at=[-73.99415196, 40.74555754],
             group="building", angle=-28.980487, replace=[[0, 0, 5, 5]],
             view=[0, 0, 49, 18.04, 56, 159])

PLAN = [(-16.785,-29.808), (-11.286,-29.808), (14.271,-29.808),
        (17.76,-29.808), (17.761,-26.093), (17.761,-24.945),
        (16.691,-24.944), (16.692,-3.832), (16.693,.035),
        (16.694,26.478), (16.695,29.95), (-16.78,29.95), (-16.782,2.321)]
buff = brick("bb916d")
ridge = brick("d1a680")
clay = "e6bc90"
iron = metal("393739")
trim = metal("b5b4ac")
bronze = metal("bd8849")
tar = "716960"


def base(w, face, count, detail):
    pitch = w.length/count
    center = w.length/2
    w.panel(center, 0, w.length, 4.8, iron, .055)
    w.box(center, 4.68, w.length, .84, .4, trim, .32)
    w.box(center, 16.7, w.length, .68, .45, clay, .22)
    if detail:
        w.panel(center, 4.81, w.length, .1, iron, .77)
        w.panel(center, 5.1, w.length, .42, ridge, .08)
        w.box(center, 16.99, w.length, .92, .14, ridge, .29)
    for i in range(count):
        s = pitch*(i+.5)
        door = i == [4, -1, 1, 5][face]
        frame = clay if face == 3 else bronze
        if door:
            w.panel(s, 0, 4.8, 4.65, frame, .12)
        w.panel(s, .12, 3.65 if door else pitch-.52, 4.3,
                glass("554638" if door else "53646b"), .16)
        if detail:
            for k in (-1, 0, 1):
                w.panel(s+k*1.03, .12, .12, 4.36, frame if door else iron, .21)
            w.panel(s, 2.62, 4.25, .16, frame if door else iron, .22)
            if door:
                for k in (-1,1):
                    w.box(s+k*2.04, 0, .36, .36, 4.6, frame, .3)
                w.panel(s, 3.56, 3.75, .09, frame, .24)
        w.panel(s, 5.5, pitch-.96, 11.2, iron, .07)
        for j in range(3):
            z = 5.73+3.75*j
            pane = room_window("546773", *w.pt(s,z))
            w.panel(s, z, pitch-1.27, 2.94, pane, .13)
            if detail:
                w.panel(s, z+1.52, pitch-1.24, .1, iron, .22)
        if detail:
            for k in (-1,0,1):
                w.panel(s+k*1.05, 5.5, .18 if k else .09, 11.2, iron, .2)


def loft(w, face, count, low, high, floors, detail):
    pitch = w.length/count
    step = (high-low)/floors
    rear = face == 1
    if not rear:
        w.box(w.length/2, high-.24, w.length, .52, .24, clay, .08)
    for i in range(count):
        s = (i+.5)*pitch
        corner = i in (0,count-1) and not rear
        n = 4 if face == 0 and i >= count-3 else 3
        if high == 93.9 and corner and face == 3:
            n = 1
        span = min(pitch-1.16, n*1.44)
        if detail and not rear:
            if corner:
                w.box(s, low, pitch-.14, .32, high-low-.26, ridge, .08)
            else:
                w.box(s-pitch/2, low, .68, .42, high-low+.22, ridge, .16)
                w.panel(s-pitch/2, high-5.7, .27, 5.76, clay, .4)
                w.panel(s, high-1.04, span*.64, .44, ridge, .08)
        for j in range(floors):
            z = low+j*step
            if rear and i != count-1 and z < (47 if s<25 else 12 if s<35 else 62) and low<60:
                continue
            tint = room_window("435461" if (i+j)%3 else "596975", *w.pt(s,z))
            out = .31 if corner and detail else .08
            if detail:
                for k in range(n):
                    w.panel(s+(k-(n-1)/2)*span/n, z+.62, span/n-.29, 2.09, tint, out)
                if corner:
                    w.panel(s, z+.38, pitch-.16, .17, buff, .32)
                elif not rear and j >= floors-2:
                    w.panel(s, z+.04, 1.34, .4, clay, .12)
            else:
                w.panel(s, z+.62, span-.42, 2.09, tint, out)


def build(m):
    # Register the older roof survey to the photogrammetric street corners.
    m.prism(PLAN, 0, 63.2, buff, cap=tar)
    for face, (a,b,n) in enumerate([(0,3,6),(6,10,10),(10,11,6),(11,0,11)]):
        w = m.wall(PLAN[a], PLAN[b])
        if face != 1:
            base(w, face, n, m.detail)
        loft(w, face, n, 17.2, 63.2, 13, m.detail)
    for x,y,t,low,high,num,a,b in [
            (-11.96,-24.94,24.98,63.2,83.7,6,5,9),
            (-9.16,-21.86,22.51,83.7,93.9,3,5,9)]:
        ring = [(x,y),(16.69,y),(16.69,t),(x,t)]
        m.prism(ring, low, high, buff, cap="bcb6a8")
        for face,w in enumerate(m.walls(ring)):
            loft(w, face, (a,b)[face%2], low, high, num, m.detail)

    # Interlocking service roofs around the high transverse core.
    def block(x,y,r,t,z,paint=buff,deck=tar):
        m.box((x+r)/2,(y+t)/2,93.9,r-x,t-y,z-93.9,paint,top=deck,bottom=False)

    block(-8.15,-20.99,1.44,-13.52,99.2,deck="c9c4b9")
    block(-6.76,-13.52,-1.76,14.06,97.5)
    block(-6.76,14.06,16.69,21.16,99.6,deck="c9c4b9")
    block(-1.76,-13.52,7.24,-8,100.9)
    block(-1.76,-8,4.64,-2.23,100.9)
    block(4.64,-8,11.1,-2.23,106.1)
    block(-1.76,-2.23,16.69,2.9,104.4)
    block(11.1,-13.52,16.69,-2.23,104.4)
    block(10.96,2.9,16.69,14.06,104.4)
    block(-1.76,2.9,10.96,14.06,100.9)
    m.box(7.6,6.72,100.9,6.72,7.64,1.6,trim,top=iron,bottom=False)
    for w,n in [(m.wall((-6.76,14.06),(-6.76,-13.52)),5),
                (m.wall((16.69,21.16),(-6.76,21.16)),5)]:
        loft(w, 3, n, 93.9,97.5,1,m.detail)
    if m.detail:
        # Recessed mechanical louvers facing the party line and terraces.
        for wall, count in [(m.wall((16.69,-13.52),(16.69,14.06)), 5),
                            (m.wall((16.69,14.06),(10.96,14.06)), 1),
                            (m.wall((11.1,-8),(11.1,-2.23)), 1)]:
            for i in range(count):
                s = (i+.5)*wall.length/count
                wall.panel(s,101.36,2.6,1.98,iron,.11)
                for j in range(4):
                    wall.panel(s,101.6+j*.44,2.6,.12,trim,.17)
        for x,y,z in [(-4,-18,99.2),(1,8,100.9),(14,10,104.4),
                      (-4,-7,97.5),(-4,4,97.5),(13,-10,104.4)]:
            m.box(x,y,z,2.8,3.8,1.12,trim,top=iron,bottom=False)
            for dy in (-1,1):
                m.column(x,y+dy,z+1.12,.76,.18,metal("777b79"),8)
