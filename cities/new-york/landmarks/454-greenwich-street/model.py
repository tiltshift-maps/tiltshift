"""Fouquet's on Desbrosses, between Washington and Greenwich."""
from art import brick, metal, glass, room_window, standing_seam

PLAN = [(-21.243,-9.171), (26.269,-16.734), (28.405,-1.966),
        (4.439,1.402), (6.470,16.607), (-18.235,20.003)]
PLACE = dict(name="Fouquet’s New York", at=[-74.009954,40.7236956], angle=0,
             group="building", view=[2,-4,14,19.15,56,-30],
             replace=[[0,0,3,3]],
             buildingCut=[[(5.9,1.18),(28.34,-1.97),(28.3,-2.2),(5.9,.91)]])

clay = brick("bc6248")
iron = metal("333239")
slate = standing_seam("475059")


def storefront(m, w, s, width, kind):
    door = kind in ('entry','lobby')
    bottom = .54 if door else .94
    w.panel(s,bottom,width,4.28-bottom,iron,.045)
    for k in range(4):
        t = s + (k-1.5)*width/4
        w.panel(t,bottom+.07,width/4-.1,4.09-bottom,glass('38434a'),.092)
    w.box(s,3.41,width,.18,.12,iron,.1)
    if door:
        for i in range(4):
            w.box(s,.135*i,width,1.13-.25*i,.135,"807976",.53-.125*i)
        if m.detail:
            for t in (s-width*.39,s+width*.39):
                m.beam(w.pt(t,.95,1.05),w.pt(t,1.47,.08),.035,"baa079")
                w.box(t,.1,.055,.055,.85,"baa079",1.05)
    if kind=='awning':
        for side in (1,-1):
            t=s+side*width/2
            m.tri(w.pt(t,4.18,.12),w.pt(t,3.51,1.58),w.pt(t,3.51,.12),'922331')
        m.quad(w.pt(s-width/2,4.18,.1),w.pt(s-width/2,3.51,1.6),
               w.pt(s+width/2,3.51,1.6),w.pt(s+width/2,4.18,.1),'d64340')
        w.box(s,3.34,width,.07,.18,'b62c38',1.58)
    if m.detail:
        w.box(s-width/2-.32,2.56,.13,.23,.94,iron,.16)
        w.panel(s-width/2-.32,2.68,.07,.7,'e3bc83',.29)


def canopy(m,w,s,width):
    w.box(s,4.45,width,2.23,.18,iron,1.08)
    w.box(s,4.61,width,2.21,.07,"858481",1.08)
    for t in (s-width/2+.18,s+width/2-.18):
        w.box(t,3.91,.1,2.18,.1,iron,1.08)
        if m.detail:
            for k in range(4):
                m.beam(w.pt(t,3.97+.51*(k%2),.05+.52*k),
                       w.pt(t,4.48-.51*(k%2),.57+.52*k),.055,iron,4)
            m.beam(w.pt(t,4.64,2.07),w.pt(t,5.92,.03),.03,iron,4)


def elevation(m,w,n,street):
    L=w.length
    pitch=(L-1.32)/n
    w.box(L/2,.02,L,.09,.86,"514c4c",.01)
    for z in (5.08,23.43,23.7,24.05):
        w.box(L/2,z,L,.19,.105,brick('ca7356'),.05)
    for i in range(n):
        s=.66+pitch*(i+.5)+(.11 if i%2==0 else -.11)
        width=pitch*.756
        if i%2==0:
            mid=.66+pitch*(i+1)
            if m.detail:
                for t in (mid-pitch+.08,mid+pitch-.08):
                    w.box(t,5.43,.09,.13,17.58,'a54f39',.055)
                for z in (5.4,22.97):
                    w.box(mid,z,2*pitch-.08,.13,.09,'aa533e',.055)
            kind='awning' if street=='south' else 'service'
            if street=='east' and i==0: kind='lobby'
            if street=='south' and i==4: kind='entry'
            storefront(m,w,mid,1.57*pitch,kind)
            if kind=='entry': canopy(m,w,mid,1.85*pitch)
        for z in (6,12.94):
            w.panel(s,z,width,6.32,iron,.04)
            if m.detail:
                for t in (s-width/2,s+width/2):
                    w.box(t,z,.102,.23,6.32,'8d4735',.103)
                w.box(s,z+6.26,width,.26,.085,'9e503c',.097)
                w.box(s,z-.045,width+.1,.29,.09,iron,.111)
            for j in range(2):
                sill=z+.13+3.13*j
                color=('465462','586471','414d5a')[(i+j+int(z))%3]
                w.panel(s,sill,width-.29,2.93,room_window(color,*w.pt(s,sill)),.083)
                if m.detail:
                    for t in (-.245,.245):
                        w.panel(s+t*width,sill,.078,2.93,iron,.134)
                    for h in (.54,2.24):
                        w.panel(s,sill+h,width-.22,.076,iron,.156)
        for t in (s-pitch*.205,s+pitch*.205):
            w.panel(t,20.03,pitch*.335,2.56,iron,.056)
            w.panel(t,20.13,pitch*.335-.19,2.36,room_window('435161',*w.pt(t,20.13)),.099)
            if m.detail:
                w.panel(t,21.3,pitch*.335,.083,iron,.15)
                w.box(t,22.54,pitch*.35,.24,.078,'944631',.10)
    if street=='east': canopy(m,w,L/2,L-1.1)
    if street=='west': canopy(m,w,L*.375,1.87*pitch)


