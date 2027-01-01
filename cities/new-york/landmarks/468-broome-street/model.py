"""The corner and middle triplets of the Arnold frontage."""
from math import pi, sin, cos
from art import room_window, metal, brick, glass

plan = [(-7.380,-15.190), (7.649,-15.190), (7.644,10.804),
        (5.790,10.804), (5.789,15.709), (-7.387,15.709)]
PLACE = dict(name="466–468 Broome Street", group="building",
             at=[-74.00110644,40.72268241], angle=-32.73642,
             view=[-1,-3,12,19.95,58,64], replace=[[0,0,3,3]],
             buildingCut=[[(-6.83,14.99),(5.788,14.99),(5.788,15.708),(-6.83,15.708)]])

limestone = 'dec8a5'
light = 'f1dfbd'
shade = 'aa9072'
iron = metal('e1e5df')
frame = metal('303e40')
slate = metal('505359')
sills = [6.78,11.14,15.60,19.83]


def sash(m,w,x,z,width,h,arched=False):
    color = ('36505a','49606a','334a50','536972')[int(x*5+z)%4]
    pane = room_window(color,*w.pt(x,z))
    for d,b,c in ((.055,.14,frame),(.086,0,pane)):
        if arched:
            w.arch(x,z-b/2,width+b,h+b,c,d,10 if m.detail else 6)
        else:
            w.panel(x,z-b/2,width+b,h+b,c,d)
    if m.detail:
        w.panel(x,z+h*.49,width,.077,frame,.108)
        w.panel(x,z,.049,h,frame,.111)
        w.box(x,z-.16,width+.29,.23,.12,light,.05)


def arcade(m,w,x,z):
    spring = z+2.32
    sash(m,w,x,z,1.48,3.06,True)
    if not m.detail:
        return
    for inner,outer,d,c in [(.82,1.024,.127,shade),(.85,.99,.151,light),(.895,.93,.16,limestone)]:
        def arc(i,r):
            a=pi*i/12
            return w.pt(x+r*cos(a),spring+r*sin(a),d)
        for i in range(12):
            m.quad(arc(i,inner),arc(i,outer),arc(i+1,outer),arc(i+1,inner),c)
    w.box(x,spring+.81,.245,.29,.36,light,.10)
    w.box(x,spring+1.11,.33,.34,.09,limestone,.1)


def shop(m,w):
    mid=w.length/2
    w.box(mid,0,w.length,.47,.71,'292933',.2)
    w.panel(mid,.71,w.length,4.45,iron,.043)
    for i in range(6):
        x=1.45+i*2.42
        door=i in (0,3,4)
        bottom=1.03 if i==4 else 1.45
        top=3.67 if i==4 else 4.08
        pane=room_window('324551',*w.pt(x,bottom))
        w.panel(x,bottom,1.77,top-bottom,pane,.079)
        w.panel(x,top+.18,1.79,4.91-top,glass('485458'),.08)
        if door:
            w.panel(x,bottom,.096,top-bottom,iron,.12)
            for j in range(3):
                w.box(x,j*.23,2.04,1.14-j*.24,.235,'30303a',.55-j*.12)
        if m.detail:
            for sign in (-1,1):
                w.box(x+sign*.94,.72,.105,.16,4.23,iron,.08)
                if door:
                    w.box(x+sign*.11,1.72,.04,.17,.42,frame,.17)
            if i!=4:
                w.panel(x,.9,1.67,.38,'a3afa9',.09)
                w.panel(x,.96,1.55,.26,iron,.12)
    for i in range(7):
        x=.24+i*2.42
        w.box(x,.68,.53,.64,.23,iron,.24)
        if i%3==0:
            w.box(x,.91,.45,.51,3.84,iron,.26)
        else:
            m.column(*w.xy(x,.32),.91,.201,3.84,iron,12 if m.detail else 7,upper=.167)
        w.box(x,4.72,.54,.63,.39,iron,.25)
        if m.detail:
            for k in (-1,0,1):
                w.panel(x+k*.092,1.03,.026,3.61,'b2bcb9',.529 if i%3==0 else .53)
                m.column(*w.xy(x+k*.183,.5),4.68,.048,.32,iron,6,upper=.113)
            for z,b in [(.9,.47),(4.62,.43),(5.02,.65)]:
                w.box(x,z,b,b,.095,iron,.29)
    w.box(mid,5.11,w.length,.57,.59,iron,.23)


def trim(m,w,length):
    for z,h,d,c in [(5.7,.18,.72,iron),(14.62,.19,.39,shade),
                    (14.81,.15,.5,light),(23.2,.22,.52,light),
                    (23.42,.59,.45,'b9a889'),(24.01,.23,.89,light),(24.24,.14,.98,limestone)]:
        w.box(length/2,z,length,d,h,c,d*.39)
    if m.detail:
        for z,d in [(5.53,.68),(23.66,.83)]:
            n=round(length/.57)
            for j in range(n):
                w.box((j+.5)*length/n,z,.21,d,.34 if z>20 else .16,light if z>20 else iron,d*.39)


