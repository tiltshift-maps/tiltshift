"""Four-bay Chelsea loft, local south faces West 25th."""
from art import brick, glass, metal, room_window

PLACE = dict(name="127 West 25th Street", at=[-73.99304226, 40.74492332],
             angle=-28.9815, group="building", replace=[[0, 0, 3, 3]],
             view=[-2.6, -5, 29, 19.02, 28, 1], frame=320)

F = 13.612
stone, cream, relief = brick("cfb797"), "efdfc3", "a38a6c"
iron, pewter = metal("30373c"), metal("899594")
tar, curb = "686565", "b2aba1"


def build(m):
    box = m.box
    box(0, 0, 0, 22.56, 2*F, 48.6, brick("957565"), top=tar)

    def panel(x, z, w, h, paint, depth, side=-1):
        assert min(w, h, depth) > 0
        y = side*(F+depth)
        a, b = x+side*w/2, x-side*w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    def trim(x, z, w, h, paint, depth):
        assert min(w, h, depth) > 0
        box(x, -F-depth/2, z, w, depth, h, paint)

    # Buff brick and a smoother two-height glazed base.
    panel(0, 0, 22.56, 7.4, "ddc8ae", .03)
    panel(0, 7.4, 22.56, 41.2, stone, .03)
    for i in range(5):
        x = (i-2)*5.32
        trim(x, 7.4, .82, 41.2, stone, .2)
        for z in (10.84, 39.64):
            trim(x, z-.46, .63, .32, relief, .31)
            trim(x, z-.14, .94, .2, cream, .39)
            if m.detail:
                trim(x, z+.06, 1.12, .13, relief, .43)
        if m.detail:
            m.beam((x,-F,6.86), (x,-F-.15,6.86), .26, relief, 10)
            m.beam((x,-F-.15,6.86), (x,-F-.2,6.86), .18, cream, 8)

    for z in (7.31, 10.91, 39.71):
        trim(0, z, 22.5, .17, relief, .35)
        trim(0, z+.17, 22.5, .1, cream, .44)

    for i, x in enumerate((-7.98, -2.66, 2.66, 7.98)):
        lobby = i == 3
        w = 3.94 if lobby else 4.24
        panel(x, .05, w, 6.23, glass("507471" if lobby else "50636b"), .08)
        for s in (-1, 1):
            trim(x+s*(w/2+.07), 0, .14, 6.34, cream, .15)
        trim(x, 6.34, w+.28, .15, relief, .19)
        for z in ([2.65, 4.92] if lobby else [3.12, 3.66, 5.76]):
            trim(x, z, w, .1 if z != 3.12 else .36, pewter, .13)
        if m.detail:
            for s in (-1, 1):
                panel(x+s*(.88 if lobby else 1.01), .06, .085, 6.22, "d7dad1", .17)
            panel(x, .06, .07, 2.56, pewter, .18)
            if lobby:
                panel(x, .1, 1.62, 2.42, glass("32474a"), .15)
                for s in (-1,1):
                    trim(x+s*.13, .86, .05, .87, cream, .23)
            if i == 0:
                panel(x-1.09, .04, 2, 3.04, "837d71", .2)
                for j in range(10):
                    panel(x-1.09, 1.7+j*.13, 1.94, .065, iron, .24)

        for j in range(11):
            z = 7.4+3.6*j+.33
            n = 4 if 2 <= j <= 7 else 3
            h = 2.96 if n == 4 else 2.62
            pane = room_window(("587184","647a86","495e70")[(i+j)%3], x, -F, z)
            panel(x, z, 4.36, h, iron, .07)
            if m.detail:
                step = 4.24/n
                for k in range(n):
                    panel(x+(k-(n-1)/2)*step, z+.12, step-(.21 if n==3 else .09),
                          h-.24, pane, .11)
                panel(x, z+h*.52, 4.28, .09, iron, .15)
                if n == 4:
                    panel(x, z+.53, 4.28, .075, iron, .15)
                trim(x, z-.09, 4.42, .09, relief, .18)
            else:
                panel(x, z+.12, 4.06, h-.24, pane, .12)
                for k in range(1,n):
                    panel(x+(k/n-.5)*4.2, z+.1, .14, h-.2, iron, .17)

        # Segmental crowns above the triplets, corbel table and inset spandrel.
        trim(x, 43.09, 4.43, .39, cream, .16)
        trim(x, 47.94, 4.47, .23, relief, .31)
        trim(x, 48.17, 4.55, .32, cream, .42)
        for a in range(-4,4):
            def arch(t, y, dz):
                return x+t*.54, -F-y, 46.68+.82*(1-(t/4)**2)+dz
            for y, low, high, paint in ((.13,0,.19,relief),(.18,.19,.31,cream)):
                m.quad(arch(a,y,low), arch(a+1,y,low),
                       arch(a+1,y,high), arch(a,y,high), paint)
            if m.detail:
                trim(x+(a+.5)*.54, 47.81, .2, .25, cream, .35)
                panel(x+(a+.5)*.54, 43.13, .13, .23, relief, .21)
                trim(x+(a+.5)*.54, 10.71, .22, .2, relief, .24)

    # Rear factory lights face the interior of the block.
    for j in range(12):
        z = 3.76+j*3.66
        for i in range(9):
            x = (i-4)*2.4
            pane = room_window("455661", x, F, z)
            panel(x, z, 1.72, 2.47, pane, .055, 1)
            if m.detail:
                panel(x, z+1.26, 1.72, .1, iron, .11, 1)
                panel(x, z, .09, 2.47, iron, .11, 1)
                box(x,F+.06,z-.12,1.95,.21,.12,curb)

    # Rectified survey penthouses, including the short inward returns.
    for ring, high in [
        ([(-11.28,-5.5),(-8.5,-5.5),(-8.5,-3),(-6.74,-3),(-6.74,-.55),
          (-8.59,-.55),(-8.59,.91),(-11.28,.91)],50.9),
        ([(8.42,-7.5),(11.28,-7.5),(11.28,11.42),(7.57,11.42),(7.57,1),
          (8.33,1),(8.33,-.63),(6.46,-.63),(6.46,-2.94),(8.42,-2.94)],52.2)]:
        m.prism(ring,48.6,high,brick("87695a"),cap="797373")
    for y in (-13.46,13.46):
        box(0,y,48.6,22.56,.29,.43,curb)
    for x in (-11.13,11.13):
        box(x,0,48.6,.29,26.6,.39,curb)
    for x,y,w,d in [(0,5.3,4,4), (4,4,2.4,6), (-3,-5,3,2), (-6,1.7,2,2)]:
        box(x,y,48.6,w,d,1.35,pewter,top="a8b1af")
        if m.detail:
            m.column(x,y,49.95,min(w,d)*.39,.16,iron,12)
            m.column(x,y,50.11,.22,.08,pewter,8)
    # Metal coping and ventilation run between the rear units.
    box(2.4,4.6,48.6,1.06,1.34,.88,pewter)
    box(0,-12.75,48.6,19.8,.6,.66,"807977",top=curb)
    if m.detail:
        for x,y,w,d,z in [(-9.9,-2.3,2.6,6.35,50.9),
                          (9.43,6.2,3.6,10.3,52.2),(9.85,-3.24,2.73,8.45,52.2)]:
            box(x,y,z,w,d,.14,"97918a")
            for dx in (-1,1):
                box(x+dx*(w/2-.08),y,z+.14,.16,d,.12,curb)
        for x in (-8,-4,0,4,8):
            box(x,-12.75,49.26,.14,.61,.07,pewter)
    for x,y,r in [(-6.3,7.8,1.87),(3.38,-5.6,2.22)]:
        n = 16 if m.detail else 10
        for dx in (-1,1):
            for dy in (-1,1):
                box(x+dx*r*.63,y+dy*r*.63,48.6,.24,.24,2.8,iron)
        if m.detail:
            t = r*.63
            for sign in (-1,1):
                m.beam((x-t,y+sign*t,48.69),(x+t,y+sign*t,51.32),.06,iron,4)
                for end in (-1,1):
                    m.beam((x+sign*t,y+end*t,48.69),(x+sign*t,y-end*t,51.32),.06,iron,4)
                m.beam((x+t,y+sign*t,48.69),(x-t,y+sign*t,51.32),.06,iron,4)
        box(x,y,51.4,2*r,2*r,.32,iron)
        m.column(x,y,51.72,r,4.35,"956d50",n)
        if m.detail:
            for j in range(6):
                m.column(x,y,51.81+j*.8,r+.05,.083,iron,n)
        m.column(x,y,56.07,r+.13,1.12,"be9373",n,upper=.12)
