"""Greene Street at the foot of Spring. Local +y runs into the lot."""
from art import brick, glass, metal, room_window, leaf

PLACE = dict(name="80–82 Greene Street", at=[-74.00034865, 40.72346097],
             angle=-122.736699, group="building", view=[0,-9,15,20.06,36,112],
             replace=[[0,0,3,3]],
             buildingCut=[[(-7.628,-13.91),(-6.90,-13.91),(-6.90,2.92),(-7.628,2.92)]])

W = 7.629
F = -14.493
milk, shade, pearl = "f4eee0", "bfb5a5", "dfd8c9"
iron = metal("adaeaa")
rail = metal("dadbd3")
brickwork = brick("987263")
bays = [-5.85,-3.51,-1.17,1.17,3.51,5.85]


def build(m):
    # The narrow rear bay carries only the shop. Keep the two roof terraces
    # separate, with the projection of the penthouse reaching into the back.
    m.prism([(-W,F),(W,F),(W,10.84),(-W,10.84)],0,24.7,brickwork,"90867a")
    m.prism([(-W,10.84),(W,10.84),(W,14.495),(-W,14.491)],0,7.3,brickwork,"acaaa1")
    m.prism([(-W,F),(W,F),(W,-9.06),(-W,-9.06)],24.7,25.4,brickwork,"b8a68c")
    ph = [(-W,-9.06),(W,-9.06),(W,-3.49),(2.07,-3.49),(2.06,0),
          (.34,0),(.32,-.54),(-2.52,-.51),(-2.5,-5.18),(-W,-5.18)]
    m.prism(ph,24.7,28.57,"887b6e",False)
    m.prism(ph,28.57,28.67,metal("736e65"),"c6b9a2")
    roof(m)
    facade(m)
    escape(m)
    for level,z in enumerate([8,12.7,17.1,21.2]):
        for i,x in enumerate(bays):
            h = 3.45-.29*level
            pane = room_window("51606a",x,10.84,z)
            m.quad((x+.78,10.93,z),(x-.78,10.93,z),
                   (x-.78,10.93,z+h),(x+.78,10.93,z+h),pane)
            if m.detail:
                m.box(x,10.99,z-.12,1.82,.32,.13,shade)
                m.box(x,10.95,z+h*.5,1.56,.06,.09,pearl)
                m.box(x,10.95,z,.07,.06,h,pearl)
                m.box(x,10.91,z+h,1.77,.18,.18,"80594b")


