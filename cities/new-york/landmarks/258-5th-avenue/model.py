"""Fifth Avenue loft, local +X towards the avenue."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="260 Fifth Avenue", at=[-73.98734626, 40.74519121],
             angle=-29.304874, group="building", replace=[[0, 0, 3, 3]],
             frame=320, view=[9, 0, 26, 19.04, 39, -22])

F = 15.329
W = 7.33
stone = ashlar("d6c4ac")
cream = "ead9bd"
buff = brick("dfcfae")
bronze = metal("534945")
shade = "998473"
rim = "c2af96"
deck = "b4b0a7"
flashing = metal("84817b")


def build(m):
    # Low full-depth base. Terminate against the live rear survey wall.
    back = -12.55
    m.prism([(-14.756,-W), (F,-W), (F,W), (-14.745,W), (-14.749,-.69)],
            0, 9.5, brick("bba993"), cap=deck)
    m.box((F+back)/2, 0, 9.5, F-back, 2*W, 15.5, brick("c4b195"), bottom=False)
    # Narrow reveal behind the south corner piers for the lot-line windows.
    ring = [(back,-W), (-12,-W), (-12,-7.21), (14.85,-7.21),
            (14.85,-W), (F,-W), (F,W), (back,W)]
    m.prism(ring, 25, 49.4, brick("ccbc9e"), cap=deck)
    front = m.wall((F,0),(F,W))

    def trim(y,z,w,h,depth,color=cream):
        assert min(w,h,depth)>0
        if (w < .25 or (not m.detail and w < 3 and h < .8)):
            front.panel(y,z,w,h,color,depth)
        else:
            front.box(y,z,w,depth,h,color,depth/2)

    def face(y,z,w,h,color,d):
        assert min(w,h,d)>0
        front.panel(y,z,w,h,color,d)

    trim(0,0,14.64,33.8,.055,stone)
    trim(0,33.8,14.64,15.6,.055,buff)
    # Projecting end bays, with a recessed central triplet.
    for sign in (-1,1):
        trim(sign*5.62,0,3.36,33.65,.18,stone)
        trim(sign*5.62,34,3.36,15.38,.18,buff)
    for z,h,d,col in [(5.12,.22,.46,rim),(9.46,.24,.42,rim),(9.7,.19,.6,cream),
                      (29.62,.18,.39,cream),(32.8,.35,.36,rim),
                      (33.15,.25,.68,cream),(33.4,.28,.96,shade),(33.68,.15,1.04,cream),
                      (37.16,.32,.42,cream),(45.15,.36,.41,rim),
                      (45.51,.21,.67,cream),(49.26,.18,.29,rim)]:
        trim(0,z,14.64,h,d,col)
    for i in range(13):
        y=(i-6)*1.13
        trim(y,32.47,.39,.67,.56,rim)
        trim(y,32.95,.48,.22,.74,cream)
        if m.detail:
            trim(y,32.54,.21,.36,.6,cream)
            for a in (-.38,.38):
                trim(y+a,33,.13,.18,.47,cream)

    # Paired portals and a broad glazed retail opening.
    for y in (-5.62,5.62):
        trim(y,0,2.17,4.37,.23,shade)
        face(y,.09,1.83,4.1,glass("394854"),.265)
        for s in (-1,1):
            trim(y+s*1.22,0,.37,4.52,.38,cream)
            trim(y+s*1.22,0,.48,.51,.46,rim)
            trim(y+s*1.22,4.05,.54,.43,.52,rim)
            if m.detail:
                face(y+s*.44,.17,.76,2.93,room_window("54616a",F,y,1),.3)
                trim(y+s*.1,1,.045,.61,.39,metal("caa26c"))
        trim(y,0,.083,3.24,.33,bronze)
        trim(y,3.19,1.91,.16,.34,bronze)
        trim(y,4.44,3.14,.53,.41,rim)
        trim(y,4.55,.62,.46,.55,cream)
    for i in range(6):
        y=(i-2.5)*1.26
        face(y,.23,1.24,4.77,room_window("48606a",F,y,1),.11)
        trim(y-.63,.18,.065,4.9,.17,bronze)
    trim(3.78,.18,.065,4.9,.17,bronze)
    trim(0,.02,7.71,.22,.22,bronze)
    trim(0,3.82,7.63,.11,.24,bronze)
    trim(0,3.99,7.64,.24,.61,metal("635c50"))
    trim(0,5.56,7.25,3.53,.12,shade)
    for y,w in [(-2.69,1.53),(0,3.69),(2.69,1.53)]:
        face(y,5.68,w,3.23,room_window("617687",F,y,6),.157)
    trim(0,8.26,7.08,.1,.2,cream)
    trim(0,5.45,7.52,.21,.32,cream)
    for y in (-6.76,-4.36,4.36,6.76):
        trim(y,9.1,.55,.53,.45,cream)

    # Sashes, alternating hood mouldings, attic arcade.
    bays = (-5.62,-2.5,0,2.5,5.62)
    levels = [(6,2.57),(10.18,2.87),(14.15,2.87),(18.12,2.87),
              (22.09,2.87),(26.06,2.87),(29.94,2.12),(34.1,2.63),
              (37.67,2.83),(41.95,2.86),(45.9,2.69)]
    for floor,(z,h) in enumerate(levels,2):
        for y in bays:
            outer = abs(y)>4
            if floor==2 and not outer:
                continue
            arch = floor==12 and not outer
            out = .22 if outer else .1
            w = 1.54 if floor<9 else 1.45
            color = room_window("607789",F,y,z)
            if arch:
                front.arch(y,z-.08,w+.25,h+.24,shade,out,10)
                front.arch(y,z,w,h,color,out+.045,10)
                trim(y,z+h-.04,.26,.38,.32,cream)
            else:
                face(y,z-.08,w+.22,h+.23,bronze,out)
                face(y,z,w,h,color,out+.045)
            if m.detail:
                face(y,z+h*.49,w,.073,bronze,out+.08)
                for a in (-1,1):
                    trim(y+a*(w/2+.1),z-.06,.088,h-(.64 if arch else 0),out+.09,rim)
            if floor>=9 or outer:
                trim(y,z-.16,w+.39,.145,out+.19,cream)
            if (outer and 3<=floor<=7) or floor==8:
                for a in (-1,1):
                    u=y+a*1.01
                    trim(u,z,.21,h+.1,out+.14,cream)
                    if m.detail:
                        for j in range(5):
                            face(u,z+.19+j*(h-.4)/4,.116,.123,shade,out+.168)
                if floor in (3,5,7):
                    trim(y,z+h+.13,2.31,.38,.41,rim)
                    trim(y,z+h+.51,2.6,.16,.61,cream)
                    trim(y,z+h+.18,.47,.36,.5,cream)
            if floor==10:
                trim(y,40.94,.66,.58,out+.12,shade)
                trim(y,41.04,.42,.38,out+.21,cream)
        if 3<=floor<=7:
            trim(0,z-.155,7.87,.146,.32,cream)
            if m.detail:
                for j in range(5):
                    face(0,z+.24+j*.61,7.85,.037,rim,.077)
                    for a in (-1,1):
                        face(5.62*a,z+.24+j*.61,3.33,.037,rim,.199)
    for y in (-3.68,-1.25,1.25,3.68):
        trim(y,37.48,.54,7.62,.225,cream)
        trim(y,44.84,.72,.29,.35,rim)
        if m.detail:
            for k in (-1,0,1):
                trim(y+.144*k,37.62,.054,7.19,.268,rim)

    # South wall: three forward files, blind service spine, rear group.
    side = m.wall((0,-7.21),(1,-7.21))
    rear = m.wall((back,0),(back,-1))
    for wall,centres in [(side,(-10.52,-8.14,-5.76,7.15,10.29,12.93)),
                         (rear,(-5.17,-2.6,0,2.6,5.17))]:
        for z,h in levels:
            if z< (26 if wall is side else 10):
                continue
            for u in centres:
                wall.panel(u,z,1.36,h,shade,.026)
                wall.panel(u,z+.09,1.17,h-.19,room_window("536675",*wall.pt(u,z)),.056)
                if m.detail:
                    wall.panel(u,z+h*.5,1.19,.073,bronze,.08)
                    wall.panel(u,z-.06,1.52,.13,cream,.10)

    # Mechanical house on the southern edge and low roof fittings.
    m.box(1,-4.8,49.4,5.2,4.98,6.77,brick("aa907b"),bottom=False)
    m.box(1,-4.75,56.17,5.41,5.13,.23,flashing,top=deck)
    for x in (-1.07,3.07):
        m.box(x,-2.28,52.63,.78,.16,1.64,bronze)
    for x in (-12.41,15.19):
        m.box(x,0,49.4,.24,14.6,.49,rim,bottom=False)
    for x,w,y in [(1.39,27.42,7.16),(-7,10.55,-7.05),(9.45,11.4,-7.05)]:
        m.box(x,y,49.4,w,.23,.43,rim,bottom=False)
    for x,y,w,d in [(-9.44,-3.8,4.34,5.2),(10.5,-3.9,5.7,4.65),(5.7,-4,2.19,2.6)]:
        m.box(x,y,49.4,w,d,.37,flashing,top="d9d4c8",bottom=False)
        if m.detail:
            for j in range(4):
                m.box(x+w*(j-1.5)/5,y,49.77,.075,d-.24,.09,flashing,bottom=False)
    for x,y in [(-10,2),(-7.55,2),(-5.1,2),(6,-1.9)]:
        m.box(x,y,49.4,1.88,1.26,.84,flashing,top="ccc5b6",bottom=False)
        if m.detail:
            m.column(x,y,50.24,.46,.1,bronze,10)
