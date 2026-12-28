"""The Spears Building. Local X follows 22nd Street towards the High Line."""
from art import brick, metal, glass, room_window

PLACE = dict(name="The Spears Building", at=[-74.00549467, 40.74761395],
             angle=-28.95778, group="building", view=[0, -4, 14, 19.15, 39, 57],
             replace=[[0, 0, 3, 3]],
             buildingCut=[
                 [(-28.274,-13.095),(-27.68,-13.095),(-27.68,16.16),(-28.269,16.16)],
                 [(-28.269,16.12),(-7.325,16.12),(-7.325,16.883),(-28.269,16.883)]])

red = brick("b65e43")
side = brick("97523e")
stone = "d3beaa"
iron = metal("38383a")
deck = "bca693"
panes = ["547182","79919a","435969","617783","95a3a6"]


def build(m):
    # Registered outer corners, starting at the west jamb. Low L wraps the court.
    a,b,c,d,e,f,g,h,i,j = outline = [
        (-28.275,-13.096),(31.504,-13.10),(31.508,13.199),(27.108,13.2),
        (27.107,9.888),(-5.358,9.89),(-5.357,13.191),(-7.325,13.191),
        (-7.324,16.884),(-28.27,16.885)]
    k,l,n,o,p = (-28.274,-5.38),(-23.99,-5.38),(-23.99,13.46),(-11.82,13.46),(-11.82,16.884)
    main = [a,b,c,d,e,f,g,h,(-7.325,13.46),n,(-23.99,-2.3),(-25.96,-2.3),(-25.96,-5.38),k]
    m.prism(outline,0,4.1,red,"bab7ad")
    m.prism([o,(-7.325,13.46),i,p],4.1,17,side,"a19d95")
    m.prism(main,4.1,25,red,"aea69b")
    front = m.wall(a,b)
    for wall in m.walls(main):
        w = wall.length
        wall.box(w/2,25,w,.26,.78,red,-.13)
        wall.box(w/2,25.78,w,.32,.13,"c69173",-.13)

    def sash(wall,s,z,w,ht,key,frontage=False):
        mat = room_window(panes[key%5],*wall.pt(s,z))
        if not m.detail:
            wall.panel(s,z,w,ht,mat,.075)
            return
        wall.panel(s,z-.06,w+.15,ht+.12,iron,.06)
        wall.panel(s,z,w,ht,mat,.098)
        wall.panel(s,z+ht*.49,w,.088,iron,.14)
        if w>1.9:
            wall.panel(s,z,.115,ht,iron,.14)
        if frontage:
            u=s+(.46 if w>1.9 else 0)
            wall.panel(u,z-.52,.74,.34,"b8a594",.078)
            wall.panel(u,z-.47,.63,.245,"574f4d",.115)
            wall.panel(u,z-.365,.62,.036,"938477",.15)
            wall.panel(s,z-.10,w+.18,.10,"866757",.16)
        else:
            wall.panel(s,z-.16,w+.24,.13,stone,.13)

    # Narrow individual sashes west of the seam, paired loft lights to its east.
    rhythm = [(1.14+1.86*r,1.09) for r in range(13)]
    rhythm += [(25.52,1.1)]+[(28.25+3.36*r,2.31) for r in range(7)]
    rhythm += [(51.0,1.08),(53.5,2.15),(56,1.07),(58.08,1.96)]
    for row in range(5):
        z=6.25+row*3.88
        ht=[2.48,2.34,2.25,2.16,1.95][row]
        front.panel(29.89,z+ht+.045,59.77,.32,stone,.045)
        front.panel(29.89,z-.135,59.77,.12,stone,.038)
        for r,(s,w) in enumerate(rhythm):
            sash(front,s,z,w,ht,7*r+row*3+r*row,True)
        for start,end,count in [(b,c,9),(e,f,14),(c,d,2),(n,(-23.99,-2.3),7)]:
            wall=m.wall(start,end)
            for r in range(count):
                sash(wall,wall.length*(r+.5)/count,z,1.43,ht,3*r+row+count)
    for z,depth,height,tint in [(6.02,.26,.18,stone),(24.54,.19,.18,"8a412d"),
                                  (24.77,.32,.17,"ba684c"),(25.68,.37,.14,"954630")]:
        front.box(29.89,z,59.77,depth,height,tint)
    front.box(24.14,5.8,.13,.22,18.7,"674539")

    # Raised gallery fronts and inset double door beneath the suspended marquee.
    for left,right,count,doors in [(0,18.62,6,(1,)),(24.22,59.78,11,(0,3,8))]:
        span=(right-left)/count
        front.panel((right+left)/2,0,right-left,1.39,"ded1bc",.05)
        for r in range(count):
            s=left+span*(r+.5)
            door=r in doors
            w=span-.74
            front.panel(s,1.35,w+.16,3.35,iron,.075)
            front.panel(s,1.42,w,2.28 if door else 3.16,
                        room_window("97afb0",*front.pt(s,1.42)),.11)
            if m.detail:
                front.panel(s,1.42,.075,2.3 if door else 3.16,stone,.15)
                front.panel(s,3.67,w,.085,stone,.15)
                if door:
                    for t in range(6):
                        front.panel(s,3.81+t*.14,w,.057,"988d80",.15)
                    for t in range(8):
                        front.box(s,t*.177,2.45,.285,.177,"baa997",2.16-t*.285)
                    for sign in [-1,1]:
                        u=s+sign*1.12
                        m.beam(front.pt(u,1,2.25),front.pt(u,2.32,.16),.045,iron)
                        for v in [0,1]:
                            m.beam(front.pt(u,.15+v*1.26,2.25-v*2.09),
                                   front.pt(u,1+v*1.32,2.25-v*2.09),.04,iron)
    front.panel(21.42,0,5.6,5.1,"744033",.055)
    front.panel(21.42,.03,4.6,4.52,iron,.09)
    front.panel(21.42,.09,4.18,4.23,glass("685951"),.13)
    for s in [19.37,20.34,21.42,22.5,23.47]:
        front.panel(s,.05,.105,2.96,"d5caba",.18)
    front.panel(21.42,2.96,4.22,.12,"d5caba",.18)
    front.box(21.42,4.48,6.52,3.1,.33,metal("39434b"),1.49)
    for s in [19.14,23.7]:
        m.beam(front.pt(s,4.76,2.86),front.pt(s,9.56,.08),.05,iron)

    # Five CityGML roof clusters, regularized in the footprint frame.
    roofs = [
        (29.3,[(-28.27,-13.095),(-24.9,-13.095),(-24.9,-8.77),(-20.7,-8.77),
               (-20.7,-3.78),(-17.4,-3.78),(-17.4,-2.3),(-25.96,-2.3),
               (-25.96,-5.38),(-28.27,-5.38)]),
        (29.5,[(-10.3,-8.14),(-5.83,-8.14),(-5.83,-5.67),(-2.98,-5.67),
               (-2.98,-10.39),(-1.28,-10.39),(-1.28,-8.6),(2.8,-8.6),
               (2.8,-4.64),(-1.28,-4.64),(-1.28,-3.8),(-10.3,-3.8)]),
        (29.5,[(10.33,-7.72),(12.58,-7.72),(12.58,-8.71),(19.93,-8.71),
               (19.93,-3.12),(10.33,-3.12)]),
        (28.8,[(-13.16,-.88),(-6.05,-.88),(-6.05,1.48),(-4.63,1.48),
               (-4.63,9.86),(-8.2,9.86),(-8.2,4.66),(-10.67,4.66),
               (-10.67,3.99),(-13.16,3.99)]),
        (28.6,[(9.73,.08),(19.85,.08),(19.85,2),(20.2,2.66),(19.98,3.46),
               (19.04,4),(18.34,3.85),(16.82,3.85),(16.82,7.62),(10.9,7.62),
               (10.9,3.36),(9.73,3.36)])]
    for top,ring in roofs:
        m.prism(ring,25,top,"cfbfa9","ede7d9")
        for wall in m.walls(ring):
            if wall.length>3:
                wall.row(int(wall.length/1.6),25.97,2.37,1.27,glass("56676a"),.25)
                if m.detail:
                    wall.box(wall.length/2,top-.24,wall.length,.24,.16,stone)
    for x,y,w,d in [(-18.7,5.46,8.85,13.65),(2.52,3.74,10.65,10.98),
                    (25.24,-.91,9.8,20.43)]:
        m.box(x,y,25,w,d,.10,deck,bottom=False)
        if m.detail:
            for r in range(1,int(d)):
                m.box(x,y-d/2+r,25.1,w,.044,.03,"9d8878",bottom=False)
    for x,y in [(-14,-6.7),(23.1,-8.6),(6.7,-5.8),(-18.7,-.6)]:
        m.box(x,y,25,2.2,1.64,.89,"807e76",top="d6d3c8",bottom=False)
        if m.detail:
            for u in [-.51,.51]:
                m.column(x+u,y,25.89,.42,.08,iron,8)

    for x,y in [(-11.96,-10.56),(28.45,-10.48)]:
        for dx in [-1.12,1.12]:
            for dy in [-1.12,1.12]:
                m.box(x+dx,y+dy,25,.18,.18,3.85,iron,bottom=False)
                if m.detail:
                    m.beam((x+dx,y+dy,25.26),(x-dx,y+dy,28.7),.054,iron)
                    m.beam((x+dx,y+dy,25.26),(x+dx,y-dy,28.7),.054,iron)
        seg=16 if m.detail else 10
        m.column(x,y,28.72,1.88,.29,iron,seg)
        m.column(x,y,29,1.79,4.06,"99765b",seg,cap=False)
        m.column(x,y,33.06,1.9,.65,"725746",seg,upper=.12)
        if m.detail:
            for r in range(7):
                m.column(x,y,29.13+r*.62,1.83,.081,iron,seg,cap=False)
            for u in [-.29,.29]:
                m.box(x+u,y-1.88,28.68,.057,.06,4.95,iron)
            for r in range(13):
                m.box(x,y-1.89,28.86+.37*r,.58,.07,.05,iron)
