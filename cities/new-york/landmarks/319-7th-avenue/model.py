"""333 Seventh Avenue. Local +Y follows Seventh toward 29th Street."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="333 Seventh Avenue", at=[-73.99282551, 40.74742211],
             angle=-28.986387, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 0, 39, 18.4, 46, 69])

# Photogrammetric perimeter rotated into the avenue frame.
W, E = -15.354, 15.52
plan = [(W,-30.684),(-6.943,-30.678),(-6.946,-29.868),(E,-29.871),
        (15.516,26.533),(14.898,26.533),(14.894,30.029),(-6.905,30.025),
        (-6.907,30.504),(W,30.5)]
buff = brick("b9a693")
stone = ashlar("d3c3ad")
trim = "ebdeca"
shadow = "897a6d"
roof = "6c6969"
iron = metal("423e3b")


def build(m):
    def slab(a,b,c,d,z,h,paint=buff):
        m.box((a+c)/2,(b+d)/2,z,c-a,d-b,h-z,paint,top=roof,bottom=False)

    m.prism(plan,0,13.1,stone,cap=False)
    m.prism(plan,13.1,60.2,buff,cap=roof)
    # Align roof survey to footprint by the two avenue corners.
    slab(-11.35,-26.28,E,26.51,60.2,76.1)
    slab(-8.25,-16.6,11.19,17.12,76.1,80.6,stone)
    slab(-.32,17.12,4.84,20.66,76.1,80.6,stone)
    slab(-2.13,-6.56,11.18,6.65,80.6,82,"918984")
    slab(.54,-7.96,2.84,-6.56,80.6,82,"918984")

    def ledge(w,z,depth=.4,h=.24,color=trim):
        w.box(w.length/2,z,w.length+.08,depth,h,color,.04)

    def bay(w,s,z,width,h=2.38,n=3):
        tint = room_window(("485963","576570","49565c")[int(s+z)%3],*w.pt(s,z))
        if m.detail:
            w.panel(s,z-.07,width+.19,h+.21,iron,.055)
            w.panel(s,z,width,h,tint,.097)
            for j in range(1,n):
                w.panel(s+width*(j/n-.5),z,.14,h,iron,.15)
            w.panel(s,z+h*.54,width,.09,iron,.16)
            w.panel(s,z-.17,width+.33,.13,trim,.13)
        else:
            w.panel(s,z,width,h,tint,.08)

    def shop(w,s,width,entry=False,awning=False):
        if entry:
            w.box(s,0,width+.6,.54,9.1,trim)
            w.panel(s,.04,width,8.75,iron,.35)
            w.panel(s,3.4,width-.48,5,glass("34404a"),.41)
            for j in (-1,0,1):
                w.panel(s+j*1.27,.1,1.15,2.94,glass("62727a"),.44)
            w.box(s,3.08,width,2,.31,metal("b8b4a7"),.94)
            return
        bay(w,s,.26,width,3.73,4)
        bay(w,s,5.43,width,3.02,4)
        w.box(s,3.84,width+.12,.32,.83,iron,.15)
        if awning:
            w.box(s,3.5,width,1.47,.46,"275957",.69)
        if m.detail:
            for j in range(3):
                w.panel(s,4.75+j*.14,width,.065,shadow,.08)

    def pier(w,s):
        w.box(s,0,1.05,.45,8.66,stone)
        if m.detail: w.box(s,8.42,1.48,.64,.54,trim)
        if m.detail:
            w.box(s,.01,1.31,.56,.89,shadow)
            w.panel(s,1,.73,7.24,"bea88f",.26)
            for x in (-.35,0,.35):
                w.panel(s+x,8.05,.22,.67,trim,.39)
            w.box(s,9.76,.88,.41,2.74,trim)
            w.panel(s,10,.56,2.19,"c0ad96",.26)

    def street(w,bays):
        for z,d,h,col in [(8.98,.76,.46,trim),(9.44,.54,.18,shadow),
                          (12.66,.54,.26,shadow),(12.92,.83,.33,trim),
                          (45.52,.52,.34,trim),(56.46,.67,.36,trim),
                          (59.84,.52,.36,stone)]:
            ledge(w,z,d,h,col)
        for s,width,entry,awning in bays:
            shop(w,s,width+.52,entry,awning)
            bay(w,s,9.86,width+.55,2.57,4)
            for i in range(13):
                bay(w,s,13.83+i*3.605,width,n=2 if width<4 else 3)
        posts=[.57]+[(a[0]+b[0])/2 for a,b in zip(bays,bays[1:])]+[w.length-.57]
        for s in posts:
            pier(w,s)
            if m.detail: w.box(s,45.86,.69,.34,10.6,stone)
            if m.detail:
                w.box(s,55.93,.97,.52,.53,trim)
                w.panel(s,46.4,.4,9.4,"c6b49d",.21)

    def crown(w,s,z):
        ledge(w,z-.37,1.26,.37)
        ledge(w,z-5.65,.72,.31)
        w.panel(s,z-5.34,w.length,4.97,stone,.04)
        bay(w,s,z-4.79,3.29,2.79,2)
        for sign in [-1,1]:
            for offset in (2.13,2.85):
                x=s+sign*offset
                w.box(x,z-1.97,.42,.82,1.6,trim,.18)
                if m.detail:
                    w.box(x,z-.98,.53,1.14,.46,stone,.16)
            if m.detail:
                x=s+sign*2.35
                w.arch(x,z-7.58,1.15,1.59,trim,.11)
                w.arch(x,z-7.46,.88,1.33,stone,.16)
        w.arch(s,z-1.91,1.38,1.44,trim,.17,n=6)
        if m.detail: w.arch(s,z-1.81,.95,1.12,shadow,.23)

    front=m.wall(plan[-1],plan[0])
    street(front,[(30.592+i*6.81,3.32 if abs(i)==4 else 4.99,
                   i==0,i==-4) for i in range(-4,5)])
    for i in range(-4,5):
        s=30.592+i*6.81
        if abs(i)==4:
            for dx in (-2.34,2.34):
                front.panel(s+dx,13.29,1.08,46.45,ashlar("c3b19c"),.075)
            continue
        if abs(i)==3:
            wall=m.wall((W,22.1),(W,16.35)) if i<0 else m.wall((W,-16.1),(W,-22.1))
            h=65 if i<0 else 65.3
            slab(W,wall.b[1],-11.35,wall.a[1],60.2,h)
            bay(wall,wall.length/2,60.99,4.47,2.78)
            ledge(wall,h-.42,.8,.42)
        back=m.wall((-11.35,26.51),(-11.35,-26.28))
        for j in range(int(abs(i)==3),4):
            bay(back,26.51-i*6.81,60.95+j*3.88,4.9)
    ledge(back,75.65,.73,.45)

    for north in (True,False):
        y=30.5 if north else -30.684
        end=30.025 if north else -29.87
        step=26.51 if north else -26.28
        h=72.9 if north else 73.7
        def cross(x1,x2,v):
            return m.wall((x2,v),(x1,v)) if north else m.wall((x1,v),(x2,v))
        def wing(x1,x2,v1,v2,low,high):
            slab(x1,min(v1,v2),x2,max(v1,v2),low,high)
        wing(W,-6.94,y,step,60.2,h)
        wing(W,-11.35,step,22.1 if north else -22.1,60.2,h)
        wing(-6.94,-1.15,end,step,60.2,65.2 if north else 64.9)
        wing(-1.15,14.89 if north else E,end,step,60.2,61.9 if north else 61.7)
        corner=m.wall((W,y),(W,22.1)) if north else m.wall((W,-22.1),(W,y))
        side=cross(W,-6.94,y)
        for wall,s in [(corner,3.35 if north else corner.length-3.35),
                       (side,5.06 if north else 3.35)]:
            bay(wall,s,60.98,3.32,2.48,2)
            bay(wall,s,64.39,3.32,2.49,2)
            crown(wall,s,h)
            if m.detail:
                for j in range(63):
                    for dx in (-2.28,2.28):
                        wall.panel(s+dx,13.62+j*.85,1.03,.06,shadow,.17)
        street(side,[(5.06 if north else 3.35,3.32,False,north)])
        flank=cross(-6.94,14.89 if north else E,end)
        street(flank,[(flank.length*(i+.5)/4,4.18,False,north and i>=2) for i in range(4)])
        bay(flank,flank.length-2.85 if north else 2.85,60.94,4.17)
        upper=cross(-6.94,E,step)
        for j in range(4):
            for i in range(4):
                if j or (i!=3 if north else i!=0):
                    bay(upper,(i+.5)*upper.length/4,62.04+j*3.55,4.04,2.31)
        ledge(upper,75.67,.66,.43)
        wing(11.28 if north else 12.2,E,19.7 if north else -19.5,
             24.88 if north else -24.5,76.1,78.7 if north else 79.3)
        pent=cross(-8.25,11.19,17.12 if north else -16.6)
        for i in range(4):
            if not north or i!=1:
                bay(pent,2.43+i*4.86,76.9,3.5)
        ledge(pent,80.23,.61,.37)

    rear=m.wall((E,-26.28),(E,26.51))
    for j in range(16):
        for s in (3,9,19,23,30,34,44,50):
            if j>=10 or 23<=s<=30 or (s<19 and j>=6):
                bay(rear,s,14.1+j*3.83,2.31,2.24,2)
    ledge(rear,75.64,.35,.46)
    for x in (-8.25,11.19):
        wall=m.wall((x,17.12),(x,-16.6)) if x<0 else m.wall((x,-16.6),(x,17.12))
        for i in range(6):
            bay(wall,2.81+i*5.62,76.93,4.12)
        ledge(wall,80.25,.49,.35)

    # Central tank, service penthouses and low mechanical equipment.
    m.column(6.85,.2,82,2.18,2.63,metal("827970"),16 if m.detail else 10)
    m.column(6.85,.2,84.63,2.36,.47,metal("b6b1a7"),16 if m.detail else 10,upper=.17)
    for x,y,z,w,d in [(7,11,80.6,7,3.8),(9,-4,82,3,4),(1,3,82,4,3),
                      (5,23,76.1,6,2),(12,-13,76.1,2,9)]:
        m.box(x,y,z,w,d,1.31,metal("969696"),top="bdc0ba")
        if m.detail:
            for dx in (-.24,.24):
                m.column(x+dx*w,y,z+1.31,min(w*.19,d*.36),.14,iron,10)
    if m.detail:
        for z in (82.35,83.33,84.31):
            m.column(6.85,.2,z,2.21,.09,iron,16)
        # Shared sleepers bear on the penthouse roof beside the fan casing.
        deck, rise = 80.6, .34
        for y in (7.4, 10, 12.6):
            m.box(2.59, y, deck, 1.48, .32, rise, iron, bottom=False)
        for x in (2.18, 3.0):
            m.box(x, 10, deck + rise, .39, 6, .42, metal("cec7ba"))