def roof(m):
    for x in (-7.52,7.52):
        for a,b,z in [(F,-9.06,25.4),(-3.49,10.84,24.7)]:
            m.box(x,(a+b)/2,z,.21,b-a,.49,brickwork,top=pearl)
    m.box(0,10.73,24.7,15.25,.22,.45,brickwork,top=shade)
    for x in bays:
        m.box(x,-9.1,25.55,2.07,.11,2.62,room_window("536669",x,-9.1,25.55))
        if m.detail:
            m.box(x,-9.18,25.55,.08,.08,2.62,pearl)
            m.box(x,-9.18,27.65,2.08,.08,.07,pearl)
    # Flat lights on the high roof and a bank of sloping shop lights.
    for x,y in [(-5.8,-6.94),(-2.8,-6.94),(3.55,-5.25),(5.85,-7.6)]:
        m.quad((x-.67,y-.55,28.7),(x+.67,y-.55,28.7),
               (x+.67,y+.55,28.7),(x-.67,y+.55,28.7),glass("726961"))
    for x in (-5,0,5):
        m.box(x,12.7,7.3,4.59,2.62,.16,iron)
        m.quad((x-2.2,11.45,8),(x+2.2,11.45,8),
               (x+2.2,13.95,7.47),(x-2.2,13.95,7.47),glass("798888"))
        if m.detail:
            for k in range(-3,4):
                u=x+k*.72
                m.beam((u,11.45,8.02),(u,13.95,7.49),.05,iron,4)
    for x,y,w,d in [(-6.8,-11.6,.7,4),(6.8,-11.6,.7,4),(-5,-13.7,3,.6),
                    (-5,1,3,.8),(5.7,6,.8,6),(-3,8,4,.8),(2,9,3,.7)]:
        z=25.4 if y<0 else 24.7
        m.box(x,y,z,w,d,.48,"866c59")
        for k in (range(4) if m.detail else (1,3)):
            u,v = x+(k-2)*max(0,w-.8)/5,y+(k-2)*max(0,d-.8)/5
            r = [.49,.64,.42,.55,.46][k]*(1.95 if y>0 else 1.17)
            m.dome(u,v,z+.44,r,r*1.44,leaf(["596338","708049","475934"][k%3]),
                   5 if m.detail else 4,2 if m.detail else 1)
    for x in (-6,-3,0,3,6):
        m.box(x,-14.25,25.4,.06,.06,.99,iron)
    m.box(0,-14.25,26.36,14.9,.08,.07,iron)
    if m.detail:
        # A small seating group on the street terrace.
        m.column(1,-11.58,25.4,.12,.69,iron,6)
        m.column(1,-11.58,26.09,.76,.09,"b59c80",12)
        for x,y in [(1,-12.78),(1,-10.38),(-.19,-11.58),(2.19,-11.58)]:
            m.box(x,y,25.4,.36,.36,.42,"826957")
            m.box(x,y,25.82,.51,.51,.08,pearl)
        for x,y in [(-6,-2.6),(4,-1.8),(4,.4)]:
            m.box(x,y,24.7,1.45,1.62,.91,iron)
            m.column(x,y,25.61,.51,.08,"505554",10)
        for k in range(11):
            m.box(-4.5,3+.36*k,24.71,3.1,.33,.06,"ae9479")


def facade(m):
    def trim(x,z,w,h,out,color=milk):
        if (out<=.23 and w<3) or (not m.detail and out<.4):
            pane(x,z,w,h,out,color)
        else:
            m.box(x,F-out/2,z,w,out,h,color)
    def pane(x,z,w,h,out,color):
        y=F-out
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),color)

    trim(0,0,15.25,25.32,.05,pearl)
    # Raised plinth, two numbered vestibules and a separate shop entrance.
    trim(0,0,15.23,.38,.41,"474949")
    for i,x in enumerate(bays):
        door=i in (1,4,5)
        tint=room_window("465456",x,F,.6)
        pane(x,.48 if door else 1.34,1.96,4.72 if door else 3.86,.09,tint)
        trim(x,.4,2.03,.26 if door else .89,.18)
        trim(x,.55,.09,4.64,.21,pearl)
        trim(x,4.09 if door else 2.95,2.04,.13,.23)
        if m.detail:
            for s in (-1,1):
                trim(x+s*.49,.72,.78,.39,.2,shade)
                trim(x+s*.49,.78,.66,.27,.23,pearl)
                if door:
                    trim(x+s*.15,1.64,.04,.5,.26,metal("bba56c"))
            if door:
                trim(x,.03,2.07,.16,.86,"636260")
                trim(x,.19,2.07,.17,.63,"565658")
    for i in range(7):
        x=(i-3)*2.34
        trim(x,.34,.54,.53,.46)
        m.column(x,F-.24,.87,.217,4.22,milk,12 if m.detail else 6,upper=.17)
        for z,w,h in [(.83,.54,.14),(4.96,.45,.16),(5.12,.57,.15)]:
            trim(x,z,w,h,.5)
    trim(0,5.27,15.24,.68,.42)
    trim(0,5.94,15.25,.2,.7)
    if m.detail:
        for k in range(39):
            trim((k-19)*.38,5.73,.17,.22,.59,pearl)
    levels=[(6.68,3.91),(11.91,3.56),(16.8,3.11),(21.12,2.54)]
    for j,(z,h) in enumerate(levels):
        trim(0,z-.55,15.25,.17,.52)
        trim(0,z-.37,15.24,.34,.26,pearl)
        trim(0,z-.12,15.24,.14,.38)
        for i,x in enumerate(bays):
            tint=room_window(["586975","475766","647481"][(i+j*2)%3],x,F,z)
            pane(x,z,1.8,h-.24,.09,tint)
            # Cast hoods return around softly rounded window shoulders.
            for k in range(5):
                profile=[(-.90,-.24),(-.83,-.08),(-.66,0),(.66,0),(.83,-.08),(.90,-.24)]
                a,b=profile[k]; c,d=profile[k+1]
                def p(u,v,out=.09):
                    return (x+u,F-out,z+h+v)
                m.tri(p(0,-.24),p(c,d),p(a,b),tint)
                if m.detail:
                    m.quad(p(a,b,.25),p(c,d,.25),p(c,d+.15,.25),p(a,b+.15,.25),milk)
            trim(x,z+h*.48,1.82,.09,.17,milk)
            if m.detail:
                trim(x,z,.048,h,.16,pearl)
                for side in (-1,1):
                    trim(x+side*.91,z,.073,h-.2,.21,shade)
        for i in range(7):
            x=(i-3)*2.34
            trim(x,z,.43,h-.24,.28)
            trim(x,z+h-.35,.52,.16,.38)
            if m.detail:
                trim(x,z+h-.51,.46,.09,.32,shade)
                trim(x,z-.32,.52,.28,.33)
        for x in (-7.33,7.33):
            trim(x,z-.06,.58,h+.42,.32)
            if m.detail:
                for k in range(1,int(h/.46)+1):
                    trim(x,z+k*.46-.39,.59,.39,.41)
    for z,h,out,col in [(23.98,.16,.4,milk),(24.14,.67,.32,pearl),
                        (24.81,.22,.86,milk),(25.03,.11,.96,shade),(25.14,.26,1.04,milk)]:
        trim(0,z,15.25,h,out,col)
    for k in range(-12,13):
        if k%4 and not m.detail:
            continue
        x=k*.60
        trim(x,24.35,.18 if k%4 else .42,.46,.73)
        if k%4==0:
            trim(x,24.05,.32,.31,.58)
            trim(x,24.61,.48,.15,.82)


