"""Through loft with a bowed iron escape on Broadway. Local +Y runs to Mercer."""
from art import brick, glass, metal, room_window

F, B = -31.026, 31.033
A, D = -4.527, 4.719
C = .12
PLACE = dict(name="547 Broadway / 118 Mercer Street", group="building",
             at=[-73.99876814, 40.72378858], angle=56.690825,
             view=[C, -30, 14.4, 20.65, 49, -48], frame=350, detail=62,
             replace=[[0, 0, 2, 2]])

iron = metal("24232b")
sash = "342f32"
cream = "d8be99"
red = brick("ad5541")
blue = "243657"
tin = metal("686569")


def escape(m, z, rise):
    def pt(i, h=0):
        t = i / 4
        return C + 3.16*t, F - 1.47 + .97*t*t, z+h

    def rod(a, b, radius=.025):
        m.wire(a, b, radius, iron)

    for i in range(-4, 5):
        x, y, _ = pt(i)
        rod((x,F,z), pt(i), .052)
        rod(pt(i), pt(i, .94), .036)
        if i == 4:
            break
        for h, r in [(0,.062),(.94,.045),(.19,.025)]:
            rod(pt(i,h), pt(i+1,h), r)
        if m.detail:
            for j in range(1,5):
                u = i+j/5
                rod(pt(u), pt(u,.94), .016)
            rod(pt(i,.78), pt(i+1,.78))
            for j in range(4):
                u = i+j/4
                xx, yy, _ = pt(u)
                rod((xx,F,z), (xx,yy,z), .034)
    for i in (-4,4):
        rod(pt(i,.94), (pt(i)[0],F,z+.94),.04)
    # Two stringers straddle the central sash. Rungs meet both rails.
    if rise:
        def stair(x,t):
            return C+x+.98*(1-t), F-.88, z-rise*(1-t)
        for x in (-.65,.04):
            rod(stair(x,0),stair(x,1),.065)
            for t in (0,1):
                p=stair(x,t)
                rod(p,(p[0],F,p[2]),.045)
        for i in range(1,13,1 if m.detail else 2):
            rod(stair(-.65,i/13),stair(.04,i/13),.045)
    else:
        for x in (-.38,.34):
            rod((x,F-1.44,z-1.14),(x,F-1.44,z+1.2),.035)
        for j in range(8):
            h=z-1.12+j*.32
            rod((-.38,F-1.44,h),(.34,F-1.44,h))


