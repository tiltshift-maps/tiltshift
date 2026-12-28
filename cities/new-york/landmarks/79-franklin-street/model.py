"""79 Franklin. Station increases west along the shopfront, depth to the south."""
from art import glass, metal, room_window

E = (7.72886, 8.46082)
W = (3.33080, 11.09001)
SW = (-7.84491, -7.61670)
SE = (-2.55911, -10.77653)


def along(a, b, fraction):
    return tuple(x+(y-x)*fraction for x, y in zip(a, b))


# Only generated shells cross this narrow strip at the west party wall.
PLACE = dict(name="79 Franklin Street", at=[-74.00459291, 40.71774439],
             group="building", angle=0, frame=320, view=[4.15, 7.15, 8.5, 21.48, 41, -146],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[along(W, E, .11), W, SW, along(SW, SE, .095)]])


def build(m):
    front = m.wall(E, W)
    span = front.length
    cream, trim, shadow = "e8d8b9", "fff0d3", "bca98b"
    iron, bronze = metal("383437"), metal("796556")
    roof = "978f87"

    def east(d):
        return along(E, SE, d/21.815)

    def west(d):
        return along(W, SW, d/21.785)

    def at(u, d):
        return front.xy(u, -d)

    # Leave the street skin open for the shop recesses and deep sash reveals.
    back = 13.39
    m.prism([east(.19), west(.19), west(back), east(back)], 0, 13.1,
            "af9079", roof)
    m.prism([west(back), SW, SE, east(back)], 0, 5.8, "ac8870", "837873")
    m.prism([at(2.72, 6.16), west(6.16), west(back), east(back),
             east(7.38), at(2.72, 7.38)], 13.1, 15.6, "a99683", "b0a598")

    def strip(a, b, z, h, color, projection=0):
        front.box((a+b)/2, z, b-a, .20+projection, h, color, (projection-.20)/2)

    # Two registers of plain stucco, tall lower lights and shorter attic sash.
    bays = [.91, 2.56, 4.21]
    for z, h, base, end in [(5.8, 2.48, 4.65, 9.03), (10.02, 1.94, 9.03, 13.1)]:
        strip(0, span, base, z-base, cream)
        strip(0, span, z+h, end-z-h, cream)
        edge = 0
        for i, u in enumerate(bays):
            strip(edge, u-.42, z, h, cream)
            edge = u+.42
            front.panel(u, z, .84, h, iron, -.154)
            pane = room_window(("627381", "526673", "465761")[i], *front.pt(u, z))
            front.panel(u, z+.06, .73, h-.12, pane, -.13)
            front.box(u, z+h*.52, .79, .088, .065, iron, -.089)
            if m.detail:
                front.box(u, z-.045, .89, .25, .05, shadow, -.06)
                front.panel(u, z+h-.18, .73, .12, bronze, -.104)
                for side in (-1, 1):
                    front.box(u+side*.388, z, .044, .075, h, iron, -.094)
        strip(edge, span, z, h, cream)

    # Pilasters, glazed double entry in the middle and separate west stair door.
    for u in [.145, 1.7, 3.37, span-.145]:
        strip(u-.145, u+.145, 0, 3.76, trim, .07)
        if m.detail:
            for z, w, h, out, paint in [(0,.29,.26,.13,shadow),(.26,.29,.08,.16,trim),
                                        (3.43,.29,.062,.12,shadow),(3.5,.29,.17,.16,trim),
                                        (3.67,.29,.09,.21,cream)]:
                strip(max(0,u-w/2), min(span,u+w/2),z,h,paint,out)
            front.panel(u, .4, .18, 2.97, cream, .084)
    for i, (a,b) in enumerate([(.29,1.555),(1.845,3.225),(3.515,span-.29)]):
        u, w = (a+b)/2, b-a
        front.panel(u, 0, w, 3.76, iron, -.16)
        color = room_window("41515b", *front.pt(u,.32))
        front.panel(u, 2.77, w-.10, .92, color, -.12)
        front.box(u, 2.65, w, .12, .12, iron, -.07)
        front.box(u, 0, w, .33, .095, shadow, -.02)
        for dx in ([-w/4,w/4] if i==1 else [0]):
            width = w/(2 if i==1 else 1)
            front.panel(u+dx,.34,width-.115,2.20,color if i!=2 else glass("697477"),-.12)
            if m.detail:
                front.panel(u+dx,.13,width-.11,.155,bronze,-.105)
                if i:
                    front.box(u+dx+(.2 if dx<=0 else -.2),1.03,.038,.092,.44,bronze,-.045)
                else:
                    front.box(u,2.44,w-.13,.09,.09,bronze,-.048)

    for z,h,p,c in [(3.76,.09,.14,shadow),(3.85,.12,.19,trim),(3.97,.55,.09,cream),
                    (4.52,.13,.21,trim),(12.81,.065,.07,shadow),(12.875,.09,.105,trim),
                    (13.1,.16,.03,cream),(13.26,.055,.085,trim)]:
        strip(0,span,z,h,c,p)

    # Roof guard, lower deck and recessed upper return.
    def guard(wall,z,n):
        length = wall.length
        wall.box(length/2,z+.91,length,.05,.055,iron)
        for j in range(n+1):
            wall.box(j*length/n,z,.036,.036,.93,iron)
        if m.detail:
            wall.box(length/2,z+.18,length,.034,.036,iron)
            for j in range(1,4*n):
                if j%4:
                    wall.box(j*length/(4*n),z+.18,.019,.02,.73,iron)

    guard(m.wall(at(.09,.35),at(span-.09,.35)),13.1,6)
    guard(m.wall(along(SW,SE,.025),along(SW,SE,.975)),5.8,7)
    for side, sign in [(west,-1),(east,1)]:
        for a,b,z in [(.23,6.16 if sign<0 else 7.38,13.1),(back,21.77,5.8)]:
            w = m.wall(side(a),side(b))
            w.box(w.length/2,z,w.length,.13,.22,shadow,sign*.07)
    for face, z, n, h in [(m.wall(west(back),east(back)),6.12,3,2.35),
                           (m.wall(west(back),east(back)),10,3,1.97),
                           (m.wall(at(2.72,6.16),west(6.16)),13.46,2,1.65),
                           (m.wall(SW,SE),1.4,3,2.28)]:
        for j in range(n):
            u = face.length*(j+.5)/n
            face.panel(u,z,.89,h,iron)
            face.panel(u,z+.07,.77,h-.14,room_window("566977",*face.pt(u,z)),.07)
            if m.detail:
                face.box(u,z+h/2,.82,.05,.055,iron,.095)
                face.box(u,z-.055,.98,.17,.07,shadow,.06)
    # Low roof fittings kept below the survey high point.
    front.box(1.21,13.1,1.14,1.57,.18,iron,-5.15)
    front.box(1.21,13.28,.99,1.42,.06,glass("718693"),-5.15)
    front.box(3.8,13.1,.85,.74,.56,metal("aba79c"),-5.52)
    if m.detail:
        for j in range(5):
            front.box(3.8,13.19+.074*j,.71,.04,.035,iron,-5.14)
        for j in range(3):
            front.box(1.21,13.34,1.04,.04,.035,iron,-4.8-.35*j)
        for j in range(15):
            d = 13.68+.54*j
            m.wall(west(d),east(d)).box(2.9,5.8,5.46,.027,.018,bronze)
