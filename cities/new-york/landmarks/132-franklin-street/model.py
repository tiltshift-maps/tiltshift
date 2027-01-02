"""Walton lofts at Franklin and Varick. Dimensions in the Franklin street frame."""
from math import cos, sin, pi, sqrt
from art import brick, glass, metal, room_window

PLACE = dict(name="140 Franklin Street", group="building", at=[-74.0072639, 40.71938004],
             angle=-7.35, view=[1, -2, 14, 19.25, 59, -34],
             replace=[[0, 0, 3, 3]])

buff = brick("d8a67e")
trim = "edc297"
clay = "ac694d"
brown = "80513e"
iron = metal("383236")
slate = "555052"


def sheet(w, x, z, width, h, paint, depth):
    # Face with a folded lower reveal returning to the masonry.
    w.panel(x, z, width, h, paint, depth)
    a, b = x-width/2, x+width/2
    w.model.quad(w.pt(a,z), w.pt(b,z), w.pt(b,z,depth), w.pt(a,z,depth), paint)


def opening(w, x, z, width, h, arch=False, parts=1):
    m = w.model
    pane = room_window("475767", *w.pt(x,z+h/2))
    r = width/2
    straight = h-r if arch else h
    sheet(w,x,z,width,straight,pane,.08)
    if arch:
        spring = z+straight
        n = (16 if parts>1 else 8) if m.detail else (8 if parts>1 else 5)
        def arc(i, radius, d):
            a = pi*i/n
            return w.pt(x+radius*cos(a), spring+radius*sin(a), d)
        for i in range(n):
            m.tri(w.pt(x,spring,.08),arc(i,r,.08),arc(i+1,r,.08),pane)
            if m.detail:
                for lo,hi,d,color in ((r,r+.115,.14,iron),(r+.115,r+.3,.2,trim)):
                    m.quad(arc(i,lo,d),arc(i,hi,d),arc(i+1,hi,d),arc(i+1,lo,d),color)
                    m.quad(arc(i,lo,0),arc(i,lo,d),arc(i+1,lo,d),arc(i+1,lo,0),color)
    if m.detail:
        for s in (-1,1):
            sheet(w,x+s*(r+.055),z,.11,straight,iron,.14)
        if not arch:
            w.box(x,z+h,width+.21,.24,.14,iron,.055)
        if z > 0:
            w.box(x,z-.115,width+.3,.33,.115,brown,.08)
        sheet(w,x,z+straight*.58,width,.075,iron,.125)
        if arch:
            sheet(w,x,z+straight-.05,width,.09,iron,.13)
    for i in range(1,parts):
        dx = width*(i/parts-.5)
        rise = sqrt(r*r-dx*dx) if arch else 0
        sheet(w,x+dx,z+.025,.22 if parts==3 else .14,straight+rise-.025,iron,.16)
    if m.detail and parts>1:
        for i in range(parts):
            dx = width*((i+.5)/parts-.5)
            sheet(w,x+dx,z+.045,.055,straight-.045+(sqrt(r*r-dx*dx) if arch else 0),iron,.115)


def avenue(w, bays):
    m = w.model
    length = w.length
    step = length/bays
    for z,d,h,col in [(0,.24,.44,brown),(5.1,.48,.28,brown),(5.38,.6,.16,iron),
                      (20.28,.26,.31,clay),(23.76,.51,.28,iron),(24.04,.4,.75,trim),
                      (24.79,.72,.22,brown),(25.01,.84,.16,iron)]:
        w.box(length/2,z,length,d,h,col)
    if m.detail:
        for i in range(bays*12):
            w.box((i+.5)*step/12,24.08,.21,.25,.57,clay,.16)
            sheet(w,(i+.5)*step/12,20.33,.19,.19,trim,.19)
    for i in range(bays):
        x = step*(i+.5)
        flank = i in (0,bays-1)
        entry = i==0 and bays==5
        width = step*.71
        if m.detail:
            pier = (step-(3.65 if entry else width))/2
            for side in (-1,1):
                for level in range(1,5):
                    w.box(x+side*(step-pier)/2,level*.98,pier,.21,.16,clay)
        if entry:
            opening(w,x,0,3.65,4.67,True,2)
            w.box(x,3.1,4.1,1.4,.18,iron,.62)
        else:
            opening(w,x,.43,width,4.04,False,3)
            w.box(x,4.62,width+.38,.48,.26,iron,.12)
            sheet(w,x,3.24,width,.22,iron,.21)
            if m.detail:
                sheet(w,x,.46,width,.34,iron,.18)
        if not flank:
            for j,z in enumerate((6,9.63,13.26,16.89)):
                opening(w,x,z,step*.756,3.06 if j<3 else 3.1,j==3,3)
            if m.detail:
                for side in (-1,1):
                    w.box(x+side*(step*.378+.22),5.57,.19,.29,11.6,trim,.055)
                for z in (9.32,12.95,16.58):
                    w.box(x,z,step*.775,.34,.14,clay,.08)
        for j in (-1,0,1):
            u = x+j*step*.258
            if flank:
                for k,z in enumerate((6,9.63,13.26,16.89)):
                    opening(w,u,z,1.19,3.05,k%2==1)
            opening(w,u,20.84,1.14,2.74)
        if flank:
            w.box(x,12.83,step*.86,.32,.17,clay,.065)
        if i:
            w.box(x-step/2,5.55,.43,.28,18.19,buff)
            if m.detail:
                for z,size in ((11.74,.35),(12.07,.56),(12.62,.35)):
                    w.box(x-step/2,z,size,.22,size,iron,.16)
        # Perforated parapet represented by dark slots and raised end blocks.
        w.box(x,25.17,step,.39,1.16,buff)
        w.box(x,26.33,step,.51,.13,brown)
        if not flank:
            for j in range(10):
                sheet(w,x+step*((j+.5)/10-.5),25.39,.28,.73,slate,.23)
        elif m.detail:
            for j in (-1,0,1):
                w.box(x+j*step*.33,25.24,.33,.52,1.25,trim)


