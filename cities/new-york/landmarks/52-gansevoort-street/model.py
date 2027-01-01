"""Gansevoort Street, north elevation. Station zero is the east jamb."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="52–58 Gansevoort Street", at=[-74.00703871, 40.73918796],
             angle=.317, group="building", replace=[[0, 0, 2, 2]],
             frame=420, view=[1, 12, 4.4, 20.12, 62, 236])

X, Y = 13.745, 12.905
iron = metal("34363a")
steel = metal("60656a")
stone = "ac9985"
red = brick("9e5946")
buff = brick("bd9278")
dark = "282327"


def frontage(m):
    f = m.wall((X, Y), (-X, Y))
    # Three masonry campaigns, with the taller former loading bay at center.
    for a,b,finish,h in [(0,6.8,red,8.23),(6.8,20.65,buff,8.64),(20.65,2*X,brick("ac7460"),8.23)]:
        f.box((a+b)/2, 4.2, b-a, .32, h-4.2, finish, -.16)
        f.box((a+b)/2, h, b-a, .4, .09, stone, -.15)
        if a != 6.8:
            f.box((a+b)/2, 8.78, b-a, .052, .05, iron, -.24)
            for j in range(4):
                f.box(a+.1+j*(b-a-.2)/3, 8.32, .052, .052, .46, iron, -.24)
    for i,s in enumerate([1.15,3.42,5.69,8,10.3,12.98,15.6,17.6,19.6,21.8,24.06,26.32]):
        middle = 3 <= i <= 8
        paired = i == 5
        w = 2.02 if paired else 1.02 if middle else 1.15
        z = 4.66
        h = 2.15 if middle else 1.6
        pane = room_window(("48555a","526468","3e494e")[i%3], *f.pt(s,z))
        f.panel(s,z,w+.16,h+.09,dark,.035)
        f.panel(s,z+.08,w,h-.08,pane,.07)
        f.box(s,z-.09,w+.28,.26,.11,stone,.07)
        f.panel(s,z+h*.51,w,.085,iron,.11)
        if paired:
            f.panel(s,z,w*.045,h,iron,.11)
        if middle and not paired:
            # Shallow segmental arches and individual projecting brick headers.
            for j in range(7):
                u,v = j/7-.5,(j+1)/7-.5
                def at(t, lift, out):
                    return f.pt(s+t*(w+.16),z+h+.08+.12*(1-4*t*t)+lift,out)
                m.quad(at(u,-.08,.08),at(v,-.08,.08),at(v,0,.08),at(u,0,.08),dark)
                m.quad(at(u,0,.105),at(v,0,.105),at(v,.18,.105),at(u,.18,.105),
                       ("945c48","ac7359","85503e")[j%3])
        else:
            f.box(s,z+h+.09,w+.34,.21,.21,iron if not paired else "714937",.07)
            if m.detail and not paired:
                f.box(s,z+h+.3,w+.44,.28,.07,steel,.08)

    # Separate east door, three restaurant openings, stair door and west shop.
    f.box(23.99,3.86,6.96,.2,.32,iron,.05)
    for i,(s,w,n) in enumerate([(1,1.55,1),(4.51,4.6,6),(10.25,5,6),(16.35,4.86,6),
                                 (19.74,1.3,1),(21.57,1.45,1),(23.98,2.97,2),(26.49,1.42,1)]):
        f.panel(s,.04,w,3.78,iron,.04)
        pane = room_window("354448", *f.pt(s,.26))
        f.panel(s,.26,w-.19,3.42,pane,.08)
        f.panel(s,2.89,w,.13,iron,.12)
        for k in range(1,n):
            f.panel(s+w*(k/n-.5),.2,.075,3.53,iron,.12)
        if m.detail:
            if i in (1,2,3):
                for k in range(n):
                    f.panel(s+w*((k+.5)/n-.5),3,.045,.68,iron,.12)
                f.panel(s,3.28,w,.045,iron,.14)
            if i in (0,1,4,5):
                for off in ((-.11,.11) if i==1 else (.4,)):
                    f.box(s+off,.88,.045,.09,.58,"c69b63",.18)
    # Cantilevered market shed. Leave the last shop uncovered.
    f.box(10.27,4,20.54,3.85,.16,steel,1.93,top="9a9b96")
    f.box(10.27,3.8,20.54,.14,.39,steel,3.85)
    f.box(3.84,3.78,7.6,.08,.49,"912e24",3.96)
    f.panel(3.84,3.84,7.46,.35,"e8c687",4.02)
    f.box(3.84,3.77,1.92,.13,.75,"ad4332",4.06)
    for i in range(9):
        s=.1+2.54*i
        f.box(s,3.74,.12,3.84,.26,iron,1.93)
        if m.detail:
            m.beam(f.pt(s,3.79,1.38),f.pt(s,3.02),.064,iron,4)
            for d in (1.7,3.49):
                m.column(*f.pt(s,3.56,d),.068,.18,warm("f7ba69"),6)
    if m.detail:
        for j in range(1,82):
            f.box(j*.25,4.16,.032,3.73,.035,"838583",1.92)
        for s in (2,7.22,13.34,18.98):
            m.beam(f.pt(s,2.36,.04),f.pt(s,2.36,.41),.04,iron)
            m.column(*f.pt(s,2.26,.42),.135,.22,warm("ffd9a2"),8)


def terrace(m):
    rear = m.wall((-X,-3.1),(X,-3.1))
    for j in range(9):
        s=3.35+2.58*j
        rear.panel(s,4.23,2.54,2.82,iron)
        rear.panel(s,4.31,2.39,2.6,room_window("546469",*rear.pt(s,4.31)),.07)
        rear.panel(s,4.3,.06,2.65,iron,.105)
    m.box(0,-Y+.14,4.2,2*X,.28,1.1,buff,top=stone)
    for sign in (-1,1):
        m.box(sign*(X-.14),-8,4.2,.28,9.8,1.1,buff,top=stone)
    # Low planted borders and outdoor seating groups.
    for x,y,w,d in [(-12,-8,1,6),(12,-9,1,5),(-6,-12,8,.65),(7,-12,7,.65)]:
        m.box(x,y,4.2,w,d,.51,"796453",top="536143")
        if m.detail:
            for j in range(7):
                m.dome(x+w*(j-3)/8,y+d*(j-3)/8,4.7,.42,.45+.09*(j%3),"586847",7,3)
    for x in (-7,1,8):
        m.box(x,-8,4.2,2,1,.42,"99806b")
        for y in (-6.5,-9.5):
            m.box(x,y,4.2,2.8,.85,.46,"e4d4bf")
            m.box(x,y+(y+8)*.24,4.66,2.8,.17,.37,"cdb8a1")


def plant(m):
    for x,y,w,d,h in [(-10.7,1,4.3,3,1.49),(-6.1,.6,3.4,4,1.08),
                      (-2.8,2,1.86,3,1.28),(3.6,1.3,2.2,5,1.22),
                      (8.2,2.2,5.7,2.3,1.48),(10.2,-.5,3.4,2,.95)]:
        m.box(x,y,7.2,w,d,.28,iron)
        m.box(x,y,7.48,w-.16,d-.16,h-.28,metal("959893"),top="babcb6")
        if m.detail:
            for s in (-1,1):
                m.column(x+s*w*.212,y,7.2+h,min(w,d)*.188,.08,iron,10)
                m.column(x+s*w*.212,y,7.28+h,.13,.05,steel,6)
            for k in range(4):
                m.box(x,y+d/2-.06,7.6+k*.12,w*.84,.06,.057,steel)
    for x in (-.95,.65):
        m.box(x,1.8,7.2,1,8,.82,"cdcac0")
        if m.detail:
            for j in range(8):
                m.box(x,j-1.7,8.02,1.02,.06,.045,steel)
    for x in (-9,7):
        m.box(x,10,7.2,1.48,.92,.23,"d8d3c7",top=glass("65757b"))


def build(m):
    m.box(0,0,0,2*X,2*Y,4.2,brick("945d48"),top="d2bfaa",bottom=False)
    m.box(0,(Y-.32-3.1)/2,4.2,2*X,Y-.32+3.1,3,red,top="b9b9b1",bottom=False)
    for x in (X-.13,-X+.13):
        m.box(x,4.74,7.2,.26,15.66,.92,red,top=stone)
    m.box(0,-2.97,7.2,2*X-.52,.26,.56,red,top=stone)
    frontage(m)
    terrace(m)
    plant(m)