def build(m):
    south,east,_,_,_,west=m.walls(PLAN)
    # Setbacks and plant in axes parallel and perpendicular to Desbrosses.
    def path(points):
        return [south.xy(x,-y) for x,y in points]

    court=path([(11,12),(11,24),(22,24),(22,12)])
    m.prism(PLAN,0,5,clay,cap=False)
    m.cap(court[::-1],5,'877664')
    m.sides(PLAN,5,PLAN,24.2,clay)
    m.sides(court,5,court,24.2,brick('956052'))
    m.cap(PLAN,24.2,'baa997',[court])
    for w in m.walls(court):
        for j in range(5):
            for i in range(3):
                s=w.length*(i+.5)/3
                z=6+j*3.47
                w.panel(s,z,2,2.5,room_window('384652',*w.pt(s,z)),.08)
    for wall,n,name in [(south,12,'south'),(east,4,'east'),(west,8,'west')]:
        elevation(m,wall,n,name)
        wall.box(wall.length/2,24.2,wall.length,.38,.45,clay,-.19)

    upper=path([(2.35,2.6),(45,2.6),(45,13.8),(9.7,11.4),(9.7,27.8),(1.1,27.8)])
    m.prism(upper,24.2,28.24,slate,cap='b9aa95')
    for w,n in zip(m.walls(upper),(12,3,9,4,2,7)):
        step=w.length/n
        w.box(w.length/2,28,w.length,.34,.24,iron)
        for i in range(n):
            s=step*(i+.5)
            w.panel(s,24.56,step*.78,3.14,room_window('53616e',*w.pt(s,24.56)),.08)
            if m.detail:
                w.panel(s,24.56,.1,3.14,iron,.14)
                w.box(s,24.2,step*.83,.7,.27,'847c72',.43)
                if i%3==0: w.box(s,24.47,step*.78,.57,.46,'596447',.43)
    # Eighth floor recedes to open the terrace at Greenwich.
    core=path([(4,4),(30,4),(30,11),(8.9,10.6),(8.9,25),(2.95,25)])
    m.prism(core,28.24,31.78,slate,cap='80858a')
    for w in m.walls(core)[:2]:
        count=round(w.length/3.1)
        for i in range(count):
            s=(i+.5)*w.length/count
            w.panel(s,28.46,2.32,2.83,room_window('52636c',*w.pt(s,28.46)),.09)
    for w in m.walls(upper):
        w.box(w.length/2,28.24,w.length,.18,.38,iron,-.12)
        w.box(w.length/2,29.2,w.length,.11,.1,iron,-.12)
        n=round(w.length/1.7)
        for i in range(n):
            w.box((i+.5)*w.length/n,28.62,.07,.07,.58,iron,-.12)
    for x,y,a,b in [(9,7.3,8.8,5.6),(5.8,16.4,4,11),(21,7,5,4)]:
        south.box(x,31.78,a,b,1.38,slate,-y)
        if m.detail:
            for i in range(int(a)):
                for j in range(int(b/2)):
                    m.column(*south.xy(x+i-(int(a)-1)/2,-y+j*1.7-(int(b/2)-1)*.85),
                             33.16,.41,.06,iron,8)
    for i in range(5):
        for y in (5,10):
            x=32.1+i*2.64
            south.box(x,28.24,2.25,.66,.75,'536249',-y)
            if m.detail:
                m.column(*south.xy(x, -y+(.98 if y==10 else -.98)),28.24,.42,.71,'dfc8aa',8)