def escape(m):
    y=F-1.41
    floors=[6.6,11.82,16.71,21.03]
    for i,z in enumerate(floors):
        width,center=(4.95,0) if i==0 else (10.16,.04)
        m.box(center,y+.55,z-.12,width,1.14,.12,iron)
        for dz in (.12,1.02):
            m.box(center,y,z+dz,width,.06,.055,rail)
        count=round(width/(.18 if m.detail else .88))
        for k in range(count+1):
            x=center+width*(k/count-.5)
            m.wire((x,y,z),(x,y,z+1.06),.021,rail)
        for s in (-1,1):
            x=center+s*width/2
            m.box(x,y+.54,z+1.02,.065,1.11,.06,rail)
            if m.detail:
                for k in range(1,7):
                    m.wire((x,y+k*.16,z),(x,y+k*.16,z+1.02),.02,rail)
                m.beam((x,y,z-.1),(x,F-.26,z-1.02),.043,iron,4)
        if i==3:
            break
        x0,x1=[(-1.63,2.84),(-.91,3.98),(.26,4.91)][i]
        rise=floors[i+1]-z
        for dy in (-.09,.61):
            m.beam((x0,y+dy,z),(x1,y+dy,z+rise),.098,iron,4)
            m.beam((x0,y+dy,z+.95),(x1,y+dy,z+rise+.95),.045,rail,4)
        if m.detail:
            for k in range(22):
                t=(k+.5)/22
                x=x0+t*(x1-x0)
                h=z+t*rise
                m.box(x,y+.26,h,.235,.71,.046,iron)
                m.wire((x,y-.09,h),(x,y-.09,h+.96),.022,rail)
    for x in (1.57,2.46):
        m.beam((x,y,5.3),(x,y,7.62),.05,rail,4)
    for k in range(5):
        m.box(2.015,y,5.3+k*.27,.89,.06,.044,iron)
