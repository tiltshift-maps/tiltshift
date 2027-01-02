"""115 Waverly. Local positive Y runs back from the stoop."""
from math import cos, sin, pi
from art import ashlar, brick, metal, room_window, glass, leaf, warm

PLACE = dict(name="115 Waverly Place", group="building",
             at=[-73.99916054, 40.73269278], angle=-32.78456,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, -5.6, 6.65, 21.23, 61, 25])

F = -8.991
R = 6.72
stone = ashlar("947665")
trim = "ae9079"
edge = "c2a78c"
shade = "695143"
iron = metal("303331")
sash = "dfcdb4"
back = brick("986858")


def build(m):
    box = m.box
    # The survey sides taper by less than 2 mm over the full depth.
    m.prism([(-2.817,F),(2.820,F),(2.819,R),(-2.819,R)],
            0, 15.10, stone, cap="998e82")
    box(0, (R+8.99)/2, 0, 5.637, 8.99-R, 6.4, back, bottom=False)

    def band(z, h, depth, paint, width=5.63, x=0):
        box(x, F-depth/2, z, width, depth, h, paint)

    def opening(x, y, z, w, h, side, front=False):
        def layer(dx, dz, width, height, out, thick, color):
            box(x+dx, y+side*(out+thick/2), z+dz, width, thick, height, color)
        layer(0, 0, w+.14, h+.06, 0, .045, shade)
        pane = room_window("485659" if front else "506065", x, y, z)
        layer(0, .03, w, h, .045, .035, pane)
        layer(0, h*.5, w, .055, .08, .04, sash)
        layer(0, -.10, w+.29, .12, 0, .195, trim)
        if front:
            layer(0, h+.06, w+.32, .095, 0, .16, trim)
        if m.detail:
            for sign in (-1, 1):
                layer(sign*(w/2+.017), .03, .047, h, .045, .06, sash)
            if front:
                layer(0, .03, .035, h, .08, .025, sash)
                layer(0, h+.155, w+.39, .05, 0, .205, edge)
                layer(0, -.16, w+.14, .06, 0, .115, shade)
                layer(0, h-.02, w, .045, .08, .03, sash)

    band(0, 2.42, .08, ashlar("735a4e"))
    band(2.42, .15, .18, trim)
    for x in (-1.89, -.11, 1.67):
        for z, h in [(6.45,2.06), (9.48,1.76), (12.17,1.50)]:
            opening(x,F,z,.88,h,-1,True)
        if x < 1:
            opening(x,F,3.14,.91,2.73,-1,True)
            opening(x,F-.08,.42,.84,1.46,-1)
        for z in (7.05,10.03,12.73):
            opening(x,R,z,1.01,1.7,1)
        for z in (.56,3.49):
            opening(x,8.99,z,1.17,2.15,1)

    # Deep coved cornice, paired end brackets and shadow line.
    for z,h,d,c in [(14.05,.10,.18,trim),(14.15,.43,.13,shade),
                    (14.58,.13,.36,"57483e"),(14.71,.12,.44,trim),
                    (14.83,.17,.52,shade),(15,.10,.55,metal("514e49"))]:
        band(z,h,d,c)
    for i in range(10):
        x = (i-4.5)*.59
        box(x,F-.225,14.17,.16,.19,.41,trim)
        if m.detail:
            box(x,F-.32,14.37,.20,.12,.19,edge)
            box(x,F-.30,14.22,.11,.10,.12,shade)
    if m.detail:
        for i in range(31):
            box((i-15)*.18,F-.43,14.72,.08,.09,.085,edge)

    # Raised double door with round fanlight and a shallow segmental hood.
    cx = 1.67
    band(2.39,2.56,.10,"302523",1.44,cx)
    for s in (-1,1):
        x = cx+s*.81
        band(2.38,2.57,.26,trim,.18,x)
        band(4.82,.13,.34,edge,.28,x)
        band(5.32,.43,.32,shade,.23,x)
        if m.detail:
            for z,h in [(2.63,.52),(3.38,1.31)]:
                box(cx+s*.34,F-.125,z,.52,.05,h,"55382b")
                box(cx+s*.34,F-.16,z+.07,.39,.025,h-.14,"352823")
            box(x,F-.405,4.16,.155,.29,.27,warm("ffbf72"))
    def arch(z, rx, rise, width, depth, color, fan=False):
        def point(i, r, out):
            t = pi*i/n
            return (cx+(rx+r)*cos(t), F-out, z+(rise+r)*sin(t))
        n = 16 if m.detail else 8
        for i in range(n):
            a,b,c,d = (point(i,0,depth),point(i,width,depth),
                       point(i+1,width,depth),point(i+1,0,depth))
            m.quad(a,b,c,d,color)
            m.quad(c,b,point(i,width,0),point(i+1,width,0),color)
            m.quad(a,d,point(i+1,0,0),point(i,0,0),shade)
            if fan:
                m.tri((cx,F-.10,z),point(i,0,.10),point(i+1,0,.10),glass("473e35"))
    arch(4.95,.72,.64,.18,.26,trim,True)
    arch(5.69,1.03,.31,.10,.46,shade)
    arch(5.79,1.03,.31,.09,.49,edge)
    band(5.69,.12,.39,trim,1.95,cx)
    band(4.89,.06,.19,"54382a",1.4,cx)

    # Stone flight and thin continuous wrought iron handrails.
    landing = F-.86
    box(cx,F-.47,0,1.73,.78,2.39,shade)
    run = .235
    for i in range(12):
        level = (12-i)*2.39/13
        y = landing-(i+.5)*run
        box(cx,y,0,1.71,run,level,stone,bottom=False)
        if m.detail:
            box(cx,y-run/2-.018,level-.055,1.74,.036,.055,trim)
    for s in (-1,1):
        x = cx+s*.80
        for i in range(13):
            y = landing-i*run
            z = (13-i)*2.39/13
            box(x,y,z-.16,.055,.055,1.02,iron)
        a = (x,landing,3.25)
        b = (x,landing-12*run,.86+2.39/13)
        m.beam(a,b,.05,iron,6)
        m.beam(a,(x,F-.19,3.25),.05,iron,6)
        box(x,b[1],0,.145,.145,1.14,iron)
        box(x,b[1],1.14,.21,.21,.09,iron)
        box(x,landing+.24,2.39,.30,.32,.36,"625043")
        box(x,landing+.24,2.75,.39,.40,.44,leaf("46603a"))
    for x in (-2.24,-1.08,.08):
        box(x,F-1.11,0,.95,.58,.66,shade)
        box(x,F-1.11,.66,1.06,.71,.73,leaf("394e35"))
        if m.detail:
            box(x-.15,F-1.09,1.39,.59,.48,.19,leaf("526845"))

    # Terrace, central ribbed roof light and rear service housing.
    for x in (-2.72,2.72):
        box(x,(F+R)/2,15.1,.19,R-F,.34,trim)
    box(0,R-.1,15.1,5.24,.20,.32,shade)
    box(0,-6.49,15.10,5.13,4.58,.08,"b79976")
    for x in (-2.26,2.26):
        box(x,-6.42,15.18,.49,3.96,.40,metal("515049"))
        box(x,-6.42,15.58,.43,3.86,.23,leaf("52633d"))
    box(.38,4.68,15.10,4.25,3.61,2.17,metal("726c60"))
    box(.38,4.68,17.27,4.39,3.73,.13,"b4aa95")
    box(-.87,2.82,15.10,1.03,.11,1.97,metal("42423e"))
    box(0,-.63,15.10,3.51,6.19,.29,metal("514842"))
    n = 32 if m.detail else 16
    def oval(i,k,z):
        a = 2*pi*i/n
        return (1.68*k*cos(a),-.63+2.99*k*sin(a),z)
    for i in range(n):
        a,b = oval(i,1,15.39),oval(i+1,1,15.39)
        c,d = oval(i+1,.76,15.92),oval(i,.76,15.92)
        m.quad(a,b,c,d,metal("77655c"))
        m.tri(d,c,(0,-.63,16.08),glass("504e4e"))
        if m.detail and i%2==0:
            m.wire(a,d,.038,iron)
            m.wire(d,(0,-.63,16.08),.024,iron)
