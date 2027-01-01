"""North Sixth retail conversion. X runs toward Kent, Y into the block."""
from art import brick, metal, glass, room_window

PLACE = dict(name="60 North 6th Street", at=[-73.96193081, 40.71924573],
             group="building", angle=140.45624, frame=420, view=[0,-11,4.6,20.25,54,-123],
             replace=[[0,0,2,2]], buildingCut=[[(7.1,-14.6),(7.846,-14.6),
                                              (7.838,15.15),(7.1,15.15)]])

F = -15.152
B = 15.151
clay = brick("ad5844")
iron = metal("302d30")
trim = metal("554942")
roof = "d7d4c6"


def build(m):
    box = m.box
    # The two side walls skew slightly across the depth.
    def ends(y):
        t = (y-F)/(B-F)
        return -7.839-.009*t, 7.847-.008*t

    def section(y):
        l,r = ends(y)
        return [(l,y,7.34),(0,y,8.23),(r,y,7.34)]

    m.prism([(-7.839,F),(7.847,F),(7.839,B),(-7.848,B)],-.23,7.34,
            brick("935344"),cap=False)
    for y in (F,B):
        a,b,c = section(y)
        m.tri(a,c,b,clay)
    for i in range(2):
        a,b = section(F)[i:i+2]
        c,d = section(B)[i:i+2]
        m.quad(a,b,d,c,roof)
        m.beam(a,b,.087,trim,6)
        m.beam(c,d,.063,trim,6)

    def surface(x):
        return 8.23-abs(x)*.89/7.843

    for x in (-7.75,7.75):
        box(x,0,7.34,.17,30.30,.23,clay,top=trim)
    if m.detail:
        for i in range(-6,7):
            x=i*1.13
            box(x,0,surface(x)-.02,.044,30.2,.05,"bcbbae")
    # Return brick across the front with openings left in relief.
    def face(l,r,z,h,color,depth=.18):
        box((l+r)/2,F-depth/2,z,r-l,depth,h,color,bottom=False)

    def pane(l,r,z,h,color,depth=.034):
        y=F-depth
        m.quad((l,y,z),(r,y,z),(r,y,z+h),(l,y,z+h),color)

    face(-7.839,7.847,3.42,1.24,clay)
    face(-7.839,7.847,6.31,1.03,clay)
    m.tri((-7.839,F-.18,7.34),(7.847,F-.18,7.34),(0,F-.18,8.23),clay)
    for s in (-1,1):
        m.beam((0,F-.1,8.23),(s*7.84,F-.1,7.34),.125,iron,6)
    face(-.46,.46,6.99,.49,"e6d6bc",.22)
    face(-6,-5.46,0,8.34,brick("924b41"),.32)
    box(-5.73,F-.15,8.34,.62,.42,.1,iron)
    left=-7.839
    for i in range(7):
        x=(i-3)*2.18
        face(left,x-.46,4.66,1.65,clay)
        left=x+.46
        pane(x-.46,x+.46,4.66,1.65,iron)
        pane(x-.389,x+.389,4.73,1.50,room_window("567889",x,F,5.45),.066)
        if m.detail:
            face(x-.49,x+.49,4.59,.07,trim,.235)
            face(x-.51,x+.51,6.31,.13,brick("874537"),.21)
            for z in (5.23,5.73):
                pane(x-.39,x+.39,z,.024,trim,.102)
            pane(x-.012,x+.012,4.73,1.5,trim,.102)
    face(left,7.847,4.66,1.65,clay)

    # Segmental arches, including the bricked-in fifth opening.
    left=-7.839
    for index,(x,w,rise) in enumerate([(-6.58,1.34,.31),(-3.33,2,.34),
                                       (.50,3.94,.32),(4.49,1.94,.35),(6.77,1.07,.44)]):
        l,r=x-w/2,x+w/2
        blind=index==1
        if not blind:
            face(left,l,0,3.42,clay)
            left=r
            pane(l,r,0,3.42,iron)
            tint=room_window("575f60",x,F,.21)
            pane(l+.09,r-.09,.21,3.18,tint,.07)
            face(l,r,2.30,.11,iron,.12)
            if index==2:
                for j in range(1,4):
                    u=l+j*w/4
                    face(u-.04,u+.04,.14,3.24,iron,.116)
                for z in (.62,1.17,1.74,2.83):
                    face(l,r,z,.071,iron,.13)
            if index==3:
                face(x-.055,x+.055,.12,2.2,iron,.13)
            if m.detail and index!=2:
                for u in ([x-.14,x+.14] if index==3 else [r-.23]):
                    face(u-.022,u+.022,.91,.54,metal("dbc194"),.155)
        n=16 if m.detail else 8
        def spring(j,out):
            t=2*j/n-1
            return x+t*(w/2+out*.12),3.42-rise*t*t+out*.205
        for j in range(n):
            a,z=spring(j,0)
            b,h=spring(j+1,0)
            c,k=spring(j+1,1)
            d,g=spring(j,1)
            if not blind:
                m.quad((a,F-.18,z),(b,F-.18,h),(b,F-.18,3.43),(a,F-.18,3.43),clay)
                m.quad((a,F-.03,z),(b,F-.03,h),(b,F-.18,h),(a,F-.18,z),trim)
            y=F-.22
            m.quad((a,y,z),(b,y,h),(c,y,k),(d,y,g),
                   brick(("873f32","c07151","a05039","b46449")[j%4]))
    face(left,7.847,0,3.42,clay)
    if m.detail:
        for x in (-5.68,-2.09,3,5.95):
            face(x-.049,x+.049,1.91,.33,iron,.37)
        for i in range(6):
            x=(i-2.5)*2.18
            face(x-.05,x+.05,4.04,.12,iron,.23)
        for x in (-7.51,-4.05,-3.68,-3.31,-2.94,-2.57,2.99,5.97,7.59):
            face(x-.17,x+.17,.12,.37,brick("893f32"),.213)

    # Landing and inclined steel ramp to the upper storey entrance.
    box(-6.58,F-.94,0,2.03,1.4,.65,iron)
    for y in (F-.31,F-1.57):
        m.quad((-5.58,y,0),(-1.56,y,0),(-1.56,y,.42),(-5.58,y,.65),iron)
        for z in (.56,1.02):
            m.beam((-5.58,y,.65+z),(-1.56,y,.42+z),.036,iron)
        for j in range(5):
            box(-5.58+j*1.005,y,.65-j*.0575,.057,.057,1.02,iron)
    m.quad((-5.58,F-1.57,.65),(-1.56,F-1.57,.42),(-1.56,F-.31,.42),(-5.58,F-.31,.65),trim)

    # Rooflights and mechanical pair on curbs near the music hall wall.
    for x,y in [(4.52,-5.7),(-2.8,-3.8),(-3.94,6.15)]:
        z=surface(x)
        box(x,y,z-.1,1.53,1.19,.34,"91897b")
        box(x,y,z+.24,1.28,.93,.055,glass("718188"))
        if m.detail:
            box(x,y,z+.295,.066,.96,.05,trim)
    for x in (-5.59,-4.29):
        z=surface(x)
        box(x,-10.8,z-.11,1.26,2.69,.37,trim)
        box(x,-10.8,z+.26,1.11,2.38,1.29,metal("bbbdb2"))
        box(x,-12,z+.45,.92,.05,.82,iron)
        if m.detail:
            for j in range(5):
                box(x,-12.04,z+.48+j*.16,.93,.04,.043,"aaa89f")
        for y in (-11.32,-10.28):
            m.column(x,y,z+1.55,.4,.04,iron,10)
            m.column(x,y,z+1.59,.14,.04,"96978f",8)
    for x,y in [(5.85,-9),(-5,-7),(-5.7,-1),(-6,6.2)]:
        m.column(x,y,surface(x)-.06,.21,.51,metal("948c83"),8)
