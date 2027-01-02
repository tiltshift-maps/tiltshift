"""West 23rd loft. Local x follows the storefront toward Seventh Avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="241 West 23rd Street", group="building",
             at=[-73.996911, 40.74494428], angle=-28.97,
             view=[0, -9, 13.6, 19.64, 61, 39], frame=340,
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-6.162, -14.11), (-5.6, -14.11),
                           (-5.6, -4.55), (-6.162, -4.55)]])

F = -14.113
stone, shade = "cdb89e", "997f69"
iron, patina = metal("265649"), metal("497763")
sash = metal("323438")


def build(m):
    box = m.box
    box(0, 0, 0, 12.326, 28.226, 26.5, brick("aa8270"), top="c7c3b6")

    def front(x, z, w, h, paint, out=.12, start=0):
        box(x, F-(start+out)/2, z, w, out-start, h, paint)

    # A warm grey brick field, with banded stone returns.
    front(0, 4, 11, 21.55, brick("ac9280"), .065)
    for x in (-5.69, 5.69):
        front(x, .16, .94, 25.45, stone, .21)
        if m.detail:
            for i in range(49):
                front(x, 8.25+i*.35, .96, .065, shade, .24, .19)
            front(x, .12, .95, .48, shade, .33)
            front(x, 3.64, .96, .27, stone, .34)
    for z, h, d, color in ((3.88,.26,.38,shade),(7.79,.22,.37,stone),
                           (8.01,.14,.46,shade),(21.81,.23,.36,stone),
                           (22.04,.13,.44,shade),(25.27,.28,.43,patina)):
        front(0, z, 12.31, h, color)

    def opening(x, z, w, h, pane, split=True):
        front(x, z, w, h, sash, .155, .055)
        front(x, z+.105, w-.21, h-.21, pane, .18, .15)
        if split:
            front(x, z+.06, .12, h-.12, sash, .22, .17)
        if m.detail:
            front(x, z+h*.53, w-.14, .094, sash, .25, .16)
            front(x, z-.12, w+.21, .13, stone, .325)
            front(x, z+h, w+.19, .16, shade, .195)

    # Tall piano nobile and four brick spandrels. Central translucent blocks.
    for i, z in enumerate((4.38, 8.34, 11.78, 15.22, 18.66)):
        h = 3.12 if not i else 2.42
        for j, x in enumerate((-3.66, 0, 3.66)):
            tint = ("435560", "728984", "40515a")[j]
            opening(x, z, 2.86 if not i else 2.54, h, room_window(tint,x,F,z))
            if m.detail and j == 1:
                for k in (-.87,-.58,-.29,.29,.58,.87):
                    front(k,z+.11,.033,h-.22,"536760",.203,.18)
                for k in range(1, int((h-.21)/.27)):
                    front(x,z+.1+k*.27,2.3,.035,"546560",.213,.18)
            if m.detail and (i,j) in ((1,2),(3,0),(4,2)):
                front(x+.55,z+.08,.87,.46,"b2ac9e",.55,.17)
                for k in range(4):
                    front(x+.55,z+.15+k*.09,.69,.043,sash,.575,.55)
        if i:
            front(0,z-.2,10.44,.15,stone,.265)
    for j in range(6):
        x = (j-2.5)*1.73
        opening(x,22.38,1.47,2.56,room_window("485765",x,F,22.38),False)
        if j < 5:
            front(x+.865,22.19,.24,3.04,patina,.31)
    # The crown breaks at the fire ladder.
    for a,b in ((-6.16,-2.4),(-1.32,6.16)):
        for z,h,d,c in ((25.55,.62,.48,iron),(26.17,.29,.81,patina),
                        (26.46,.29,.97,iron),(26.75,.17,1.04,patina)):
            front((a+b)/2,z,b-a,h,c,d)
        if m.detail:
            for j in range(int((b-a)/.43)):
                front(a+.23+j*.43,25.67,.18,.5,patina,.76,.45)

    # Storefront with a distinct right-hand residential portal.
    front(0,0,10.44,3.87,sash,.116)
    for x,w in ((-4.2,1.78),(-2.13,2.14),(-.12,1.66),(1.96,2.23),(4.22,1.54)):
        front(x,.27,w,2.65,glass("45616a"),.154,.11)
        if m.detail:
            front(x,2.4,w,.09,iron,.19,.15)
            if x in (-.12,4.22):
                front(x-.52,.87,.078,.63,stone,.245,.15)
    front(3.28,.04,.32,3.76,stone,.27)
    front(-.97,3,8.16,.73,iron,.21)
    front(4.26,2.85,1.85,.78,"374362",1.24)
    escape(m)

    # Plain yard elevation and exposed flank above the lower western roof.
    for i in range(6):
        z=4.62+3.5*i
        for x in (-4.44,-1.55,1.55,4.44):
            box(x,-F+.04,z,1.92,.12,2.27,room_window("475662",x,-F,z))
            if m.detail:
                box(x,-F+.114,z,.084,.07,2.27,sash)
                box(x,-F+.14,z+1.15,1.92,.075,.087,sash)
                box(x,-F+.105,z-.13,2.15,.28,.13,stone)
    roof(m)


def escape(m):
    def rod(a,b,r=.032):
        m.wire(a,b,r,"285749")

    y=F-1.41
    for i in range(6):
        z=4.26+3.56*i
        m.box(-.2,F-.75,z-.15,5.34,1.38,.15,iron)
        for x in (-2.8,2.4):
            rod((x,y,z+1),(x,F,z+1),.045)
            rod((x,F,z-1),(x,y,z-.12),.055)
        rod((-2.8,y,z+1),(2.4,y,z+1),.055)
        count=26 if m.detail else 8
        for j in range(count+1):
            x=-2.8+5.2*j/count
            rod((x,y,z),(x,y,z+1),.045 if j%4==0 else .023)
        if m.detail:
            rod((-2.8,y,z+.38),(2.4,y,z+.38))
        if i<5:
            for dy in (.16,.86):
                for dz in (0,.81):
                    rod((1.78,y+dy,z+dz),(-1.77,y+dy,z+3.56+dz),.058)
                for k in range(5):
                    x=1.78-.8875*k
                    rod((x,y+dy,z+.89*k),(x,y+dy,z+.89*k+.81))
            for k in range(1,15):
                m.box(1.78-3.55*k/15,y+.51,z+3.56*k/15-.07,
                      .25,.74,.07,patina)
    for x in (-2.22,-1.5):
        rod((x,F-.59,22.06),(x,F-.59,27.3),.052)
    for i in range(15):
        rod((-2.22,F-.59,22.32+i*.35),(-1.5,F-.59,22.32+i*.35))


def roof(m):
    for s in (-1,1):
        m.box(6.045*s,0,26.5,.23,28.22,.4,"938675")
        m.box(0,13.99*s,26.5,11.86,.24,.4,"938675")
    m.box(4.58,-8.82,26.5,3.08,4.4,2.83,brick("a67866"))
    m.box(4.58,-8.82,29.33,3.15,4.48,.17,"ded6c7")
    m.box(2.99,-8.8,26.51,.13,1.24,2.16,iron)
    for x,y,w in ((-1.5,-5.5,8.3),(0,-.65,11),(.18,4.53,10.6),(-3.27,12.1,4.25)):
        m.box(x,y,26.5,w,1.69,.21,"736e64")
        m.box(x,y,26.71,w-.15,1.54,.12,glass("485662"))
        if m.detail:
            n=round(w/.85)
            for k in range(1,n):
                m.box(x-w/2+k*w/n,y,26.83,.074,1.6,.055,"aaa99e")
    for x in (-4.5,-3):
        m.box(x,1.82,26.5,1.2,1.55,.65,"aba99f")
        if m.detail:
            m.column(x,1.82,27.15,.42,.06,sash,10)
