"""San Bernardino de Siena, Sisal. Local +X runs from the portal to the apse."""
from math import pi,sin,cos
from art import rectangle, Paint, metal

PLACE=dict(name='Ex Convento de San Bernardino de Siena',at=[-88.20985797,20.68585041],
           angle=-41.11,group='building',view=[-7,-3,6,18.81,54,131],detail=131,
           anchor=[-10,-10,11],
           replace=[[-2,1,40,46],[22,-12,11,21],[-18,33,18,23],
                    [-25,7,8,12],[-24,-39,10,9],[-2,-30,8,17],[2,-40,17,6]])
LIME=Paint('dbc4a3')
STONE=Paint('b2987b')
SHELL=Paint('c9af8a')
TRIM=Paint('f2dcb1')
SUN=Paint('e7c883')
VAULT=Paint('ccbda5')
RED=Paint('ad5d45')
DARK=metal('47382f')
WOOD=Paint('65402c')


def arcade(m,a,b,n,z,head,top,depth,paint):
    """Open arch soffits and spandrels. Faces walk with exterior to the right."""
    f=m.wall(a,b)
    step=f.length/n
    r=step*.393
    spring=head-r
    parts=8 if m.detail else 4
    for i in range(n+1):
        w=step-2*r
        f.box(i*step,z,w,depth,top-z,paint)
        if m.detail:
            f.box(i*step,spring-.11,w+.15,depth+.17,.19,TRIM)
            f.box(i*step,z,w+.12,depth+.14,.25,STONE)
    for i in range(n):
        s=step*(i+.5)
        # Front/rear spandrels and the curved surface between them.
        def p(j,side,roof=False):
            a=j*pi/parts
            return f.pt(s-r*cos(a),top if roof else spring+r*sin(a),side*depth*.5)
        for k in range(parts):
            m.quad(p(k,1),p(k+1,1),p(k+1,1,True),p(k,1,True),paint)
            m.quad(p(k,-1),p(k,-1,True),p(k+1,-1,True),p(k+1,-1),paint)
            m.quad(p(k,-1),p(k+1,-1),p(k+1,1),p(k,1),TRIM)
    f.box(f.length/2,top,f.length+step*.24,depth+.17,.18,LIME)


def merlon(m,x,y,z,w):
    m.box(x,y,z,w,w,1.03*w,SHELL,bottom=False)
    m.prism(rectangle(x,y,w+.07,w+.07),z+1.03*w,z+1.78*w,LIME,
            roof=rectangle(x,y,.12,.12))


def church(m):
    m.box(-2,-12,0,40,14,15.9,SHELL,bottom=False)
    apse=[(18,-19),(23,-19),(27,-15),(27,-9),(23,-5),(18,-5)]
    m.prism(apse,0,14.8,SHELL,cap=VAULT)
    m.prism(apse,14.8,16.35,VAULT,roof=[(21+(x-21)*.39,-12+(y+12)*.48) for x,y in apse])
    # Long limewashed vault between the nave parapets.
    n=14 if m.detail else 6
    for j in range(n):
        def edge(x,i):
            a=pi*i/n
            return x,-12-6.45*cos(a),15.9+1.83*sin(a)
        m.quad(edge(-21,j),edge(18,j),edge(18,j+1),edge(-21,j+1),VAULT)
    for y in (-18.75,-5.25):
        m.box(-2,y,15.9,40,.5,.66,LIME,bottom=False)
        for x in range(-21,18,5):
            merlon(m,x,y,16.56,.69)
    for x in (-18.58,-14.18,-9.82,-5.42):
        merlon(m,-21.53,x,17.21,1)
    m.box(-21.5,-12,15.9,1.18,14.24,1.32,LIME,bottom=False)
    front=m.wall((-22,-5),(-22,-19))
    front.arch(7,.12,4.54,6.46,TRIM,.11)
    front.arch(7,.12,3.53,5.95,WOOD,.19)
    front.box(7,11.37,3.47,.72,.41,TRIM,.22)
    front.arch(7,8.07,2.17,3.29,TRIM,.11)
    front.arch(7,8.17,1.54,2.96,DARK,.18)
    for y in (-18.77,-5.23):
        m.box(-22.18,y,0,.91,.88,17.16,LIME)
    # Narrow bell wall rises above the north corner.
    arcade(m,(-21.55,-7.9),(-21.55,-5.45),1,17.2,19.47,19.93,.86,LIME)
    m.column(-21.55,-6.68,17.84,.49,.75,DARK,8,upper=.25)
    m.box(-21.55,-6.68,18.57,.14,.14,.96,DARK)
    for x in (-15,-7,1,9,16):
        m.prism(rectangle(x,-19.88,1.77,2.1),0,12.6,STONE,
                roof=rectangle(x,-19.41,1.55,1.16))
    south=m.wall((-22,-19),(18,-19))
    for i in range(4):
        south.arch(11+8*i,10.1,1.38,2.62,DARK)
    if m.detail:
        for x in (-1.23,-.78,-.33,.12,.57,1.02):
            front.panel(7+x,.21,.06,4.91,DARK,.23)
        for z in (1.2,3.4,4.92):
            front.panel(7,z,3.32,.11,DARK,.24)
        for i in range(5):
            front.panel(6.4+.3*i,8.23,.056,2.54,STONE,.25)


