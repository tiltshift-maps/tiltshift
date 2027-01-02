"""246 Tenth. Local x runs from the avenue toward the gardens."""
from art import brick, glass, metal, room_window, shingle, warm

F, R, W = -15.491, 15.491, 3.774
PLACE = dict(name="246 Tenth Avenue", group="building",
             at=[-74.00321159, 40.74845088], angle=-28.97334,
             frame=320, view=[-13, 0, 9.6, 20.79, 54, 110],
             replace=[[0, 0, 2, 2]])

iron = metal("323238")
trim = metal("49474a")
stone = "99877b"
slate = shingle("4d5059")
side = brick("986353")
front = brick("b96447")
roof = "98928d"


def build(m):
    # Common slab and party walls, then the three irregular upper volumes.
    a, b = (-.47, -W), (1.36, .55)
    c, d = (3.91, -.69), (2.52, -W)
    e, f = (4.51, -1), (6.22, 2.23)
    g, h = (5.36, 2.62), (5.87, W)
    k = (1.36, W)
    m.prism([(F,-W),(R,-W),(R,W),(F,W)], 0, 3.6, "514b47", "aaa59b")
    m.prism([a,d,c,b], 3.6, 12.4, side, roof)
    m.prism([b,c,e,f,g,h,k], 3.6, 15.9, side, "b6ada4")
    main = [(F,-W),a,b,k,(F,W)]
    m.prism(main, 3.6, 12.58, front, False)
    crown = [(F+1.63,-W),a,b,k,(F+1.63,W)]
    m.prism(main, 12.58, 18.6, side, roof, crown)
    # Slate plane on the avenue slope, with a metal cheek on the south edge.
    m.quad((F-.03,W,12.58),(F-.03,-W,12.58),
           (F+1.60,-W,18.6),(F+1.60,W,18.6),slate)
    for y in (-W+.06, W-.06):
        m.beam((F-.04,y,12.52),(F+1.59,y,18.66),.085,trim,6)

    wall = m.wall((F,W),(F,-W))

    def sash(w, s, z, width, height, out=0, color="536572"):
        pane = room_window(color, *w.pt(s,z))
        w.panel(s,z,width,height,iron,out+.035)
        w.panel(s,z+.075,width-.14,height-.15,pane,out+.07)
        if m.detail:
            w.box(s,z+height*.46,width,.07,.065,trim,out+.096)
            for edge in (-1,1):
                w.box(s+edge*(width/2-.036),z,.075,.1,height,trim,out+.055)
        w.box(s,z-.09,width+.14,.2,.09,stone,out+.075)

    for row,z in enumerate((3.9,6.8,9.7)):
        for i,s in enumerate((1.24,3.79,6.26)):
            sash(wall,s,z,1.14,1.88,color=("536674","455968","63747b")[(i+row)%3])
            wall.box(s,z+1.88,1.43,.16,.174,stone,.052)
            if m.detail:
                wall.box(s,z+2.054,1.55,.19,.055,"b69c88",.06)
                if (row,i) in ((0,1),(2,1)):
                    wall.box(s,z,.75,.42,.39,"b3aaa0",.21)
                    wall.panel(s,z+.06,.62,.23,"646260",.443)
                    for j in range(3):
                        wall.panel(s,z+.09+j*.075,.6,.025,"aaa49c",.46)

    def balcony(z, reach, length, tint):
        wall.box(length/2,z,length,reach,.105,tint,reach/2)
        y = W-length+.045
        x = F-reach+.04
        for level in (.98,.22):
            m.wire((x,W,z+level),(x,y,z+level),.032,"333137")
            m.wire((x,y,z+level),(F,y,z+level),.032,"333137")
        n = 13 if m.detail else 4
        for j in range(n+1):
            p = W-.025-(W-.025-y)*j/n
            m.wire((x,p,z+.09),(x,p,z+.98),.022,"353337")
        for j in range(1,5):
            xx = x+(F-x)*j/5
            m.wire((xx,y,z+.09),(xx,y,z+.98),.022,"353337")
        if m.detail:
            for s in (.17,length*.52,length-.14):
                m.beam(wall.pt(s,z-.45),wall.pt(s,z,reach*.88),.036,iron,4)

    for z in (3.61,6.52,9.42):
        balcony(z,.83,2.24,iron)
    wall.box(W,11.98,7.5,.32,.21,trim,.115)
    wall.box(W,12.19,7.52,.44,.37,"39383b",.19)
    wall.box(W,12.56,7.54,.76,.15,trim,.354)
    wall.box(W,12.71,7.54,.83,.09,"797477",.395)
    for j in range(11):
        s = .34+j*.685
        wall.box(s,12.1,.175,.39,.41,trim,.37)
        if m.detail:
            wall.box(s,12.47,.26,.4,.09,"676060",.433)
            wall.box(s,12.15,.13,.17,.18,"575155",.56)

    # Penthouse loggia, broad picture window, and individual peaked dormers.
    wall.box(1.15,12.8,2.26,1.03,2.65,"52494a",-.61)
    sash(wall,1.2,12.94,1.47,2.22,-.095)
    wall.box(4.98,12.8,4.28,1.1,2.03,"776359",-.49)
    for s,width in ((3.74,1.0),(4.98,1.48),(6.22,1.0)):
        sash(wall,s,13.04,width,1.55,.06)
    wall.box(4.98,14.83,4.39,1.04,.15,trim,-.43)
    if m.detail:
        for j in range(25):
            wall.box(2.92+j*.17,14.74,.075,.11,.09,stone,.108)
    balcony(15.37,.87,2.28,trim)
    for j,s in enumerate((1.19,3.81,6.26)):
        base = 15.475 if j==0 else 15.56
        wall.box(s,base,1.46,1.22,17.62-base,"685852",-.59)
        sash(wall,s,base+.1,1.22,17.44-base,.02)
        wall.box(s,17.62,1.62,1.4,.1,trim,-.59)
        left, right = wall.pt(s-.84,17.72,.15),wall.pt(s+.84,17.72,.15)
        tip = wall.pt(s,18.43,.15)
        m.tri(left,right,tip,trim)
        for u,v in ((left,tip),(tip,right)):
            m.quad(u,v,(v[0]+1.63,*v[1:]),(u[0]+1.63,*u[1:]),slate)
            if m.detail:
                m.beam(u,v,.056,"777372",5)
        if m.detail:
            m.tri(wall.pt(s-.53,17.8,.17),wall.pt(s+.53,17.8,.17),
                  wall.pt(s,18.25,.17),"5e5857")

    # Separate residential door and the restaurant's asymmetric display and canopy.
    for s,w in ((.095,.19),(1.64,.24),(5.55,.2),(7.41,.25)):
        wall.box(s,0,w,.33,3.17,iron,.11)
        if m.detail:
            for z in (0,2.98):
                wall.box(s,z,w+.02,.37,.17,trim,.145)
    for s,w in ((.86,1.29),(6.4,1.39)):
        wall.panel(s,.16,w,2.93,iron,.04)
        wall.panel(s,2.43,w-.12,.49,glass("383638"),.076)
        for shift in (-.24,.24):
            wall.panel(s+shift,.56,.405,1.67,glass("34434a"),.078)
        if m.detail:
            wall.box(s+.08,.98,.046,.082,.42,"b9a387",.12)
        wall.box(s,0,w,.51,.16,stone,.244)
    wall.box(3.61,0,3.68,.24,.74,"94867b",.085)
    for j in range(4):
        s = 2.23+j*.92
        wall.panel(s,.74,.91,2.27,glass("40505a"),.106)
        if j<3:
            wall.box(s+.46,.74,.07,.19,2.27,iron,.115)
        if m.detail:
            wall.panel(s,2.31,.85,.048,trim,.14)
            if j<2:
                wall.panel(s,2.05,.21,.18,warm("ffd292"),.15)
    for z,depth,height,paint in ((3.1,.32,.12,trim),(3.22,.28,.27,iron),(3.49,.44,.11,trim)):
        wall.box(W,z,7.54,depth,height,paint,depth/2)
    m.quad(wall.pt(5.42,3.1,.18),wall.pt(5.42,2.71,1.25),
           wall.pt(7.45,2.71,1.25),wall.pt(7.45,3.1,.18),"776b64")
    wall.box(6.435,2.5,2.03,.055,.21,"514846",1.25)
    for s in (5.45,7.42):
        m.wire(wall.pt(s,3.09,.14),wall.pt(s,2.7,1.25),.033,"373336")

    # Angled return facing the garden, and the lower enclosed dining area.
    for start,end,count,levels in ((d,c,2,3),(e,f,2,4),(f,g,1,4),
                                   (g,h,1,4),(a,b,2,2),(b,c,2,1)):
        w = m.wall(start,end)
        for i in range(count):
            for j in range(levels):
                z = 4.12+2.91*j
                if start in (a,b):
                    z += 8.73
                sash(w,(i+.5)*w.length/count,z,min(1,w.length/count*.68),1.56)
    garden = m.wall((R,-W),(R,W))
    for i in range(4):
        garden.panel(3.3+i*1.15,.38,1.02,2.75,glass("566668"),.04)
    m.box(10.61,.32,3.6,7.72,5.6,.16,"d0c9b9")
    for j in range(6):
        m.box(7.46+1.25*j,.32,3.76,1.14,5.3,.055,"ede3cf")
    # Skylight curbs, roof access and grouped mechanical plant.
    for x,y,z,dx,dy in ((-10.3,.84,18.6,1.12,1.1),(-6.52,1.3,18.6,2.72,1.65),
                        (2.81,1.53,15.9,1.16,1.32)):
        m.box(x,y,z,dx,dy,.25,"cec3af")
        m.box(x,y,z+.25,dx-.17,dy-.17,.09,glass("495660"))
        if m.detail:
            m.box(x,y,z+.34,.06,dy-.14,.046,trim)
    m.box(-1.79,2.39,18.6,2.16,1.68,1.12,"867e74",top="c4bdb0")
    for x,y,z in ((-1.02,-2.53,18.6),(-2.25,-2.53,18.6),
                  (4.6,1.32,15.9),(3.93,.08,15.9),(1.9,-2.42,12.4)):
        m.box(x,y,z,1,.98,.64,"bdb8ac")
        m.column(x,y,z+.64,.35,.065,trim,10)
        if m.detail:
            m.column(x,y,z+.705,.12,.04,"aaa392",8)
            for i in range(4):
                m.box(x,y-.501,z+.13+i*.108,.8,.035,.057,"666469")
