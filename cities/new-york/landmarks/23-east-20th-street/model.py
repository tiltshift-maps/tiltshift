"""East 20th Street loft, in axes parallel to the frontage."""
from math import cos, sin, pi
from art import brick, ashlar, metal, glass, room_window

PLACE = dict(name="23 East 20th Street", at=[-73.98917382, 40.73914595],
             angle=-28.933, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -11.5, 16, 19.38, 32, -12], frame=320)

F = -11.537
W = 2.994
R = 9.66
buff = brick("c59c79")
side = brick("956952")
stone = ashlar("d9c9ac")
cream = "f0deb9"
shade = "a38c70"
iron = metal("343c3f")
sash = metal("585853")
roof = "958d81"


def build(m):
    box = m.box
    # The Broadway building steps slightly into the party line above 22 m.
    def floor(z, top, left, cap=False):
        ring = [(left,F),(W,F),(W,R),(-W,R)]
        if left == -2.883:
            ring += [(-W,F+.28),(left,F+.28)]
        elif left != -W:
            ring += [(-W,5.48),(left,5.48)]
        m.prism(ring,z,top,side,cap=cap)

    for z, inset, depth in [(14.16,.111,.28),(14.65,.111,.28),
                            (18.28,.111,.28),(18.63,.111,.28),(22,.041,5.48-F)]:
        m.cap([(-W,F),(-W+inset,F),(-W+inset,F+depth),(-W,F+depth)],z,side)
    floor(0,14.16,-W)
    floor(14.16,14.65,-2.883)
    floor(14.65,18.28,-W)
    floor(18.28,18.63,-2.883)
    floor(18.63,22,-W)
    floor(22,32.13,-2.953,roof)
    box(0,(11.537+R)/2,0,2*W,11.537-R,21.3,side,top=roof)
    street = m.wall((0,F),(1,F))
    band = street.box
    # Pale base, narrow coursed piers and inset relief panels.
    band(.045,0,5.84,.18,10.05,stone,.07)
    band(.045,10.05,5.84,.17,22.73,buff,.065)
    for x in (-2.61,2.7):
        band(x,.1,.42,.28,9.92,cream,.12)
        if m.detail:
            for j in range(22):
                band(x,.55+j*.4,.21,.075,.25,stone,.28)
        for z in (10.1,24.2,25.16,31.02):
            band(x,z,.51,.39,.29,stone,.2)
    for z,w,d,h,paint in [(5.46,5.7,.39,.25,shade),(5.71,5.74,.44,.21,cream),
                          (9.75,5.76,.48,.28,cream),(24.49,5.77,.46,.27,stone),
                          (24.93,5.81,.69,.23,cream),(31.47,5.76,.37,.19,stone),
                          (32.59,5.8,.42,.21,cream)]:
        band(.045,z,w,d,h,paint,d/2)
    for i in range(15):
        band(-2.55+i*.37,24.76,.17,.49,.18,cream,.29)
    # Black shop transom and separate narrow residential entrance at left.
    band(.045,.14,4.86,.18,5.31,iron,.18)
    for x,w in [(-1.8,.94),(-.03,2.33),(1.81,1.04)]:
        street.panel(x,.42,w,2.82,glass("425961"),.29)
        street.panel(x,3.38,w,1.93,glass("63777a"),.29)
        if m.detail and w<1.1:
            band(x-.33,1.05,.05,.11,1.12,shade,.34)
    band(.045,0,4.95,.64,.14,stone,.31)
    # Three-sided wood oriel with shallow splayed lights.
    bay = [(-2.41,F-.14),(-1.86,F-.63),(1.95,F-.63),(2.5,F-.14)]
    m.prism(bay,5.92,9.75,sash,bottom=True)
    for i,(a,b) in enumerate(zip(bay,bay[1:])):
        face=m.wall(a,b)
        count=3 if i==1 else 1
        step=face.length/count
        assert step>.16
        for k in range(count):
            s=(k+.5)*step
            face.panel(s,6.16,step-.12,3.36,room_window("617982",*face.pt(s,6.16)))
            face.box(s,8.66,step-.04,.11,.1,iron,.04)
    for j,z in enumerate((10.66,14.25,17.84,21.43,25.62,28.87)):
        for i in range(4):
            x=-1.725+1.18*i
            h=2.68 if j<4 else 2.31 if j==4 else 1.92
            tint=room_window("526e79",x,F,z)
            band(x,z-.07,1.1,.13,h+.14,sash,.2)
            street.panel(x,z,.97,h,tint,.28)
            if j==5:
                for k in range(8):
                    def arc(n,r,d):
                        t=n*pi/8
                        return (x+r*cos(t),F-d,z+h+r*sin(t))
                    m.tri((x,F-.29,z+h),arc(k,.485,.29),arc(k+1,.485,.29),tint)
                    m.quad(arc(k,.485,.3),arc(k,.575,.3),
                           arc(k+1,.575,.3),arc(k+1,.485,.3),stone)
            if m.detail:
                band(x,z+h*.48,1,.085,.07,iron,.29)
                band(x,z-.14,1.13,.4,.11,cream,.19)
                if j in (1,2,3):
                    band(x,z-.73,.98,.11,.44,stone,.18)
                    band(x,z-.65,.72,.08,.27,shade,.25)
                    band(x,z-.6,.54,.07,.17,cream,.31)
        if m.detail:
            for x in (-1.135,.045,1.225):
                band(x,z-.05,.1,.21,h+.15,stone,.235)
                band(x,z+h,.16,.27,.13,cream,.22)

    # Escape landings, continuous flights and roof ladder.
    levels=[6.01,10.44,14.03,17.62,21.21,25.4,28.65]
    for k,z in enumerate(levels):
        out=1.71 if k==0 else 1.36
        band(0,z,4.18,out,.11,iron,out/2)
        band(0,z+.98,4.22,.08,.08,iron,out-.04)
        count=20 if m.detail else 4
        for i in range(count+1):
            band(-2.05+4.1*i/count,z+.105,.043,.05,.89,iron,out-.04)
        for sign in (-1,1):
            band(sign*2.05,z+.98,.065,out,.08,iron,out/2)
            if m.detail:
                m.beam((sign*1.9,F-.13,z-.76),(sign*1.9,F-out+.1,z+.03),.048,iron,4)
        if k:
            low=levels[k-1]
            for off in (.49,1.1):
                m.beam((-1.48,F-off,low+.05),(1.48,F-off,z+.05),.068,iron,4)
            if m.detail:
                for i in range(1,15):
                    band(-1.48+2.96*i/15,low+(z-low)*i/15,.21,.65,.055,iron,.79)
    for x in (1.09,1.69):
        band(x,28.69,.062,.074,4.52,iron,.81)
        band(x,32.7,.07,.83,.07,iron,.42)
    for i in range(13):
        band(1.39,29+i*.33,.61,.06,.05,iron,.81)

    east=m.wall((W,0),(W,1))
    back=m.wall((0,R),(-1,R))
    heel=m.wall((0,11.537),(-1,11.537))
    for wall,positions,base in [(east,(-6.43,-.26,6.55),17),(back,(-1.76,0,1.76),22),
                                (heel,(-1.76,0,1.76),0),(east,(10.57,),6)]:
        for z in (2,6.57,10.88,14.47,18.06,21.65,25.66,29.01):
            if z<base or (wall==heel or base==6) and z>19:
                continue
            for x in positions:
                wall.panel(x,z,1.11,2.22,sash,.03)
                wall.panel(x,z+.09,.93,2.03,room_window("52646a",*wall.pt(x,z)),.06)
                if m.detail:
                    wall.box(x,z-.09,1.28,.21,.11,stone,.08)
                    wall.box(x,z+1.12,1,.08,.07,iron,.065)

    # Low surround, stair enclosure and tank with a solid bearing plate.
    box(2.88,-.94,32.13,.21,21.2,.67,buff)
    box(-2.83,-.94,32.13,.22,21.2,.67,buff)
    box(.02,9.52,32.13,5.47,.24,.67,buff)
    box(0,F+.09,32.13,5.64,.22,.67,buff)
    box(-1.41,5.63,32.13,2.65,7.7,3.57,side,top="857970")
    box(-1.41,5.63,35.7,2.74,7.82,.12,shade)
    box(-.85,-7.8,32.13,2.3,2.46,.55,shade,top="d4c8ad")
    box(-.72,-3.26,32.13,1.55,4.6,.36,"cdbfa7")
    for y in (-8.8,-5.5,1.5,6.7):
        box(1.37,y,32.13,1.26,1.53,.76,"bdb5a3")
        if m.detail:
            m.column(1.37,y,32.89,.51,.1,iron)
            m.column(1.37,y,32.99,.36,.05,sash)
    x,y=-1.31,3.48
    n=16 if m.detail else 10
    box(x,y,35.82,2.72,2.72,.27,iron)
    m.column(x,y,36.09,1.32,2.93,"977153",n)
    for z in (36.12,37.48,38.91):
        m.column(x,y,z,1.35,.08,iron,n)
    m.column(x,y,39.02,1.4,.56,"b09171",n,upper=.11)