def cloister(m):
    # The 2023 height depression sits inside the four inward-facing walks.
    for x,y,w,d,h in [(-14.8,9.5,14.4,29,12.1),(12,9.5,10,29,10.94),
                      (-.3,17.55,14.6,12.9,11.65),(-.3,-2.3,14.6,5.4,10.74)]:
        m.box(x,y,0,w,d,h,SHELL,top=VAULT,bottom=False)
        for f in m.walls(rectangle(x,y,w,d)):
            f.box(f.length/2,h,f.length,.32,.57,LIME)
            if m.detail and f.length>6:
                f.row(max(2,round(f.length/5)),6.97,1.89,.97,DARK)
    court=rectangle(-.25,5.75,10.5,7.5)
    m.box(-.25,5.75,0,15,11,.11,STONE,top='d9b792',bottom=False)
    for f in m.walls(court):
        a,b=f.xy(f.length),f.xy(0)
        n=4 if f.length>9 else 3
        for z in (0,4.65):
            arcade(m,a,b,n,z,z+3.85,z+4.42,.63,RED)
            f.box(f.length/2,z+4.42,f.length+1.7,2.31,.26,VAULT,1.02)
        if m.detail:
            f.box(f.length/2,4.67,f.length,.52,.93,RED)
            m.light(*f.xy(f.length/2,.9),3.11,4.3,'ffb374')
    m.column(-.25,5.75,.11,.99,.77,SHELL,12,cap=DARK)


