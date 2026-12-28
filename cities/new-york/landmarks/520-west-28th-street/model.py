"""Split slabs along West 28th and around the High Line court."""
from math import cos, sin, radians, hypot
from art import glass, metal, clear_glass, room_window

PLACE = dict(name="520 West 28th Street", at=[-74.00300013, 40.75099897],
             angle=-29.85, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 0, 19, 18.99, 56, -9])

LOT = [(-22.123,-39.420), (-7.593,-39.421), (-7.586,-9.439),
       (30.715,-9.442), (30.722,22.136), (-23.132,22.140)]
RIM = metal("524b49")
STEEL = metal("afa79e")
EDGE = metal("d6cdc0")
FRAME = metal("302f31")
DECK = "bbb4a6"
GLAZE = glass("59737e")
H = 3.6


def arc(x, y, r, start, end):
    angles = [radians(start+(end-start)*i/4) for i in range(5)]
    return [(x+r*cos(a), y+r*sin(a)) for a in angles]


def side(m, a, b, z, top, paint):
    m.quad((*a,z), (*b,z), (*b,top), (*a,top), paint)


def ribbon(m, path, z, balcony=False):
    # Return the projecting slab over the glass line. The tips die into steel.
    outside = []
    for i,(x,y) in enumerate(path):
        a,b = path[max(i-1,0)], path[min(i+1,len(path)-1)]
        dx,dy = b[0]-a[0], b[1]-a[1]
        width = .36
        if balcony and i and i<len(path)-1:
            width += 1.12 if x>17 or y<-12 else .42
        k = width/hypot(dx,dy)
        if x < -21:
            k = .055/hypot(dx,dy)
        outside.append((x+dy*k,y-dx*k))
    for a,b,c,d in zip(path,path[1:],outside,outside[1:]):
        side(m,c,d,z-.35,z,RIM)
        m.quad((*a,z),(*c,z),(*d,z),(*b,z),DECK)
        if m.detail:
            m.quad((*b,z-.35),(*d,z-.35),(*c,z-.35),(*a,z-.35),EDGE)
            if z < 41:
                side(m,c,d,z,z+.075,EDGE)
            if balcony:
                side(m,c,d,z+.075,z+1,clear_glass("92b2bf"))
                side(m,c,d,z+1,z+1.06,STEEL)


def rooms(m,path,z):
    for a,b in zip(path,path[1:]):
        dx,dy = b[0]-a[0],b[1]-a[1]
        length = hypot(dx,dy)
        count = max(1,round(length/3.55))
        def point(t,offset=0):
            return (a[0]+dx*t+dy*offset/length,a[1]+dy*t-dx*offset/length)
        if a[0]<-21 and b[0]<-21:
            side(m,a,b,z,z+H,"958e87")
            continue
        for j in range(count):
            x,y = point((j+.5)/count)
            paint = room_window("65828d" if j%3 else "536f80",x,y,z)
            side(m,point(j/count),point((j+1)/count),z,z+H,paint)
            if m.detail and length>2:
                for t in (j/count,(j+.5)/count):
                    side(m,point(t,.04),point(t+.085/length,.04),z,z+H-.3,FRAME)


def splice(m,x,y,sign):
    # Stagger two rows of tapered glass ends over a continuous steel web.
    def p(u,d=0):
        return x+u,y+sign*d
    side(m,p(7*sign),p(-7*sign),5.15,39.35,STEEL)
    for direction,levels in [(-1,10),(1,9)]:
        for i in range(levels):
            z = 5.15+i*H+(1.8 if direction==1 else 0)
            profile = [(0,7),(.4,3.1),(1.13,-.65),(1.6,-1.18),
                       (2.12,-.65),(2.85,3.1),(3.25,7)]
            if not m.detail:
                profile = [profile[j] for j in (0,2,3,4,6)]
            for (lo,u),(hi,v) in zip(profile,profile[1:]):
                def node(t,h,d=.07):
                    return (*p(t*direction,d),z+h)
                def face(a,b,c,d,paint):
                    if direction==sign:
                        m.quad(a,b,c,d,paint)
                    else:
                        m.quad(b,a,d,c,paint)
                face(node(7,lo),node(u,lo),node(v,hi),node(7,hi),GLAZE)
                if m.detail:
                    face(node(u,lo,.12),node(u-.22,lo,.12),
                         node(v-.22,hi,.12),node(v,hi,.12),RIM)
    side(m,p(0 if sign==1 else -7),p(-7 if sign==1 else 0),39.35,41.15,STEEL)


