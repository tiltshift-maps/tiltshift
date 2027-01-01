"""Fifth Avenue Building. Local south is the West 23rd Street frontage."""
from art import ashlar, glass, metal, room_window

PLACE = dict(name="200 Fifth Avenue", group="building",
             at=[-73.9899007183, 40.742163525], angle=-28.920717,
             replace=[[0, 0, 4, 4]], view=[0, 0, 28, 18.11, 61, -52])

A, B, C, D = (-31.74,-31.39), (41.04,-31.39), (41.04,9.83), (33.8,29.13)
E = (-43.23,29.13)
outline = [A,B,C,D,E,(-43.23,28.64),(-47.34,28.64),(-47.34,-1.09),
           (-41.75,-1.09),(-41.75,.98),(-31.74,.98)]
lime = ashlar("dfd4c0")
ivory, shadow, trim = "f2e6ce", "a89680", "cbbcaa"
iron, brass = metal("413e40"), metal("c99b56")
pane = "405563"


def frontage(m, a, b, count, door, fifth=False):
    w = m.wall(a,b)
    span = w.length/count
    # Lower entablature, transitional courses, arcade spring and modillions.
    for z,h,d,col in [(9.4,.55,.42,trim),(10,.32,.83,ivory),(13.66,.32,.58,ivory),
                      (40.38,.22,.28,trim),(43.92,.42,.56,ivory),
                      (55.28,.45,.55,trim),(56.16,.54,1.08,ivory),
                      (56.7,.92,.24,shadow),(57.62,.2,.34,ivory)]:
        if m.detail or z not in (9.4,40.38,55.28,57.62):
            w.box(w.length/2,z,w.length+.07,d+.06,h,col,d/2)
    for i in range(count):
        s = span*(i+.5)
        narrow = count==1
        if door==i:
            w.arch(s,.05,4.32,8.88,shadow,.09)
            w.arch(s,.05,3.88,8.55,glass("364550"),.15)
            w.box(s,2.36,4,.19,.27,brass,.21)
            for sign in (-1,1):
                t = s+sign*2.64
                if fifth:
                    m.column(*w.xy(t,.32),1.28,.61,7.31,"baa997",12,.51)
                    for z in (1.14,8.56):
                        m.column(*w.xy(t,.32),z,.69,.29,ivory)
                else:
                    w.box(t,1,.76,.48,7.9,trim,.26)
                w.box(t,0,1.36,.96,1.2,"aa9b8e",.32)
            w.box(s,8.85,6.73,1.1,.54,ivory,.47)
            if m.detail:
                for j in range(-2,3):
                    w.panel(s+j*.88,.08,.065,2.28,brass,.21)
                for z in (4.65,6.59):
                    w.panel(s,z,3.86,.08,brass,.2)
                w.box(s,8.42,.51,.33,.47,ivory,.24)
        else:
            wide = span-1.32
            w.panel(s,.23,wide,4.64,room_window("495b62",*w.pt(s,.23)),.1)
            w.panel(s,4.87,wide,.57,iron,.12)
            w.panel(s,5.91,wide-.56,2.87,room_window(pane,*w.pt(s,5.91)),.08)
            if m.detail:
                w.box(s,3.4,wide,.94,.14,iron,.49)
                w.panel(s,3.53,wide,.12,iron,.14)
                w.panel(s,0,wide,.25,iron,.13)
                for j in (-1,1):
                    w.panel(s+j*wide*.16,.22,.11,4.67,iron,.16)
                    w.box(s+j*(wide-.56)/6,5.84,.23,.32,3,ivory,.17)
        for level in range(9):
            z = 10.82+3.75*level
            for dx in ([0] if narrow else [-1.31,1.31]):
                x = s+dx
                if m.detail:
                    w.panel(x,z-.06,1.86,2.65,shadow,.05)
                    w.panel(x,z+1.32,1.63,.095,iron,.15)
                w.panel(x,z,1.63,2.43,room_window(pane,*w.pt(x,z)),.1)
        width = min(span-1.35,3.78)
        for z in (44.6,48.23,51.88):
            tint = room_window("324959",*w.pt(s,z))
            if z>51:
                w.arch(s,z,width,3.12,tint,.12,10 if m.detail else 5)
            else:
                w.panel(s,z,width,2.7,tint,.12)
            if m.detail:
                for j in (-1,1):
                    w.panel(s+j*width/6,z,.13,2.73,iron,.18)
                w.panel(s,z+1.26,width,.11,iron,.19)
                w.box(s,z-.22,width+.38,.33,.17,ivory,.16)
        if m.detail:
            w.box(s,54.82,.46,.38,.55,ivory,.21)
            for j in range(4):
                x = s+span*((j+.5)/4-.5)
                w.box(x,55.68,.56,.85,.48,ivory,.4)
                w.box(x,9.66,.39,.65,.34,ivory,.33)
            for j in range(8):
                w.panel(s+span*((j+.5)/8-.5),56.76,.24,.86,ivory,.29)
    if m.detail:
        for i in range(count+1):
            s = i*span
            s = max(.48,min(w.length-.48,s))
            w.box(s,44.34,1,.27,7.85,ivory,.14)
            w.box(s,56.7,1.11,.42,1.24,ivory,.19)
            w.box(s,0,.91,.29,9.4,lime,.14)
            if i in (0,count):
                for j in range(32):
                    w.panel(s,14+j*.82,.82 if j%2 else 1.19,.75,trim,.17)