def elevation(m, front):
    sign, y = (1,F) if front else (-1,B)
    def trim(x,z,w,h,color,out=.15):
        # Open-backed profile. End the returns at the masonry.
        def pt(u,d,hgt):
            return C+sign*(x+u*w), y-sign*d, z+hgt
        a,b,c,d = [pt(u,out,v) for u,v in ((-.5,0),(.5,0),(.5,h),(-.5,h))]
        e,f,g,l = [pt(u,0,v) for u,v in ((-.5,0),(.5,0),(.5,h),(-.5,h))]
        m.quad(a,b,c,d,color)
        m.quad(b,f,g,c,color)
        m.quad(e,a,d,l,color)
        m.quad(d,c,g,l,color)
        m.quad(e,f,b,a,color)

    def pane(x,z,w,h,color,depth):
        # Separate the reveal, glass and face of the sash.
        trim(x,z,w+.16,h+.16,sash,depth)
        trim(x,z+.08,w,h,color,depth+.035)

    if front:
        for x in (-3.59,3.59):
            trim(x,2.03,.74,21.46,red,.08)
    paint = blue if front else sash
    trim(-.02,.02,6.44,4.72 if front else 4.0,paint,.09)
    for x in (-3.59,3.59):
        trim(x,0,.77,2.03,cream,.21)
        if m.detail:
            for z in (.38,.53,1.92):
                trim(x,z,.8,.085,"efdbb7",.265)
        for z in (2.92,3.84):
            trim(x,z,.76,.18,cream,.16)
    for i,(x,w) in enumerate([(-2.24,1.65),(-.51,1.39),(1.04,1.38),(2.51,1.02)]):
        door = i in (1,3)
        depth = .13 if door else .36
        h = 3.02 if front else 2.55
        pane(x,.53 if i!=3 else 1.14,w,h-(.69 if i!=3 else 1.3),
             glass("475366" if door else "83959d"),depth)
        pane(x,h+.19,w,1.14 if front else .82,glass("586473"),.18)
        if m.detail:
            trim(x,.11,w,.35,paint,depth+.055)
            if door:
                for dx in (-w*.21,w*.21):
                    trim(x+dx,.16,w*.36,.24,"374866",depth+.07)
                trim(x-.32,.89,.055,.55,"c7a975",depth+.09)
            else:
                for dx in (-w/2-.05,w/2+.05):
                    trim(x+dx,0,.11,h,paint,.43)
    sills = [5.22,9.65,13.46,17.14,20.61] if front else [4.49,8.2,11.8,15.31,18.62]
    for k,z in enumerate(sills):
        upper = (sills+[23.48 if front else 21.43])[k+1]
        h = upper-z-.72
        trim(0,z-.53,7.5 if k<2 else 6.54,.42,iron if k<2 else "763a33",.26)
        trim(0,z-.11,7.83 if k<2 else 6.65,.11,iron,.35)
        for j,x in enumerate((-2.11,0,2.11)):
            tint = room_window(("637985","83929a","566977")[(k+j)%3], C+sign*x,y,z)
            pane(x,z+.12,1.58,h-.21,tint,.065)
            if m.detail:
                trim(x,z+h*.54,1.64,.085,sash,.15)
                trim(x,z+.05,1.81,.12,cream,.23)
                if front and (j,k) in ((0,1),(0,3),(1,2)):
                    trim(x+.32,z+h-.53,.68,.43,"ae9e89",.47)
                    trim(x+.32,z+h-.46,.55,.27,"514744",.51)
        if front:
            escape(m,z+.08,0 if not k else sills[k]-sills[k-1])
            if not m.detail:
                for x in (-3.13,-1.055,1.055,3.13):
                    trim(x,z,.29,h+.2,iron if not k else red,.23)
            for x in (-3.59,3.59):
                for t in (.31,.65):
                    trim(x,z+t*h,.75,.19,cream,.14)
                trim(x,z-.45,.72,.52,"b69779",.28)
                if k<2 and m.detail:
                    trim(x,z-.34,.53,.27,iron,.32)
                    trim(x,z-.29,.41,.17,cream,.37)
                    for i in range(-2,3):
                        trim(x+i*.12,z+.07,.12,.32-i*i*.054,cream,.24)
            for x in (-3.13,-1.055,1.055,3.13):
                if m.detail:
                    m.column(C+x,F-.085,z,.19,h+.19,metal("454043") if not k else red,10)
                    if k:
                        for t in (.31,.65):
                            m.column(C+x,F-.085,z+t*h,.212,.18,cream,10)
                    trim(x,z+h-.1,.43,.28,cream if k else iron,.31)
                    trim(x,z+h+.18,.48,.07,sash,.34)
        elif m.detail:
            for x in (-2.11,0,2.11):
                trim(x,z+h,1.89,.16,"bf9779",.21)
    top = 24.4 if front else 22.1
    trim(0,top-.91,7.89,.17,iron,.26)
    trim(0,top-.74,7.94,.52,"41383a",.39)
    trim(0,top-.22,7.99,.22,iron,.72)
    if m.detail:
        for x in (-3.72,-1.25,1.25,3.72):
            trim(x,top-.74,.24,.52,iron,.54)
        for i in range(-10,11):
            trim(i*.34,top-.35,.12,.13,"665750",.6)


def build(m):
    # Absolute footprint coordinates in the rotated city plane.
    skin = brick("895547")
    m.prism([(-3.8866,F),(4.1173,F),(4.1227,A),(1.9967,A),
             (1.9968,-3.95),(-3.881,-3.95)],0,24.4,skin,"746f69")
    m.prism([(-3.881,-3.95),(1.9968,-3.95),(1.9985,D),(4.1246,D),
             (4.13,B),(-3.8739,B)],0,22.1,skin,"89827a")
    for front in (True,False):
        elevation(m,front)
    for z,y0,y1,left,right in [(24.4,F,A,-3.77,4.01),(22.1,D,B,-3.76,4.01),
                               (22.1,-3.95,D,-3.76,1.88)]:
        for x in (left,right):
            m.box(x,(y0+y1)/2,z,.18,y1-y0,.28,"ae9782")
    for i in range(5):
        for j in range(3):
            z=5+i*3.38
            y=-2.65+2.8*j
            m.box(2,y,z,.13,1.45,2.12,room_window("58626a",2,y,z))
            if m.detail:
                m.box(2,y,z-.13,.28,1.68,.13,cream)
    # Modest service housings, vents and a timber deck inside the parapets.
    m.box(-.38,18,22.1,5.6,10,.12,"a98969")
    if m.detail:
        for j in range(19):
            m.box(-.38,13.5+j*.5,22.22,5.55,.035,.02,"79614e")
    for x,y,z,w,d,h in [(-1.86,6.4,22.1,3.3,4,2.15),(1.68,-26,24.4,2.4,3.4,1.43)]:
        m.box(x,y,z,w,d,h,skin)
        m.box(x,y,z+h,w+.23,d+.23,.16,tin)
    for x,y,z in [(2,9,22.1),(-2,-10,24.4),(-2,-12,24.4),(2,26,22.1)]:
        m.box(x,y,z,1.45,1.58,.76,"aea9a0")
        m.column(x,y,z+.76,.57,.1,iron,10)
        if m.detail:
            m.column(x,y,z+.86,.22,.07,tin,8)
            for i in range(5):
                m.box(x,y-.4+i*.2,z+.86,.76,.045,.04,"8e8b83")