def lobby(m):
    m.prism(LOT,0,5.15,"887f76",DECK)
    for y,s,start,end,n in [(22.14,1,-21,29,14),(-39.42,-1,-21,-8.6,4)]:
        for i in range(n):
            x = start+i*(end-start)/n
            w = (end-start)/n
            side(m,(x+w-.08 if s>0 else x+.08,y+s*.06),
                 (x+.08 if s>0 else x+w-.08,y+s*.06),.18,4.8,GLAZE)
            if m.detail:
                m.box(x+w/2,y+s*.1,.2,.09,.09,4.5,FRAME)
        m.box((start+end)/2,y+s*.13,3.4,end-start,.14,.13,FRAME)
    m.box(-4,22.35,3.65,8,1.85,.32,RIM)
    for x in (-6.6,-4,-1.4):
        m.box(x,22.28,0,.22,.28,3.65,EDGE)
    m.box(-4,22.24,.1,4.95,.09,3.44,glass("37444a"))
    m.box(-16,22.29,.05,6,.13,3.35,FRAME)
    if m.detail:
        for i in range(10):
            m.box(-16,22.38,.25+i*.3,5.9,.07,.07,STEEL)
    for y in (-35,-26):
        m.box(-15,y,5.15,12,7,.2,"697451")
    m.box(-15,-21,5.15,13,3,2.1,STEEL)


def build(m):
    lobby(m)
    # The west core continues towards 27th. The High Line end steps back twice.
    west = [(-2,21.6),(-22.97,21.6),(-22.28,-18.5)] + arc(-10,-16.5,2,-90,0)
    west += arc(-2,-11.2,6,180,90)+[(3,-5.2)]
    for i in range(10):
        z = 5.15+i*H
        rooms(m,west,z)
        ribbon(m,west,z,i>0)
        if i==9:
            ribbon(m,west,z+H)
            m.cap(west+[(10,-5.2),(5,21.6)],40.25,"a69f94")
            side(m,(10,-5.2),(5,21.6),39.35,41.15,RIM)
    for i in range(9):
        z = 6.95+i*H
        right = 28.9 if i<7 else (25 if i==7 else 21)
        back = -5.2 if i<7 else (-3 if i==7 else 1)
        east = [(17,-5.2)] + arc(right-2,back+2,2,-90,0)
        east += [(right,8)] + arc(right-2,19.6,2,0,90)+[(12,21.6)]
        if not i:
            m.prism([(10,-5.2)]+east+[(5,21.6)],5.15,z,GLAZE,False)
        rooms(m,east,z)
        ribbon(m,east,z,i%2==0 and i<7)
        if i>=6:
            if i==8:
                ribbon(m,east,z+H)
            elif m.detail:
                for a,b in zip(east[1:],east[2:]):
                    side(m,a,b,z+H,z+H+.86,clear_glass("92acb7"))
                    side(m,a,b,z+H+.86,z+H+.94,RIM)
            m.cap([(10,-5.2)]+east+[(5,21.6)],z+H,DECK)
        if i<7:
            y = 8
            for direction in (-1,1):
                curve = [(0,2.4),(.35,1.2),(1,.5),(1.63,.32),
                         (2.25,.5),(2.9,1.2),(3.25,2.4)]
                for (lo,u),(hi,v) in zip(curve,curve[1:]):
                    def point(t,h):
                        return (right+.45,y+direction*t,z+h)
                    m.quad(point(0,lo),point(u,lo),point(v,hi),point(0,hi),RIM)
                    if m.detail:
                        m.quad((-7.53,-13+direction*u,lo+z-1.8),
                               (-7.53,-13,lo+z-1.8),(-7.53,-13,hi+z-1.8),
                               (-7.53,-13+direction*v,hi+z-1.8),RIM)
    splice(m,5,21.6,1)
    splice(m,10,-5.2,-1)
    # Equipment wells and recessed deck on the lower roof.
    for x,y,w,d in [(-14,16,14,6),(-18,3,5,14),(-17,-11,6,6),(-5,8,12,3)]:
        m.box(x,y,40.25,w,d,.7,FRAME,bottom=False)
        if m.detail:
            for j in range(5):
                m.box(x,y+(j-2)*d/5,40.95,w-.3,.16,.06,STEEL)
    m.box(13,13,39.35,10,9,1.8,"a0988c",top="d2cabc")
    if m.detail:
        for x,y in [(-17,16),(-9,16),(-18,6),(-17,-11)]:
            m.box(x,y,40.97,4.4,3,.14,"d9d6cd")
            for dx in (-1,1):
                m.column(x+dx,y,41.11,.81,.04,FRAME,12)
        for x,y,w,d in [(-11,4,2,13),(-5,12,11,1.6),(-4,3,10,1.2),
                        (-8,-1,1.6,7),(-18,-4,4,2),(-13,10,4,2)]:
            m.box(x,y,40.25,w,d,.59,STEEL,top="c8c5be")
        for x in (-14,-12,-10,-8,-6,-4,-2):
            m.box(x,19.7,40.25,1.6,.9,.76,"ded9cc")
        for x,y,w,d in [(19,10,1.1,8),(14,4,6,1),(13,19,8,1)]:
            m.box(x,y,39.35,w,d,.38,RIM)
            m.box(x,y,39.73,w-.1,d-.1,.26,"758557")
        for y in (-36,-32,-26):
            m.box(-19,y,5.35,3,1.6,.55,STEEL)
        m.box(-13,-34,5.35,4,5,.21,"b4aa97")
        for y in (-36,-34,-32):
            m.box(-13,y,5.56,2.7,1,.12,GLAZE)
