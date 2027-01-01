"""Ralph Walker's Western Union Building. Local east runs down Worth."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Western Union Building (60 Hudson Street)",
             at=[-74.0083225, 40.71765628], angle=-30.9, group="building",
             replace=[[0, 0, 4, 4]], view=[-4, 0, 54, 17.94, 61, 151])

# BUILDING outline, including the narrow returns on both long elevations.
BLOCK = [(-35.08,-28.31),(-20.08,-28.31),(-20.08,-27.87),(21.08,-27.87),
         (21.08,-28.25),(42.5,-28.25),(42.5,26.55),(20.52,26.56),
         (20.52,26.25),(-28.41,26.26),(-28.41,25.84),(-47.78,25.84),
         (-47.78,2.03),(-40.94,2.04),(-40.94,-13.38),(-35.08,-13.38)]
SHOULDER = [(-35.08,-28.31),(-20.08,-28.31),(-20.08,-27.87),(-13.64,-27.87),
            (-13.64,-25.27),(39.18,-25.27),(39.18,-12.46),(42.5,-12.46),
            (42.5,11.2),(39.18,11.2),(39.18,23.49),(-13.82,23.49),
            (-13.82,26.26),(-28.41,26.26),(-28.41,25.84),(-35.83,25.84),
            (-35.83,23.05),(-47.78,23.05),(-47.78,5.42),(-39.59,5.42),
            (-39.59,-13.38),(-35.08,-13.38)]
HIGH = [(-35.06,-22.94),(-13.64,-22.94),(-13.64,-19.88),(35.06,-19.88),
        (35.06,18.86),(-13.82,18.86),(-13.82,22.16),(-35.83,22.16),
        (-35.83,10.98),(-39.59,10.98),(-39.59,-13.38),(-35.06,-13.38)]
SLAB = [(-39.59,-13.38),(-20.6,-13.38),(-20.6,-14.58),(-19.72,-15.94),
        (18.52,-15.94),(19.72,-14.78),(19.72,-12.46),(32.64,-12.46),
        (32.64,11.21),(19.72,11.21),(19.72,13.06),(18.38,14.36),
        (-19.49,14.36),(-20.6,13.08),(-20.6,10.98),(-39.59,10.98)]
CROWN = [(-20.6,-14.58),(-19.72,-15.94),(18.52,-15.94),(19.72,-14.78),
         (19.72,13.06),(18.38,14.36),(-19.49,14.36),(-20.6,13.08)]
bronze = metal("574139")
stone = "d3ad8d"
deck = "665b58"


def portal(w, s, width, entry, detail):
    # Nested shoulders and pleated head above the bronze mezzanine glass.
    h = 7.75 if entry else 7.1
    w.panel(s, .12, width, h, glass("302e33"), .08)
    w.panel(s, 3.35, width-.35, h-3.6, glass("536065"), .13)
    if not detail:
        w.panel(s,3,width,.36,bronze,.18)
        return
    w.box(s, 3, width, .33, .36, bronze, .14)
    for sign in (-1,1):
        for j in range(3):
            w.box(s+sign*(width/2+.14+j*.27), 0, .28, .9-j*.21,
                  9.65-j*.39, brick("a85538"), .23)
        for j in range(1,4):
            w.panel(s+sign*width*j/8, .12, .1, h-.28, bronze, .19)
    w.panel(s, .12, .12, h-.28, bronze, .19)
    for i in range(-4,5):
        z = h-.09*abs(i)
        w.box(s+i*width/9, z, width/9, .48+.13*(i%2), 9.68-z,
              brick("b16544"), .22)
    if entry:
        for j in range(4):
            w.panel(s+(j-1.5)*width/4,.18,width/4-.19,2.46,glass("493b36"),.24)


def build(m):
    m.prism(BLOCK, 0, 1.15, "95655a", cap=False)
    m.prism(BLOCK, 1.15, 9.45, brick("8d432e"), cap=False)
    for i,w in enumerate(m.walls(BLOCK)):
        if w.length < 5:
            continue
        if i in (5,11,13,15):
            count = {5:7,11:3,13:1,15:2}[i]
            for j in range(count):
                entry = i==13 or (i==5 and j==3)
                portal(w, (j+.5)*w.length/count, 6.9 if entry else 4.85, entry, m.detail)
        else:
            n = round(w.length/3.5)
            for j in range(n):
                s = (j+.5)*w.length/n
                loading = i==4 and j in (2,4)
                w.panel(s,.25 if loading else 1.2,2.85 if loading else 1.83,
                        7.75 if loading else 6.9,metal("55423c") if loading else glass("39373a"),.07)
                if m.detail:
                    for z in (3.25,5.9):
                        w.panel(s,z,1.87,.19,bronze,.12)
                    w.panel(s,1.2,.09,6.9,bronze,.13)

    tiers = [(BLOCK,9.45,55.6,11,"994d34"),(SHOULDER,55.6,65.2,2,"a65739"),
             (HIGH,65.2,83.8,4,"ad6041"),(SLAB,83.8,97.4,3,"b76c49"),
             (CROWN,97.4,113.7,2,"c27b56")]
    for t,(ring,low,top,rows,hue) in enumerate(tiers):
        m.prism(ring,low,top,brick(hue),cap=deck)
        for i,w in enumerate(m.walls(ring)):
            length = w.length
            if length<3:
                continue
            crown = t==4
            west = w.sn<-.98
            side = abs(w.cs)>.98
            n = max(1,round(length/3.31))
            if crown:
                n = 8 if side else 6
            if west and 23<length<25:
                n = 6
            pitch = length/n
            if m.detail:
                w.box(length/2,top-.16,length,.38,.21,stone,0)
            for j in range(n):
                s = (j+.5)*pitch
                x,y = w.xy(s)
                if side and -27.7<x<-20.1 and t<3:
                    continue
                if crown:
                    s += (.14 if not j%2 else -.14)*pitch
                width = min(1.68,pitch*.54)
                for k in range(rows):
                    # Windows in the projecting east dormers move to their outer face.
                    if w.sn>.99 and ((t==2 and k==0 and abs(y+.6)<11.75) or
                                      (t==3 and (k==0 or (k==1 and abs(y+.6)<7.5)))):
                        continue
                    z = low+.74+k*(top-low)/rows
                    h = (5.45 if k else 3.25) if crown else 2.46
                    if crown and k:
                        z -= 2.1
                    pane = room_window("42434a",*w.pt(s,z))
                    if t==0 and k==0 and side and abs(x)<17:
                        pane = metal("66504a")
                    w.panel(s,z,width,h,pane,.075)
                    if m.detail:
                        w.panel(s,z+h*.51,width,.095,bronze,.13)
                        if west or crown:
                            w.panel(s,z,.09,h,bronze,.14)
                    if crown and k:
                        w.panel(s,z+h,width*.68,.68,pane,.075)
                if m.detail and j and (not crown or j%2==0):
                    w.box(j*pitch,low,.56 if j%2 else .91,.39,top-low-.17,
                          brick(hue),.12)
                if (crown or (west and t==3)) and not j%2:
                    # A folded buttress between each pair, splayed into the parapet.
                    u = max(.53,j*pitch)
                    m.prism([w.xy(u-.53,.05),w.xy(u,1.07),w.xy(u+.53,.05)],
                            top-8.35,top+.38,brick(hue),cap=stone)
                    if m.detail:
                        w.box(u,top-10.4,.44,.65,2.05,brick(hue),.27)

    # Dormers over the stair strips, and the narrower West Broadway projection.
    for x,y,z,a,b,h in [(-24,-26.1,65.2,7.6,3.3,4.4),(-24,24.18,65.2,7.6,3.8,4.1),
                        (37,-.6,65.2,4,23.5,4.4),(33.84,-.6,83.8,2.4,23.5,4.4),
                        (33.84,-.6,88.2,2.4,15,4.5)]:
        m.box(x,y,z,a,b,h,brick("ac6143"),top=deck,bottom=False)
        if x>0:
            face = m.wall((x+a/2,y-b/2),(x+a/2,y+b/2))
            count = 7 if b>20 else 5
            for j in range(count):
                s = b*(j+.5)/count
                face.panel(s,z+.74,1.68,2.46,room_window("42434a",*face.pt(s,z+.74)),.075)
                if m.detail:
                    face.panel(s,z+1.99,1.68,.095,bronze,.13)
                    if j:
                        face.box(j*b/count,z,.6,.34,h-.17,brick("ac6143"),.12)
    m.box(8.03,-.82,113.7,11.28,8.47,4.6,brick("bc7956"),top="c7bcb0",bottom=False)
    m.box(16.7,-2.07,113.7,5.8,5.22,3,metal("9c9087"),bottom=False)

    def fans(x,y,z,n,dx,dy,size=3.3):
        if not m.detail:
            run, rise = dx*(n-1), dy*(n-1)
            m.box(x+run/2,y+rise/2,z,size+run,size+rise,1.65,metal("938780"),
                  top="ac9f94",bottom=False)
            return
        for i in range(n):
            a,b = x+i*dx,y+i*dy
            m.box(a,b,z,size,size,1.65,metal("938780"),top="cabfb0",bottom=False)
            if m.detail:
                m.column(a,b,z+1.65,size*.38,.13,metal("484444"),8)
                m.box(a,b,z+1.79,size*.77,.18,.08,"c1b8a8",bottom=False)
    fans(-17.5,-7,113.7,4,0,3.75)
    for y in (6.4,10.3):
        fans(3.3,y,113.7,3,4.65,0)
    m.box(-34.14,-1.2,97.4,10.9,24.32,1.8,brick("b76c49"),top=deck,bottom=False)
    fans(-36,-10,99.2,6,0,3.55)
    fans(37,-20,65.2,2,0,4)
    fans(-9,20.93,65.2,6,7.5,0)
    fans(-9,-22.52,65.2,6,7.5,0)
    for x in (23.55,27.6):
        m.box(x,-9.3,97.4,2.8,6.3,5.6,metal("896e60"),top="bc9277",bottom=False)
    for x in (-7,-2):
        m.box(x,-3,113.7,4,10,2.6,metal("a17b67"),top="cc9a75",bottom=False)
    if m.detail:
        # Smaller service banks and paired condenser rows along the upper walks.
        fans(-43,10,65.2,4,0,2.7,2.4)
        fans(-32,-26.4,65.2,2,3,0,2.6)
        fans(-32,24.16,65.2,2,3,0,2.55)
        fans(23,6.7,97.4,3,3.75,0,2.8)
        fans(37,13.6,65.2,3,0,3.5,2.9)
        fans(8,-12.7,113.7,3,3.8,0,3)
        m.box(-12.6,-2,113.7,3.4,15,2.1,metal("80746e"),top="b1aca3",bottom=False)
        for y in (16,-17):
            m.box(26,y,83.8,14,3,1.75,metal("846f62"),top="ad9688",bottom=False)
            for j in range(5):
                m.box(20.7+j*2.65,y,85.55,2.15,2.25,.22,metal("574f4a"),bottom=False)
    # Compact open communications cage on the north half of the crown.
    for sign in (-1,1):
        for axis in (0,1):
            def at(q,z):
                x,y = (q,sign*3) if axis else (sign*3,q)
                return (x-5,y+8,z)
            q = sign*3 if axis else -sign*3
            m.wire(at(q,113.7),at(q,118.3),.16,"635651")
            m.beam(at(-3,118.3),at(3,118.3),.14,metal("635651"),4)
            for d in (-3,3):
                m.wire(at(d,113.7),at(-d,118.3),.09,"685d56")
