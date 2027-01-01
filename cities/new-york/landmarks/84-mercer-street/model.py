"""Through-block loft. Local x runs from Mercer to Broadway."""
from art import brick, glass, metal, room_window, standing_seam

PLACE = dict(name="84–94 Mercer Street · 513–519 Broadway",
             at=[-73.99957324, 40.72286328], angle=-33.508, group="building",
             view=[3, -1, 14, 18.64, 44, -26], replace=[[0, 0, 3, 3]],
             buildingCut=[[-19.96, 24.06, 16.18, .78], [13.85, 11.83, 36.64, .78]])

plan = [(-28.51,-18.22),(-11.79,-18.22),(-11.79,-9.09),(-9.42,-6.99),
        (-.90,-6.99),(1.21,-9.01),(1.21,-18.22),(32.17,-18.22),
        (32.17,12.22),(-11.87,12.22),(-11.87,24.45),(-28.53,24.45)]
clay = brick("b46450")
trim = "d69372"
iron = metal("69938b")
black = metal("33343e")
stone = "cda889"
roof = "d6d1bf"
floors = [0,6.15,11.35,16.15,20.6,25.05,29.55]


def escape(m, w, x, span, direction):
    for i, z in enumerate(floors[1:-1], 1):
        w.box(x,z,span,1.18,.12,black,.66)
        w.box(x,z+.99,span,.085,.09,black,1.22)
        n = int(span/.32) if m.detail else 4
        for j in range(n+1):
            w.panel(x+span*(j/n-.5),z,.065,1,black,1.24)
        if i == 5:
            continue
        # Sloped flights are open at the sides.
        a, b = x-direction*1.15, x+direction*1.15
        high = floors[i+1]
        for off in (.36,1.02):
            m.beam(w.pt(a,z,off),w.pt(b,high,off),.088,black,4)
        if m.detail:
            m.beam(w.pt(a,z+.87,1.02),w.pt(b,high+.87,1.02),.048,black,4)
            for j in range(1,14):
                t = j/14
                w.box(a+(b-a)*t,z+(high-z)*t,.22,.68,.055,black,.69)


def gable(m,w,x,width,z,h):
    a,b = x-width/2,x+width/2
    for left,right in [(a,x),(x,b)]:
        u,v = (z,z+h) if left==a else (z+h,z)
        m.quad(w.pt(left,u,.6),w.pt(right,v,.6),
               w.pt(right,v,-.65),w.pt(left,u,-.65),black)
        m.beam(w.pt(left,u,.62),w.pt(right,v,.62),.17,black,4)
    for d in (.58,-.65):
        m.tri(w.pt(a,z,d),w.pt(b,z,d),w.pt(x,z+h,d),clay)
    w.box(x,z-.15,width,.88,.22,black,.24)
    if m.detail:
        m.tri(w.pt(a+.6,z+.13,.61),w.pt(b-.6,z+.13,.61),
              w.pt(x,z+h-.36,.61),trim)


