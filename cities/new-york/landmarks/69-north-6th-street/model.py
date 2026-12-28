"""North Sixth, looking into the block along local +Y."""
from art import brick, metal, room_window

PLACE = dict(name="65 North 6th Street", at=[-73.96117634, 40.71935023],
             angle=-39.24, group="building", view=[0,-4,14,19.59,51,23],
             replace=[[0,0,2,2]], buildingCut=[
                 [(-11.405,-14.30),(-11.16,-14.30),(-11.40,14.66)]])

L, A, B, R = -11.41, -4.56, 6.63, 11.38
F, P, E = -14.31, -15.23, -14.34
masonry = brick("b4775c")
iron = metal("302e30")
stone = "eee2ce"
tar = "807b7c"


def build(m):
    box = m.box
    # The short central projection steps back at the top floor.
    front = [(L,F),(A,F),(A,P),(B,P),(B,E),(R,E)]
    base = front + [(R,14.78),(-11.42,14.78)]
    m.prism(base,0,6.5,masonry,tar)
    back = [(R,14.78),(4.81,14.78),(4.81,1.76),(L,1.76)]
    m.prism(front+back,6.5,20.4,masonry,"afa49a")
    top = [(L,F),(A,F),(A,-9.84),(B,-9.84),(B,E),(R,E),
           (R,10.65),(4.81,10.65),(4.81,1.76),(-4.80,1.76),
           (-4.80,-1.39),(L,-1.39)]
    m.prism(top,20.4,23.8,masonry,tar)
    box(-8.105,.185,20.4,6.61,3.15,.6,stone)
    box(8.095,12.715,20.4,6.57,4.13,.3,tar)
    rim = top[:6]+[(R,-5.94),(R,2.55)]+top[6:]
    for (x,y),(u,v) in zip(rim,rim[1:]+rim[:1]):
        if y != -5.94:
            box((x+u)/2,(y+v)/2,23.8,abs(u-x)+.13,abs(v-y)+.13,.32,stone)
    for a,b,y,z in [(L,A,F,23.8),(A,B,P,20.4),(B,R,E,23.8)]:
        box((a+b)/2,y,z-1.04,b-a,.19,1.04,stone)
        box((a+b)/2,y,z-1.1,b-a,.29,.09,"fff5df")
        box((a+b)/2,y,5.26,b-a,.38,.25,iron)
        if z>21:
            box((a+b)/2,y,19.23,b-a,.2,.13,stone)

    def panel(x,y,z,w,h,c,side=-1):
        a,b=x+side*w/2,x-side*w/2
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),c)

    def window(x,y,z,w=2.24,arch=False,side=-1):
        paint=room_window("526678",x,y,z)
        h=2.26
        def pane(offset,sill,width,height,c,d):
            panel(x+offset,y+side*d,z+sill,width,height,c,side)
        pane(0,-.36,w+.16,h+.46,iron,.035)
        pane(0,0,w,h,paint,.075)
        if arch:
            for k in range(6):
                a,b=k/3-1,(k+1)/3-1
                for dep,extra,c in [(.04,.105,iron),(.075,0,paint)]:
                    def point(t,rise):
                        return x+t*w/2,y-dep,z+h+rise
                    m.quad(point(a,-.01),point(b,-.01),
                           point(b,.05+.27*(1-b*b)+extra),
                           point(a,.05+.27*(1-a*a)+extra),c)
        if m.detail:
            for j in (-1,1):
                pane(j*w/6,0,.068,h+(.27 if arch else 0),iron,.11)
            for dz in (.52,1.39):
                pane(0,dz,w,.075,iron,.11)
            box(x,y+side*.085,z-.39,w+.22,.24,.095,iron)
            for dz in (-.28,-.18):
                pane(0,dz,w*.76,.036,"524b45",.085)

    def rail(a,b,y,z):
        if not m.detail:
            for h in (.12,.57,1.02):
                panel((a+b)/2,y,z+h,b-a,.09,iron)
            for x in (a+.05,(a+b)/2,b-.05):
                panel(x,y,z,.1,1.08,iron)
            return
        for j in range(7):
            box((a+b)/2,y,z+.12+j*.15,b-a,.065,.058,iron)
        for j in range(5):
            box(a+.04+(b-a-.08)*j/4,y,z,.075,.08,1.09,iron)

    for floor in range(4):
        z=6.36+3.43*floor
        for x,y in [(-9.63,F),(-6.43,F),(-2.66,P),(1.04,P),(4.74,P),
                    (7.87,E),(10.12,E)]:
            window(x,y,z,1.93 if x>B else 2.28,floor==3)
        if floor:
            box(9,E-.79,z-.65,4.73,1.72,.19,"b8a798")
            rail(B,R,E-1.61,z-.46)
            for x in (6.7,11.30):
                for h in (.16,.58,1.02):
                    box(x,E-.81,z-.46+h,.07,1.6,.06,iron)
        for x,y in [(-9.64,1.76),(-6.42,1.76),(-3.1,1.76),
                    (.12,1.76),(3.22,1.76),(6.54,14.78),(9.72,14.78)]:
            window(x,y,z+.35,2.12,side=1)
    for x,y in [(-9.63,F),(-6.43,F),(-2.66,-9.84),(1.04,-9.84),
                (4.74,-9.84),(9,E)]:
        window(x,y,20.08 if y!=-9.84 else 20.55,2.14)
    rail(A,B,P+.14,20.4)
    box(.15,-12.54,20.4,.14,5.25,1.24,stone)
    box(-2.2,-12.68,20.4,1.9,1.12,.45,"887567")
    box(-2.2,-12.68,20.85,1.74,.96,.08,"554942")
    rail(4.91,R-.1,14.65,20.7)
    for x,y in [(-3,1.76),(.1,1.76),(3.16,1.76),(6.55,10.65),(9.7,10.65)]:
        window(x,y,20.15,2.05,side=1)

    # Garage shutter, apartment lobby, shop windows and paired entries.
    for a,b,y,c in [(L,A,F,iron),(A,B,P,"dbccb4"),(B,R,E,iron)]:
        box((a+b)/2,y,0,b-a,.18,5.26,c)
    panel(-9.23,F-.13,.08,3.88,4.28,"514e4c")
    if m.detail:
        for j in range(21):
            panel(-9.23,F-.16,.2+j*.19,3.84,.045,iron)
    for x,y,w,door in [(-5.93,F,1.92,True),(-2.75,P,2.91,False),
                       (.03,P,1.97,True),(3.79,P,4.62,False),
                       (7.9,E,1.86,True),(10.13,E,1.97,False)]:
        panel(x,y-.135,.12,w,4.03,room_window("46525a",x,y,.12))
        for u in (x-w/2,x,x+w/2):
            box(u,y-.17,.08,.1,.1,4.11,iron)
        box(x,y-.17,2.93,w,.1,.12,iron)
        if door:
            for dx in (-.15,.15):
                box(x+dx,y-.25,1,.055,.12,1,metal("c9ab7d"))
    box(9,E-.62,4.61,4.69,1.36,.13,iron)
    for x in (7,8.3,9.6,11):
        box(x,E-.6,4.74,.075,1.31,.085,iron)

    # Roof access and tall service enclosure on the right return.
    tower=[(8.11,-5.94),(R,-5.94),(R,2.55),(8.35,2.55),
           (8.35,-2.69),(8.11,-2.69)]
    m.prism(tower,23.8,32.16,"a19a92","686464")
    for x in (8.46,11.25):
        box(x,-1.69,32.16,.19,8.48,.24,stone)
    for y in (-5.82,2.43):
        box(9.85,y,32.16,2.62,.18,.24,stone)
    if m.detail:
        for y in (-4.9,-3.4,-.5,1.1):
            box(9.77,y,32.16,1.38,.89,.16,"aaa5a0")
    box(-9.22,-5.79,23.8,4.36,3.02,2.6,"c3bcb1",top="dfdbd2")
    for j in range(3):
        panel(9.76,-5.99,27+j*1.27,2.24,.93,"585957")
        if m.detail:
            for k in range(5):
                panel(9.76,-6.03,27.1+j*1.27+k*.17,2.24,.055,"888684")
    if m.detail:
        for x,y in [(-6,-7),(-3,-6),(1,-7),(3,-4),(-1,-3),(6,5),(7,8)]:
            m.column(x,y,23.8,.18,.61,"c2bcb7",8)
            m.column(x,y,24.41,.24,.1,iron,8)
    for x in (6.1,8,9.9):
        box(x,13,20.7,1.42,1.54,1,"cbc8bc")
        if m.detail:
            m.column(x,13,21.7,.49,.08,iron,10)
