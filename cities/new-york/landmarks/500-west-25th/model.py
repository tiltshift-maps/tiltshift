"""The Emerson. Station coordinates run from the southwest corner to Tenth."""
from art import metal, glass, room_window, brass

W = 23.13
SW, SE = (-11.6045, -6.0031), (11.6885, -5.9475)
NW, NE = (-11.5964, 5.9761), (11.5337, 6.0018)
PLACE = dict(name="The Emerson", group="building", at=[-74.00359742, 40.74897965],
             angle=-29, view=[0, 0, 21, 19.39, 60, -101],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[SW, (-11.05, -6), (-11.05, 5.10), (-11.597, 5.10)]])

stone = "dfd6c8"
shade = "b2a698"
bronze = metal("635449")
frame = metal("30373a")
rim = brass("ae8960")
tones = ("507080", "435e6c", "587888", "395561")


def xy(x, y):
    u, v = x/W, y/12
    return tuple((a*(1-u)+b*u)*(1-v)+(c*(1-u)+d*u)*v
                 for a, b, c, d in zip(SW, SE, NW, NE))


def build(m):
    def block(a, b, c, d, z, t, color, roof=None):
        m.prism([xy(a,c), xy(b,c), xy(b,d), xy(a,d)], z, t, color,
                cap=roof, bottom=z > 0)

    def wall(a,b,c,d):
        return m.wall(xy(a,b), xy(c,d))

    def pane(w, s, z, width, height, key):
        paint = room_window(tones[key % 4], *w.pt(s,z))
        w.panel(s,z,width,height,paint,.045)
        if m.detail:
            w.box(s-width*.21,z,.083,.09,height,frame,.085)
            w.panel(s-width*.355,z+height-.36,width*.29,.06,frame,.09)

    # Recessed glass line with a limestone screen on 25th.
    block(4.42,22.68,.32,11.47,0,41.12,frame)
    block(4.42,22.68,0,.32,0,41.12,"b5aea5")
    block(22.68,W,0,.65,0,41.12,stone)
    block(22.68,W,11.35,12,0,41.12,stone)
    north = wall(22.68,11.47,4.42,11.47)
    east = wall(22.68,.65,22.68,11.35)
    west = wall(4.42,11.47,4.42,.32)
    # The corner shop and bronze-framed residential portal.
    block(0,4.42,0,11.47,0,5.12,shade)
    shop = wall(22.68,11.47,0,11.47)
    for j in range(5):
        s = 1.98+j*4.58
        shop.panel(s,.10,3.89,5.0,frame,.04)
        for k in (-1,0,1):
            shop.panel(s+k*1.2,.16,1.12,3.18,glass("364e58" if j<4 else "806b55"),.09)
            shop.panel(s+k*1.2,3.44,1.12,1.5,glass("526671"),.09)
        if j in (1,4):
            shop.box(s,3.34,3.63,1.18,.22,rim,.57)
            for k in (-1,1):
                shop.box(s+k*1.66,0,.17,.48,3.34,bronze,.29)
                if m.detail:
                    shop.box(s+k*.49,1.05,.05,.11,1.04,rim,.14)
    for j in range(6):
        x = min(22.68,j*4.58+.33)
        block(x-.33,min(22.68,x+.33),11.47,12,0,5.12,stone)
    for j in range(6):
        east.panel((j+.5)*east.length/6,.12,1.69,5.27,glass("38525c"),.065)
    east.panel(east.length/2,3.35,east.length,.14,bronze,.13)

    # West terraces float between two deeper, stone-framed sections.
    for i in range(9):
        z = 5.12+i*4
        deep = i == 0 or i >= 6
        start = 0 if deep or i == 1 else 4.42
        block(start,22.68,11.47,12,z,z+.7,stone)
        for j in range(4):
            a = 4.42+4.565*j
            # Asymmetric splay on the western reveal of every opening.
            b = a+4.565
            ring = [xy(a,11.47),xy(a+1.44,11.47),xy(a+.53,12),xy(a,12)]
            m.prism(ring,z+.7,z+4,stone)
            block(b-.53,b,11.47,12,z+.7,z+4,stone)
            pane(north,22.68-a-2.735,z+.79,2.46,3.12,3*i+j)
            if m.detail:
                reveal = wall(a+.53,12,a+1.44,11.47)
                for h in (1.5,2.35,3.2):
                    reveal.panel(reveal.length/2,z+h,reveal.length,.023,shade,.02)
                north.box(22.68-a-2.735,z+.7,2.58,.48,.066,bronze,.25)
            else:
                s = 22.68-a-2.735
                m.quad(*(north.pt(s+dx,z+.766,out) for dx,out in
                         [(-1.29,.49),(1.29,.49),(1.29,.01),(-1.29,.01)]), bronze)
                north.panel(s,z+.7,2.58,.066,bronze,.49)
        for j in range(5):
            if not deep and not j:
                continue
            joint = wall(W,12,0,12)
            s = .49 if j==4 else W-(4.42+j*4.565)
            joint.panel(s,z+.88,.10,2.95,bronze,.035)
            if m.detail:
                joint.panel(s,z+.94,.045,2.84,"ffdf9d",.068)
        # Three groups of windows behind continuous bronze sun fins.
        for j in range(3):
            span = east.length/3
            s = (j+.5)*span
            east.panel(s,z+.52,span-.16,3.35,
                       room_window(tones[(j+i)%4], *east.pt(s,z+.52)),.06)
            if m.detail:
                for k in (-1,1):
                    east.panel(s+k*span/4,z+.52,.058,3.35,frame,.106)
        east.panel(east.length/2,z,east.length,.43,metal("263e50"),.085)
        for j in range(3):
            pane(west,(j+.5)*west.length/3,z+.45,3.28,3.45,i+j)
        if deep:
            block(0,4.42,0,11.47,z,z+.7,shade,"948e87")
            block(0,.66,0,.87,z+.7,z+4,stone)
            block(0,.66,11.14,12,z+.7,z+4,stone)
            block(3.96,4.42,11.47,12,z+.7,z+4,stone)
            block(.66,4.42,0,.30,z+.7,z+4,"bbb4ab")
            block(.23,.45,.87,11.14,z+.7,z+1.68,bronze)
            block(.66,3.96,11.54,11.75,z+.7,z+1.68,bronze)
        else:
            edge = 0 if i==1 else 1.12
            back = 11.47 if i==1 else 10.88
            block(edge,4.42,.3,back,z,z+.42,bronze,"978f83")
            for r in (wall(edge+.1,back-.1,edge+.1,.4),
                      wall(4.42,back-.1,edge+.1,back-.1),
                      wall(edge+.1,.4,4.42,.4)):
                count = round(r.length/.29)
                r.box(r.length/2,z+1.4,r.length,.08,.08,frame)
                for k in range(count+1):
                    # Flat pickets preserve the shadow density at the switch.
                    s = k*r.length/count
                    if m.detail:
                        r.box(s,z+.42,.054,.054,.98,frame)
                    else:
                        r.panel(s,z+.42,.054,.98,frame,0)
    for j in range(10):
        east.box(j*east.length/9,0,.113,.36,41.12,bronze,.26)
        if m.detail:
            east.panel(j*east.length/9,.08,.084,40.96,rim,.466)

    # Flush crown, recessed roof walk and central mechanical enclosure.
    block(0,W,0,12,41.12,41.48,stone,"c1b9ad")
    for a,b,c,d in [(0,W,0,.27),(0,W,11.73,12),(0,.27,.27,11.73),(W-.27,W,.27,11.73)]:
        block(a,b,c,d,41.48,42.06,stone)
    block(4.2,17.35,1.1,8.45,41.48,42.48,frame,"555957")
    block(14.9,17.35,1.1,8.45,42.48,44.02,"968f85","c5c3bc")
    block(7.3,13.35,5.2,7.5,42.48,43.65,"bcb8ad","ebe5d8")
    for x,y in [(5.6,6.7),(5.6,4.4),(5.6,2.3),(8,3),(10.3,3),(12.6,3)]:
        block(x-.92,x+.92,y-.91,y+.91,42.48,43.48,metal("959c98"))
        if m.detail:
            m.column(*xy(x,y),43.48,.72,.09,frame,12)
            m.column(*xy(x,y),43.57,.23,.06,"aaa99f",8)
        else:
            m.column(*xy(x,y),43.48,.72,.09,frame,6)
    for j in range(9):
        block(2+j*2,3.47+j*2,10.85,11.51,41.48,41.88,bronze,"686548")
    for j in range(4):
        block(18.6,21.5,2+j*1.88,3.58+j*1.88,41.48,41.79,"a99f90","e3d7bd")
