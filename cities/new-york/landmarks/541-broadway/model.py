"""Broadway is local -Y. The other shop front faces Mercer."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="541 Broadway", group="building", at=[-73.99892576, 40.72360438],
             angle=56.6913175, frame=348, view=[-.32, -28, 13.8, 20.55, 39, -52],
             replace=[[0, 0, 3, 3]])

# Collinear survey vertices reduced to the exterior corners.
PLAN = [(-6.146,-30.919), (5.484,-30.919), (5.498,31.14), (-6.133,31.14),
        (-6.136,14.792), (-2.904,14.792), (-2.905,6.777), (-6.138,6.777),
        (-6.14,-3.738), (-2.979,-3.738), (-2.981,-11.846), (-6.142,-11.846)]

IRON = "92877c"
LIGHT = "b6a99a"
SHADE = "695f59"
SASH = metal("493f3c")
DECK = "504f55"


def build(m):
    fine = m.detail
    m.prism(PLAN, 0, 27, brick("957567"), cap=DECK)
    # Recessed party flashing and backing to the existing displaced twin.
    for y0,y1,left in [(-30.89,-12.45,-6.84),(-3.73,5.95,-6.85),(14.8,30.51,-6.83)]:
        m.box((left-6.1)/2,(y0+y1)/2,0,-6.1-left,y1-y0,26.97,SHADE,bottom=False)

    for y,x in [(-7.792,-2.98),(10.784,-2.905)]:
        for z in (7.9,13.35,18.35,23):
            for j in range(4):
                t=y+(j-1.5)*1.86
                m.quad((x-.06,t+.61,z),(x-.06,t-.61,z),
                       (x-.06,t-.61,z+2.76),(x-.06,t+.61,z+2.76),
                       room_window("465460",x,t,z))
                if fine:
                    m.box(x-.09,t,z-.16,.23,1.48,.16,LIGHT)
                    m.box(x-.08,t,z+1.37,.06,1.22,.09,SASH)
        m.box(x+.14,y,27,.26,8.15,.38,IRON)
        for end in (y-4.16,y+4.16):
            m.box(x-1.46,end,27,3.2,.22,.38,IRON)

    # Dark membrane, Mercer stair head, service curb, pale roof repairs and vents.
    m.box(5.32,.1,27,.24,61.84,.42,SHADE)
    for a,b in [(-30.82,-11.89),(-3.68,6.73),(14.86,31.05)]:
        m.box(-5.99,(a+b)/2,27,.22,b-a,.41,IRON)
    m.box(-3.69,25.83,27,4.72,2.92,2.02,brick("806357"))
    m.box(-3.69,25.83,29.02,4.9,3.08,.18,metal("706d6a"))
    m.box(-2.37,24.34,27.02,1,.12,1.84,SASH)
    for x,y,w,d in [(-.7,-17,3.4,4.4),(1.74,-17,1.48,2.16),(3,-21,1.8,2)]:
        m.box(x,y,27,w,d,.06,"dbd3c0" if y==-17 else "b7a286")
    for x,y,w,d in [(3.7,10,2.3,10),(3.38,-10,1.78,4.8)]:
        m.box(x,y,27,w,d,.32,IRON)
        m.box(x,y,27.32,w-.32,d-.34,.15,metal("46494d"))
    for x,y in [(2,4),(3.38,-9),(3.38,-11),(2.9,2.7),(-3.9,-26),(1,27)]:
        z=27.47 if x==3.38 else 27
        m.box(x,y,z,.94,1,.77,"aaa79f")
        if fine:
            m.column(x,y,z+.77,.37,.08,SASH,10)
            m.column(x,y,z+.85,.13,.06,LIGHT,8)
    facade(m, True)
    facade(m, False)


def facade(m, broadway):
    fine=m.detail
    side=-1 if broadway else 1
    y=-30.919 if broadway else 31.14
    count=4 if broadway else 5
    pitch=11.16/count
    centers=[-.32+(i-(count-1)/2)*pitch for i in range(count)]
    axes=[-5.9+i*pitch for i in range(count+1)]

    def block(x,z,w,h,reach,paint,start=0):
        m.box(x,y+side*(start+reach)/2,z,w,reach-start,h,paint)

    def face(x,z,w,h,d,color):
        a,b=x+side*w/2,x-side*w/2
        v=y+side*d
        m.quad((a,v,z),(b,v,z),(b,v,z+h),(a,v,z+h),color)

    def band(z,h,d,color):
        block(-.32,z,11.58,h,d,color)

    # Sweep a projecting moulding along a curve in the elevation.
    def strip(path,h,d):
        for (x,z),(u,v) in zip(path,path[1:]):
            a,b=(x,y+side*d,z),(u,y+side*d,v)
            c,e=(u,y+side*d,v+h),(x,y+side*d,z+h)
            m.quad(a,b,c,e,LIGHT)
            m.quad(e,c,(u,y,v+h),(x,y,z+h),IRON)
            m.quad(b,a,(x,y,z),(u,y,v),SHADE)

    band(0,26.98,.09,IRON)
    band(5.56,.86,.37,SHADE)
    band(6.42,.24,.62,LIGHT)
    if fine:
        for i in range(33):
            block(-5.92+i*.35,6.2,.14,.22,.54,IRON,.34)
    for i,x in enumerate(centers):
        door=i in (1,3) if broadway else i==4
        w=pitch-.48
        block(x,.12,w,5.37,.14,glass("384752"))
        if door:
            for sign in (-1,1):
                block(x+sign*w*.25,.18,w*.46,.63,.22,SHADE,.12)
                if fine:
                    block(x+sign*.105,1.44,.045,.51,.28,metal("c5995a"),.13)
            block(x,.81,.11,2.65,.21,SASH,.12)
        else:
            block(x,.07,w,1.78 if not broadway else .88,.24,SHADE)
            if fine:
                for j in range(8):
                    block(x+(j-3.5)*w/9,.22,.08,.6,.27,SASH,.21)
        block(x,3.46,w,.16,.26,IRON,.13)
        if broadway and i in (0,2):
            fabric="2f405a"
            m.prism([(x-1.12,y-1.32),(x+1.12,y-1.32),(x+1.12,y-.1),(x-1.12,y-.1)],
                    3.91,4.02,fabric,bottom=True)
            a,b=x-1.12,x+1.12
            m.quad((a,y-1.32,4.02),(b,y-1.32,4.02),(b,y-.1,5.1),(a,y-.1,5.1),fabric)
            block(x,3.69,2.24,.22,1.32,fabric,1.24)
            for t in (a,b):
                m.tri((t,y-.1,4.02),(t,y-1.32,4.02),(t,y-.1,5.1),fabric)
    for i,x in enumerate(axes):
        if i in (0,count) or (broadway and i==3):
            block(x,0,.46,5.56,.43,IRON)
            if fine:
                for j in range(9):
                    block(x,.06+j*.61,.48,.54,.51,LIGHT,.41)
        else:
            m.column(x,y+side*.26,.3,.235,5.03,IRON,10 if fine else 6)
            block(x,0,.55,.3,.56,LIGHT)
            block(x,5.33,.55,.23,.56,LIGHT)

    levels=[7.32,12.87,17.99,22.81,26.63] if broadway else [6.82,12.65,17.86,22.7,26.63]
    if broadway:
        band(6.66,.5,.17,SHADE)
        for x in axes:
            block(x,6.66,.52,.5,.45,IRON)
        for x in centers:
            for j in range(7):
                if not fine:
                    face(x+(j-3)*.313,6.66,.17,.5,.3,LIGHT)
                    continue
                m.column(x+(j-3)*.313,y-.29,6.66,.084,.5,LIGHT,6)
                if fine:
                    m.column(x+(j-3)*.313,y-.29,6.75,.125,.17,IRON,7,upper=.075)
    for row,(base,top) in enumerate(zip(levels,levels[1:])):
        band(base-.16,.16,.48,LIGHT)
        if fine and row:
            band(base-.31,.15,.38,SHADE)
        high=top-(.56 if row==3 else 1.01)
        for j,x in enumerate(centers):
            w=pitch-.73
            z=base+.15
            h=high-z
            face(x,base,w+.29,h+.29,.145,SHADE)
            pane=room_window(("566776","495964","60727b")[(j+row)%3],x,y,z)
            face(x,z,w,h,.18,pane)
            face(x,z+h*.49,w,.095,.24,SASH)
            if fine:
                face(x,z,.048,h,.223,SASH)
                for sign in (-1,1):
                    face(x+sign*(w/2+.066),base,.094,h+.26,.26,IRON)
            if fine and broadway and row<3:
                # Flat arch crown with radiused shoulders.
                path=[]
                for k in range(4):
                    a=pi-k*pi/6
                    path.append((x-.74+.46*cos(a),high-.19+.46*sin(a)))
                strip(path+[(2*x-u,v) for u,v in reversed(path)],.115,.38)
        for j,x in enumerate(axes):
            if j in (0,count):
                block(x,base,.44,top-base-.16,.43,IRON)
                if fine:
                    block(x,base+.21,.23,top-base-.8,.46,SHADE,.42)
            else:
                if not fine:
                    block(x,base,.39,high-base+.15,.44,LIGHT)
                    continue
                cap=high-.24
                m.column(x,y+side*.25,base,.184,cap-base,IRON,10 if fine else 6)
                m.column(x,y+side*.25,cap,.185,.27,LIGHT,8,upper=.31)
                block(x,cap+.27,.59,.125,.55,IRON)
                if fine:
                    block(x,base,.46,.19,.49,LIGHT)
                    for dz in (base+.19,cap-.1):
                        m.column(x,y+side*.25,dz,.218,.09,LIGHT,10)
                    if broadway and row<3:
                        for r,d,paint in ((.244,.25,LIGHT),(.178,.29,SHADE),(.08,.33,LIGHT)):
                            c=high+.43
                            m.beam((x,y-.1,c),(x,y-d,c),r,paint,10)
                            for k in range(10):
                                a,b=k*pi/5,(k+1)*pi/5
                                m.tri((x,y-d,c),(x+r*cos(a),y-d,c+r*sin(a)),
                                      (x+r*cos(b),y-d,c+r*sin(b)),paint)

    band(26.47,.31,.61,SHADE)
    band(26.78,.3,.81,LIGHT)
    for x in axes:
        block(x,26.02,.37,.45,.55,LIGHT)
    if fine:
        for j in range(28):
            block(-5.72+j*.4,26.51,.16,.27,.76,IRON,.6)
    if broadway:
        # Half of the common gable belongs to this parcel.
        for path in [[(-6.12,28.12),(-3.11,27.08)],
                     [(2.47-1.52*cos(i*pi/12),27.08+.69*sin(i*pi/12)) for i in range(13)]]:
            for (x,z),(u,v) in zip(path,path[1:]):
                m.quad((x,y-.39,27.08),(u,y-.39,27.08),(u,y-.39,v),(x,y-.39,z),IRON)
                m.quad((x,y,27.08),(u,y,27.08),(u,y,v),(x,y,z),SHADE)
            strip(path,.18,.72)