def build(m):
    church(m)
    cloister(m)
    # High north wing and projecting corner room.
    m.box(-17.9,34.3,0,16,20.6,7.27,STONE,top=VAULT,bottom=False)
    m.box(-24.8,17.2,0,6.3,10.4,8.43,SHELL,top=VAULT,bottom=False)
    corner=m.wall((-27.95,22.4),(-27.95,12))
    corner.panel(5.2,1.69,1.94,2.36,DARK)
    corner.box(5.2,4.13,2.41,.46,.26,LIME)
    if m.detail:
        for j in range(6):
            corner.panel(4.42+j*.31,1.69,.048,2.36,STONE,.09)
    for y in (12.55,21.75,34.54,43.63):
        m.prism(rectangle(-27.43,y,3.89,1.15),0,7.26,STONE,
                roof=rectangle(-26.35,y,1.74,1.14))
    wing=m.wall((-25.9,44.6),(-25.9,24))
    wing.row(3,1.43,2.12,1.49,DARK)
    wing.arch(9.3,.1,1.93,4.28,WOOD)
    # Single-storey chapel and yard against the nave.
    for x,y,w,d,h in [(-24,-39,10,8.4,6.41),(-2,-30,8,17,6.8),(2,-40.37,16,5.74,6.36)]:
        m.box(x,y,0,w,d,h,STONE,top=VAULT,bottom=False)
        for f in m.walls(rectangle(x,y,w,d)):
            f.box(f.length/2,h,f.length,.39,.52,SHELL)
    m.box(-11.9,-42.7,0,14.36,.64,3.64,SHELL,bottom=False)
    m.box(-21.8,-28.2,0,1.21,14.4,5.84,STONE,bottom=False)
    # Unequal openings, set forward of the church door.
    arcade(m,(-27.25,11.5),(-27.25,-9.33),3,0,4.34,6.42,1.12,SHELL)
    arcade(m,(-27.25,-9.33),(-27.25,-14.67),1,0,5.34,7.35,1.31,SUN)
    arcade(m,(-27.25,-14.67),(-27.25,-35.5),4,0,4.34,6.42,1.12,SHELL)
    m.box(-24.42,-12,6.08,5.84,47.42,.4,VAULT)
    for y in (-14.48,-12,-9.52):
        merlon(m,-27.25,y,7.48,.52)
    m.box(-24,-35.17,0,7,.7,6.32,STONE,bottom=False)
    for y in (-31,-22,-12,-1,8):
        m.light(-25.1,y,4.8,7,'ffc585',True)
    m.light(-29,-12,1.1,9,'ffce8d')
    for y in (-31,-20,-7,5):
        m.light(-29.4,y,1.1,7.5,'eab779')
    # The lawn and public plaza belong to the city. Limit paving to
    # the entrance terrace and axis inside the historic block.
    with m.drape():
        m.cap(rectangle(-31,-11,7,51),.09,'d3bfa7')
        m.cap(rectangle(-49,-12,29,4.25),.08,'d9c8b3')
    for i,(x,y) in enumerate([(-50,26),(-58,16),(-43,-35),(-55,-40),
                              (28,19),(40,26),(46,-11),(21,-39),(32,-33)]):
        m.tree(x,y,0,6.4+i%4,'palm' if i in (4,6,7) else 'tree')
    if m.detail:
        # Narrow courses expose the limestone beneath the surviving lime
        # finish. Keep all openings clear and vary joints between courses.
        def courses(f,bottom,rows,step,cols):
            tones=(Paint('b9a17e'),Paint('d8bda1'),Paint('ad977c'),LIME)
            span=(f.length-.42)/(cols+.57)
            for row in range(rows):
                for j in range(cols):
                    index=(row*13+j*17+(row+1)*j)%19
                    if index>7:
                        continue
                    center=.21+span*(j+.5+.48*(row%2))
                    f.panel(center,bottom+step*row,span*.92,step*.84,tones[index%4],.051)
        courses(m.wall((-22,-5),(-22,-19)),11.91,11,.34,16)
        courses(m.wall((-22,-19),(18,-19)),13.07,6,.38,40)
        courses(wing,4.84,5,.36,23)
        courses(corner,4.68,9,.39,13)
        for y1,y2 in ((11.5,-9.33),(-14.67,-35.5)):
            courses(m.wall((-27.81,y1),(-27.81,y2)),4.76,4,.36,23)
        # Subtle voussoir joints in the central frame, with a taller key.
        f=m.wall((-27.91,-9.33),(-27.91,-14.67))
        for i in range(13):
            u,v=pi*(i+.045)/13,pi*(i+.955)/13
            def stone(a,r):
                return f.pt(2.67+r*cos(a),3.24+r*sin(a),.038)
            r=2.58 if i==6 else 2.43
            m.quad(stone(u,2.11),stone(u,r),stone(v,r),stone(v,2.11),TRIM)
        for y in (5.3,.44,-3.61):
            m.box(-22.08,y,7.4,.24,1.03,1.87,DARK)
            m.box(-22.1,y,9.29,.5,1.45,.17,LIME)
        for x in (-14,-5,4,13):
            m.box(x,-18.33,16.57,.41,1.36,.37,STONE)
        for y in (-33,-27,-20,-5,2,8):
            m.box(-32,y,.13,1.17,3.57,.66,'75834b')
