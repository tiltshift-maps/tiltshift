"""20 West 23rd Street. Local north faces the street."""
from art import brick, metal, room_window

PLACE = dict(name="Daniel LeRoy House", at=[-73.9905923, 40.74167057],
             angle=-29, group="building", frame=320, view=[.55, 14.4, 11.1, 20.96, 64, -145],
             detail=52, replace=[[0, 0, 3, 5]])


def build(m):
    cream, light, recess = "eee6d6", "fff6e4", "b8a992"
    iron, edge = metal("282d35"), metal("42464a")
    side, deck = brick("947563"), "918e85"
    c, front = .55, 14.39
    box = m.box

    # Follow the returns of both tiled roofs, keeping the footprint end lines.
    m.prism([(-3.77,-9.36), (4.89,-9.39), (4.87,-5.35),
             (4.9,5.17), (4.9,front), (-3.8,front), (-3.77,7.15),
             (-3.78,2.64), (-3.82,-6.17)], 0, 18.7, side, deck)
    m.prism([(-3.77,-14.39),(4.87,-14.39),(4.89,-9.39),(-3.77,-9.36)],
            0, 12.3, side, "777875")
    box(2.83,7.95,18.7,4.1,2.58,2.61 if m.detail else 2.7,brick("987563"),top="cec7b7",bottom=False)
    for x in (-3.65,4.76):
        box(x,2.5,18.7,.23,23.7,.48,side,top=cream,bottom=False)
        box(x,-11.89,12.3,.2,5,.31,side,top=recess,bottom=False)
    box(c,-9.22,18.7,8.1,.25,.35,side,top=recess)
    box(c,-14.25,12.3,8.2,.24,.3,side,top=recess)
    # Low roof housings, with folded sheet-metal caps.
    for x,y,w,d,h in [(-1.9,7.7,2,3,.92), (1.3,1.5,2,5,.69),
                      (2.1,-4,1.4,1.7,.53)]:
        box(x,y,18.7,w,d,h,edge,bottom=False)
        box(x,y,18.7+h,w+.1,d+.1,.1,"c6c3b7")
        if m.detail:
            for i in range(4):
                box(x,y+d*(i-1.5)/5,18.81+h,w,.065,.04,"85817b")
    if m.detail:
        box(2.83,7.95,21.31,4.15,2.65,.09,"ded5c3",bottom=False)
        box(1.55,6.61,18.7,.95,.13,2.08,iron)
        for x in (3,3.75):
            box(x,6.6,19.42,.58,.15,.72,edge)
            for i in range(4):
                box(x,6.5,19.5+i*.15,.56,.08,.05,iron)

    for y,levels in [(-14.39,(1.1,5,9)),(-9.38,(13,16.1))]:
        for z in levels:
            for x in (c-2.55,c,c+2.55):
                box(x,y-.04,z,1.13,.15,1.87,room_window("48525a",x,y,z))
                if m.detail:
                    box(x,y-.1,z+.94,1.16,.1,.08,iron)
                    box(x,y-.12,z-.13,1.35,.27,.13,recess)
                    box(x,y-.1,z+1.87,1.35,.19,.19,"715548")

    def face(x,z,w,h,out,paint,start=-.02):
        box(c+x,front+(start+out)/2,z,w,out-start,h,paint)

    face(0,0,8.7,18.7,.05,cream)
    # Paired entrance jambs and two differently divided glazed stories.
    for z,h in [(.19,3.24),(4.68,2.13)]:
        for i in range(6):
            x = (i-2.5)*1.3
            face(x,z,1.32,h,.095,iron)
            face(x,z+.1,1.16,h-.22,.14,room_window("384955",x+c,front,z))
            if m.detail:
                for a in (-.61,.61):
                    face(x+a,z,.066,h,.18,edge)
                if z<1:
                    face(x,.19,1.24,.26,.19,iron)
                    face(x,2.83,1.24,.1,.19,iron)
                    if i in (0,5):
                        face(x-.39,1.02,.055,.74,.24,"b69b67")
        for x in (-4.09,4.09):
            face(x,z,.42,h,.22,light)
        face(0,z+h,8.56,.14,.24,light)
    face(-2.6,.1,.19,3.35,.24,cream)
    face(2.6,.1,.19,3.35,.24,cream)
    face(0,3.63,8.28,.82,.11,"e0d5c0")
    face(0,4.48,8.61,.16,.27,light)
    face(0,7.82,8.68,.17,.28,light)
    if m.detail:
        face(0,7.67,8.64,.15,.17,recess)
        face(0,3.7,8.02,.68,.16,cream)
        face(0,0,8.64,.18,.25,"817a71")

    # Italianate heads with a projecting center tablet and stepped architraves.
    for level,(z,h) in enumerate([(8.09,2.42),(11.94,2.15),(15.31,1.5)]):
        for x in (-2.71,0,2.71):
            face(x,z,1.66,h+.11,.12,recess)
            face(x,z,1.48,h,.16,iron)
            face(x,z+.08,1.32,h-.16,.19,room_window("46505b",c+x,front,z))
            face(x,z-.13,1.94,.15,.39,light)
            face(x,z+h+.16,1.91,.23,.34,cream)
            face(x,z+h+.39,2.05,.105,.46,light)
            if m.detail:
                face(x,z+h*.54,1.46,.094,.24,iron)
                for s in (-1,1):
                    face(x+s*.8,z,.14,h+.17,.245,light)
                    face(x+s*.9,z,.065,h+.24,.19,"d3c6af")
                    face(x+s*.7,z-.26,.18,.14,.3,cream)
                face(x,z+h+.06,1.77,.1,.27,light)
                face(x,z+h+.31,2,.08,.39,"d7cbb5")
                if level!=2:
                    face(x,z+h+.13,.59,.28,.41,light)
                    face(x,z+h+.18,.49,.15,.43,cream)

    # Deep black cornice with paired consoles between bays.
    face(0,17.68,8.7,1.38,.34,iron)
    for z,out,h in [(17.65,.45,.12),(18.78,.61,.21),(19.0,.84,.18)]:
        face(0,z,8.7,h,out,edge)
    for x in (-4,-1.7,-1,1,1.7,4):
        face(x,17.45,.28,1.39,.59,iron)
        if m.detail:
            face(x,17.32,.19,.22,.49,edge)
            face(x,18.19,.31,.61,.74,iron)
            face(x,18.59,.36,.17,.79,edge)
            face(x,18.08,.32,.15,.67,edge)
    if m.detail:
        face(0,18.58,8.7,.09,.45,edge)
        face(0,18.92,8.7,.12,.73,iron)
