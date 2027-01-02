"""Eagle Warehouse. Local north faces West 22nd, east is toward Tenth."""
from art import brick, glass, metal, room_window

PLACE = dict(name="The Eagle Warehouse", group="building",
             at=[-74.00640578, 40.74754114], angle=-29,
             frame=360, view=[0, 10, 9.8, 20.12, 39, 176], replace=[[0, 0, 2, 2]])

WEST, EAST, FRONT = -18.314, 19.876, 12.95
RETURN, BACK, END = -10.927, -11.374, -18.096
COURT = -2.19
red = brick("aa5742")
buff = brick("aa907b")
trim = "c2b5a0"
iron = metal("393c41")
slate = "817e79"


def build(m):
    # Shared survey edge with 530, insetting the last centimetre at the back.
    base = [(WEST, END), (RETURN, END), (RETURN, BACK), (19.861, BACK),
            (EAST, FRONT), (WEST, FRONT)]
    upper = [(WEST, END), (RETURN, END), (RETURN, COURT), (19.867, COURT),
             (EAST, FRONT), (WEST, FRONT)]
    m.prism(base, 0, 4.5, buff, cap="ada8a0")
    m.prism(upper, 4.5, 19.8, buff, cap="b7aea2")
    front = m.wall((EAST, FRONT), (WEST, FRONT))
    width = front.length
    bay = width / 5
    mid = width / 2
    front.box(mid, 4.35, width, .12, 15.85, red, .04)
    front.box(mid, 19.57, width, .28, .15, "814034", .1)
    front.box(mid, 20.2, width, .33, .14, trim, .04)
    # Narrow pilasters ending on stepped brick corbels.
    for j in range(6):
        s = max(.23, min(width-.23, j*bay))
        front.box(s, 4.62, .45, .22, 15.47, brick("9c4937"), .13)
        if m.detail:
            for i in range(3):
                front.box(s, 4.38+i*.08, .33+i*.05, .18, .08, red, .01+i*.04)
            front.box(s, 19.25, .55, .19, .13, trim, .21)

    def sash(w, s, z, size, height, arch=False, guard=False):
        assert size > .3 and height > size/2+.2
        tone = ("55707a", "69828a", "495f6c", "809095")[int(s*9+z*2)%4]
        pane = room_window(tone, *w.pt(s, z))
        if arch:
            w.arch(s, z, size, height, pane, .16, 8 if m.detail else 4)
        else:
            w.panel(s, z, size, height, pane, .16)
        if m.detail:
            upright = height - (size/2 if arch else 0)
            for d in (-1, 1):
                w.box(s+d*(size/2+.03), z, .07, .115, upright, iron, .14)
            w.panel(s, z+height*.49, size, .075, iron, .21)
            w.panel(s, z, size, .07, iron, .20)
            if arch:
                from math import pi, sin, cos
                for i in range(8):
                    def point(k, r):
                        return w.pt(s+r*cos(k*pi/8), z+upright+r*sin(k*pi/8), .19)
                    r = size/2
                    m.quad(point(i,r), point(i,r+.08), point(i+1,r+.08), point(i+1,r), iron)
            if guard:
                for off in (.18,.35,.52):
                    m.wire(w.pt(s-size/2,z+off,.22), w.pt(s+size/2,z+off,.22), .018, iron)
                for dx in (-.32,.32):
                    m.wire(w.pt(s+dx,z,.22), w.pt(s+dx,z+.65,.22), .022, iron)

    for j in range(5):
        centre = (j+.5)*bay
        for floor in range(4):
            z = 5.04+floor*3.68
            front.box(centre, z-.15, 7.15, .25, .15, trim, .14)
            if floor < 3:
                front.box(centre, z+2.61, 7.14, .16, .24, "b6aa98", .11)
            for k in range(4):
                sash(front, centre+(k-1.5)*1.78, z, 1.29, 2.86 if floor==3 else 2.61,
                     floor==3, floor==0)
        # Storefront openings, with transoms above the paired gallery doors.
        front.box(centre, 0, bay-.16, .16, 3.66, iron, .05)
        for k in range(6):
            pitch = (bay-.34)/6
            s = centre+(k-2.5)*pitch
            door = (j,k) in ((1,0),(1,1),(2,3),(3,2),(3,3))
            vent = (j,k)==(1,5)
            z = .055 if door else .34
            front.panel(s, z, pitch-.06, 3.59-z,
                        "858883" if vent else glass("aac1bd" if j<2 else "79999f"), .16)
            if m.detail:
                front.box(s-pitch/2, z, .045, .12, 3.61-z, metal("b0b0a6"), .15)
                if door:
                    front.panel(s, 2.48, pitch-.06, .085, trim, .21)
                    front.box(s+(.44 if k%2==0 else -.44), .88, .055, .14, .57, trim, .21)
                if vent:
                    for i in range(25):
                        front.panel(s, .4+i*.125, pitch-.1, .04, iron, .19)
        if j:
            front.box(j*bay, 0, .29, .36, 3.68, iron, .09)
    front.box(mid, 3.66, width, .54, .72, metal("44474c"), .22)
    if m.detail:
        front.box(mid, 4.38, width, .6, .075, "8d8882", .21)

    for a,b,n,first in [((RETURN,COURT),(19.867,COURT),16,0),
                        ((RETURN,END),(RETURN,COURT),7,0),
                        ((19.867,COURT),(EAST,FRONT),7,2)]:
        w = m.wall(a,b)
        for f in range(first,4):
            for k in range(n):
                if n==7 and k in (2,4):
                    continue
                s = (k+.5)*w.length/n
                z = 5.16+f*3.68
                sash(w,s,z,1.18,2.42)
                if m.detail:
                    w.box(s,z-.12,1.39,.24,.12,trim,.1)

    # The inset duplex storey turns around the lift and reaches the street
    # in one narrow strip. The wing continues underneath to the rear lot line.
    pent = [(WEST,-2.19),(-12.68,-2.19),(-12.68,.22),(3.91,.22),
            (3.91,-.31),(11.96,-.31),(11.96,7.8),(4.4,7.8),
            (4.4,FRONT),(.98,FRONT),(.98,10.72),(-11.38,10.72),
            (-11.38,4.82),(WEST,4.82)]
    m.prism(pent,19.8,22.9,brick("906053"),cap="aca89e")
    m.box(.98+1.71,FRONT+.055,20.34,3.42,.18,2.56,red)
    for i in (4,6,10,12,2):
        w = m.wall(pent[i],pent[i+1])
        count = int(w.length/1.85)
        for k in range(count):
            sash(w,(k+.5)*w.length/count,20.14,1.32,2.22)
    m.box(-.41,2.17,22.9,5.64,3.91,3.1,"867e74",top="c2bcb1")
    for x,y,dx,dy,z in [(14.62,4.2,1.92,7.4,19.8),(-7,6,2.5,1.25,22.9),
                        (-14.9,1.1,1.45,1.75,22.9),(6.3,3,1.1,2.4,22.9)]:
        m.box(x,y,z,dx,dy,.28,slate)
        m.box(x,y,z+.28,dx-.17,dy-.17,.19,glass("59717a"))
        if m.detail:
            for i in range(1,5):
                m.box(x,y+dy*(i/5-.5),z+.47,dx-.12,.06,.065,trim)
    for x,y,z,n in [(2.65,8.35,22.9,3),(-5.8,1.25,22.9,1),
                    (-16,9.5,19.8,2),(2.6,4.65,22.9,1)]:
        for i in range(n):
            for dx in (-.69,.69):
                cy = y+1.32*i
                m.box(x+dx,cy,z,1.21,1.19,.83,"898885",top="555657")
                if m.detail:
                    m.column(x+dx,cy,z+.83,.46,.09,"babbb3",10,cap="45474a")
                    m.column(x+dx,cy,z+.92,.14,.04,trim,8)
    # Low rear addition and terrace edges.
    for y in (-7.8,-5.6):
        for x in (-8.8,16.9):
            m.box(x,y,4.5,1.65,1.75,.34,slate,top="ccc5b7")
    for a,b,z in [((RETURN,BACK),(19.55,BACK),4.5),
                  ((RETURN,END),(RETURN,COURT),19.8),
                  ((RETURN,COURT),(19.56,COURT),19.8),
                  ((19.56,COURT),(19.56,FRONT-.3),19.8),
                  ((WEST+.26,END),(RETURN-.2,END),19.8)]:
        w = m.wall(a,b)
        w.box(w.length/2,z,w.length,.19,.44,buff,-.1,top=trim)