def broome(m,w):
    shop(m,w)
    trim(m,w,w.length)
    for i in range(6):
        x=1.45+2.42*i
        for j,z in enumerate(sills):
            if j%2:
                arcade(m,w,x,z)
                if m.detail:
                    w.panel(x,z-.92,1.63,.63,shade,.045)
                    w.panel(x,z-.84,1.48,.47,limestone,.067)
            else:
                sash(m,w,x,z,1.44,3.02)
                w.box(x,z+3.11,1.69,.19,.15,light,.06)
        if m.detail:
            w.panel(x,6.01,1.68,.49,shade if i<3 else '655549',.058)
            if i>=3:
                for k in range(-3,4):
                    w.box(x+k*.22,5.99,.09,.16,.54,light,.09)
            else:
                w.panel(x,6.08,1.55,.35,limestone,.077)
    for i in range(7):
        x=.24+i*2.42
        for z in (6.58,15.39):
            w.box(x,z,.45,.22,6.95,limestone,.043)
            w.box(x,z+6.74,.58,.32,.21,light,.081)
            if m.detail:
                if i<=3:
                    for k in range(12):
                        w.panel(x,z+k*.56,.45,.035,shade,.17)
                else:
                    w.panel(x,z+.18,.24,6.35,shade,.17)
                    w.panel(x,z+.23,.18,6.25,light,.185)
                    for r,c,d in [(.26,light,.205),(.15,shade,.22)]:
                        for k in range(10):
                            def p(t):
                                return w.pt(x+r*cos(t*pi/5),z+4+r*sin(t*pi/5),d)
                            m.tri(w.pt(x,z+4,d),p(k),p(k+1),c)
    # The historical pediment belongs over the centre three openings.
    x=11.105
    for d,c in [(0,shade),(.26,light)]:
        m.tri(w.pt(x-3.69,24.37,d),w.pt(x+3.69,24.37,d),w.pt(x,25.72,d),c)
    for sign in (-1,1):
        m.beam(w.pt(x+sign*3.69,24.38,.18),w.pt(x,25.72,.18),.235,limestone,6)
        if m.detail:
            m.beam(w.pt(x+sign*2.87,24.44,.285),w.pt(x,25.48,.285),.071,shade,5)


def greene(m,w):
    L=w.length
    # Return of the stone courses stops after the close-set pair.
    corner=m.wall(w.xy(L-5.47),w.b)
    trim(m,corner,corner.length)
    for z in [6.49,10.86,15.29,19.54,23.03]:
        w.box(L/2,z,L,.2,.144,limestone,.045)
    w.box(L/2,23.19,L,.4,.46,'9b5340',.09)
    w.box((L-5.47)/2,23.68,L-5.47,.53,.19,light,.17)
    w.panel(L/2,0,L,1.32,limestone)
    w.panel(L-2.71,.01,5.42,5.67,iron,.058)
    for i in range(10):
        x=1.68+3.13*i if i<8 else L-(3.84 if i==8 else 1.54)
        width=1.25 if i<8 else 1.51
        for j,z in enumerate(sills):
            h=3.02 if j<2 else 2.88
            sash(m,w,x,z,width,h)
            w.panel(x,z+h+.08,width+.29,.25,limestone,.066)
        if i<8:
            w.panel(x,.12,1.94,.98,glass('303c40'),.068)
            sash(m,w,x,3,2.28,2.38)
        else:
            w.panel(x,1.23,1.85,3.68,glass('344857'),.092)
            w.panel(x,3.95,1.86,.13,iron,.13)
    w.box(12.65,5.48,25.3,.23,.28,limestone,.054)
    w.box(12.65,2.77,25.3,.25,.18,shade,.07)
    for x in [L-.26,L-5.35]:
        for z in [6.55,15.4]:
            w.box(x,z,.4,.27,7.8,limestone,.06)
            if m.detail:
                for k in range(14):
                    w.box(x,z+k*.55,.51 if k%2 else .4,.16,.51,light,.15)


def roof(m):
    for w in m.walls(plan):
        w.box(w.length/2,23.2,w.length,.21,.58,'897664',-.11)
        w.box(w.length/2,23.78,w.length,.25,.09,slate,-.13)
    m.box(-.08,-6.86,23.2,14.25,15.93,.06,slate)
    m.box(-1.61,-3.17,23.26,9.94,6.32,.1,'996f56')
    for x,y,w,d in [(5.9,-7.95,3.44,5.94),(-4.85,-4.1,2.85,3.95)]:
        h=26.4 if x>0 else 25.15
        m.box(x,y,23.26,w,d,h-23.38,'836454')
        m.box(x,y,h-.12,w+.04,d+.05,.12,slate)
    # Low pitched glazed monitor across the front roof.
    for s in [-1,1]:
        y=-10.1
        a,b=(-6.48,3.54) if s==1 else (3.54,-6.48)
        m.quad((a,y,24.55),(b,y,24.55),(b,y+s*1.37,23.67),(a,y+s*1.37,23.67),glass('657983'))
        if m.detail:
            for i in range(15):
                x=-6.48+i*.715
                m.beam((x,y,24.55),(x,y+s*1.37,23.67),.052,slate,4)
    m.box(-1.47,-10.1,23.26,10.02,2.74,.41,slate)
    for x in [-6.48,3.54]:
        m.tri((x,-11.47,23.67),(x,-8.73,23.67),(x,-10.1,24.55),slate)
    for x,y in [(-4.4,13.34),(-2.15,13.34),(.1,13.34),(4.35,11.96),(5.32,-2.06)]:
        base = 23.26 if y<0 else 23.2
        height = .88
        m.box(x,y,base,1.74,1.92,height,metal('969991'))
        if m.detail:
            fan = base + height
            m.column(x,y,fan,.62,.09,frame,10)
            m.column(x,y,fan+.09,.19,.08,slate,8)
    if m.detail:
        for k in range(5):
            m.box(5.48-k*.36,13,23.2,.12,4.1,.22,metal('aaa59a'))


def build(m):
    m.prism(plan,0,23.2,brick('a44b3d'),cap='bdb9aa')
    front=m.wall(plan[0],plan[1])
    front.panel(front.length/2,0,front.length,23.2,limestone,.018)
    broome(m,front)
    greene(m,m.wall(plan[-1],plan[0]))
    roof(m)
