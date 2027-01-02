"""77 Washington Place. Local south is the street."""
from math import pi, sin, cos
from art import brick, room_window, glass, metal, warm

PLACE = dict(name="77 Washington Place", at=[-73.99967365, 40.73215741],
             angle=-32.843, group="building", replace=[[0, 0, 1.6, 1.6]],
             frame=320, view=[0, -12.9, 7.3, 20.8, 37, 18])

F = -13.83
rose = brick("a55758")
party = brick("975e51")
trim = "e4c69c"
stone = "906e61"
edge = "694e46"
iron = metal("302e34")


def build(m):
    box = m.box
    fine = m.detail
    # The low rear roof and the main block share a break at y=2.38.
    box(0, -5.725, 0, 6.60, 16.21, 17.2, party, top="cac4b6")
    box(0, 8.105, 0, 6.6, 11.45, 5.7, party, top="565557")

    def face(x, z, w, h, paint, out, y=F, sign=-1):
        assert min(w, h, out) > 0
        a, b = x-w/2, x+w/2
        if sign > 0:
            a, b = b, a
        t = y+sign*out
        m.quad((a,t,z), (b,t,z), (b,t,z+h), (a,t,z+h), paint)

    def molding(x, z, w, h, depth, color):
        assert min(w, h, depth) > 0
        box(x, F-depth/2, z, w, depth, h, color)

    face(0, 0, 6.6, 2.38, "80625c", .018)
    face(0, 2.38, 6.6, 14.82, rose, .018)
    for row, (sill, h) in enumerate(((.3,1.54),(3.15,2.52),(7.31,2.05),
                                    (10.86,1.93),(14.19,1.81))):
        for x in (-2.12, 0, 2.12):
            if row == 0 and x < 0:
                continue
            z = 4.41 if x < 0 and row == 1 else sill
            height = sill+h-z
            pane = room_window("537082", x, F, z+height/2)
            face(x, z, 1.09, height, trim, .055)
            face(x, z+.075, .95, height-.15, pane, .072)
            molding(x, z-.11, 1.22, .11, .19, stone)
            face(x, z+height/2-.036, 1, .072, trim, .093)
            if fine:
                for u in (-.16,.16):
                    face(x+u, z+.07, .024, height-.14, trim, .088)
                for j in (1,2,4,5):
                    face(x, z+height*j/6, .96, .022, trim, .091)
            if not row:
                for j in range(-4,5,1 if fine else 2):
                    m.wire((x+j*.12,F-.14,z),(x+j*.12,F-.14,z+h),.018,iron)
                molding(x, z+h, 1.15, .07, .16, iron)
            elif row < 4:
                molding(x, z+height, 1.28, .155, .17, edge)
                molding(x, z+height+.155, 1.46, .084, .26, stone)
                if fine:
                    molding(x, z+height+.239, 1.49, .038, .28, trim)
            if row in (2,3):
                for side in (-1,1):
                    u = x+side*.81
                    molding(u, z, .425, h, .10, trim)
                    if fine:
                        face(u, z+.07, .34, h-.38, "bf9875", .112)
                        for j in range(14):
                            face(u, z+.11+j*.107, .341, .029, "ddbc93", .129)
                        face(u, z+h-.19, .048, .078, edge, .12)
            if row == 4:
                for side in (-1,1):
                    molding(x+side*.76, 14.08, .21, 2.19, .17, trim)
                    if fine:
                        molding(x+side*.76, 16.18, .27, .09, .235, stone)
                molding(x, 16, 1.31, .16, .156, stone)

    for z, w, h, depth, paint in (
            (13.77,6.46,.24,.45,stone),(14.01,6.52,.07,.5,trim),
            (16.27,6.36,.14,.26,trim),(16.41,6.48,.38,.23,edge),
            (16.79,6.54,.18,.65,stone),(16.97,6.58,.11,.71,trim),
            (17.08,6.59,.12,.72,edge)):
        molding(0, z, w, h, depth, paint)
    for j in range(6):
        molding((j-2.5)*1.04, 13.55, .16, .22, .33, edge)
    for j in range(17):
        molding((j-8)*.38, 16.5, .135, .29, .57, "b38d70")

    # Arched hood with recessed warm tympanum and a diamond grille.
    cx = -2.12
    molding(cx, 0, 1.69, 2.78, .105, "282731")
    for side in (-1,1):
        molding(cx+side*.927, 0, .18, 2.78, .25, stone)
        u = cx+side*.39
        face(u, .79, .57, 1.74, glass("3c414b"), .124)
        if fine:
            face(u, .19, .58, .42, iron, .129)
            for i in range(2):
                for j in range(4):
                    for s in (-1,1):
                        x = u+(i-.5)*.28
                        z = .8+j*.43
                        m.wire((x-s*.14,F-.142,z),(x+s*.14,F-.142,z+.43),.019,iron)
    molding(cx, 2.78, 2.23, .16, .35, edge)
    def arc(t, r, d):
        return (cx+r*cos(t), F-d, 2.94+.94*r*sin(t))
    n = 18 if fine else 10
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri((cx,F-.11,2.94),arc(a,.9,.11),arc(b,.9,.11),"d5a374")
        m.quad(arc(a,.9,.3),arc(a,1.07,.3),arc(b,1.07,.3),arc(b,.9,.3),stone)
        m.quad(arc(a,1.07,.3),arc(a,1.07,0),arc(b,1.07,0),arc(b,1.07,.3),edge)
        m.quad(arc(a,.9,.3),arc(b,.9,.3),arc(b,.9,.11),arc(a,.9,.11),edge)
    molding(cx, 3.05, .16, .26, .28, warm("ffbf70"))
    molding(cx, 3.31, .25, .08, .31, iron)

    def fence(x, y, z, length, count):
        for h in (.15, .96):
            box(x,y,z+h,length,.055,.055,iron)
        for i in range(count+1):
            box(x+(i/count-.5)*length,y,z,.035,.039,1.12,iron)
    fence(1.11,F-1.03,0,4.26,28 if fine else 12)
    for x in (-1.02,3.24):
        box(x,F-.515,.96,.06,1.03,.06,iron)
        box(x,F-.515,0,.05,.05,1.1,iron)

    for y, levels in ((2.38,(7.22,10.67,14.14)),(13.83,(.52,3.18))):
        for z in levels:
            for x in (-2,0,2):
                face(x,z,1.31,1.94,edge,.035,y,1)
                face(x,z+.09,1.13,1.76,room_window("4d6672",x,y,z),.061,y,1)
                if fine:
                    face(x,z+.94,1.16,.06,trim,.08,y,1)
                    box(x,y+.09,z-.08,1.42,.18,.08,stone)

    # Terrace, party upstands, stair and lift enclosures, rear service roof.
    for x in (-3.2,3.2):
        box(x,-5.725,17.2,.2,16.21,.48,party,top=trim)
        box(x,8.105,5.7,.2,11.45,.31,party,top="bca899")
        box(x*.95,-13.32,17.68,.43,.9,.35,rose,top=trim)
    box(0,-8.63,17.2,5.91,7.75,.10,"d0bca0")
    fence(0,-12.45,17.3,5.82,16 if fine else 8)
    if fine:
        for j in range(19):
            box(0,-12.1+j*.39,17.3,5.8,.018,.012,"ac947f")
    for x,y,w,d,h in ((-1.72,-2.45,2.46,4.26,2.54),(-1.62,.92,2.6,2.4,3.07)):
        box(x,y,17.2,w,d,h,"b4a595")
        box(x,y,17.2+h,w+.15,d+.15,.14,"ebe5d6",top="a6a29b")
    face(-1.56,17.32,1.02,2.15,iron,.04,-4.58)
    for i in range(3):
        y = -3.72+i*1.43
        box(2.19,y,17.2,1.34,1.21,.96,"8e8780")
        m.column(2.19,y,18.16,.435,.09,iron,12 if fine else 6)
    box(0,13.72,5.7,6.18,.21,.31,stone)
    box(0,10.8,5.7,3.6,2.5,.18,iron)
    box(0,10.8,5.88,3.3,2.22,.06,glass("566976"))
    if fine:
        for x in (-.85,0,.85):
            box(x,10.8,5.94,.06,2.24,.055,iron)
