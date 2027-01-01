"""Bloomingdale's SoHo. Local +Y faces Broadway, +X runs up the block."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="Bloomingdale’s SoHo", at=[-73.99894033, 40.72204599],
             angle=56.898404, group="building", view=[-1.5, 32, 11.25, 20.21, 47, 137],
             detail=52, replace=[[0, 0, 3, 3]],
             buildingCut=[[(4.32,13.492),(5.112,13.492),(5.113,37.85),(4.32,37.85)],
                          [(18.5,-22.976),(19.273,-22.967),(19.273,1.417),(18.5,1.416)]])

# NYC perimeter, clockwise. Keep the very shallow kink in Crosby Street.
outline = [(5.112,13.492),(-1.613,13.49),(-1.613,9.83),(1.201,9.831),
           (1.201,6.563),(12.907,6.566),(12.907,4.336),(14.108,4.336),
           (14.108,1.416),(19.273,1.417),(19.273,-22.967),(1.201,-23.213),
           (-16.873,-23.458),(-16.872,-1.791),(-16.872,6.995),(-8.1,6.997),
           (-8.1,8.406),(-8.099,38.38),(5.113,38.383)]
cream, ivory, shade = 'ddcbb3', 'f6e9d2', '9f8975'
iron = metal('454849')
roof = 'd5d1c6'


def broadway(m):
    w = m.wall(outline[18], outline[17])
    mid = w.length/2
    w.panel(mid,0,w.length,24.85,cream,.022)
    step = (w.length-.92)/6

    def archivolt(s,z,r,depth,color):
        n = 10 if m.detail else 6
        def point(i,rad,d):
            return w.pt(s+rad*cos(pi*i/n),z+rad*sin(pi*i/n),d)
        for i in range(n):
            a,b = point(i,r,depth),point(i+1,r,depth)
            m.quad(a,point(i,r+.12,depth),point(i+1,r+.12,depth),b,color)
            if m.detail:
                m.quad(a,b,point(i+1,r,.07),point(i,r,.07),shade)

    # A single order at the shop, then two giant orders with pierced spandrels.
    for order,(base,spring,split) in enumerate([(0,4.72,None),(6.38,13.68,10.33),
                                                 (15.36,21.78,18.55)]):
        stone = ivory if not order else cream
        for i in range(6):
            s = .46+(i+.5)*step
            sill = base+.26
            if split:
                w.panel(s,sill-.08,1.77,split-sill+.16,shade,.055)
                w.panel(s,sill,1.57,split-sill,room_window('526574',*w.pt(s,sill)),.09)
                w.box(s,split,1.76,.16,.12,ivory,.12)
                if m.detail:
                    for k in range(-3,4):
                        x=s+k*.217
                        w.panel(x,split+.2,.16,.18,shade,.085)
                        w.panel(x,split+.23,.12,.13,cream,.11)
                sill=split+.6
            r=.80 if order else .87
            day = '526880' if order else '263a42'
            pane = room_window(day,*w.pt(s,sill))
            w.arch(s,sill,2*r,spring+r-sill,pane,.091,10 if m.detail else 6)
            archivolt(s,spring,r,.22,ivory)
            if m.detail:
                archivolt(s,spring,r+.12,.16,stone)
                w.box(s,spring+r+.035,.17,.17,.24,cream,.225)
                frame = 'd0c3af' if order else iron
                w.panel(s,spring-.06,2*r,.075,frame,.12)
                w.panel(s,sill,.055,spring+r-sill,frame,.13)
                if split:
                    w.panel(s,base+.26,.055,split-base-.26,frame,.13)
                    for h in ((base+split)/2,sill+1.22):
                        w.panel(s,h,1.58,.048,frame,.13)
            if not order and i in (2,3):
                w.box(s,.04,1.82,.32,.12,iron,.16)
                w.box(s,3.03,1.94,.82,.15,iron,.39)
                for j in (-1,1):
                    w.panel(s+j*.4,.17,.74,2.82,glass('28313a'),.15)
                    if m.detail:
                        w.box(s+j*.13,1.03,.038,.08,.79,ivory,.2)
        for i in range(7):
            s=.46+i*step
            x,y=w.xy(s,.19)
            m.column(x,y,base,.195,spring-base-.22,stone,10 if m.detail else 6,.159)
            m.column(x,y,spring-.29,.17,.29,ivory,8,.27)
            if m.detail:
                for z,r,h in ((base,.243,.16),(base+.21,.21,.08),
                              (spring-.36,.205,.08),(spring-.075,.264,.09)):
                    m.column(x,y,z,r,h,stone,10)
                for dx in (-.105,0,.105):
                    w.box(s+dx,spring-.25,.066,.09,.154,cream,.39)
    for s in (.18,w.length-.18):
        w.box(s,0,.36,.42,24.6,cream,.13)
        w.box(s,6,.46,.61,.51,ivory,.21)
        if m.detail:
            for i in range(45):
                w.box(s,6.55+i*.386,.35,.12,.306,ivory,.35)
            w.box(s,23.7,.42,.75,1.23,cream,.32)
            m.column(*w.xy(s,.32),24.93,.15,.23,ivory,8,.09)
    for z,d,h,color in [(5.87,.41,.18,shade),(6.05,.56,.33,ivory),
                         (15.04,.44,.32,cream),(23.47,.48,.18,ivory),
                         (24.18,.72,.26,shade),(24.44,.91,.42,ivory)]:
        w.box(mid,z,w.length,d,h,color,d*.45)
    if m.detail:
        for i in range(30):
            s=.6+i*(w.length-1.2)/29
            w.arch(s,22.93,.245,.5,shade,.07,6)
            if i%5==2:
                w.box(s,23.64,.22,.52,.54,cream,.29)
            else:
                w.box(s,23.74,.15,.32,.44,ivory,.27)
        for i in range(36):
            w.box(.23+i*(w.length-.46)/35,24.85,.032,.04,.49,iron,.11)
        w.box(mid,25.32,w.length-.38,.05,.05,iron,.11)


def crosby(m,w,top,stories):
    span = w.length/9
    floor = (top-5.75)/(stories-1)
    trim = 'bda591' if stories==5 else '957869'
    w.box(w.length/2,0,w.length,.17,4.97,iron,.04)
    for i in range(9):
        s=(i+.5)*span
        w.panel(s,.32,1.73,4.24,room_window('334854',*w.pt(s,.32)),.15)
        if m.detail:
            w.box(s,3.46,1.79,.1,.11,iron,.2)
            w.box(s,.31,.075,.09,4.27,iron,.19)
            if i in (7,8) and stories==5:
                w.box(s,3.12,span,.84,.16,iron,.5)
        for j in range(stories-1):
            sill=5.55+j*floor
            h=floor-.98
            w.panel(s,sill-.07,1.42,h+.15,'503733',.034)
            w.panel(s,sill,1.22,h,room_window('435361',*w.pt(s,sill)),.07)
            if m.detail:
                w.box(s,sill+h,1.55,.23,.21,trim,.1)
                w.box(s,sill-.14,1.45,.26,.14,trim,.1)
                w.panel(s,sill+h*.49,1.22,.08,iron,.11)
                w.panel(s,sill,.058,h,iron,.11)
    for i in range(10):
        w.box(i*span,.01,.22,.33,4.94,'64615b',.17)
        if m.detail and i%3==0:
            w.box(i*span,5.1,.31,.19,top-5.54,brick('955640'),.085)
    for z,d,h in [(4.9,.46,.28),(top-.59,.32,.29),(top-.3,.57,.4)]:
        w.box(w.length/2,z,w.length,d,h,iron,d*.42)
    if m.detail:
        for i in range(27):
            w.box((i+.5)*span/3,top-.87,.21,.33,.32,trim,.19)


def build(m):
    masonry=brick('925544')
    # Divide the stepped plates at the survey break lines.
    joint=(-16.872,1.36)
    elbow=(-8.1,1.36)
    low=[joint,outline[14],outline[15],elbow]
    south=outline[:5]+[outline[11],outline[12],outline[13],joint,elbow]+outline[15:]
    north=outline[4:12]
    for ring,z,wall in [(low,3.7,masonry),(south,24.4,masonry),(north,26,brick('a66047'))]:
        m.prism(ring[::-1],-.22,z,wall,cap=roof)
    booth=[(-16.873,-22.74),(-13.85,-22.74),(-13.85,-19),(-13.24,-19),
           (-13.24,-11.63),(-16.872,-11.63)]
    m.prism(booth,24.4,26,masonry,cap='888788')
    m.box(3.0,1.98,26,3.44,9.13,4.7,'a59b90',top='cecbc4',bottom=False)
    for x in (1.3,4.7):
        m.box(x,1.98,30.49,.13,9.13,.21,'e5dfd1')
    # Short parapets and the central change in roof height.
    for a,b,z in [(15,17,24.4),(18,0,24.4),(9,10,26),(4,5,26),(12,13,24.4)]:
        wall=m.wall(outline[a],outline[b])
        wall.box(wall.length/2,z,wall.length,.19,.35,'b4a797',-.097)
    m.box(1.31,-12.85,26,.18,20.45,.33,'b7a28b')
    # Tank and skylight on the north half of Crosby.
    m.column(10.4,3.45,26,1.63,.8,iron,12)
    m.column(10.4,3.45,26.8,1.89,2.83,'897363',16)
    m.column(10.4,3.45,29.63,2.04,.87,metal('868786'),16,.12)
    for h in (27.1,28.3,29.4):
        m.column(10.4,3.45,h,1.93,.074,iron,16)
    m.box(8,-13,26,4,4.7,.34,'877e71')
    for a,b in m_edges([(6,-15.35),(10,-15.35),(10,-10.65),(6,-10.65)]):
        m.tri((*a,26.34),(*b,26.34),(8,-13,27.83),glass('648187'))
        if m.detail:
            m.beam((*a,26.34),(8,-13,27.83),.058,iron)
    for x,y,z in [(16,-18,26),(16,-14.8,26),(13.5,-18,26),(-12,-14,24.4),(-2.75,11.5,24.4)]:
        m.box(x,y,z,1.76,2.61,1.05,'ada99f',top='e2ded0',bottom=False)
        if m.detail:
            for dy in (-.63,.63):
                m.column(x,y+dy,z+1.05,.47,.09,iron,10)
            for j in range(4):
                m.box(x,y+1.32,z+.21+j*.17,1.52,.07,.08,iron)
    if m.detail:
        for x in range(-7,5):
            start = 13.55 if x > -2 else 1.86
            m.box(x,(start+37.86)/2,24.4,.038,37.86-start,.034,'bcb6ac')
        for i in range(7):
            m.box(3,6.57,27+i*.24,2.52,.09,.13,iron)
    broadway(m)
    crosby(m,m.wall(outline[12],outline[11]),24.4,5)
    crosby(m,m.wall(outline[11],outline[10]),26,6)


def m_edges(points):
    return zip(points,points[1:]+points[:1])
