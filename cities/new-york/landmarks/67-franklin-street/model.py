"""The White building and the two-storey glass addition."""
from art import glass, metal, room_window

A = (23.52981, -8.40625)
B = (24.08795, 7.48204)
C = (-26.20188, 7.48204)
D = (-26.31019, -4.33387)
E = (-14.53652, -4.44528)
F = (-14.56960, -8.04577)

PLACE = dict(name="Cast Iron House", group="building",
             at=[-74.00400132, 40.71751469], angle=-30.871459,
             view=[8, 6, 15, 19.32, 47, -68], frame=320,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-26.308, -4.33), (-25.65, -4.33),
                           (-25.54, 6.82), (-26.206, 6.82)]])

ivory, pearl, shade = "ebdfc9", "fff5de", "baa98f"
sash = "493f38"
snow = "f6f7ee"


def front(m, w, n):
    mid = w.length/2
    pitch = (w.length-.84)/n
    levels = [0, 5.3, 9.5, 13.42, 17.17, 20.78, 23.68]
    for floor, (z, end) in enumerate(zip(levels, levels[1:])):
        heavy = floor >= 4
        height = end-z
        corn = .76 if heavy else .49
        w.box(mid, end-.31, w.length+.45, corn+.1, .31, ivory, .28)
        if m.detail:
            w.box(mid, end-.48, w.length, .48, .17, shade, .19)
            w.box(mid, end-.09, w.length+.78, corn+.27, .12, pearl, .31)
            if heavy:
                for j in range(n*4):
                    w.box((j+.5)*w.length/(4*n), end-.54, .24, .39, .24, ivory, .39)
        for j in range(n+1):
            s = .42+j*pitch
            pier = j%6 == 0
            base = .58 if floor else .37
            if pier:
                w.box(s, z, .84, .51, height-.31, ivory, .2)
                if m.detail:
                    w.panel(s, z+base, .56, height-base-.66, shade, .47)
                    w.panel(s, z+base+.07, .41, height-base-.8, ivory, .51)
            elif m.detail:
                radius = [.25,.21,.19,.18,.18,.16][floor]
                m.column(*w.xy(s,.26), z+base, radius, height-base-.63,
                         ivory, 8, upper=radius-.035, cap=False)
            width = .93 if pier else .61
            if m.detail:
                w.box(s, z, width, .58, base, ivory, .22)
                w.box(s, end-.69, width, .57, .24, pearl, .24)
                if floor in (3,4) and not pier:
                    w.box(s, z+base+.65, .4, .4, .12, pearl, .26)
            if j == n:
                continue
            x = s+pitch/2
            lobby = n == 18 and j >= 15 and not floor
            door = not floor and ((n == 6 and j in (0,3)) or
                                  (n == 18 and j in (3,16)))
            sill = .08 if door or lobby else (1.32 if not floor and n == 18 else .53)
            h = height-sill-.56
            span = pitch-(.48 if floor else .54)
            pane = room_window(("50616a","45545c","64747a")[(j+floor*2)%3],
                               *w.pt(x,z+sill))
            w.panel(x, z+sill, span, h, pane, .084)
            if m.detail or door:
                w.panel(x, z+sill-.07, span+.17, h+.16, sash, .04)
                w.panel(x, z+sill+h*(.62 if floor else .68), span, .09, sash, .13)
                if door:
                    w.panel(x, z+sill, .11, h*.68, sash, .14)
                    w.panel(x, z+1, .23, .6, metal("c69b60"), .18)
                elif not floor and n == 18 and not lobby:
                    w.panel(x, .24, span-.15, .77, shade, .05)
                    w.panel(x, .33, span-.35, .59, ivory, .09)
    w.box(mid, 23.68, w.length, .38, .76, ivory, .03)
    w.box(mid, 24.44, w.length+.25, .56, .13, pearl, .06)
    if n == 6:
        w.box(mid, 23.68, 3.62, .88, 1.98, ivory)
        w.panel(mid, 24.46, 3.03, .9, shade, .46)
        w.panel(mid, 24.56, 2.8, .7, ivory, .5)
        w.box(mid, 25.62, 4.12, 1.15, .2, pearl)
        for out in [-.45,.45]:
            m.tri(w.pt(mid-2,25.82,out), w.pt(mid+2,25.82,out),
                  w.pt(mid,27,out), ivory)
        for side in [-1,1]:
            m.beam(w.pt(mid,27),w.pt(mid+side*2.12,25.76),.51,pearl,4)
    else:
        x = mid+7.5*pitch
        w.box(x, 3.66, pitch*3, 1.75, .14, metal("a7babd"), .86)
        w.box(x, 3.55, pitch*3, .12, .13, sash, 1.69)
        for i in (-1,1):
            m.beam(w.pt(x+i*pitch,4.84,.15),w.pt(x+i*pitch,3.8,1.6),.045,sash)


def build(m):
    m.prism([A,B,C,D,E,F], 0, 23.68, "d4c5af", cap="c6bba9")
    front(m, m.wall(A,B), 6)
    front(m, m.wall(B,C), 18)
    # South light court, clear of both party walls.
    for wall, count in [(m.wall(D,E),4),(m.wall(E,F),1)]:
        for j in range(count):
            x = (j+.5)*wall.length/count
            for z in (2,6,10,14,18,21.35):
                wall.panel(x, z, 1.45, 1.92, room_window("46555a",*wall.pt(x,z)), .06)

    lower = [(-12,-6.9),(16,-6.9),(16,3.0),(-21,3.0),(-21,-2.5),(-12,-2.5)]
    upper = [(-13.5,-7.5),(19,-7.5),(19,5.55),(-24,5.55),(-24,-3.45),(-13.5,-3.45)]
    for ring,z,h in [(lower,23.68,2.96),(upper,26.64,3.46)]:
        m.prism(ring,z,z+h,snow,cap="bcb9ae",bottom=z>24)
        for w in m.walls(ring):
            n = max(1,round(w.length/2.17))
            d = w.length/n
            for j in range(n):
                x = (j+.5)*d
                w.panel(x,z+.22,d-.19,h-.58,
                        room_window("769597",*w.pt(x,z)),.06)
                if m.detail:
                    w.box(j*d,z+.2,.14,.2,h-.5,snow,.08)
    for x in (-19,-5,8,17):
        m.beam((x,4.3,23.68),(x+.75,4.3,26.64),.16,snow,6)
    for w in m.walls(upper):
        w.box(w.length/2,30.1,w.length,.16,.43,snow)
    # Long roof screens and a raised service core.
    m.box(8.9,-5.5,30.1,10.6,3.47,3.2,"c9cac2",top="e9e9df")
    m.box(16.5,-6.2,30.1,4.6,2.05,1.26,"adaea5")
    for x in (-10,-1):
        m.box(x,-.96,30.1,8.44,3.9,.31,"dfded3")
        m.box(x,-.96,30.41,8.14,3.62,.1,glass("475e66"))
        if m.detail:
            for i in range(1,10):
                m.box(x-4.07+i*.814,-.96,30.51,.07,3.62,.07,"c5cecd")
            m.box(x,-.96,30.51,8.14,.09,.07,"c5cecd")
    for x in (5,8,11,14):
        m.box(x,-1,30.1,1.96,1.56,.82,"888781")
        m.column(x,-1,30.92,.57,.13,"464949",8)
