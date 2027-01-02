"""91–93 Fifth. Local x follows Fifth south, y runs back from the shop."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="91–93 Fifth Avenue", at=[-73.99202507, 40.73758857],
             angle=-118.9048, group="building", replace=[[0, 0, 2, 2]],
             frame=320, view=[0, -14, 19, 19.32, 47, 151])

N, S, F, B = -8.429, 8.662, -18.087, 17.831
C = (N + S) / 2
stone, highlight, shade = ashlar("ddd3c5"), "f6efe1", "ad9d90"
iron, bronze = metal("353237"), metal("584e49")
roof, rear = "bdb8b0", brick("ac9180")


def build(m):
    fine = m.detail
    # The well has a lower roof, with unequal flanking service towers.
    north, left, right, well = -8.927, -3.70, 1.81, 14.36
    outline = [(N,F),(S,F),(S,B),(right,B),(right,well),(left,well),
               (left,B),(north,B),(north,1.29),(N,1.29)]
    m.prism(outline, 0, 36.5, rear, cap=roof)
    m.box((left+right)/2, (well+B)/2, 0, right-left, B-well, 22.6, rear, top="827977")
    m.prism([(N,-15.93),(-4.75,-15.93),(-4.75,-12.1),(-5.50,-12.1),
             (-5.50,-7.38),(N,-7.38)], 36.5, 40, brick("997a69"), cap="807775")
    for a,b,y,h in [(north,-6.04,11.84,38.8),(right,S,12.13,40.6)]:
        m.box((a+b)/2,(y+B)/2,36.5,b-a,B-y,h-36.5,rear,top="918987")
        if fine:
            for j in range(6):
                m.box((a+b)/2,y,h-1.6+j*.13,1.58,.15,.09,bronze)

    def sash(w, x, z, width, h, bars=2, arch=False, tint="52616a"):
        assert width > .36 and h > .4 and (not arch or h > width/2+.2)
        pane = room_window(tint,*w.pt(x,z))
        if arch:
            for pad,out,color in [(.24,.045,shade),(.16,.07,highlight),
                                  (.07,.095,iron),(0,.12,pane)]:
                w.arch(x,z,width+2*pad,h+pad,color,out,12 if fine else 7)
            spring = z+h-width/2
            # Keep the spring course on the two imposts only in front of the frame.
            if fine:
                for sign in [-1,1]:
                    w.box(x+sign*(width/2+.14),spring-.11,.32,.37,.22,highlight,.13)
                w.box(x,z+h-.09,.27,.33,.38,stone,.14)
        else:
            w.panel(x,z-.09,width+.18,h+.18,iron,.05)
            w.panel(x,z,width,h,pane,.09)
        if fine or arch:
            for j in range(1,bars):
                w.panel(x+width*(j/bars-.5),z,.079,h,iron,.15)
            if bars>1:
                for t in ([.34,.70] if fine else [.55]):
                    w.panel(x,z+h*t,width,.077,iron,.18)
        if fine:
            w.box(x,z-.19,width+.33,.32,.12,highlight,.10)

    # Stucco back, well returns and tie bars above the low infill.
    for a,b,count,start in [((S,B),(right,B),3,0),((left,B),(north,B),2,0),
                            ((right,well),(left,well),3,4),
                            ((right,B),(right,well),2,4),((left,well),(left,B),2,4)]:
        w=m.wall(a,b)
        for z in [6.1,11.4,15.7,20,24.3,28.55,32.65][start:]:
            for i in range(count):
                sash(w,w.length*(i+.5)/count,z,1.02,2.44,tint="53616a")
    for z in [27.35,31.65,35.7]:
        m.box((left+right)/2,B-.19,z,right-left,.19,.17,iron)

    # Front ashlar and pale brick, with a faceted projecting center on floors 3–5.
    front=m.wall((C,F),(C+1,F))
    def ledge(x,z,width,depth,h,color=stone):
        assert min(width,depth,h)>0
        front.box(x,z,width,depth+.08,h,color,(depth-.08)/2)

    def festoon(w,x,z,width,out):
        if fine:
            pts=[w.pt(x+width*(i/6-.5),z-.29*sin(i*pi/6),out) for i in range(7)]
            for a,b in zip(pts,pts[1:]):
                m.wire(a,b,.055,shade)

    for z,h,paint in [(0,10.66,stone),(10.66,12.71,brick("e5dfd6")),(23.37,13.13,stone)]:
        front.panel(0,z,17.09,h,paint,.022)
    for z in [10.32,23.1,27.34]:
        ledge(0,z-.28,17.05,.25,.28,shade)
        ledge(0,z,17.07,.52,.21)
        if fine:
            ledge(0,z+.21,17.09,.63,.11,highlight)
            for j in range(40):
                ledge((j-19.5)*.415,z-.21,.17,.36,.21,stone)

    for x in [-6.61,6.61]:
        sash(front,x,.32,1.90,3.92,1 if x>0 else 2,tint="394448")
        sash(front,x,5.98,1.93,3.51,1)
        ledge(x,4.43,3.23,.23,.79)
        ledge(x,5.22,3.48,.45,.17,highlight)
        ledge(x,9.66,2.76,.31,.16)
        for sign in [-1,1]:
            p=x+sign*1.4
            ledge(p,.03,.46,.27,4.4)
            ledge(p,0,.66,.41,.51)
            ledge(p,4.18,.63,.38,.25,highlight)
            festoon(front,x+sign*.74,5.06,1.17,.29)
    ledge(-6.61,.02,2.21,.47,.21,shade)
    for x in [-3.02,0,3.02]:
        sash(front,x,.27,2.81,3.95,2 if x==0 else 1,tint="354148")
        sash(front,x,5.9,2.78,3.5,1)
        if fine:
            front.panel(x,3.36,2.81,.16,iron,.21)
            front.panel(x,8.6,2.8,.12,bronze,.21)
    ledge(0,4.46,9.19,.19,1.11)
    ledge(0,5.57,9.28,.35,.15,highlight)
    for j in range(8):
        festoon(front,(j-3.5)*1.11,5.21,1.03,.26)

    mid=[(-4.49,0),(-1.59,-.36),(1.59,-.36),(4.49,0)]
    m.prism([(C+x,F+y) for x,y in mid]+[(C+4.49,F+.1),(C-4.49,F+.1)],
            10.54,22.82,stone,bottom=True)
    bays=[(front,-6.53,1.96),(front,6.53,1.96)]
    for a,b in zip(mid,mid[1:]):
        wall=m.wall((C+a[0],F+a[1]),(C+b[0],F+b[1]))
        bays.append((wall,wall.length/2,wall.length-.34))
    for w,x,width in bays:
        for i,z in enumerate([10.96,15.19,19.42]):
            sash(w,x,z,width,3.03,1 if i==0 and w is not front else
                 (3 if width>2.8 else 2))
            if i:
                for side in [-1,1]:
                    festoon(w,x+side*width/4,z-.49,width*.45,.114)
    for x in [-7.99,-4.97,4.97,7.99]:
        ledge(x,10.65,.85,.27,12.16,brick("eee8e0"))
        ledge(x,10.65,1.02,.41,2.14)
        ledge(x,12.79,1.06,.51,.21,highlight)
        ledge(x,22.28,1.03,.42,.51)
        festoon(front,x,12.36,.91,.47)
    for x in [-1.59,1.59]:
        ledge(x,10.66,.21,.56,12.15,highlight)

    # Upper order. Six tapered corbels evoke the rhythm of the figure supports.
    for j in range(5):
        x=(j-2)*3.22
        sash(front,x,23.86,2.06,3.03)
        sash(front,x,27.96,2.10,2.71)
        sash(front,x,31.82,2.02,3.29,arch=True)
        festoon(front,x,31.51,1.89,.105)
        for k in range(7 if fine else 4):
            p=x+(k/(6 if fine else 3)-.5)*2.20
            m.column(C+p,F-.43,27.54,.091,.85,stone,6,upper=.064)
            if fine:
                m.column(C+p,F-.43,28.12,.123,.19,highlight,7,upper=.079)
    ledge(0,28.39,16.75,.57,.17,highlight)
    for j in range(6):
        x=(j-2.5)*3.22
        m.column(C+x,F-.13,23.46,.155,3.62,stone,8,upper=.40)
        ledge(x,26.85,.89,.61,.44)
        ledge(x,27.51,.80,.67,1.26)
        ledge(x,28.77,.96,.74,.20,highlight)
        if j in (0,5):
            ledge(x,28.97,.71,.39,6.29,brick("eee8e0"))
        else:
            m.column(C+x,F-.12,28.97,.39,6.29,stone,12,upper=.32)
        ledge(x,35.22,.93,.55,.42)
        if fine:
            ledge(x,25.31,.64,.54,.17,highlight)
            ledge(x,26.63,.73,.59,.18,highlight)
            ledge(x,27.89,.57,.724,.63,highlight)
            for z in [29.02,29.21,35.06]:
                ledge(x,z,.79,.59,.115,highlight)
    ledge(0,35.64,17.08,.49,.99,bronze)
    ledge(0,36.63,17.09,.88,.40,iron)
    ledge(0,37.03,17.09,.97,.20,bronze)
    if fine:
        for j in range(27):
            ledge((j-13)*.63,36.34,.24,.79,.29,iron)
        for j in range(10):
            festoon(front,(j-4.5)*1.63,36.21,1.56,.57)

    # Roof lights, service chase, condensers and a timber tank on a steel stool.
    m.box(-6.53,2.21,36.5,1.74,18.63,.54,"d7d1c4")
    m.box(.69,7.95,36.5,8.68,5.26,.36,bronze,top=glass("505965"))
    for i in range(5):
        m.box(.69,5.45+1.25*i,36.86,8.65,.095,.09,"958f88")
    if fine:
        for i in range(9):
            m.box(.69+(i-4)*1.04,7.95,36.86,.074,5.24,.11,"afa8a0")
    for x,y,z in [(-4.2,6.6,36.5),(-4.2,8.4,36.5),(6.82,9.9,36.5),
                  (-6.32,-13.57,40),(-6.32,-11.84,40)]:
        m.box(x,y,z,1.39,1.52,.78,"b2aaa0")
        m.column(x,y,z+.78,.51,.11,iron,10)
        if fine:
            m.column(x,y,z+.89,.23,.05,"948e86",8)
    x,y=5.94,-2.37
    for dx in [-1,1]:
        for dy in [-1,1]:
            m.box(x+dx,y+dy,36.5,.25,.25,1.9,iron)
            if fine:
                m.beam((x+dx,y+dy,36.52),(x-dx,y+dy,38.38),.08,bronze)
    m.box(x,y,38.4,3.45,3.45,.25,iron)
    m.column(x,y,38.65,1.71,3.71,"97725a",16)
    for z in [38.65,39.57,40.49,41.41,42.25]:
        m.column(x,y,z,1.747,.10,bronze,16)
    m.column(x,y,42.36,1.84,.84,"ad8764",16,upper=.13)
