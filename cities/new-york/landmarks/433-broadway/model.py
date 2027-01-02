"""Broadway and Howard. Local east points across Broadway."""
from art import glass, metal, room_window

PLACE = dict(name="433 Broadway", at=[-74.00157224, 40.72023602],
             angle=-32.92594, group="building", replace=[[0, 0, 4, 4]],
             view=[4, -3, 15, 18.94, 53, -17])

white = "eeeae1"
edge = metal("d0d7db")
shade = metal("566371")
base = "454a50"
roof = "b4aa9d"


def frontage(m, wall, n, broadway):
    length = wall.length
    step = (length-.46)/n
    width = step-.42
    assert width > 2.6
    mid = length/2
    # End piers are inset from the party lines.
    for j in range(n+1):
        s = .23+j*step
        wall.box(s, 0, .42, .32, 27.48, white, .14)
        if m.detail:
            for dx in (-.15, .15):
                wall.box(s+dx, .46, .08, .10, 22.3, edge, .34)
            wall.box(s, 0, .44, .4, .46, base, .19)

    for row, (z, high) in enumerate(zip((0,5.1,9.85,14.24,18.63,23.02),
                                        (5.1,9.85,14.24,18.63,23.02,27.48))):
        h = high-z-.8
        wall.box(mid, high-.8, length, .49, .8, "e0e1df", .2)
        wall.box(mid, high-.12, length, .63, .13, edge, .26)
        if m.detail:
            wall.panel(mid, high-.18, length, .06, shade, .455)
            for j in range(1,n):
                wall.panel(.23+j*step, high-.8, .026, .6, shade, .46)
        for j in range(n):
            s = .23+(j+.5)*step
            tint = ("587586","638498","537485","72909c")[(j*3+row*row+row//2)%4]
            pane = room_window(tint if row else "364f59", *wall.pt(s,z))
            wall.panel(s, z, width+.02, h, pane, .045)
            if row:
                # Alternating narrow sidelights and low operable lights.
                mull = s+(.19 if j%2==0 else -.19)*width
                wall.panel(s,z+.83,width,.083,white,.103)
                if m.detail:
                    wall.box(mull,z,.115,.22,h,white,.145)
                    wall.box(s,z,width,.22,.09,edge,.16)
                    wall.panel(s,z+h-.09,width,.09,shade,.08)
                    side = s+(.345 if j%2==0 else -.345)*width
                    wall.panel(side,z+.77,.31*width,.06,base,.09)
                    wall.panel(side,z+.095,.31*width,.055,base,.09)
                    wall.panel(mull+(.09 if j%2==0 else -.09),z+.14,.055,.63,base,.09)
                else:
                    wall.panel(mull,z,.12,h,white,.14)
            else:
                door = j%2==1 if broadway else j<2
                wall.box(s,h-.68,width,.21,.68,shade,.14)
                wall.panel(s,2.64,width,.085,white,.13)
                if door:
                    for dx in (-.99,0,.99):
                        wall.box(s+dx,0,.09,.13,2.64,edge,.15)
                    if m.detail:
                        for dx in (-.13,.13):
                            wall.box(s+dx,.87,.04,.09,.64,white,.18)
                        wall.box(s,0,2.05,.46,.085,edge,.255)
                else:
                    wall.box(s,0,width,.33,.46,base,.18)
                if m.detail:
                    for k in range(6):
                        wall.panel(s,h-.61+k*.105,width,.027,edge,.258)
    if not broadway:
        wall.box(.23+step,3.22,step*2,.99,.13,edge,.53)
    # Raised segmented sunshade, with brackets in the joints.
    wall.box(mid,27.48,length,.38,.82,"cdd3da",.16)
    cuts = [0]+[.23+step*j for j in range(1,n,2)] + [length]
    for a,b in zip(cuts,cuts[1:]):
        wall.box((a+b)/2,28.53,b-a-.18,1.87,.13,white,.835)
        if m.detail:
            wall.box((a+b)/2,28.48,b-a-.22,1.42,.05,metal("92b8d5"),.99)
    for s in cuts[1:-1]+[.27,length-.27]:
        wall.box(s,28.26,.14,1.63,.29,edge,.69)
        if m.detail:
            m.beam(wall.pt(s,27.92,.28),wall.pt(s,28.46,1.48),.07,white,6)


def build(m):
    sw,se,ne = (-14.762,-11.136),(14.784,-11.136),(14.778,11.213)
    re = (3.18,11.216)
    elbow = (3.18,3.53)
    west = (-14.781,3.53)
    m.prism([sw,se,ne,re,(-14.784,11.218),(-14.79,8.88),west],
            0,8.2,"ada79f",cap="716e69")
    m.prism([sw,se,ne,re,elbow,west],8.2,28.3,"bcbab4",cap=roof)
    frontage(m,m.wall(sw,se),8,False)
    frontage(m,m.wall(se,ne),6,True)
    m.box(15.54,-11.9,28.53,1.5,1.5,.13,white)
    m.box(14.93,-11.3,27.88,.28,.28,.65,edge)
    # Recessed seventh storey wraps the back court.
    upper = [(-14.77,-5.94),(3.07,-5.94),(3.07,-4.72),(8.1,-4.72),
             (8.1,11.214),re,elbow,west]
    m.prism(upper,28.3,31.8,"c4c1bb",cap="aca79d")
    for i,w in enumerate(m.walls(upper)):
        if i in (4,7,1):
            continue
        count = round(w.length/2.6)
        span = w.length/count
        assert span > 1
        for j in range(count):
            s = (j+.5)*span
            w.panel(s,28.51,span-.21,2.77,room_window("506c7c",*w.pt(s,28.51)))
            if m.detail:
                w.panel(s,30.71,span-.21,.08,edge,.069)
        w.box(w.length/2,31.58,w.length,.19,.25,white)
    for w in (m.wall(elbow,west),m.wall(re,elbow)):
        for k in range(4):
            w.row(round(w.length/3),10.3+4.39*k,2.85,1.94,
                  lambda s: room_window("536976",*w.pt(s,10.3+4.39*k)))
    # Elevator head and equipment grouped around the well.
    m.box(-9.04,-1.43,31.8,4.16,5.89,4.37,"cac6bd",top="dad7cb")
    m.box(-9.04,-1.43,36.17,4.34,6.06,.23,edge)
    for x,y,dx,dy in [(-3,1.67,4.8,1.55),(-2,-1.26,2.55,2.16),
                      (5.57,4.54,2.37,5.35),(-5.35,-2.79,1.25,2.15)]:
        m.box(x,y,31.8,dx,dy,.27,base)
        m.box(x,y,32.07,dx-.16,dy-.16,1.05,shade,top=edge)
        if m.detail:
            for j in (-1,1):
                cx,cy=x+j*dx*.23*(dx>dy),y+j*dy*.23*(dy>dx)
                m.column(cx,cy,33.12,.37,.09,base,12)
                m.column(cx,cy,33.21,.12,.05,edge,8)
            for k in range(4):
                m.box(x,y-dy/2+.07,32.19+k*.2,dx-.3,.07,.045,edge)
    for x,y in ((11,9),(12,9),(11,7.9),(12,7.9),(-3,-8),(1,-8)):
        m.box(x,y,28.3,.72,.72,.21,shade)
        m.column(x,y,28.51,.23,.53,edge,8)
        if m.detail:
            m.column(x,y,29.04,.31,.09,shade,8)
