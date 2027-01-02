"""American Woolen Building. Local x runs down East 18th toward Irving."""
from math import cos, sin, pi
from art import ashlar, brick, metal, glass, room_window, warm

PLACE = dict(name="American Woolen Building · 225 Park Avenue South",
             at=[-73.98788661, 40.73715656], angle=-29.06, group="building",
             view=[-14, -5, 40, 17.94, 36, 88], frame=368, replace=[[0, 0, 3, 3]])

stone = ashlar("ded0ba")
ivory = "f3e5ce"
buff = brick("dac9ae")
ceramic = "a89a89"
shadow = "766b62"
bronze = metal("423f3d")
copper = metal("619080")
slate = "68676a"
plant = metal("adafa9")
rear = brick("b38a73")

# Edges fitted to 102, 109 and 111. Keep both street lines fixed.
a, b, c = (-36.16,-20.21), (30.92,-20.20), (30.97,7.96)
d, e, f = (25.82,7.96), (25.82,11.88), (9.37,12.48)
g, h = (-17.55,11.89), (-36.16,11.84)
block = [a,b,c,d,e,f,g,h]
well = [(-29,-12.45),(20.7,-12.45),(20.7,-.75),(17.25,-.75),
        (17.25,4.45),(-29,4.45),(-29,1.2),(-23.15,1.2),
        (-23.15,-9.25),(-29,-9.25)]


def portal(m, w, s):
    w.panel(s,.04,4.12,5.96,glass("55483e"),.1)
    w.panel(s,.1,2.4,2.55,warm("ffdaa1"),.15)
    for t in (-1.2,0,1.2):
        w.panel(s+t,.08,.12,5.9,bronze,.19)
    w.panel(s,2.65,4.1,.24,bronze,.2)
    w.panel(s,5.45,4.2,.62,bronze,.21)
    for side in (-1,1):
        w.box(s+side*2.48,0,.8,.5,8.95,stone,.17)
        w.box(s+side*2.48,5.9,.98,.64,.24,ivory,.22)
    for j in range(12):
        def arc(i,r,out):
            t = pi*i/12
            return w.pt(s+r*cos(t),6.07+r*sin(t),out)
        m.tri(w.pt(s,6.07,.16),arc(j,2.07,.16),arc(j+1,2.07,.16),warm("ffd393"))
        for r,R,out,col in [(2.07,2.24,.26,bronze),(2.24,2.56,.35,ivory)]:
            m.quad(arc(j,r,out),arc(j,R,out),arc(j+1,R,out),arc(j+1,r,out),col)
    w.box(s,8.18,.48,.51,.65,stone,.22)


def street(m,w,n):
    pitch = (w.length-.9)/n
    # Limestone podium, corbel table, attic sill and upper lip.
    for z,depth,height,col in [(4.6,.22,.27,stone),(9,.42,.82,stone),
                               (9.82,.74,.26,shadow),(13.8,.76,.36,ivory),
                               (66.5,.7,.55,stone),(68,1.6,.52,ivory),
                               (81.45,.85,.5,stone),(85,1.15,.6,shadow)]:
        if m.detail or z in (13.8,68,85):
            w.box(w.length/2,z,w.length,depth,height,col,.03)
    for j in range(n):
        s = .45+(j+.5)*pitch
        pair = j in (0,n-1)
        count = 2 if pair else 3
        gap = 1.72 if pair else 1.58
        width = gap*count
        if n==5 and j==2:
            portal(m,w,s)
        else:
            w.panel(s,.08,width,4.42,glass("39494d"),.065)
            w.panel(s,3.62,width,.82,bronze,.11)
            if m.detail:
                for k in range(1,count*2):
                    w.panel(s-width/2+k*gap/2,.09,.09,3.5,bronze,.12)
                if n==5 and j<2:
                    w.box(s,3.32,width,1.12,.27,"923f3d",.51)
        if m.detail:
            w.box(s,14.18,width,.18,52.2,ceramic,.01)
            for side in (-1,1):
                w.box(s+side*(width/2+.14),14.2,.23,.34,52.15,ivory,.06)
                w.box(s+side*width*.44,67.05,.48,1,.95,stone,.26)
                w.box(s+side*(width/2+.17),68.52,.33,.62,12.9,stone,.14)
        elif not pair:
            w.panel(s,14.2,width,52.15,ceramic,.045)
        for k in range(count):
            x = s+(k-(count-1)/2)*gap
            if m.detail and k:
                w.box(x-gap/2,14.19,.19,.39,52.16,stone,.09)
            for floor in range(1,19):
                if floor==1 and n==5 and j==2:
                    continue
                crown = 15<=floor<=17
                if floor<3:
                    z,H = ((5.34,3.21) if floor==1 else (10.47,2.91))
                elif floor<15:
                    z,H = 14.47+(floor-3)*4.35,3.04
                elif crown:
                    z,H = 68.94+(floor-15)*4.2,3.13
                else:
                    z,H = 82.36,2.05
                color = room_window(("425361","526677","394958")[(floor+j+2*k)%3],*w.pt(x,z))
                if crown and not pair:
                    # Three facets of the green projecting oriels.
                    l,r = x-gap/2,x+gap/2
                    def point(u,v,out):
                        return w.pt(u,v,out+.56*min(1,(width/2-abs(u-s))/gap))
                    def sheet(u,v,Z,T,out,col):
                        m.quad(point(u,Z,out),point(v,Z,out),point(v,T,out),point(u,T,out),col)
                    if floor==15:
                        sheet(l,r,68.53,81.44,.06,copper)
                        for Z in (68.53,81.44):
                            m.quad(w.pt(l,Z),w.pt(r,Z),point(r,Z,.06),point(l,Z,.06),copper)
                    sheet(l+.12,r-.12,z,z+H,.13,color)
                    if m.detail:
                        sheet(l+.1,r-.1,z+1.5,z+1.61,.18,bronze)
                    continue
                W = gap-.3
                w.panel(x,z,W,H,color,.16)
                if m.detail:
                    w.panel(x,z+H*.5,W,.1,bronze,.21)
                    w.panel(x,z-.12,W+.12,.12,shadow,.19)
                    if 3<=floor<14 and not pair:
                        mid = z+3.65
                        w.panel(x,mid-.37,W,.74,shadow,.155)
                        w.panel(x,mid-.28,W-.16,.56,ceramic,.21)
                        m.quad(*(w.pt(x+u,mid+v,.26) for u,v in
                                 [(0,-.24),(.29,0),(0,.24),(-.29,0)]),ivory)