def rooftop(m):
    roof = [(-13.6,-7.26),(10.49,-7.26),(10.49,9.34),(1.9,9.34),(1.9,3.75),(-13.6,3.75)]
    m.prism(roof,25.3,28.8,"b6a89a","dad3c6")
    for a,b in zip(roof,roof[1:]+roof[:1]):
        w = m.wall(a,b)
        n = int(w.length/1.94)
        for i in range(n):
            x = (i+.5)*w.length/n
            sheet(w,x,25.52,w.length/n-.19,2.91,room_window("507079",*w.pt(x,25.52)),.06)
        w.box(w.length/2,28.78,w.length,.22,.18,"eee4d2")
    # High central light well, recessed plant and lower headhouse.
    m.box(-1.67,-4.82,28.8,6.1,5.45,1.2,slate)
    for x in (-4.58,1.24):
        m.box(x,-4.82,30,.28,5.45,2.6,"d6cebe")
    for y in (-7.4,-2.24):
        m.box(-1.67,y,30,5.54,.29,2.6,"c4bbac")
    m.box(-1.82,.18,28.8,3.84,4.53,2,"a79b8c",top="796f65")
    for x in (-3,-1.55):
        m.box(x,-4.65,30,1.29,2.5,.98,"91928f")
        m.column(x,-4.65,30.98,.5,.14,iron,8)
    for x,y,w,d in [(-9,-7.94,7.3,1.5),(11.64,5.8,2.4,6.8)]:
        m.box(x,y,25.3,w,d,1.76,slate,top=glass("405766"))
        if m.detail:
            for j in range(7):
                f = (j-3)/7
                m.box(x+(w*f if w>d else 0),y+(d*f if d>w else 0),27.06,
                      .11 if w>d else w,d if w>d else .11,.1,trim)
    for x,y,w,d in [(-9.7,4.7,9,1.2),(-8,-9.6,10,.85),(4,10.4,4,1)]:
        m.box(x,y,25.3,w,d,.56,brown)
        for j in range(int(w)):
            m.box(x+j-w/2+.5,y,25.86,.99,d,.5+.17*(j%3),"596041" if j%2 else "70794e")
    # Inset terrace finishes and planted strips on the upper roof.
    for tx,ty,tw,td in [(-8.94,-1.68,6.55,8.2),(6.18,1.45,5.94,13.2)]:
        m.box(tx,ty,28.8,tw,td,.095,"b59e83")
        for sign in (-1,1):
            m.box(tx+sign*(tw-.32)/2,ty,28.895,.32,td,.27,"918674")
        if m.detail:
            for j in range(1,int(td)):
                m.box(tx,ty-td/2+j,28.895,tw-.65,.04,.018,"95816c")
    m.box(-15.93,1,25.3,3.35,3.95,1.24,"867d72",top="56595a")
    for y in (0,1.98):
        for x in (-16.72,-15.14):
            m.column(x,y,26.54,.63,.18,"787b79",8)
            if m.detail:
                m.column(x,y,26.72,.49,.06,iron,8)
    x,y = 6.3,13.65
    m.box(x,y,25.3,5.3,5.4,2.9,buff,top=slate)
    m.column(x,y,28.2,1.87,3.41,"946749",16)
    if m.detail:
        for z in (28.24,29.3,30.4,31.49):
            m.column(x,y,z,1.93,.09,iron,16)
    m.cap([(x+2.04*cos(i*pi/8),y+2.04*sin(i*pi/8)) for i in reversed(range(16))],31.61,brown)
    m.column(x,y,31.61,2.04,.88,"684639",16,upper=.12)


def build(m):
    ring = [(-19.635,-13.531),(17.393,-13.531),(17.391,17.086),
            (2.289,17.086),(2.29,10.398),(-19.636,10.399)]
    m.prism(ring,0,5.1,"c08c68",cap=False)
    m.prism(ring,5.1,25.3,buff,"c7b9a6")
    avenue(m.wall(*ring[:2]),5)
    avenue(m.wall(*ring[1:3]),4)
    # Projecting corner corbel, attic cartouche and small crown.
    x,y = ring[1]
    for z,size,h,col in [(17.86,.46,.84,brown),(18.7,.79,.69,clay),(19.39,1.19,.9,brown),
                         (20.29,1.46,3.47,trim),(23.76,1.72,.32,iron),(24.08,1.7,1.03,trim),
                         (25.11,1.91,.27,brown),(25.38,1.58,1.44,buff),(26.82,1.73,.2,clay)]:
        m.box(x,y,z,size,size,h,col,pi/4)
    m.column(x,y,27.02,1.17,.54,brown,4,upper=.18)
    corner = m.wall((x,y-1.12),(x+1.12,y))
    sheet(corner,.79,25.74,.68,.68,brown,.04)
    for a,b,n in [(ring[2],ring[3],6),(ring[4],ring[5],8)]:
        w = m.wall(a,b)
        for i in range(n):
            for z in (6,9.63,13.26,16.89,20.84):
                u = w.length*(i+.5)/n
                sheet(w,u,z,1.31,2.57,room_window("53616b",*w.pt(u,z)),.07)
                if m.detail:
                    w.box(u,z-.1,1.52,.25,.1,brown)
                    sheet(w,u,z+1.52,1.31,.1,iron,.1)
        w.box(w.length/2,25.3,w.length,.29,.8,buff)
    rooftop(m)
