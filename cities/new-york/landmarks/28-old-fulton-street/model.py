"""Eagle Warehouse. X follows Old Fulton uphill, Y points into the street."""
from math import pi, sin, cos
from art import brick, glass, leaf, metal, room_window, warm

PLACE = dict(name="Eagle Warehouse & Storage Company", group="building",
             at=[-73.99366976, 40.7022781], angle=-25.21166,
             replace=[[0, 0, 3, 3]], view=[-2, 4, 16, 18.65, 60, -171])

red = brick("ad6048")
rust = brick("934b39")
clay = brick("c47956")
shadow = "532f2a"
slate = "48454a"
iron = "353639"
green = "558577"
lead = metal("958b80")

# Outer corners, with the registered GML step meeting each long frontage.
A, B, C = (25.623,-7.047), (20.966,-6.664), (20.101,-17.317)
D, E = (-22.605,-21.242), (-25.523,17.705)
F, G, H = (14.997,17.705), (21.997,17.088), (27.492,16.027)
J, K = (8.913,17.705), (9.436,-18.297)
step = [J,(8.966,5.724),(11.511,5.74),(11.47,-3.398),(9.449,-3.377),K]
well = [(-10.484,-6.185),(-11.063,-.401),(4.599,1.148),(5.178,-4.636)]


