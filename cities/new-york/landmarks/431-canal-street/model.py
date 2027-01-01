"""Holland Plaza. Local x runs along Watts, y up Varick."""
from art import ashlar, brick, glass, metal, room_window, leaf

PLACE = dict(name="Holland Plaza Building (75 Varick Street)",
             at=[-74.00681865, 40.72345065], angle=-7.253,
             group="building", replace=[[0, 0, 6, 6]],
             view=[0, -5, 31, 17.83, 61, -21])

# The southeast prow, Varick, Watts and Hudson in counterclockwise order.
A, B, C = (-57.74, 8.45), (36.28, -60.20), (38.98, -58.82)
D, E = (38.98, 33.64), (-57.74, 33.64)
foot = [A, B, C, D, E]
V, N = (38.98, -39.86), (38.98, 14.32)
I, J = (32.97, -39.86), (32.97, 14.32)
K, L = (32.97, 27.4), (19.34, 27.4)
P, Q = (19.34, 33.64), (-37.37, 33.64)
R, S = (19.34, 22.72), (-37.37, 22.72)
T = (-37.37, 27.4)
deck = [(-44.64, 6.58), (19.94, -40.26), (26.41, -31.63),
        (26.41, 21.07), (-44.5, 21.07)]
plant = [(-26, 7.72), (17.2, -23.22), (20.07, -19.83),
         (20.07, 15.14), (-26, 15.38)]
upper = [(-19, 2.48), (17.2, -23.22), (20.07, -19.83),
         (20.07, 7.96), (-19, 7.82)]
buff = brick("aa8170")
stone = ashlar("d5c2aa")
coping = "e1d2ba"
terrace = "c5b9a5"
iron = metal("45484a")
floors = [0, 5.8, 10, 14.3, 18.6, 22.9, 27.2, 31.6, 35.4,
          39.2, 43, 46.9, 51.8, 55.4, 59, 62.7]


