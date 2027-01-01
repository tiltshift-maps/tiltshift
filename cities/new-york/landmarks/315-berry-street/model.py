"""Former factory at Berry and South Third. Local west is Berry."""
from art import glass, metal, room_window

PLACE = dict(name="315 Berry Street", at=[-73.96397983, 40.71276822],
             angle=-25.592, group="building", view=[-1, 1, 14, 18.98, 60, 151],
             detail=55, replace=[[0, 0, 3, 3]])

PLAN = [(-13.216,-16.268), (17.921,-16.268), (17.916,-2.162),
        (10.691,-2.162), (10.69,.426), (7.657,.426), (7.653,13.918),
        (10.528,13.918), (10.526,19.206), (-13.227,19.206)]
FRAME = "c5c2ac"
EDGE = "dedac5"
INFILL = "acae9c"
STEEL = metal("444b4b")
SILL = metal("838878")


def build(m):
    m.prism(PLAN, 0, 1.28, "989987", cap=False)
    m.prism(PLAN, 1.28, 25.5, INFILL, cap="b7b4aa")
    walls = list(m.walls(PLAN))

    def sash(w, x, z, width, height, panes, tone):
        w.panel(x, z-.09, width+.18, height+.2, "3d4240", .045)
        w.panel(x, z, width, height, tone, .095)
        if m.detail:
            for k in range(1, panes):
                w.panel(x+width*(k/panes-.5), z, .086 if k%2==0 else .059,
                        height, STEEL, .145)
            for f in (.32, .68):
                w.panel(x, z+height*f, width, .068, STEEL, .15)
            w.box(x, z-.15, width+.26, .31, .105, SILL, .115)
            w.box(x, z+height+.08, width+.25, .26, .11, FRAME, .09)
        elif panes>3:
            w.panel(x, z, .11, height, STEEL, .16)

    def factory(w, start, end, count, front=False):
        pitch = (end-start)/count
        width = pitch-.98
        for j in range(count+1):
            x = start+j*pitch
            if j==0:
                x += .17
            if j==count:
                x -= .17
            w.box(x, 0, .7 if j in (0,count) else .87, .36, 26.35, FRAME, .13)
        for j in range(count):
            x = start+(j+.5)*pitch
            loading = front and j==0
            for i in range(7):
                z = 1.62+3.51*i
                tint = ("55696c","486069","627679","50636b")[(j+3*i+count)%4]
                paint = room_window(tint,*w.pt(x,z))
                if i==0 and loading:
                    left = x-width/2
                    w.panel(left+.95, 0, 1.94, 3.94, STEEL, .12)
                    w.panel(left+.95, 2.55, 1.72, 1.26, glass("36464a"), .17)
                    w.panel(left+.95, 0, .07, 2.54, SILL, .18)
                    sash(w,x+1.06,z,width-2.12,2.22,4,paint)
                else:
                    sash(w,x,z,width,2.22 if not i else 2.02,8 if width>5 else 6,paint)
                if m.detail and i:
                    for sign in (-1,1):
                        a=x+sign*width*.251
                        w.panel(a,z-1.1,width*.456,.62,"919d90",.05)
                        w.panel(a,z-1.1,width*.456,.056,EDGE,.105)
                    if (j*11+i*7+count)%13==2:
                        a=x+.29*width
                        w.box(a,z,.81,.55,.45,"d4d1c1",.32)
                        w.panel(a,z+.085,.65,.28,SILL,.61)
            if m.detail and not loading:
                for k in range(3):
                    a=x+(k-1)*width/3
                    w.panel(a,.29,width*.27,.69,glass("374140"),.065)
                    for dx in (-.28,0,.28):
                        w.panel(a+dx,.29,.044,.69,STEEL,.12)
            if m.detail:
                w.panel(x,25.07,width,.82,INFILL,.22)
                for k in range(5):
                    w.panel(x+(k-2)*width/5,25.2,width*.17,.55,FRAME,.27)

    # The two stairs occupy opposite ends of the public elevations.
    def stair(w, a, b, top, entry):
        x=(a+b)/2
        w.box(x,0,b-a,.42,top-.18,FRAME,.15)
        for i in range(7):
            z=1.6+3.51*i
            if entry and not i:
                w.box(x,0,2.49,.36,3.36,"85877b",.46)
                w.panel(x,0,2.12,3.12,STEEL,.68)
                for dx in (-.48,.48):
                    w.panel(x+dx,.52,.83,1.82,glass("344d54"),.74)
                w.box(x,3.19,2.76,1.02,.18,SILL,.77)
            else:
                w.panel(x,z,1.44,2.32,STEEL,.4)
                w.panel(x,z+.1,1.23,2.11,glass("516467"),.45)
                if m.detail:
                    for k in range(1,5):
                        w.panel(x,z+.1+k*.42,1.23,.055,STEEL,.5)
                    w.panel(x,z+.1,.066,2.11,STEEL,.51)
        for k in range(3 if entry else 1):
            w.panel(x+(k-1 if entry else 0)*1.01,25.58,.74,top-26.46,INFILL,.41)

    factory(walls[9],0,29.58,4,True)
    stair(walls[9],29.58,walls[9].length,30,True)
    stair(walls[8],0,2.89,28.9,False)
    factory(walls[8],2.89,walls[8].length,3)
    factory(walls[0],5.28,walls[0].length,4)
    factory(walls[1],0,walls[1].length,2)
    factory(walls[2],0,walls[2].length,1)
    factory(walls[5],0,walls[5].length,2)

    for i,w in enumerate(walls):
        w.box(w.length/2,25.5,w.length,.38,.86,FRAME,-.12)
        w.box(w.length/2,26.36,w.length+.05,.52,.14,EDGE,-.1)
        if i in (8,9):
            w.box(w.length/2,24.9,w.length,.52,.17,EDGE,.09)

    sw=[(-13.216,-16.268),(-7.95,-16.268),(-7.95,-13.74),
        (-10.62,-13.74),(-10.62,-10.38),(-13.218,-10.38)]
    ne=[(7.653,13.918),(10.528,13.918),(10.526,19.206),(7.65,19.206)]
    for ring,h in ((sw,30),(ne,28.9)):
        m.prism(ring,25.5,h-.17,FRAME,cap=False)
        m.prism(ring,h-.17,h,SILL,cap="888985")
        w=m.wall(ring[0],ring[1])
        w.panel(w.length/2,26.78,1.55,1.01,STEEL,.08)
        if m.detail:
            for i in range(5):
                w.panel(w.length/2,26.8+.2*i,1.54,.064,SILL,.13)

    # Open steelwork at the former tank position.
    m.box(-2,1,25.5,4.5,4.3,.29,SILL)
    m.box(-2,1,25.79,2.7,2.6,1.38,"9b8170",top="ccc1a6")
    for s in (-1,1):
        for t in (-1,1):
            m.box(-2+s*2.14,1+t*2,25.65,.23,.23,4.86,STEEL)
        m.box(-2+s*2.14,1,30.5,.25,4.24,.25,STEEL)
        m.box(-2,1+s*2,30.5,4.27,.25,.25,STEEL)
        if m.detail:
            m.beam((-2+s*2.14,-1,25.8),(-2+s*2.14,3,30.5),.085,STEEL,4)
            m.beam((-4.14,1+s*2,30.5),(.14,1+s*2,25.8),.085,STEEL,4)
    if m.detail:
        for x,y in [(13,-4),(15,-4),(14,-6),(-8,11),(6,-10),(-5,-9)]:
            m.box(x,y,25.5,1.32,1.08,.57,"969a94",top="d3d1c6")
            m.column(x,y,26.07,.35,.1,STEEL,8)