def build(m):
    fine = m.detail
    footing = -1.55  # Continuous below the downhill corner, including the passage.
    front = m.wall(J,E)
    mid = front.length/2
    west = m.wall(E,D)
    rear = m.wall(D,K)
    lower = [m.wall(a,b) for a,b in [(H,G),(G,F),(F,J),(C,B),(B,A),(A,H),(K,C)]]
    # Separate roof skins keep the court open, including its inner walls.
    m.cap([E,D]+step[::-1],31.9,slate,[well])
    m.cap(step+[C,B,A,H,G,F],26.8,"565157")
    m.cap(well,1.1,"343135")
    m.sides(well,-.4,well,31.9,rust)
    for w in [west,rear]+lower:
        h = 26.8 if w in lower else 31.9
        w.panel(w.length/2,footing,w.length,h-footing,red if h>30 else rust,0)
        w.box(w.length/2,h-.13,w.length,.32,.52,red,-.1,clay)
    for a,b in zip(step,step[1:]):
        w = m.wall(b,a)
        w.panel(w.length/2,26.8,w.length,5.1,rust,0)
    for w in m.walls(well):
        w.box(w.length/2,31.8,w.length,.26,.38,rust,-.1,lead)

    def band(w,z,h,d,color):
        w.box(w.length/2,z,w.length,d,h,color,d*.42)

    def pane(w,s,z,width=1.36,height=2.04,trim=False):
        tint = room_window("475865",*w.pt(s,z))
        if fine:
            w.panel(s,z-.08,width+.21,height+.22,shadow,.034)
            w.panel(s,z,width,height,tint,.075)
            w.panel(s,z+height*.46,width,.085,iron,.11)
            w.panel(s,z,.065,height,iron,.12)
            w.panel(s,z-.12,width+.25,.11,lead,.13)
        else:
            w.panel(s,z,width,height,tint,.05)
        if trim:
            for i in ([-1,0,1] if fine else [0]):
                w.box(s+i*.45,z+height+.12,.41 if fine else 1.32,.22,
                      .92 if not i else .64,clay if i==0 else rust,.06)

    # Barrel passage, springing from low jambs with the doors behind it.
    def arc(s,z,r,d,i,n):
        return front.pt(s+r*cos(pi*i/n),z+r*sin(pi*i/n),d)

    def rim(s,z,r,R,d,color,n=16,sweep=1):
        for i in range(n):
            def p(rad,k):
                return arc(s,z,rad,d,k*sweep,n)
            m.quad(p(r,i),p(R,i),p(R,i+1),p(r,i+1),color)

    r = 2.93
    spring = 2.02
    for sign in [-1,1]:
        x = mid+sign*r
        front.panel(mid+sign*(mid+r)/2,footing,mid-r,31.9-footing,red,0)
        m.quad(front.pt(x,footing),front.pt(x,spring),front.pt(x,spring,-4),
               front.pt(x,footing,-4),rust)
        front.box(mid+sign*3.68,1.79,1.48,.45,.23,clay,.05)
    front.panel(mid,7,2*r,24.9,red,0)
    for i in range(20):
        a,b = [arc(mid,spring,r,0,k,20) for k in (i,i+1)]
        m.quad(a,b,(b[0],b[1],7),(a[0],a[1],7),red)
        m.quad(a,b,arc(mid,spring,r,-4,i+1,20),arc(mid,spring,r,-4,i,20),rust)
    rim(mid,spring,r,4.25,.05,clay,20)
    rim(mid,spring,4.25,4.44,.11,rust,20)
    if fine:
        rim(mid,spring,3.02,3.13,.09,rust,20)
        for i in range(1,32):
            m.wire(arc(mid,spring,3.14,.085,i,32),arc(mid,spring,4.23,.085,i,32),.022,"93553f")
    front.arch(mid,footing,2*r,spring+r-footing,shadow,-4,20)
    for i in (-1,1):
        front.panel(mid+i*.69,0,1.24,2.42,glass("6b5744"),-3.9)
        front.panel(mid+i*.69,2.6,1.24,.59,warm("f6ca91"),-3.9)
        front.box(mid+i*2.19,0,1.43,.16,1.95,green,-.12)
        if fine:
            for j in range(7):
                front.panel(mid+i*(1.58+j*.2),.1,.06,2.16,"96b19a",.03)
    m.column(*front.xy(mid,-1.3),3.32,.24,.54,warm("ffda95"),8)
    m.column(*front.xy(mid,-1.3),3.86,.06,1.16,iron,6)

    for w in [front,west]:
        for z,h,d,c in [(1.75,.19,.14,rust),(6.78,.21,.22,clay),(7.14,.28,.28,rust),
                        (23.01,.23,.18,rust),(26.92,.38,.38,rust),(27.3,.15,.54,clay),
                        (30.94,.19,.17,rust),(31.84,.47,.36,red)]:
            if w is front and z<2:
                for side in [-1,1]:
                    front.panel(mid+side*(mid+4.5)/2,z,mid-4.5,h,c,.05)
            else:
                band(w,z,h,d,c)
        if fine:
            for i in range(int(w.length/.54)):
                w.box(.29+i*.54,26.66,.29,.23,.26,clay,.075)
        for i in [-.38,-.14,.14,.38]:
            pane(w,w.length*(.5+i),27.61,1.42,.79)
        # Alternating blind and open round-headed recesses.
        for i in range(32):
            s = w.length*(i+.5)/32
            opened = min(i,31-i) in (2,3,4,10,11,15)
            tint = room_window("35404a",*w.pt(s,23.62)) if opened else rust
            w.arch(s,23.62 if opened else 24.57,.83,2.89 if opened else 1.94,
                   tint,.06,6 if fine else 4)
            if opened and fine:
                w.panel(s,23.52,.94,.11,lead,.12)
                w.panel(s,25.04,.83,.09,iron,.11)

    # The central three stacks sit inside a shallow brick frame.
    for side in [-1,1]:
        front.box(mid+side*9.1,7.42,.33,.24,15.59,rust,.06)
        for dx in [6.06,11.63,13.57,15.51]:
            s = mid+side*dx
            for z,h in [(2.45,1.25 if dx<8 else 2.1),(5.32,1.08)]:
                front.panel(s,z,1.45,h,"284843",.055)
                if fine:
                    for j in range(-3,4):
                        front.panel(s+j*.2,z,.06,h,green,.096)
                    for j in range(1,round(h/.23)):
                        front.panel(s,z+j*.22,1.45,.052,"709482",.124)
                else:
                    front.panel(s,z+.48,1.45,.12,green,.11)
    for x in [-13.3,-4.79,0,4.79,13.3]:
        for level in range(4):
            pane(front,mid+x,8.34+3.75*level,1.14,2.12,True)
    for dx in [-3.27,3.27]:
        front.box(mid+dx,31.9,1.16,1.06,1.42,red,-.83)
        front.box(mid+dx,33.32,1.35,1.23,.2,clay,-.83)

    # A glazed clock, radial divisions and hands without numerals.
    for i in range(32):
        m.tri(front.pt(mid,29.16,.06),arc(mid,29.16,1.54,.06,i,16),
              arc(mid,29.16,1.54,.06,i+1,16),glass("7795a4"))
    rim(mid,29.16,1.54,1.73,.12,shadow,sweep=2,n=32)
    rim(mid,29.16,.81,.92,.14,iron,sweep=2,n=24)
    for i in range(12):
        m.wire(arc(mid,29.16,.91,.15,i,6),arc(mid,29.16,1.55,.15,i,6),.043,iron)
    for i,length in [(5,1.32),(19,.78)]:
        m.wire(front.pt(mid,29.16,.2),arc(mid,29.16,length,.2,i,12),.076,"211f21")

    for w,count in [(west,8),(rear,11)]:
        for i in range(count):
            s = w.length*(i+.5)/count
            for z in [2.3,8.34,12.09,15.84,19.59]:
                pane(w,s,z,1.74 if w is west else 1.49)
            if w is rear:
                for z in (23.47,27.4):
                    pane(w,s,z)
    for w in lower:
        band(w,25.22,.31,.23,red)
        if w in lower[:3]:
            band(w,6.86,.45,.36,"bca38b")
            w.panel(w.length/2,.18,w.length-.58,6.68,"bba991",.05)
            w.panel(w.length/2,.33,w.length-1.36,5.94,glass("465460"),.095)
            w.panel(w.length/2,3.9,w.length-1.36,.31,iron,.13)
            for z in (8.34,12.09,15.84,19.59,23.47):
                pane(w,w.length/2,z,1.82,1.72 if z>23 else 2.17)
        elif w is lower[-1] or w is lower[-2] or w is lower[3]:
            count = round(w.length/3.5)
            for i in range(count):
                for z in (2.3,8.34,12.09,15.84,19.59,23.47):
                    if z>14 or w is lower[-1]:
                        pane(w,w.length*(i+.5)/count,z)
    for w in m.walls(well):
        count = round(w.length/3.7)
        for i in range(count):
            for z in (8.34,12.09,15.84,19.59,23.47,27.4):
                s = w.length*(i+.5)/count
                w.panel(s,z,1.32,1.95,room_window("37434a",*w.pt(s,z)),.05)

    # West lift tower, stair enclosure and stepped service roofs above the notch.
    m.prism([(-12.175,-.294),(-24.125,-1.157),(-23.683,-7.238),(-11.723,-6.37)],
            31.9,37.4,rust,"555154")
    m.prism([(9.449,-3.377),(9.45,-8.217),(11.459,-8.233),(11.47,-3.398)],
            26.8,34.1,red,lead)
    m.prism([(26.33,1.672),(15.248,1.63),(15.425,-6.233),B,A],26.8,30.6,rust,slate)
    m.prism([(21.848,1.698),(15.248,1.63),(15.368,-3.906),(21.85,-3.894)],
            30.6,33.2,red,"736f69")
    for x in [17.3,19.96]:
        m.box(x,-1.12,33.2,1.56,2.41,1.07,lead)
    for x,y,z,w,d in [(-19,11,31.9,4,2.6),(-19,7,31.9,4,2.6),(-10,11,31.9,2.8,4),
                      (-1,11,31.9,4,4),(-10,4,31.9,2.8,3),(16,10,26.8,2,3.5),(20,10,26.8,2,3.5)]:
        m.box(x,y,z,w,d,.42,lead,top=glass("354657"))
        if fine:
            for j in (-1,0,1):
                m.box(x+w*j/4,y,z+.42,.09,d,.085,lead)
            m.box(x,y,z+.42,w,.09,.064,iron)
    for i in range(5):
        m.box(-20,-10-i*1.84,31.9,2.6,1.48,.96,lead,top="777777")
        if fine:
            m.column(-20,-10-i*1.84,32.86,.52,.13,iron,8)
    for x,y in [(-15,8),(-5,6),(3,5),(-15,-12),(-12,-16),(-7,-9)]:
        m.column(x,y,31.9,.32,.73,lead,8)

    # Garden decks set back behind the roof edge, clear of the light well.
    for x,y,z,w,d in [(.1,-12.1,31.9,10.6,11.1),(11.89,11.51,26.8,4.75,10.2)]:
        m.box(x,y,z,w,d,.12,"736158")
        for side in [-1,1]:
            m.box(x+side*(w/2-.11),y,z+.12,.22,d,.83,iron)
            m.box(x,y+side*(d/2-.11),z+.12,w-.44,.22,.83,iron)
        for side in (-1,1):
            for j in (-1,0,1):
                u,v = x+side*(w/2-1.02),y+j*d*.33
                m.box(u,v,z+.12,1.32,1.87,.52,"705044")
                m.dome(u,v,z+.64,.84,1.08+.27*j*side,
                       leaf("536849" if j else "75834d"),8 if fine else 5,3 if fine else 2)
        if fine:
            for j in range(-4,5):
                m.box(x,y+j*d*.1,z+.12,w-3.6,.034,.025,"554a46")