def roof(m):
    # Upper service rooms flank the cooling tower trench.
    def block(x,y,X,Y,z,h,c,top=None):
        m.box((x+X)/2,(y+Y)/2,z,X-x,Y-y,h-z,c,top=top,bottom=False)
    clay, zinc, lead = "95796c", metal("aaafae"), metal("5d6061")
    block(-31.74,-31.39,41.04,-9.78,56.8,56.88,clay)
    block(7.5,-9.78,13.22,10.3,56.8,61.1,trim,clay)
    block(13.22,-12,28.63,10.3,56.8,65.7,trim,clay)
    block(13.22,10.3,28.63,16.64,56.8,61.2,trim)
    block(-47.34,16,-34.15,22.73,56.8,61.9,trim,clay)
    block(-47.34,10,-44.6,16,56.8,61.9,trim,clay)
    block(-31.74,-24.64,-18.5,-12.77,56.88,61.7,trim,clay)
    block(-18.5,-27.27,-8.72,-11.62,56.88,61.7,trim,clay)
    block(-8.7,-29.7,11.5,-11.9,56.88,58.2,lead,glass("809099"))
    block(-7,-23,6,-17,58.2,59.4,trim,clay)
    block(30,-11.8,39,14,56.8,59.5,lead)
    for i in range(6):
        x,y = 32.4+4.26*(i%2), -7.4+8.2*(i//2)
        block(x-2,y-3.85,x+2,y+3.85,59.5,61.25,zinc)
        m.column(x,y,61.25,1.89,.45,lead,12)
        if m.detail:
            m.column(x,y,61.7,.47,.22,zinc,8)
            for j in range(3):
                m.box(x,y,61.72,3.41,.47,.12,zinc,j*1.047)
    block(-10,15,8,25,56.8,57.5,lead)
    for x in (-8,-4,0,4):
        block(x,16,x+3.55,24,57.5,59.8,zinc)
    if m.detail:
        for y in (-10,8):
            block(15,y,18,y+1.4,65.7,66.04,zinc)
        for j in range(4):
            for y in (-9,-6,-3,0,3,6):
                m.wall((28.63,-12),(28.63,10.3)).panel(y+12,61.7+j*.7,2.23,.38,lead,.09)
        for x in (-10,7.6):
            block(x,15,x+.4,25,57.5,60.25,lead)
        for i in range(15):
            block(-8.7+i*1.43,-29.7,-8.6+i*1.43,-11.9,58.2,58.34,"ded7c9")
        for i in range(7):
            block(-8.7,-29.7+i*2.91,11.5,-29.57+i*2.91,58.2,58.32,"ded7c9")
        for x,y,z in [(-25,-20,61.7),(18,-24,56.88),(-41,19,61.9)]:
            block(x,y,x+3,y+2,z,z+1,lead)
        for x in (-29,-27,-25):
            for y in (16,19,22):
                m.column(x,y,56.8,.88,.88,"b2997c",8)
    for y in (1,4,7):
        block(21,y,25,y+1,65.7,66.1,lead)


def build(m):
    # Court opens to the west above the shop podium.
    m.prism(outline,0,7.3,lime,cap="88857a")
    upper = outline+[(-31.74,8.63),(7.5,8.63),(7.5,-9.78),(-31.74,-9.78)]
    m.prism(upper,7.3,56.8,lime,cap="d6d0bf")
    for x,X,h in [(-31.74,-16.83,19.9),(-16.83,-13.65,15.8),(-13.65,-11.08,11.1)]:
        m.box((x+X)/2,-.57,7.3,X-x,18.4,h-7.3,trim,top="878888",bottom=False)
    mid = (41.04,-10.78)
    m.box(41.23,-.475,0,.38,20.61,56.8,lime,bottom=False)
    frontage(m,(41.42,-10.78),(41.42,9.83),3,1,True)
    for a,b,n,i in [(A,B,11,5),(B,mid,3,-1),(C,D,3,-1),(D,E,12,6),((-43.23,28.64),(-47.34,28.64),1,-1)]:
        frontage(m,a,b,n,i)
    for a,b,n,base in [(upper[11],upper[12],13,20),(upper[12],upper[13],6,8),
                       (upper[13],upper[14],13,20),(upper[6],upper[7],7,12),
                       ((-31.74,-9.78),A,4,20)]:
        wall = m.wall(a,b)
        for i in range(n):
            x = (i+.5)*wall.length/n
            for j in range(base,55,4):
                wall.panel(x,j,1.7,2.68,room_window("576873",*wall.pt(x,j)),.08)
    roof(m)