def build(m):
    for ring, low, high, paint, cap in [
        (foot, 0, 5.8, stone, False),
        (foot, 5.8, 31.6, buff, terrace),
        ([A,B,C,D,P,L,T,Q,E], 31.6, 46.7, buff, terrace),
        ([A,B,C,D,P,R,S,Q,E], 46.7, 46.9, buff, terrace),
        ([A,B,C,V,I,J,N,D,P,R,S,Q,E], 46.9, 51.8, buff, terrace),
        ([A,B,C,V,I,K,L,R,S,Q,E], 51.8, 62.7, buff, terrace),
        (deck, 62.7, 66.1, brick("967363"), "ded2bf"),
        (plant, 66.1, 72.5, "97897d", "a4a3a0"),
        (upper, 72.5, 77, "898075", "b5ada0")
    ]:
        m.prism(ring, low, high, paint, cap=cap)

    def elevation(a, b, bays, start, end, street='', offset=0):
        w = m.wall(a, b)
        pitch = w.length / bays
        center = w.length / 2
        if start == 0:
            w.box(center, 5.52, w.length, .38, .46, coping)
            w.panel(center, 9.54, w.length, .92, stone)
            w.panel(center, 0, w.length, .52, "857266")
        if end == 15:
            w.box(center, 62.27, w.length, .44, .51, coping)
        elif m.detail:
            w.box(center, floors[end], w.length, .14, .8, iron)
        for j in range(bays):
            s = pitch * (j+.5)
            k = j + offset
            width = pitch - 1.54
            if start == 0:
                entrance = (street == 'Canal' and j == 9) or (street == 'Varick' and 6 <= j <= 8)
                dock = street == 'Watts' and 3 <= k < 9
                if dock:
                    w.panel(s, .09, pitch-1, 4.82, metal("515957"), .09)
                    if m.detail:
                        for t in range(8):
                            w.panel(s, .4+t*.55, pitch-1, .08, iron, .16)
                        w.box(s-pitch/2+.33, 0, .24, .44, 1.75, "dcae46", .3)
                elif street == 'Hudson' or (street == 'West' or street == 'Watts' and k >= 9):
                    for sign in (-1, 1):
                        x = s+sign*width*.26
                        w.panel(x, .52, width*.39, 1.62, iron, .11)
                        w.panel(x, 3.53, width*.45, 1.06, glass("62787e"), .11)
                elif entrance:
                    w.panel(s, 0, pitch-1, 5.48, "332e2a", .13)
                    w.panel(s, .1, width*.8, 3.65, glass("435660"), .21)
                    w.box(s, 3.83, width+.3, 1.5, .27, iron, .65)
                    if street == 'Canal':
                        w.panel(s, 4.13, width, 5.96, metal("799286"), .31)
                        for t in range(4):
                            w.panel(s+(t-1.5)*.98, 7.16, .7, 2.44, iron, .4)
                    if m.detail:
                        for t in (-1, 0, 1):
                            w.panel(s+t*1.07, .1, .14, 3.67, "bbab91", .31)
                else:
                    w.panel(s, .54, pitch-1.35, 4.51, glass("526974"), .1)
                    if m.detail:
                        w.panel(s, 3.27, pitch-1.35, .64, iron, .18)
                        w.panel(s, .54, .15, 4.5, iron, .19)
            for f in range(max(1, start), end):
                if street == 'Canal' and j == 9 and f == 1:
                    continue
                z = floors[f] + .78
                h = floors[f+1]-floors[f]-1.39
                color = ("556974", "617581", "53636a", "71828a")[(3*k+f*7+f//3)%4]
                pane = room_window(color, *w.pt(s, z))
                if street == 'Watts' and k in (3, 5, 8) and f in (2, 4, 6):
                    pane = iron
                w.panel(s, z, width, h, pane, .09)
                if m.detail:
                    for t in (-.25, 0, .25):
                        w.panel(s+t*width, z, .112, h, iron, .16)
                    w.panel(s, z+h*.65, width, .115, iron, .17)
                    w.panel(s, z-.17, width+.31, .17, coping, .16)
                    if street == 'Canal' and 6 <= j < 13 and 3 <= f < 10:
                        w.panel(s, z+h+.1, width, .88, "705448", .12)
                if f == 14:
                    w.panel(s, z, .46, h+.6, buff, .24)
                    if m.detail:
                        for t in (-2,-1,1,2):
                            w.panel(s+t*.85, z+h-.04, .35, .41, "775848", .21)

        # Continuous piers change height at each of the three entrances.
        for j in range(bays+1):
            s = j*pitch
            if start == 0:
                count = {'Canal': 10, 'Varick': 5, 'Watts': 4}.get(street)
                if count and bays//2-3 <= j <= bays//2+4:
                    low = 0 if abs(j-bays/2) <= 1.5 else 5.8
                    w.box(s, low, 1.31, .85, floors[count]-low, buff, .19)
                    stop = 14.3 if street == 'Canal' else floors[count]
                    w.panel(s, low, 1.32, stop-low, stone, .65)
                    if m.detail:
                        for t in range(int((stop-low)/.78)):
                            w.panel(s, stop-.74-t*.78, 1.32, .17, "937968", .72)
                elif m.detail and 0 < j < bays:
                    w.panel(s, 5.83, 1.39, 4.07, stone, .1)
                    for t in range(5):
                        w.panel(s, 6.14+t*.76, 1.39, .14, "907667", .17)
            if end == 15 and 0 < j < bays:
                w.box(s, 55.1, 1.19, .65, 7.9, buff, .1, top=coping)
                if m.detail:
                    for t in range(5):
                        w.panel(s, 55.3+t*.49, 1.2, .2, "79594e", .49)
            if m.detail and 0 < j < bays:
                for f in range(max(start,3),end):
                    w.panel(s, floors[f]-.29, 1.86, .73, "be9a82", .19)

    elevation(A, B, 19, 0, 15, 'Canal')
    elevation(E, A, 4, 0, 15, 'Hudson')
    elevation(C, D, 15, 0, 11, 'Varick')
    elevation(C, V, 3, 11, 15)
    elevation(V, I, 1, 11, 15)
    elevation(I, J, 9, 11, 15)
    elevation(J, N, 1, 11, 12)
    elevation(N, D, 3, 11, 12)
    elevation(J, K, 2, 12, 15)
    elevation(K, L, 2, 12, 15)
    elevation(D, P, 3, 0, 12, 'East')
    elevation(P, L, 1, 7, 12)
    elevation(L, R, 1, 11, 15)
    elevation(P, Q, 9, 0, 7, 'Watts', 3)
    elevation(L, T, 9, 7, 11, 'Watts', 3)
    elevation(R, S, 9, 11, 15, 'Watts', 3)
    elevation(S, T, 1, 11, 15)
    elevation(T, Q, 1, 7, 15)
    elevation(Q, E, 3, 0, 15, 'West')
    prow = m.wall(B, C)
    for z in floors[1:]:
        # Continue the raised coping around the chamfer. Keep the other
        # projecting blocks clear of the intermediate terrace planes.
        height = .39 if z == 62.7 else .35
        prow.box(1.51, z-.31, 3.19, .42, height, stone,
                 top=coping if z == 62.7 else stone)
    for x in (.69, 2.33):
        prow.panel(x, 57.56, .47, 4.1, iron, .26)
    m.column(37.56, -58, 62.7, .12, 10.7, iron, 6)

    # The garden surrounds a higher mechanical core.
    for w in m.walls(deck):
        w.box(w.length/2, 66.1, w.length, .32, .54, coping)
        if w.length > 30:
            w.box(w.length/2, 66.1, w.length-10, 2.18, .42, "95725f", -1.85)
            for j in range(int((w.length-10)/6)) if m.detail else ():
                w.box(7+6*j, 66.52, 3.85, 1.53, .75, leaf("737c4a"), -1.88)
        if m.detail:
            n = int(w.length/4)
            for j in range(n):
                w.panel((j+.5)*w.length/n, 63.23, w.length/n-.61, 2.21, glass("5a696c"), .12)

    m.box(-12, -8, 66.1, 22, 6, 9.3, "605957", -.63, top="524d4c")
    m.box(15, -6, 77, 7, 21, 1.06, metal("999994"))
    for j in range(4):
        y = 1.5-5*j
        m.column(15, y, 78.06, 2.22, .26, iron, 12 if m.detail else 7)
        m.column(15, y, 78.32, .58, .23, "c2bcb2", 8 if m.detail else 4)
        if m.detail:
            for t in range(3):
                m.box(15, y, 78.34, 4, .38, .08, "aaa99f", t*1.047)
    m.box(-3, 11.4, 72.5, 27, 3.4, 2.67, metal("bbb9b0"))
    m.box(-19, 10.8, 72.5, 5, 5, 3.8, "746b62")
    m.box(1, 1, 77, 8, 5, 1.35, "ded6c8")

    if m.detail:
        # Louver banks on the core and the long diagonal equipment screen.
        for w in m.walls(plant):
            if w.length > 10:
                n = int(w.length/6)
                for j in range(n):
                    s = w.length*(j+.5)/n
                    w.panel(s, 67.29, 4.53, 3.86, iron, .12)
                    for i in range(6):
                        w.panel(s, 67.5+i*.61, 4.52, .13, "898782", .19)
        for w in m.walls(upper):
            if w.length > 10:
                for i in range(5):
                    w.panel(w.length/2, 73.46+i*.51, w.length-.66, .2, "615e5a", .15)
        # Service runs and small condenser cabinets between the fan rack and duct.
        duct = metal("c4c3bb")
        for x,y,b,d in [(-3.7, 5, 20.6, 1.3), (-7, 2.2, 1.3, 4.3),
                        (5, -4, 1.2, 6), (7.9, -8.1, 7, 1.1),
                        (9.1, -1, 1.3, 12)]:
            m.box(x, y, 77, b, d, 1.04, duct)
        for x,y in [(-9, 1.5), (-3, -3), (4, -9.5), (8, -13)]:
            m.box(x, y, 77, 3.8, 3, 1.24, "898985", top="dad6c9")
            for dx in (-.85, .85):
                m.column(x+dx, y, 78.24, .72, .18, iron, 8)
        for x,y in [(-39, 14), (-33, 10), (19, -33), (21, -27), (20, 17)]:
            m.box(x, y, 66.1, 3.5, 3, .57, "947865", -.63, bottom=False)
            m.ellipsoid(x, y, 66.94, 1.57, 1.22, .99, leaf("838355"), 7, 4)
