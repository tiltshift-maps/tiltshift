"""West 25th, looking up the block from the parish house."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="11 West 25th Street", group="building",
             at=[-73.98963969, 40.74349736], angle=-28.88,
             replace=[[0, 0, 1, 1]], frame=350, view=[0, -12.9, 19, 19.66, 21, 54])

cream = ashlar("eee4cf")
stone = ashlar("d4c5b0")
bisque = "f6ebd6"
shadow = "998673"
iron = metal("394445")
bronze = metal("78654a")
buff = brick("ae8972")
tar = "55575b"
zinc = metal("959b95")
F = -13.305
B = 13.305


def roof(m):
    # Register the two high survey polygons to the walls of the lower deck.
    m.prism([(-3.884,F),(-.55,F),(-.5,-5.25),(-3.886,-5.25)],
            45.5,49.4,buff,cap="817e77")
    m.prism([(-.46,-4.93),(3.887,-4.93),(3.884,4.9),(.45,4.9),
             (.45,.68),(-.46,.68)],45.5,49.5,buff,cap="aba79e")
    m.box(-3.75,4,45.5,.21,18.6,.58,stone)
    m.box(.11,13.19,45.5,7.49,.23,.58,stone)
    for y,d in [(-9.1,8.3),(9,8.2)]:
        m.box(3.76,y,45.5,.22,d,.58,stone)
    for x in (-3.08,-1.68):
        for i in range(5):
            y = -12.28+1.44*i
            m.box(x,y,49.4,1.08,1.14,.53,zinc,top="d6d2c6")
            if m.detail:
                m.column(x,y,49.93,.36,.055,iron,10)
    for y,d in [(-2.3,4.25),(1.2,1.54),(3.45,1.8)]:
        m.box(2.06,y,49.5,2.34,d,.48,zinc,top="cec8b7")
        if m.detail:
            for x in (1.3,2.06,2.82):
                m.box(x,y,49.98,.09,d,.065,iron)
    for x,y in [(1.62,-10.45),(.1,8.72)]:
        n = 16 if m.detail else 10
        for a in (-1,1):
            for b in (-1,1):
                m.box(x+a*.98,y+b*.98,45.5,.23,.23,1.66,iron)
        m.box(x,y,47.16,3.32,3.32,.25,iron)
        m.column(x,y,47.41,1.55,3.96,"996a46",n)
        m.column(x,y,51.37,1.64,.83,"bd956f",n,upper=0)
        if m.detail:
            for i in range(6):
                m.column(x,y,47.46+i*.75,1.58,.07,iron,n)


def build(m):
    # Match the projecting west neighbor below its eaves only.
    front = [(-3.884,F),(3.89,F)]
    back = (3.882,B)
    m.prism(front+[back,(-3.83,B),(-3.84,-13.03),(-3.884,-13.03)],
            0,14.12,buff,cap=False)
    m.prism(front+[back,(-3.89,B)],14.12,45.5,buff,cap=tar,bottom=True)
    roof(m)
    face = m.wall(*front)
    west = m.wall((-3.89,B),front[0])
    rear = m.wall(back,(-3.89,B))

    def trim(x,z,w,h,d,t=cream):
        assert min(w,h,d)>0
        m.box(x,F-d/2,z,w,d,h,t)

    def light(wall,s,z,w,h,split=False):
        assert w>.24 and h>.26
        wall.panel(s,z,w,h,iron,.045)
        tint = room_window("58717b",*wall.pt(s,z))
        wall.panel(s,z+.09,w-.16,h-.18,tint,.067)
        if m.detail:
            wall.panel(s,z+h*.52,w,.085,iron,.09)
            if split:
                wall.panel(s,z,.065,h,bronze,.11)
            wall.box(s,z-.09,w+.14,.19,.09,stone,.08)

    # Ground floor transom and recessed dark metal door pair at the east jamb.
    trim(0,0,7.74,9.42,.025,stone)
    for i in range(6):
        x = (i-2.5)*1.02
        light(face,x+3.884,.16,.995,3.09)
        face.panel(x+3.884,3.71,.97,.88,glass("83968a"),.06)
        if m.detail:
            for sign in (-1,1):
                m.beam((x-.47,F-.1,4.15-sign*.43),
                       (x+.47,F-.1,4.15+sign*.43),.022,iron,4)
    trim(-1.02,0,4.08,.38,.16,cream)
    trim(1.02,0,.15,3.26,.17,iron)
    trim(0,3.26,6.22,.44,.29,iron)
    trim(0,4.63,6.4,.2,.23)
    for x in (1.89,2.19):
        trim(x,.88,.055,.7,.18,bronze)

    # Basket arch over the shop and the segmental hood of the upper loft.
    def arch(z,rise,width):
        n = 16 if m.detail else 8
        def point(i,edge):
            f = 2*i/n-1
            return (f*width/2,F-.18,z+rise*(1-f*f)**.54+edge)
        for i in range(n):
            a,b = point(i,0),point(i+1,0)
            m.quad((a[0],F-.12,z-.03),(b[0],F-.12,z-.03),
                   (b[0],F-.12,b[2]),(a[0],F-.12,a[2]),glass("475b60"))
            m.quad(a,b,point(i+1,.17),point(i,.17),bisque)

    for x,w in [(-2.25,1.46),(0,2.84),(2.25,1.46)]:
        light(face,x+3.884,5.03,w,2.93)
    arch(7.99,.89,6.06)
    for x in (-1.51,1.51):
        trim(x,4.91,.16,3.87,.22)
    for sign in (-1,1):
        x = sign*3.46
        trim(x,0,.79,9.52,.19)
        trim(x,0,.82,.85,.27,stone)
        trim(x,9.52,.78,35.98,.14)
        trim(x,8.26,.51,1.05,.42,stone)
        trim(x,8.61,.32,.56,.49,bisque)
        trim(sign*3.13,9.84,.17,34.04,.23,bisque)
        if m.detail:
            for i in range(43 if sign == -1 else 0):
                west.panel(26.21,1+i*1.04,.77,.5,cream,.03)
            trim(sign*3.69,9.57,.075,35.81,.21,stone)
    trim(0,9.24,7.75,.31,.43)
    trim(0,8.98,.46,.55,.48,stone)

    for i in range(10):
        z = 9.92+3.48*i
        h = 2.72 if i==0 else 2.44
        trim(0,z-.35,6.24,3.48,.024,cream)
        for j in range(4):
            x = (j-1.5)*1.54
            light(face,3.884+x,z,1.29,h)
        for x in (-1.54,0,1.54):
            trim(x,z-.02,.22,h+.09,.135)
            if m.detail:
                trim(x,z,.08,h,.17,bisque)
                trim(x,z+h-.16,.31,.23,.2,stone)
        trim(0,z-.25,6.24,.17,.265,shadow)
        trim(0,z-.13,6.26,.1,.31,bisque)
        if i==9:
            arch(z+h+.03,.57,6.02)
        elif m.detail:
            for j in range(12):
                x = (j-5.5)*.51
                trim(x,z+h+.1,.21,.19,.125,stone)
                trim(x,z+h+.27,.33,.11,.185,bisque)
        if i==0:
            trim(0,z+2.84,6.27,.32,.205,shadow)
            for x in (-3.1,-1.54,0,1.54,3.1):
                trim(x,z+2.78,.2,.43,.24)
        if i>=2:
            for j,s in enumerate((2.1,4,6.1,8,11.4,13.3,15.5,17.4,20.6,22.5,24.35)):
                light(west,s,z+.08,1.14,2.12,True)
                if (j*7+i*3)%13==1:
                    west.box(s,z+.1,.86,.49,.55,zinc,.24)
        for s in (1.13,2.76,5,6.63):
            light(rear,s,z+.07,1.18,2.16,True)
    trim(0,44.32,7.54,1.18,.195)
    trim(0,44.53,7.68,.2,.32,stone)
    trim(0,45.45,7.74,.2,.4,bisque)
    for j in range(-5,6):
        x = j*.69
        tall = j in (-5,0,5)
        trim(x,44.74,.29,.99 if tall else .62,.34,stone)
        if tall:
            trim(x,45.73,.38,.17,.39)
        if m.detail:
            trim(x,44.82,.11,.41,.36,bisque)