def build(m):
    m.prism(block,0,9.1,stone,False)
    m.prism(block,9.1,14.2,stone,False)
    m.prism(block,14.2,78.3,buff,False)
    m.cap(well,78.3,"976b60")
    m.sides(block,78.3,block,85.6,buff)
    m.sides(well[::-1],78.3,well[::-1],85.6,stone)
    m.cap(block,85.6,slate,[well])
    for wall in m.walls(well):
        wall.box(wall.length/2,85.6,wall.length,.24,.24,ivory,-.1)
    for p,q,n in [(a,b,11),(h,a,5),(g,h,3),(f,g,5),(e,f,3)]:
        edge = m.wall(p,q)
        edge.box(edge.length/2,85.6,edge.length,.35,.15,ceramic,-.21)
        if m.detail:
            for i in range(n):
                edge.box((i+.5)*edge.length/n,85.6,.52,1.92,.19,plant,-1.22)
    wing = [f,e,(25.83,36.12),(9.96,36.12)]
    m.prism(wing,0,9.1,rear,slate)
    loading = m.wall(wing[2],wing[3])
    for i in range(3):
        x = 2.7+5.2*i
        loading.panel(x,.1,4,4.5,metal("56585a"))
        loading.panel(x,5.5,3.7,2.3,glass("465764"))
    street(m,m.wall(h,a),5)
    street(m,m.wall(a,b),11)
    for p,q,num,start in [(b,c,8,5),(e,f,5,2),(f,g,9,2),(g,h,6,12)]:
        wall = m.wall(p,q)
        for i in range(num):
            x = wall.length*(i+.5)/num
            for level in range(start,19):
                z = 10.55+4.25*(level-2)
                wall.panel(x,z,1.56,2.66,room_window("526372",*wall.pt(x,z)),.08)
                if m.detail:
                    wall.panel(x,z-.16,1.86,.16,ceramic,.12)
    # Raised services deck within the deep roof well.
    deck = [(-7.65,-9.75),(-.1,-9.75),(-.1,-12.45),(20.7,-12.45),
            (20.7,-.75),(17.25,-.75),(17.25,4.45),(-.1,4.45),
            (-.1,1.75),(-7.65,1.75)]
    m.prism(deck,78.3,82.6,stone,"b6afa2")
    m.box(-3.85,-8.35,82.6,4.3,2.8,3.5,plant,bottom=False)
    m.box(19.1,-2.25,82.6,3,2.9,7.8,plant,bottom=False)
    pent = [(23.55,-7.3),(27.05,-7.3),(27.05,-9.15),(30.94,-9.15),
            (30.95,1.85),(23.55,1.85)]
    m.prism(pent,85.6,90.8,ceramic,"bab9ae")
    m.box(7,-4,82.6,8.1,11,3.4,plant,bottom=False)
    for y in (-6.6,-1.4):
        m.column(7,y,86,2.29,.7,metal("7d8382"),12,cap=bronze)
        m.column(7,y,86.7,.55,.25,plant,8)
        if m.detail:
            for i in range(6):
                t = i*pi/3
                m.box(7+1.3*cos(t),y+1.3*sin(t),86.7,1.43,.47,.14,plant,t+.22,bottom=False)
    if m.detail:
        for x,y in [(-4,-3),(14,-8),(14,.5)]:
            m.box(x,y,82.6,4,3.45,2.5,plant,top=slate,bottom=False)
            for i in range(5):
                m.box(x-1.6+i*.8,y,85.1,.18,3,.23,plant,bottom=False)
    for i in range(7):
        m.box(27.3,-6.9+i*1.22,90.8,5.7,.22,.14,plant,bottom=False)
