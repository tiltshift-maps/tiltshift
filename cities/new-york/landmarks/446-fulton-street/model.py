"""Liebmann Brothers Building, southwest corner of Fulton and Hoyt."""
from math import pi, sin, cos
from art import brick, metal, glass, room_window

PLACE = dict(name="Liebmann Brothers Building", at=[-73.98537937, 40.69040746],
             angle=0, group="building", view=[2, 3, 10, 20.03, 37, 259], frame=414,
             detail=58, replace=[[0, 0, 2, 2]])

# NYC plan in city metres. The intermediate Hoyt vertices are collinear.
A, B, C, D = (-9.934, -12.427), (-3.187, -15.975), (10.583, 10.246), (1.169, 15.197)
red = brick("ae5640")
clay, rust, buff = "cb7653", "853f32", "e3b485"
iron, edge = metal("29303b"), metal("465060")
bronze = metal("976e49")


def arcade(m, w, start, end, count):
    pitch = (end-start)/count
    mid = (start+end)/2
    w.box(mid, 12.05, end-start, .42, .23, iron, .12)
    w.box(mid, 15.84, end-start, .32, .38, clay, .04)
    w.box(mid, 16.22, end-start, .47, .15, rust, .08)
    w.box(mid, 17.04, end-start, .5, .2, clay, .03)
    for i in range(count):
        s = start+(i+.5)*pitch
        pane = room_window("83989e", *w.pt(s, 12.42))
        n = 10 if m.detail else 5
        w.arch(s, 12.28, pitch*.83, 3.46, rust, .055, n)
        w.arch(s, 12.39, pitch*.71, 3.16, iron, .095, n)
        w.panel(s, 12.45, pitch*.64, 2.16, pane, .135)
        if m.detail:
            fanlight = glass("384957")
            if pitch*.30 > .66:
                # The wider Fulton fanlights have a semi-elliptical head.
                centre = w.pt(s, 14.69, .14)
                rim = [w.pt(s+pitch*.30*cos(k*pi/8), 14.69+.66*sin(k*pi/8), .14)
                       for k in range(9)]
                for a, b in zip(rim, rim[1:]):
                    m.tri(centre, a, b, fanlight)
            else:
                w.arch(s, 14.69, pitch*.60, .66, fanlight, .14, 8)
            w.box(s, 15.49, .23, .28, .33, clay, .12)
            for dx in (-.405, .405):
                w.box(s+pitch*dx, 12.32, .13, .22, 2.29, clay, .075)
                w.box(s+pitch*dx, 14.61, .28, .34, .19, rust, .09)
            for dx in (-.33, 0, .33):
                x = s+pitch*dx
                points = [w.pt(x+.13*cos(k*pi/4), 16.03+.13*sin(k*pi/4), .21)
                          for k in range(8)]
                for a, b in zip(points, points[1:]+points[:1]):
                    m.tri(w.pt(x, 16.03, .29), a, b, rust)
    for i in range(0, count+1, 2 if count > 3 else 3):
        s = min(end-.27, max(start+.27, start+pitch*i))
        w.box(s, 16.37, .43, .49, .67, rust, .015)
        x, y = w.xy(s)
        m.column(x, y, 17.24, .18, .28, clay, 8, .26)
        m.column(x, y, 17.52, .26, .23, rust, 8, .06)


def sash_band(m, w, lo, hi):
    mid = (lo+hi)/2
    w.box(mid, 4.7, hi-lo, .26, 7.35, iron, .08)
    for z in (5.05, 8.74):
        for i in (-1, 1):
            s = mid+i*(hi-lo)/4
            w.panel(s, z, (hi-lo)/2-.09, 2.51,
                    room_window("849fa7", *w.pt(s, z)), .245)
        if m.detail:
            for h in (z-.11, z+2.52, z+2.94):
                w.box(mid, h, hi-lo-.04, .1, .065, edge, .235)


def oriel(m, w, s):
    # Three glazed faces between the flared base and cap.
    ring = [w.xy(s-1.58, -.14), w.xy(s-.91, .95),
            w.xy(s+.91, .95), w.xy(s+1.58, -.14)]
    m.prism(ring, 4.56, 11.76, iron, bottom=True)
    for a, b in zip(ring, ring[1:]):
        face = m.wall(a, b)
        mid = face.length/2
        for z in (4.94, 8.51):
            pane = room_window("819494", *w.pt(s, z))
            face.panel(mid, z, face.length-.21, 2.93, pane, .05)
            if m.detail:
                face.box(mid, z+1.91, face.length-.09, .14, .11, iron, .055)
                face.panel(mid, z-.29, face.length-.19, .18, edge, .065)
    for z in (4.41, 11.76):
        m.prism([w.xy(s-1.72, -.18), w.xy(s-1, 1.08),
                 w.xy(s+1, 1.08), w.xy(s+1.72, -.18)], z, z+.15, edge, bottom=True)


