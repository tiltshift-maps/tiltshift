"""Chelsea Mercantile. Local east is towards Seventh Avenue."""
from math import sin, cos
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Chelsea Mercantile", at=[-73.99549015, 40.74531447],
             group="building", angle=-28.97967, replace=[[0, 0, 6, 6]],
             view=[0, 0, 34, 17.86, 49, -18])

X, Y = 37.93, 29.844
stone = ashlar("d2baa3")
cream = ashlar("e9d6bc")
shadow = "917967"
lip = "efdec8"
iron = metal("494746")
bronze = metal("af8752")
roof = "b4a99c"
white = "e2ded4"


def build(m):
    # The court opens west above a common commercial podium.
    m.box(0, 0, 0, X*2, Y*2, 13.3, stone, top="897d71", bottom=False)
    outline = [(-X,-Y),(X,-Y),(X,Y),(-X,Y),(-X,8.36),(-10.25,8.36),
               (-10.25,5.3),(-.72,5.3),(-.72,2.08),(.57,2.08),
               (1.84,-3.46),(-X,-3.46)]
    m.prism(outline,13.3,47.3,stone,cap=roof)
    # Coping and terraces of the shorter 24th Street wing
    m.prism([(-X,-Y),(14.72,-Y),(14.72,-3.46),(-X,-3.46)],47.3,50.6,stone,cap=roof)
    m.box(-18.475,-11.95,50.6,38.91,16.98,3.3,brick("b89680"),top="c8b8a7",bottom=False)
    main = [(14.72,-Y),(X,-Y),(X,Y),(-X,Y)] + outline[4:9] + [(14.72,2.08)]
    m.prism(main,47.3,66.2,stone,cap=roof)
    # Penthouse steps above the long northern elevation
    north = [(-X,8.36),(-10.25,8.36),(-10.25,5.3),(-.72,5.3),
             (-.72,2.08),(7.92,2.08),(7.92,13.2),(10.65,13.2),
             (10.65,15.74),(15.43,15.74),(15.43,27.08),(7,27.08),
             (7,26.05),(-10.25,26.05),(-10.25,25.74),(-30.77,25.74),
             (-30.77,26.27),(-X,26.27)]
    m.prism(north,66.2,70.4,brick("ba927c"),cap=roof)
    m.prism([(-27.56,8.36)]+north[1:14]+[(-10.25,23.8),(-24.32,23.8),
             (-24.32,16.96),(-27.56,16.96)],70.4,73.5,cream,cap=white)
    m.prism([(7.92,2.08),(14.72,2.08),(14.72,5.34),(20.24,5.34),
             (20.24,15.74),(10.65,15.74),(10.65,13.2),(7.92,13.2)],
            66.2,69.8,stone,cap=roof)
    m.box(17.48,10.54,69.8,5.52,10.4,3.1,cream,top=white,bottom=False)
    m.box(12.32,-15.2,50.6,3.75,10.34,18.5,stone,top=white,bottom=False)

    def lofts(a,b,n,top=66.2,avenue=False):
        w=m.wall(a,b)
        length=w.length
        pitch=length/n
        tall=top>60
        rows=14 if tall else 10
        step=(top-10.9)/rows
        belt=10.2+(rows-2)*step
        for z,h,d,t in [(9.92,.64,.66,cream),(belt,.56,.88,cream),(top-.55,.55,.49,lip)]:
            if m.detail or z==belt:
                w.box(length/2,z,length,d,h,t)
            else:
                w.panel(length/2,z,length,h,t,.17)
            if m.detail:
                w.box(length/2,z-.19,length,.46,.19,shadow)
                w.box(length/2,z+h,length,.78,.13,lip)
        for j in range(n):
            s=(j+.5)*pitch
            end=j in (0,n-1)
            narrow=end and not avenue
            width=pitch*(.61 if end else .755)
            entrance=avenue and j==n//2
            # Double-height store surrounds with a distinct metal spandrel.
            w.panel(s,.25,pitch-.98,9.25,iron,.06)
            w.panel(s,.36,pitch-1.31,4.58,glass("44535a"),.105)
            w.panel(s,6.36,width,2.99,room_window("657274",*w.pt(s,6.36)),.11)
            if m.detail:
                for k in (-1,0,1):
                    w.panel(s+k*width/4,6.36,.12,2.99,iron,.17)
                    if not entrance:
                        w.panel(s+k*(pitch-1.34)/4,.36,.11,4.58,iron,.17)
                for z in (5.14,5.92):
                    w.box(s,z,pitch-1,.4,.15,iron)
                w.box(s,9.5,pitch-.82,.55,.22,cream)
            if entrance:
                w.box(s,0,5.7,.72,4.37,bronze)
                for k in (-1,0,1):
                    w.panel(s+k*1.72,.09,1.53,3.47,glass("343837"),.41)
                w.box(s,4.48,9.5,4.85,.53,iron,2.32)
                w.box(s,5.01,9.3,4.61,.13,bronze,2.32)
                if m.detail:
                    for k in (-1,1):
                        m.beam(w.pt(s+k*3.8,5.14,4.4),w.pt(s+k*3.8,8.8),.09,bronze)
            elif end and tall:
                w.box(s,4.29,pitch-.42,2.06,.39,iron,.93)
                w.box(s,5.72,pitch-.52,1.19,.46,cream,.51)
                for k in range(9):
                    w.panel(s+(k-4)*(pitch-.8)/8,6.18,.085,.88,iron,.97)
                w.box(s,7.06,pitch-.7,.12,.12,iron,.97)
            if m.detail:
                for k in (-1,1):
                    w.box(s+k*(pitch/2-.31),.02,.58,.45,1.25,shadow)
                    w.box(s+k*(pitch/2-.31),9.21,.6,.59,.5,cream)
                w.box(s,top-1.02,width+.39,.39,.21,cream)
            # Deep vertical pier shadows, paired corner lights and four-light loft windows.
            for i in range(rows):
                z=10.96+i*step
                h=step*.657
                paint=room_window(("52646a","657678","566970")[(j+3*i+i//2)%3],*w.pt(s,z))
                w.panel(s,z,width,h,paint,.09)
                if narrow:
                    w.panel(s,z,.47,h,stone,.15)
                if m.detail:
                    w.panel(s,z+h,width,.17,shadow,.08)
                    w.panel(s,z-.19,width+.13,.19,cream,.13)
                    cuts=(-.25,.25) if narrow else ((-.166,.166) if end else (-.25,0,.25))
                    for k in cuts:
                        w.panel(s+width*k,z,.105,h,iron,.14)
                    w.panel(s,z+h*.71,width,.085,iron,.125)
                    if i<rows-3:
                        w.panel(s,z+h+.33,width-.18,.28,"bea38d",.06)
            if m.detail:
                for k in (-1,1):
                    w.box(s+k*(width/2+.16),10.7,.21,.34,belt-10.94,stone)
                    w.box(s+k*(width/2+.17),top-1.43,.33,.51,.65,cream)
                for k in range(10):
                    w.panel(s+(k-4.5)*pitch/10,9.69,.23,.23,lip,.28)

    lofts((X,-Y),(X,Y),9,avenue=True)
    lofts((X,Y),(-X,Y),12)
    lofts((-X,-Y),(14.72,-Y),8,50.6)
    lofts((14.72,-Y),(X,-Y),4)

    def secondary(a,b,n,low,high,rows):
        w=m.wall(a,b)
        pitch=w.length/n
        step=(high-low)/rows
        for i in range(rows):
            for j in range(n):
                s=(j+.5)*pitch
                z=low+(i+.19)*step
                w.panel(s,z,pitch*.62,step*.61,room_window("5c6869",*w.pt(s,z)),.065)
                if m.detail:
                    w.panel(s,z,.12,step*.61,iron,.13)
                    w.panel(s,z-.16,pitch*.68,.16,cream,.11)

    secondary((-X,-3.46),(-X,-Y),5,19,50,8)
    secondary((-X,Y),(-X,8.36),4,19,66,12)
    secondary((1,-3.46),(-X,-3.46),8,13.5,53.6,10)
    secondary((-X,8.36),(-10.25,8.36),6,13.5,70,14)
    secondary((-10.25,5.3),(-.72,5.3),2,13.5,73,15)
    secondary((14.72,-3.46),(1.22,-3.46),3,47.3,50.6,1)
    secondary((-.72,2.08),(7.92,2.08),2,47.3,73,7)
    secondary((7,26.05),(-10.25,26.05),4,66.2,73.5,2)
    secondary((-10.25,25.74),(-30.77,25.74),5,66.2,70.4,1)
    secondary((15.43,27.08),(7,27.08),2,66.2,73.5,2)
    secondary((-X,-20.44),(.98,-20.44),10,50.6,53.9,1)
    secondary((14.72,2.08),(14.72,-Y),6,51,65.9,4)

    for x,y,w,d,z,h in [(-27.6,-12.9,9.8,3.1,53.9,57.2),(-13.4,-12.8,12.7,3.2,53.9,57.2),
                        (-.78,-11.4,3.4,5.55,53.9,57.3),(-19.1,14.5,5,3.1,73.5,76.3),
                        (-10.9,14.7,5.9,3,73.5,76.4),(-7.95,20,5.9,2.9,73.5,76.4),
                        (.98,14.8,9.7,2.95,73.5,76.6),(20.45,-.44,8,6.5,66.2,69.9),
                        (31.7,-24.2,5,3,66.2,69.4),(23.25,-13.66,3,5.8,66.2,69.3)]:
        m.box(x,y,z,w,d,h-z,cream,top=white,bottom=False)
        if m.detail:
            m.box(x,y,h,1.62,1.55,.25,iron,top=glass("72868e"),bottom=False)
    # Western tank and plant enclosure
    m.box(-32.74,12.66,70.4,10.38,8.6,3.6,stone,top=white,bottom=False)
    m.column(-32.74,12.66,74,2.04,3.05,"926c51",12,cap=False)
    m.column(-32.74,12.66,77.05,2.04,.85,metal("98775f"),12,upper=.14)
    if m.detail:
        for z in (74.25,75.49,76.74):
            m.column(-32.74,12.66,z,2.09,.09,iron,12)
    # Deck with three linked pyramidal shade roofs and north mechanical plant
    for x,y,w,d in [(X-.18,0,.36,2*Y),(26.15,-Y+.18,22.83,.36),(0,Y-.18,75.12,.36)]:
        m.box(x,y,66.2,w,d,.72,cream,bottom=False)
    for y in (6.8,13.2,19.6):
        m.box(28.5,y,66.2,8.6,5.9,2.4,metal("7a8181"),top="bfc6c9",bottom=False)
        for x in (26.5,30.5):
            m.box(x,y,68.6,3.35,4.9,.42,iron,bottom=False)
            if m.detail:
                for k in range(6):
                    m.box(x,y+(k-2.5)*.76,69.02,3.24,.13,.09,white,bottom=False)
    a=.82
    for j in (-1,0,1):
        x,y=30+j*4.9*cos(a),-13+j*4.9*sin(a)
        for u in (-2.07,2.07):
            for v in (-2.07,2.07):
                m.box(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),66.2,.19,.19,3.1,iron,a,bottom=False)
        m.box(x,y,69.3,4.84,4.84,.21,iron,a,bottom=False)
        m.column(x,y,69.51,3.42,1.53,metal("85969f"),4,upper=.09,phase=a+.785398)
