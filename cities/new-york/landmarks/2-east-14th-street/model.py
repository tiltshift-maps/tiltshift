"""The New School, Fifth Avenue between East 13th and East 14th."""
from art import glass, metal, room_window

PLACE = dict(name="The New School University Center", group="building",
             at=[-73.99350285, 40.73547387], angle=-28.883,
             view=[-4, 0, 29, 18.39, 51, 73], detail=55, replace=[[0, 0, 5, 5]])

# Counterclockwise, beginning at Fifth and 13th.
base = [(-22.139,-31.366),(23.199,-31.369),(23.2,-.449),
        (21.079,-.449),(21.079,32.13),(-22.138,32.125)]
deck = base[:2]+[(23.2,-8),(21.079,-8)]+base[4:]
hall = [(-16.95,-19.84),(14.18,-19.84),(14.15,-3.1),(2.78,-3.1),
        (2.77,9.9),(14.26,9.9),(14.26,26.59),(-16.93,26.59)]
plant = [(-14.59,-14.8),(2.8,-14.8),(2.78,24),(-14.59,24)]
bronze = metal("84695e")
joint = "382f33"
frame = "29343e"
coping = metal("bfb7ab")
roof = "d6d2c7"


def bays(w, start, end, z, h, n, out=.12):
    pitch = (end-start)/n
    w.panel((start+end)/2,z-.1,end-start,h+.2,frame,out-.06)
    for j in range(n):
        s = start+(j+.5)*pitch
        tint = ("7292a3","597787","87a2ad","688597")[(j*7+int(z))%4]
        w.panel(s,z,pitch-.095,h,room_window(tint,*w.pt(s,z)),out)


def ribbon(m, w, points, height=4.5, red=False):
    # Fold the stair enclosure back into the shingles along both edges.
    bay = 0
    for (x,z),(end,up) in zip(points,points[1:]):
        n = max(1,round((end-x)/1.95))
        for i in range(n):
            a,b = [x+(end-x)*k/n for k in (i,i+1)]
            u,v = [z+(up-z)*k/n for k in (i,i+1)]
            def pane(low,high,d,e,paint,trim=0):
                m.quad(w.pt(a+trim,u+low,d),w.pt(b-trim,v+low,d),
                       w.pt(b-trim,v+high,e),w.pt(a+trim,u+high,e),paint)
            c = ("9b3733","7c272c") if red else ("6896af","92b4c3","7798a6")
            mat = glass(c[bay%2]) if red else room_window(c[bay%3],*w.pt(a,u))
            pane(0,.85,.18,.66,metal("acb8c1"))
            if m.detail:
                pane(.85,height-.72,.66,.66,frame)
            pane(.94,height-.81,.72,.72,mat,.055)
            pane(height-.72,height,.66,.18,glass("485d6c"))
            if m.detail:
                pane(1.77,1.85,.77,.77,frame)
                pane(.29,.38,.39,.45,frame)
                if u != v:
                    pane(1.19,1.43,.8,.8,"ded5bf")
                for lo,hi,d,e in [(0,.85,.19,.68),(height-.72,height,.68,.19)]:
                    m.quad(w.pt(a,u+lo,d),w.pt(a+.08,u+lo,d),
                           w.pt(a+.08,u+hi,e),w.pt(a,u+hi,e),frame)
            bay += 1
    for x,z in (points[0],points[-1]):
        m.quad(w.pt(x,z,.1),w.pt(x,z+.85,.67),
               w.pt(x,z+height-.72,.67),w.pt(x,z+height,.1),frame)