def shop(m, w, spans, door):
    for i, (lo, hi) in enumerate(zip(spans, spans[1:])):
        s, width = (lo+hi)/2, hi-lo
        entry = i == door
        subway = w.a == B and i == 1
        w.box(s, .03, width, .24, 4.69, iron if entry or subway else bronze, .035)
        if subway:
            w.panel(s, .1, width-.3, 2.86, "17202a", .19)
            w.box(s, 3, width-.12, .45, .46, metal("354b46"), .2)
            continue
        for j in (-1, 1):
            x = s+j*width/4
            sill = .13 if entry else .47
            w.panel(x, sill, width/2-.13, 2.97-sill, room_window("405968", *w.pt(x, sill)), .19)
            if m.detail and entry:
                w.box(s+j*.15, .91, .06, .13, .72, buff, .225)
        if m.detail:
            w.box(s, 2.95, width-.06, .48, .12, iron, .21)
            w.panel(s, 3.31, width-.15, 1.18, iron if entry else "ac8257", .21)


def turret(m):
    x, y = 9.35, 9.86
    # Lower drum has wide arched lights, upper drum a blind miniature arcade.
    n = 24 if m.detail else 12
    m.column(x, y, 12.06, 1.65, .31, iron, n, 1.52)
    m.cap([(x+1.65*cos(i*2*pi/n), y+1.65*sin(i*2*pi/n)) for i in reversed(range(n))], 12.06, iron)
    for z, height, r, bays in [(12.37, 3.88, 1.52, 8), (16.64, 1.3, 1.54, 12)]:
        ring = [(x+r*cos(i*2*pi/bays), y+r*sin(i*2*pi/bays)) for i in range(bays)]
        m.prism(ring, z, z+height, iron)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            f = m.wall(a, b)
            s = f.length/2
            f.arch(s, z+.06, f.length-.11, height-.17, edge, .05, 6)
            if bays == 8:
                f.panel(s, z+.13, f.length-.24, 2.35, room_window("8198a2", *f.pt(s, z)), .09)
            if m.detail:
                m.column(*a, z, .075, height*.74, edge, 6)
                m.column(*a, z+height*.74, .12, .13, iron, 6, .15)
    m.column(x, y, 16.24, 1.4, .45, iron, n)
    m.lathe(x, y, [(1.52,16.22),(1.7,16.39),(1.7,16.53),(1.53,16.68)], edge, n)
    m.column(x, y, 17.88, 1.54, .24, iron, n, 1.74)
    m.lathe(x, y, [(1.74,18.12),(1.69,18.74),(1.48,19.33),(.96,20.04),
                   (.47,20.67),(.26,21.14)], metal("59716b"), n)
    m.column(x, y, 21.14, .25, .32, iron, n, .22)
    m.dome(x, y, 21.46, .22, .22, iron, 12, 3)


def build(m):
    ring = [A, B, C, D]
    m.prism(ring, 0, 16.51, red, cap="938e87")
    hoyt, fulton = m.wall(B, C), m.wall(C, D)
    for w in m.walls(ring):
        w.box(w.length/2, 16.51, w.length, .27, .66, red, -.14)
    shop(m, hoyt, [0, 3, 8, 12, 16, 20, 23.5, 26.6, hoyt.length], 7)
    shop(m, fulton, [0, 3, 6.8, fulton.length], 0)
    sash_band(m, fulton, 0, 2.84)
    sash_band(m, fulton, 3.42, 10.24)
    sash_band(m, hoyt, 26.8, hoyt.length)
    sash_band(m, hoyt, 21.13, 26.21)
    pitch = 2.08
    for i in (0, 4, 8):
        for z in (4.94, 8.54):
            for j in (i, i+1):
                s = .14+(j+.5)*pitch
                w = hoyt
                w.panel(s, z, 1.56, 3.07, iron, .04)
                w.panel(s, z+.09, 1.38, 2.82, room_window("8b9d9b", *w.pt(s,z)), .08)
                if m.detail:
                    w.panel(s, z+1.15, 1.4, .075, edge, .12)
            hoyt.box(.14+(i+1)*pitch, z+1.99, 4.16, .28, .19, buff, .045)
            hoyt.box(.14+(i+1)*pitch, z+3.08, 4.16, .33, .14, clay, .05)
    for i in (3, 7):
        oriel(m, hoyt, .14+i*pitch)
    arcade(m, hoyt, .14, 27.18, 13)
    arcade(m, fulton, 2.48, 10.6, 3)
    turret(m)
    # Service bulkhead and two low curbs on the party-wall side.
    m.box(-4.14, -10, 16.51, 3.85, 3.47, 2.07, brick("885746"), hoyt.angle, top="afa89c")
    m.box(-4.14, -10, 18.58, 4.06, 3.66, .16, metal("b8b5aa"), hoyt.angle)
    if m.detail:
        m.box(-4.14, -10, 18.74, 1.54, 1.01, .14, edge, hoyt.angle)
        m.box(-4.14, -10, 18.88, 1.42, .89, .06, metal("949999"), hoyt.angle)
    for s in (16, 23):
        x, y = hoyt.xy(s, -6.74)
        m.box(x, y, 16.51, 2, 1.58, .69, metal("a5aaa5"), hoyt.angle)
        if m.detail:
            m.column(x, y, 17.2, .57, .12, iron, 12)
            for j in range(-3, 4):
                m.box(x+j*.13, y, 17.32, .044, .82, .05, edge)