def build(m):
    well = [(-25.32,12.25),(-18.36,12.25),(-18.36,16.65),(-25.32,16.65)]
    m.sides(plan,0,plan,30.5,brick("a46150"))
    m.cap(plan,30.5,roof,[well])
    m.sides(well[::-1],24.7,well[::-1],30.5,"846f64")
    m.cap(well,24.7,"746f69")
    for k in range(2,6):
        c = m.wall(plan[k],plan[k+1])
        ccount = round(c.length/2.6)
        for i in range(1,6):
            c.row(ccount,floors[i]+.7,2.65,1.23,
                  lambda j: room_window("51626a",*c.pt((j+.5)*c.length/ccount,floors[i])))
    # West service wing wraps around the sunken light well.
    m.prism([(-18.36,3.9),(-11.87,3.9),(-11.87,24.45),(-16.18,24.45),
             (-16.18,22.9),(-18.36,22.9)],30.5,33.8,"aca498",cap="bfbbaa")
    for y,d,h in [(-16.37,3.7,2.9),(22.15,4.6,3.3)]:
        m.box(-27.05,y,30.5,2.86,d,h,clay,top="90887e",bottom=False)
    for k,a in enumerate(plan):
        if k in (7,11):
            continue
        w = m.wall(a,plan[k+1])
        w.box(w.length/2,30.5,w.length,.24,.46,"9f8070",-.13)
    # Light membrane roofs with darker perimeter decks and equipment curbs.
    for x,y,dx,dy in [(6,-11,7,5),(16,-11,10,6),(-21.7,18.8,7,4),
                      (-21.7,8,7,8),(-14,-6,4,9)]:
        m.box(x,y,30.51,dx,dy,.05,"a09889",bottom=False)
    for x,y,dx,dy in [(8,-11,2,3),(26,-9,2,4),
                      (-6,8,3,3),(5,8,3,3),(10,-1,4.4,2.3),
                      (-21,20,2,1.6),(-14,-4,3,6)]:
        m.box(x,y,30.5,dx,dy,.65,"999080",bottom=False)
        m.box(x,y,31.15,dx-.44,dy-.44,.22,glass("748185"),bottom=False)
        if m.detail:
            for j in range(1,int(dx)):
                m.box(x-dx/2+j,y,31.37,.09,dy-.4,.08,"c6c0ae",bottom=False)
    m.box(15,-11,30.56,7.6,4.5,1.57,"b3ac9c",top=roof,bottom=False)
    m.box(3,-11,30.56,3.4,4,1.28,"a9a18d",top=roof,bottom=False)
    for x,y in [(-24,7),(-21,7),(21,-14),(23,-14),(24,9),(7,-14),(19.9,-10),(19.9,-12),(-22,10),(-19.9,10)]:
        m.box(x,y,30.5,1.55,1.85,.8,metal("908c82"),bottom=False)
        if m.detail:
            m.column(x,y,31.3,.5,.09,black,8)
    # Broadway colonnades and Mercer punched sash.
    for east in (True,False):
        w = m.wall(plan[7],plan[8]) if east else m.wall(plan[-1],plan[0])
        mid = w.length/2
        bands = [(.6,4),(9.7,5),(20.74,4),(29.84,0)] if east else [
            (.56,8),(17.15,4),(25.52,8),(42.11,0)]
        w.panel(mid,0,w.length,30.5,clay,.025)
        for i,(z,end) in enumerate(zip(floors,floors[1:])):
            h = end-z
            shade = iron if east and i<5 else black
            attic = east and i==5
            if attic:
                w.box(mid,z,w.length,.42,.29,black,.34)
                w.panel(mid,z+.32,w.length,4.95,standing_seam("777982"),.06)
            if not east or not attic:
                w.box(mid,end-.22,w.length,.43,.22,stone if not east else iron,.18)
                if m.detail:
                    w.box(mid,end-.36,w.length,.34,.13,"854738",.12)
                    if not east:
                        w.panel(mid,end-1.09,w.length,.24,stone,.066)
            for (a,n),(b,_) in zip(bands,bands[1:]):
                step = (b-a-1.04)/n
                sill = z+(.14 if i==0 else .09)
                height = h-(1.12 if i else 1.01)
                if attic:
                    continue
                if east or not i:
                    w.panel((a+b)/2,sill,b-a-1,height,"29343a",.07)
                for j in range(n):
                    u = a+.52+step*(j+.5)
                    width = step-.39 if east or not i else 1.12
                    shutter = not east and (u<2 or u>w.length-2)
                    pane = black if shutter else room_window(
                        ("456070","56717b","415360")[(i+j)%3],*w.pt(u,sill))
                    if m.detail and not east and i:
                        w.panel(u,sill,width+.18,height+.07,"483b36",.09)
                    w.panel(u,sill,width,height,pane,.12)
                    if m.detail:
                        w.panel(u,sill+height*.44,width,.095,shade,.16)
                        if not i or shutter:
                            w.panel(u,sill,.084,height,shade,.16)
                        if not i and (j in (0,n-1) if east else u<4 or u>38):
                            w.box(u,.1,width,.18,.32,shade,.23)
                            w.box(u,3,width,.2,.14,shade,.21)
                    if j and (east or not i):
                        col = u-step/2
                        w.box(col,z+.02,.29,.32,height+.14,shade,.22)
                        if m.detail:
                            for level in (sill+.25,sill+height-.22):
                                w.box(col,level,.49,.45,.22,shade,.23)
                            w.panel(col,sill+.5,.09,height-.85,"96b4a4" if east else "55545a",.395)
        for a,_ in bands:
            w.box(a,0,1.02,.39,25 if east else 29.25,clay,.21)
            if m.detail:
                for z in floors[1:5 if east else 6]:
                    w.box(a,z-.86,1.1,.49,.93,trim,.22)
                    w.panel(a,z-.74,.78,.64,"904833",.49)
                for j in range(5):
                    w.panel(a,1.1+j,1.02,.13,stone,.43)
        cornice = 24.75 if east else 29.98
        w.box(mid,cornice-.76,w.length,.68,.78,"854636",.22)
        w.box(mid,cornice,w.length,1.16,.28,black,.32)
        if m.detail:
            count = round(w.length/.85)
            for j in range(count):
                w.box((j+.5)*w.length/count,cornice-.61,.3,.55,.61,trim,.57)
        if east:
            for offset,n in [(-12.67,1),(-10,2),(-6,2),(0,3),(6,2),(10,2),(12.67,1)]:
                u = mid+offset
                pediment = abs(offset) in (0,10)
                top = 31.18 if not offset else 29.52 if pediment else 28.48
                w.box(u,25.07,n*1.86+.52,.49,top-25.07,clay,.12)
                for j in range(n):
                    s = u+(j-(n-1)/2)*1.86
                    w.panel(s,25.45,1.11,2.47,room_window("476173",*w.pt(s,25.45)),.4)
                    if m.detail:
                        w.box(s,27.92,1.44,.26,.21,trim,.42)
                        w.panel(s,26.51,1.11,.09,black,.44)
                        if not offset:
                            w.panel(s,28.63,1.15,1.8,"914734",.4)
                if pediment:
                    gable(m,w,u,7.65 if not offset else 4.96,top,2.56 if not offset else 1.84)
        for side in (-1,1):
            escape(m,w,mid+side*(5.53 if east else 4.23),4.35 if east else 7.95,side)