def build(m):
    m.prism(base,0,5.2,bronze,"aaa49c")
    m.prism(deck,5.2,26.5,bronze,"657052")
    south,_,_,_,north,west = m.walls(deck)
    for w in m.walls(deck):
        L = w.length
        w.box(L/2,26.5,L,.2,.46,coping,-.1)
        if w.length < 40:
            continue
        if m.detail:
            for j in range(24):
                z = 4.3+j*.93
                w.panel(L/2,z,L,.115,joint,.045)
                w.panel(L/2,z+.12,L,.07,"b19581",.05)
            for j in range(1,round(L/4)):
                w.panel(L*j/round(L/4),4,.046,22.45,"564444",.048)
    for w,a,b in [(north,4,43.2),(west,0,21),(west,24,32),
                  (west,42,63.48),(south,0,12)]:
        bays(w,a,b,.22,3.53,round((b-a)/1.85))
        if m.detail:
            w.panel((a+b)/2,2.84,b-a,.12,frame,.2)
    for s,width in [(27.7,9),(54,18.9)]:
        west.box(s,3.84,width,3,.24,coping,1.46)
        west.panel(s,.06,5.4,3.55,frame,.25)
        for k in range(4):
            t = s+(k-1.5)*1.26
            west.panel(t,.16,1.13,2.98,glass("45616c"),.32)
            if m.detail:
                west.panel(t+.38,.96,.065,.89,coping,.4)
    for j in range(4):
        south.panel(20+6*j,.14,5.3,3.76,"494949")
        if m.detail:
            for k in range(10):
                south.panel(20+6*j,.3+k*.33,5.3,.05,"737473",.1)

    # Narrow slots between the folded galleries.
    for j in range(4):
        bays(north,23+j*4,43.2,10+j*1.86,1.02,10-2*j)
        bays(west,0,17+j*3,10+j*1.86,1.02,8+j)
        bays(west,37+j*4,63.48,12+j*1.86,1.02,13-2*j)
        bays(north,.35,15+j*4,16.65+j*1.86,1.02,7+2*j)
        bays(south,21-j*3,45.32,9+j*3.7,1.21,12+j)
    ribbon(m,north,[(.9,5),(12,5),(15,4.35),(43.2,4.35)])
    ribbon(m,north,[(1,9.75),(9,9.75),(28,19.8),(31,19.8),(34,21.15),(43.2,21.15)],4.88)
    ribbon(m,west,[(0,4.35),(11,4.35),(14,7.6),(19,7.6),(27,.1)],4.45)
    ribbon(m,west,[(0,21.15),(6,21.15)],4.88)
    ribbon(m,west,[(12,12.35),(22,12.35),(39,21.1),(63.47,21.1)],4.84)
    ribbon(m,west,[(31,.12),(41,5.4),(43,5.4)],4.5)
    ribbon(m,west,[(45,16.2),(54,16.2),(57,16.2)],4.64)
    ribbon(m,west,[(44,5.4),(62,5.4)],4.4,True)
    ribbon(m,south,[(0,21.1),(9,21.1),(24,12.9),(30,12.9),(42,5.4)],4.84)

    m.prism(hall,26.5,54.1,metal("90776b"),roof)
    for w in m.walls(hall):
        L = w.length
        n = round(L/2.4)
        for i in range(9):
            z = 27.28+3*i
            bays(w,0,L,z,1.36,n)
            if m.detail:
                w.panel(L/2,z+2.13,L,.1,joint,.05)
                w.panel(L/2,z-.24,L,.085,"c3a48e",.055)
        w.box(L/2,54.1,L,.2,.25,coping,-.1)
    m.box(8.48,3.4,26.5,11.35,12.98,4.7,bronze,top="526548")
    m.box(16.07,-11.47,26.5,3.74,16.71,13.6,metal("62534b"),top=roof)
    light = [(-17.59,-24.89),(-.38,-24.89),(.75,-19.85),(-16.95,-19.85)]
    m.prism(light,26.5,30.8,frame,glass("94a3a3"))
    if m.detail:
        for i in range(17):
            m.box(-16.5+i,-22.4,30.81,.08,4.85,.07,coping)
    m.prism(plant,54.1,64.5,metal("443839"),roof)
    for w in m.walls(plant):
        L = w.length
        w.panel(L/2,64.18,L,.3,joint)
        if m.detail:
            for j in range(23):
                w.panel(L/2,54.45+j*.42,L,.13,"756458",.06)
    # High plant penthouse, cooler bank and smaller service runs.
    m.box(-6.82,11.35,64.5,7.6,9.1,3.2,"ada99f",top=roof)
    m.box(-.93,14.93,64.5,4.4,4.08,3.2,"948f83",top=coping)
    m.box(-9.54,.14,64.5,7.1,13.3,1.33,"756e64",top=coping)
    for y in (-4.12,.14,4.4):
        m.column(-9.54,y,65.83,1.97,1.72 if m.detail else 1.87,"a69c89",12,1.68,frame)
        if m.detail:
            m.column(-9.54,y,67.55,.48,.15,coping,8)
    for x,y in [(-2,-5),(-2,1),(-11,-10),(-11,19),(-4,19)]:
        m.box(x,y,64.5,3,3.9,1.6,"9d9990",top=coping)
        if m.detail:
            for k in [-.86,.86]:
                m.column(x,y+k,66.1,.75,.2,frame,8)
