"""The two iron fronts of the Greene Street condominium."""
from math import hypot, atan2, sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="32–34 Greene Street", at=[-74.00224272, 40.72124931],
             angle=-122.8463, group="building", replace=[[0, 0, 1.6, 1.6]],
             view=[0, -12, 13, 20.28, 28, 154], detail=52, frame=400)

ivory, sun, putty = "e9dcc6", "fff4dd", "bcaa92"
sash, iron = "a48b70", metal("414347")
F = -13.513


def build(m):
    fine = m.detail
    wall = brick("a57460")
    plan = [(-7.38,F),(7.498,F),(7.509,13.037),(.131,13.035),
            (.128,13.961),(-7.372,13.964),(-7.381,5.01),(-7.381,-.718)]
    # Follow the actual lower end wall of command 82, then return above it.
    notch = [(-7.379,-6.638),(-6.682,-6.638),(-6.67,-12.879),(-7.38,-12.879)]
    m.prism(plan+notch, 0, 21.8, wall, cap=False)
    m.prism(plan, 21.8, 24.69, wall, cap="c4bbb0")
    m.cap(notch[::-1],21.8,wall)

    def plate(x, out, z, w, h, color, y=F):
        assert min(w,h) > 0
        a,b=x-w/2,x+w/2
        v=y-out
        m.quad((a,v,z),(b,v,z),(b,v,z+h),(a,v,z+h),color)

    def relief(x,z,w,h,d,color):
        assert min(w,h,d)>0
        m.box(x,F-(d+.025)/2,z,w,d-.025,h,color)

    def arch(x,z,r,rise,depth,color,band=0):
        # Filled fan or raised archivolt with soffit.
        n=10 if fine else 6
        def point(i,extra,d):
            t=i*pi/n
            return (x+(r+extra)*cos(t),F-d,z+(rise+extra)*sin(t))
        for i in range(n):
            a,b=point(i,0,depth),point(i+1,0,depth)
            if band:
                c,d=point(i,band,depth),point(i+1,band,depth)
                m.quad(a,c,d,b,color)
                m.quad(a,b,point(i+1,0,.04),point(i,0,.04),putty)
                m.quad(d,c,point(i,band,.04),point(i+1,band,.04),ivory)
            else:
                m.tri((x,F-depth,z),a,b,color)

    # Iron screen above the masonry shell. No. 34 is on the viewer's left.
    plate(.06,.045,0,14.86,24.69,ivory)
    left=[-6.18,-4.37,-2.56,-.75]
    right=[1.46,3.81,6.16]
    for floor,(base,top) in enumerate(zip([0,5.65,10.39,14.97,19.41],
                                            [5.65,10.39,14.97,19.41,23.62])):
        for j,x in enumerate(left+right):
            south=j>=4
            w=1.39 if not south else 1.65
            low=base+.39 if floor else (.26 if j==0 else 1.34)
            high=top-(.49 if floor else .69)
            rise=(.81 if floor==4 else .23) if south and floor else 0
            pane=room_window(["4d6874","627e89","526571","71848a"][(floor*3+j)%4],x,F,low)
            if not floor and j==6:
                pane=glass("85796c")
            plate(x,.072,low,w,high-low-rise,pane)
            if rise:
                arch(x,high-rise,w/2,rise,.072,pane)
                arch(x,high-rise,w/2,rise,.215,sun,.135)
                if fine:
                    relief(x,high-.04,.18,.24,.26,ivory)
            if fine:
                for side in (-1,1):
                    relief(x+side*(w/2+.036),low-.06,.075,high-low-rise+.06,.136,putty)
                relief(x,low-.09,w+.21,.09,.18,sun)
                if not rise:
                    relief(x,high,w+.14,.095,.14,putty)
            if floor:
                plate(x,.11,low+(high-low)*.51,w,.087,sash)
                if fine:
                    plate(x,.094,low,.054,high-low,sash)
            else:
                relief(x,3.98,w+.1,.15,.15,putty)
                if j in (0,1,5):
                    relief(x,3.23,w+.12,.14,.17,ivory)
                    if j:
                        plate(x,.112,.84,w, .56,sash)
                        plate(x,.127,.86,.115,2.37,ivory)
                        if fine:
                            for dx in (-.13,.13):
                                relief(x+dx,1.67,.05,.4,.21,iron)
                elif j==6:
                    relief(x,.12,w,3.13,.12,"cfbda5")
                elif fine:
                    relief(x,.79,w,.4,.102,"d4c1a6")
                    plate(x,.083,.07,w,.55,iron)
                    for k in range(-5,6):
                        plate(x+.116*k,.11,.07,.036,.55,putty)

        for x in (-7.09,.14,7.23):
            relief(x,base,.45,top-base,.255,ivory)
            if fine:
                plate(x,.269,base+.47,.26,top-base-.96,putty)
                plate(x,.282,base+.52,.195,top-base-1.06,sun)
                relief(x,base+.15,.5,.22,.32,sun)
                relief(x,top-.64,.52,.19,.34,sun)
        for x in (-5.275,-3.465,-1.655,2.635,4.985):
            if not floor and x<0:
                relief(x,0,.31,4.12,.26,ivory)
                relief(x,3.83,.44,.22,.32,sun)
                if fine:
                    plate(x,.28,.36,.14,3.24,putty)
                    m.ellipsoid(x,F-.29,1.98,.139,.072,.14,sun,8,4)
                continue
            r=.146 if x<0 else .204
            y=F-(.145 if x<0 else .285)
            m.column(x,y,base,r,top-base-.24,ivory,10 if fine else 6,cap=False)
            if fine:
                m.column(x,y,top-.69,r,.32,sun,10,upper=r*1.46)
                m.column(x,y,base+.18,r*1.3,.18,sun,10,upper=r)
                relief(x,base+.02,r*2.95,.17,.54 if x>0 else .36,ivory)
                relief(x,top-.37,r*3,.16,.61 if x>0 else .38,sun)
        relief(.06,top-.25,14.86,.25,.36,sun)
        relief(3.81,top-.34,2.97,.32,.685,ivory)
        if fine:
            relief(.06,top-.38,14.86,.125,.286,putty)
            relief(.06,top,14.86,.076,.414,ivory)
            relief(3.81,top+.012,3.08,.09,.73,sun)
            for i in range(34):
                relief(-6.97+i*.21,top-.49,.1,.11,.234,sun)
            for x in (.48,7.01):
                for k in range(8):
                    plate(x,.103,base+.31+k*.46,.19,.066,putty)

    # Split stoops, a level residential entry and the raised shop doors.
    for x,w in [(-3.55,3.64),(4.86,4.05)]:
        for k in range(4):
            m.box(x,F-1.36+.36*k,.18*k,w,.36,.18,iron)
        for side in (-1,1):
            a=x+side*(w/2-.075)
            for y,z in [(-1.42,.18),(-.34,.72)]:
                m.column(a,F+y,z,.041,.86,iron,6)
            m.beam((a,F-1.42,1.04),(a,F-.34,1.58),.044,iron)
            m.beam((a,F-.34,1.58),(a,F,1.58),.044,iron)

    relief(.06,23.62,14.86,1.22,.32,ivory)
    relief(.06,24.84,14.86,.24,.7,sun)
    for x in [-7.04,-5.37,-1.51,.14,2.56,5.06,7.19]:
        relief(x,23.77,.38,1.28,.77,ivory)
    for x in [-3.44,3.81]:
        relief(x,24.37,3.48,.77,.79,ivory)
    # Pitched northern pediment and segmental southern crown.
    for side in (-1,1):
        a,b=(-3.44,F-.62,25.88),(-3.44+side*1.83,F-.62,25.1)
        m.tri(a,b,(-3.44,F-.62,25.1),ivory)
        m.quad(a,b,(b[0],F,b[2]),(a[0],F,a[2]),putty)
        m.beam(a,b,.166,sun,6)
    arch(3.81,25.1,1.67,.69,.64,ivory)
    arch(3.81,25.1,1.67,.69,.78,sun,.19)
    m.column(3.81,F-.5,25.78,.21,.63,ivory,8,upper=.042)
    if fine:
        for i in range(31):
            x=-6.77+i*.45
            m.box(x,F-.51,24.47,.2,.48,.36,putty)
        for x in right:
            m.ellipsoid(x,F-.36,24.06,.235,.075,.178,sun,10,4)
        for i in range(-4,5):
            m.beam((-3.44,F-.66,25.15),(-3.44+i*.31,F-.66,25.79-abs(i)*.13),.034,sun)

    for x,y in [(-3.62,13.96),(3.82,13.036)]:
        for z in (1.2,6.3,11,15.54,19.95):
            for dx in (-2.25,0,2.25):
                plate(x+dx,-.05,z,1.24,2.83,room_window("52636c",x+dx,y,z),y)
                if fine:
                    m.box(x+dx,y,z-.15,1.55,.38,.15,putty)
                    plate(x+dx,-.085,z+1.42,1.24,.09,iron,y)

    # The high roof wraps obliquely around the eastern terrace.
    upper=[(-7.37,-7.84),(2.26,-7.84),(2.26,8.44),(-1.56,8.44),
           (-1.56,3.67),(-7.37,.95)]
    m.prism(upper,24.69,30.91,"ac9b89",cap="997c69")
    for ring,z,h in [(plan,24.69,1.91),(upper,30.91,1.09)]:
        for (a,b),(c,d) in zip(ring,ring[1:]+ring[:1]):
            if b==d==F: continue
            length=hypot(c-a,d-b)
            m.box((a+c)/2-(d-b)*.095/length,(b+d)/2+(c-a)*.095/length,
                  z,length,.19,.43 if min(b,d)==F else h,"d8cabb",atan2(d-b,c-a),top=sun)
    for i in range(6):
        x=-6.45+i*1.55
        plate(x,.046,26.72,1.37,3.24,room_window("526e78",x,-7.84,26.72),-7.84)
    m.box(-2.58,-9.42,24.69,8.7,1.65,.57,iron,top=glass("516879"))
    m.box(.26,6.2,30.91,2.87,3.45,.49,putty,top=glass("648899"))
    for x in (-5.93,-4.37,-2.81):
        for y in (10.42,12.15):
            m.box(x,y,24.69,1.21,1.32,1.46,"aea99e")
            if fine:
                m.column(x,y,26.15,.43,.09,iron,10)
    for x,y,w,d in [(-4.48,-3.4,4.05,2.3),(-2.05,-.46,1.51,3.08),(-4.88,-6.3,3.3,1.1)]:
        m.box(x,y,30.91,w,d,.85,"cfc2b3",top="e6dbcd")
    if fine:
        for k in range(1,10):
            m.box(-6.93+k*.87,-9.42,25.26,.066,1.65,.07,putty)
        for i in range(3):
            m.box(-.6+i*.86,6.2,31.4,.065,3.45,.09,iron)
