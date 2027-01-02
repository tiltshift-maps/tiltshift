"""Through-block loft, looking from North Moore toward Ericsson Place."""
from math import cos, sin, pi
from art import room_window, brick, metal, glass

PLACE = dict(name="39 North Moore Street", group="building",
             at=[-74.00794114, 40.72023084], angle=-7.46938,
             replace=[[0, 0, 2, 2]], view=[0, -26.7, 12, 20.12, 41, 16], frame=340)

buff = brick("d39562")
red = brick("995341")
stone = "e5d6be"
shade = "af9277"
iron = metal("343338")
bronze = metal("695044")
slate = "68646a"


def build(m):
    near = m.detail
    # The east edge follows the slight skew of the built neighbor.
    def edge(y):
        return (4.0845-.00017*y, y)

    tiers = [(-26.805, -15.95, 22.6), (-15.95, 12.55, 25.3),
             (12.55, 26.806, 22.2)]
    for a,b,h in tiers:
        m.prism([(-4.075,a), edge(a), edge(b), (-4.075,b)], 0,h,red,cap=slate)
        for x in (-3.97,3.97):
            m.box(x,(a+b)/2,h,.19,b-a,.33,shade,top=stone)
    front = m.wall((0,-26.805),(1,-26.805))
    back = m.wall((0,26.806),(-1,26.806))
    court = m.wall((-4.075,0),(-4.075,-1))

    def band(z,h,depth,tint,w=8.1):
        front.box(0,z,w,depth,h,tint,depth/2)

    def sash(wall,x,z,w,h,frame,arch=False):
        assert w>.35 and h>w/2+.35
        col = room_window("527182" if x<0 else "617c88",*wall.pt(x,z))
        if arch:
            wall.arch(x,z,w,h,frame,.045)
            wall.arch(x,z+.08,w-.16,h-.16,col,.074)
        else:
            wall.panel(x,z,w,h,frame,.047)
            wall.panel(x,z+.09,w-.18,h-.18,col,.075)
        wall.panel(x,z+h*.51,w-.1,.078,frame,.099)
        if near:
            wall.panel(x,z+.12,.041,h*.37,metal("899393"),.106)
            wall.box(x,z-.07,w+.08,.19,.092,frame,.095)

    def rail(wall,x,z,width,out,height=.94):
        wall.box(x,z+height,width+.07,.075,.074,iron,out)
        count = max(2,round(width/(.31 if near else 1.1)))
        for j in range(count+1):
            wall.box(x-width/2+width*j/count,z,.055,.055,height,iron,out)
        if near:
            wall.box(x,z+.18,width,.046,.05,iron,out)

    # Raised loading platform, two sets of doors flanking a display light.
    band(0,4.74,.12,"efe4ce",8.13)
    for x in (-2.56,0,2.56):
        front.panel(x,.73,1.85,3.53,iron,.145)
        front.panel(x,3.51,1.61,.62,glass("797b76"),.18)
        for dx in ((-.417,.417) if x else (0,)):
            front.panel(x+dx,1.36,.74 if x else 1.63,1.99,glass("344953"),.18)
            if near:
                front.panel(x+dx,.9,.61 if x else 1.44,.36,metal("494140"),.19)
                if dx:
                    front.box(x+dx*.32,1.51,.046,.078,.54,stone,.213)
    band(.01,.69,1.49,"84756a",8.02)
    band(.7,.1,1.52,"bba991",8.04)
    for k in range(4):
        front.box(1.42,0,2.22,.29,.64-.16*k,"ac9e8a",1.665+.29*k)
    for x,w in [(-1.86,4.22),(3.29,1.34)]:
        rail(front,x,.8,w,1.45)
        if near:
            for i in range(2 if x<0 else 1):
                cx=x-w/2+w*(i+.5)/(2 if x<0 else 1)
                for s in [-1,1]:
                    m.beam(front.pt(cx+s*.59,1,1.5),front.pt(cx-s*.59,1.73,1.5),.027,iron,4)
    band(4.45,.17,.34,bronze)
    band(4.62,.19,.46,stone)
    band(4.81,17.79,.012,buff,8.14)
    for i in range(4):
        z=5.02+3.36*i
        front.panel(0,z-.04,5.84,2.71,bronze,.029)
        for x in (-2.13,-.71,.71,2.13):
            sash(front,x,z,1.36,2.52,"665954")
        for x in (-1.42,0,1.42):
            m.column(x,-26.96,z,.108,2.51,stone,10 if near else 5)
            if near:
                for dz,r,h in [(0,.15,.13),(2.28,.14,.11),(2.39,.185,.12)]:
                    front.box(x,z+dz,r*2,.34,h,stone,.17)
        for dz,h,d,c in [(-.18,.16,.27,bronze),(2.51,.22,.23,stone),(2.73,.08,.32,shade)]:
            band(z+dz,h,d,c,5.97 if i!=2 else 8.09)
        if near:
            for x in (-3.66,3.66):
                for dz in (.29,1.91):
                    front.box(x,z+dz,.71,.064,.078,"c48451",.04)
    band(18.0,.21,.32,bronze)
    band(18.21,.14,.44,stone)
    for x in (-2.13,-.71,.71,2.13):
        sash(front,x,18.49,1.02,2.11,bronze,True)
        for j in range(12 if near else 6):
            n=12 if near else 6
            def voussoir(k,r):
                a=pi*k/n
                return front.pt(x+r*cos(a),20.09+r*sin(a),.135)
            m.quad(voussoir(j,.53),voussoir(j,.7),voussoir(j+1,.7),
                   voussoir(j+1,.53),stone if j%3 else shade)
        if near:
            for dx in (-.61,.61):
                front.box(x+dx,19.99,.19,.21,.13,stone,.116)
    for z,h,d,c in [(20.93,.12,.21,shade),(21.05,.62,.17,stone),
                    (21.67,.12,.28,shade),(22.19,.15,.58,bronze),
                    (22.34,.26,.66,stone)]:
        band(z,h,d,c)
    for j in range(15):
        x=(j-7)*.535
        front.box(x,21.79,.205,.47,.4,stone,.235)
        if near:
            front.box(x,21.99,.285,.55,.17,shade,.275)
            front.panel(x,21.19,.32,.3,shade,.2)
            front.panel(x,21.24,.22,.2,stone,.215)
    # Ericsson's utilitarian three-bay elevation.
    back.box(0,0,8.09,.11,4.64,iron,.055)
    for x in (-2.41,0,2.41):
        back.panel(x,.89,1.93,3.35,glass("40515a"),.15)
        back.panel(x,3.33,2,.1,iron,.18)
        back.panel(x,.89,.09,3.35,iron,.18)
    back.box(0,0,7.95,1.34,.86,slate,.67)
    back.box(0,4.35,7.98,1.53,.16,iron,.765)
    for i in range(5):
        z=5.12+i*3.34
        for x in (-2.4,0,2.4):
            sash(back,x,z,1.46,2.32,iron)
            back.box(x,z+2.32,1.78,.15,.17,"874533",.075)
        w=2 if not i else 6.72
        back.box(0,z-.21,w,1.02,.13,iron,.51)
        rail(back,0,z-.08,w,.97)
        for x in (-w/2,w/2):
            back.box(x,z+.86,.064,.97,.074,iron,.485)
            if near:
                m.beam(back.pt(x,z-.91),back.pt(x,z-.21,.91),.045,iron)
        if i and near:
            for x in (.32,1.05):
                m.beam(back.pt(x,z-3.42,.3),back.pt(x,z-.21,.79),.04,iron)
            for k in range(10):
                back.box(.685,z-3.34+k*.32,.75,.076,.052,iron,.31+k*.049)
    back.box(0,22.2,8.12,.32,.33,shade)
    for i in range(5):
        for x in (-15.7,-13.65,-8.1,-6.05,-.9,1.15,3.2):
            sash(court,x,5.25+i*3.36,1.14,2.14,bronze)
    # Setback floor faces the two deck spaces.
    for wall in (m.wall((0,-15.95),(1,-15.95)),m.wall((0,12.55),(-1,12.55))):
        for x in (-2.7,-.9,.9,2.7):
            sash(wall,x,22.93,1.61,2.06,iron)
    m.box(2.79,-2.34,25.3,2.56,5.23,3.4,"8e8376",top="beb3a1")
    m.box(2.93,21.06,22.2,2.28,4.9,2.7,"897664",top="ada498")
    for y,z in [(-21.37,22.6),(15.78,22.2)]:
        m.box(0,y,z,7.39,9.99 if y<0 else 5.96,.095,"94755c")
        if near:
            for i in range(-8,9):
                m.box(i*.42,y,z+.095,.034,9.94 if y<0 else 5.9,.018,"635549")
    rail(front,0,22.6,7.94,-.19)
    for x in (-3.14,3.14):
        m.box(x,-22.15,22.695,.95,5.93,.61,bronze)
        for i in range(4):
            m.box(x,-24.31+i*1.44,23.305,.83,1.28,.62+i%2*.19,"536047")
    m.box(-.99,4.43,25.3,2.72,4.08,.39,bronze)
    m.box(-.99,4.43,25.69,2.54,3.91,.12,glass("709799"))
    if near:
        for y in (3.3,4.43,5.56):
            m.box(-.99,y,25.81,2.62,.077,.06,stone)
    for x,y,z in [(-2.5,-13.8,25.3),(-.8,-13.8,25.3),(1,-13.8,25.3),
                  (2.7,-13.8,25.3),(-2.5,23,22.2),(-.9,23,22.2),(-2.5,25,22.2)]:
        m.box(x,y,z,1.27,1.41,.79,"a19e93")
        m.column(x,y,z+.79,.48,.09,iron,12 if near else 6)
        if near:
            m.column(x,y,z+.88,.18,.09,"b6b3a8",8)
