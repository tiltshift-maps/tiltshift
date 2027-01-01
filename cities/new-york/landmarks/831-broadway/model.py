"""831 Broadway, the northern of Griffith Thomas's two loft buildings."""
from art import brick, glass, metal, window

SE = (13.2446, -9.0136)
NE = (15.4223, 2.3752)
NW = (-15.2842, 9.2175)
PLAN = [SE, NE, NW, (-16.0293, 5.873), (-12.8616, 5.1672), (-14.6368, -2.8007)]
DECK = 20.205

PLACE = dict(name="831 Broadway", at=[-73.99130606, 40.73380352], angle=0,
             group="building", frame=365, view=[14.5, -3.3, 12.3, 20.94, 35, -82],
             replace=[[0, 0, 1, 1]],
             # Only the strip inside the north wall occupied by shell 58.
             buildingCut=[[NW, (-15.514, 8.184), (15.22, 1.32), NE]])

stone = "dbab83"
ivory = "f5e5ce"
trim = "e3cdb3"
shadow = "965f43"
iron = metal("302f32")
lead = metal("746e69")


def lofts(m, w):
    mid = w.length / 2
    for floor, (base, head, sill) in enumerate([(5.5, 9.64, 10.52),
                                                (10.52, 14.35, 15.21),
                                                (15.21, 18.69, 19.54)]):
        z = base + .16
        h = head - z
        for bay in range(4):
            s = mid + (bay - 1.5)*2.66
            occupied = (floor, bay) in ((0, 1), (1, 3), (2, 0))
            pane = (window if occupied else glass)(("425059", "514e4a", "394751")[floor])
            # Dark recessed sash with broad paired lights and a transom.
            w.panel(s, z-.04, 2.18, h+.05, iron, .05)
            w.panel(s, z+.07, 1.96, h-.18, pane, .08)
            w.panel(s, z, .105, h, iron, .115)
            bar = head - (.95 if floor == 0 else h*.39)
            w.panel(s, bar, 2.05, .105, iron, .115)
            if m.detail and floor == 0:
                for dx in (-.51, .51):
                    w.panel(s+dx, bar, .045, head-bar, iron, .13)
                w.panel(s, bar+.44, 2, .04, iron, .13)
            # Cut corners and a deep soffit below the stone spandrel.
            for sign in (-1, 1):
                w.box(s+sign*1.2, base, .24, .23, head-base, stone, .13)
                a = s+sign*1.085
                b = s+sign*.805
                m.tri(w.pt(a, head-.31, .26), w.pt(a, head, .26),
                      w.pt(b, head, .26), stone)
                if m.detail:
                    w.panel(s+sign*1.057, z, .06, h-.23, shadow, .15)
                    m.quad(w.pt(a, head-.31, .26), w.pt(b, head, .26),
                           w.pt(b, head, .04), w.pt(a, head-.31, .04), shadow)
        w.box(mid, head, 11.44, .27, sill-head-.1, stone, .13)
        w.box(mid, sill-.17, 11.56, .49, .17, ivory, .19)
        if m.detail:
            w.box(mid, sill-.31, 11.5, .37, .14, trim, .18)
        for i in (-1, 0, 1):
            s = mid+i*2.66
            w.box(s, base, .59, .5, .22, trim, .24)
            x, y = w.xy(s, .295)
            m.column(x, y, base+.22, .205, head-base-.62, ivory,
                     10 if m.detail else 6, upper=.164)
            m.column(x, y, head-.4, .18, .3, trim, 8, upper=.30)
            w.box(s, head-.1, .61, .54, .12, ivory, .27)
            if m.detail:
                for level, r in [(base+.22, .25), (head-.43, .21), (head-.19, .285)]:
                    m.column(x, y, level, r, .085, ivory, 10)
                for dx in (-.13, 0, .13):
                    w.box(s+dx, head-.32, .055, .085, .18, ivory, .495)
        for side in (-1, 1):
            s = mid+side*5.51
            if floor < 2:
                n = 9 if m.detail else 1
                step = (sill-base-.18)/n
                for k in range(n):
                    w.box(s, base+k*step, .54, .46, step-.045, "e6bb94", .215)
            else:
                w.box(s, base, .51, .5, h+.5, trim, .23)
                w.panel(s, z, .28, h, ivory, .51)
    if m.detail:
        w.box(mid+4, 13.38, .67, .5, .47, "aaa69a", .28)
        w.panel(mid+4, 13.46, .53, .3, iron, .55)


def crown(m, w):
    mid = w.length/2
    for z, d, h, paint in [(19.54, .47, .45, trim), (19.99, .82, .19, ivory),
                           (20.18, .91, .13, lead)]:
        w.box(mid, z, 11.57, d, h, paint, d/2-.04)
    for i in range(-2, 3):
        s = mid+i*2.66
        w.box(s, 19.19, .32, .52, .8, ivory, .41)
        if m.detail:
            w.box(s, 19.73, .44, .62, .26, trim, .44)
            m.column(*w.xy(s, .57), 19.08, .075, .24, trim, 8, upper=.18)
    for side in (-1, 1):
        s = mid+side*5.48
        w.box(s, 20.31, .44, .48, .25, trim, .38)
        m.column(*w.xy(s, .38), 20.56, .21, .53, ivory, 8, upper=.025)
        foot = mid+side*3.02
        m.tri(w.pt(foot, 20.31, .43), w.pt(mid, 21.29, .43),
              w.pt(mid, 20.31, .43), stone)
        for offset, radius, tint in [(0, .14, ivory), (.14, .077, lead)]:
            m.beam(w.pt(foot, 20.31+offset, .5), w.pt(mid, 21.29+offset, .5),
                   radius, tint, 6)
    if m.detail:
        for i in range(7):
            w.box(mid+(i-3)*1.77, 20.205, .042, .05, .91, lead, -.31)
        w.box(mid, 21.1, 10.68, .05, .05, lead, -.31)


def shop(m, w):
    mid = w.length/2
    w.panel(mid, 0, 11.58, 5.32, iron, .04)
    for s, width in [(1.04, 1.35), (3.82, 3.2), (7.44, 3.27), (10.17, 1.3)]:
        door = width < 2
        bottom = .11 if door else .5
        w.panel(s, bottom, width, 3.72-bottom, (window if s == 3.82 else glass)("383c40"), .09)
        w.box(s, 0, .085, .14, 3.76, iron, .15)
        if m.detail:
            for side in (-1, 1):
                w.box(s+side*(width/2+.095), 0, .19, .29, 3.89, iron, .18)
                if door:
                    w.box(s+side*.11, 1.05, .041, .08, .56, "bfaa86", .28)
                else:
                    w.panel(s+side*.79, bottom, .045, 3.23, iron, .16)
            w.panel(s, 2.88, width, .11, iron, .18)
    for s in (5.62, 9.29):
        m.column(*w.xy(s, .2), 0, .19, 3.9, "716e66", 8)
    w.box(mid, 3.82, 11.56, .38, 1.48, iron, .18)
    w.box(mid, 5.3, 11.58, .55, .2, trim, .24)
    m.quad(w.pt(2, 4.1, 1.21), w.pt(9.55, 4.1, 1.21),
           w.pt(9.55, 5.09, .4), w.pt(2, 5.09, .4), "393538")
    w.box(5.775, 3.91, 7.55, .085, .2, iron, 1.2)
    if m.detail:
        for s in (2, 9.55):
            m.tri(w.pt(s, 4.1, 1.21), w.pt(s, 5.09, .4), w.pt(s, 4.1, .4), iron)
        for i in range(11):
            m.column(*w.xy(2.45+i*.66, .61), 3.76, .067, .12, "f5d397", 6)


def build(m):
    m.prism(PLAN, 0, DECK, brick("996c54"), cap="aaa79c")
    front = m.wall(SE, NE)
    front.panel(front.length/2, 5.35, front.length, 14.8, stone, .021)
    shop(m, front)
    lofts(m, front)
    crown(m, front)
    back = m.wall(PLAN[4], PLAN[5])
    for z in (1.1, 6.4, 11.37, 16.14):
        for s in (1.49, 4.08, 6.67):
            back.panel(s, z, 1.6, 2.79, iron)
            back.panel(s, z+.09, 1.39, 2.57, (window if (z, s) in ((6.4, 1.49), (11.37, 4.08)) else glass)("485559"), .08)
            if m.detail:
                back.panel(s, z+1.46, 1.46, .09, iron, .12)
                back.box(s, z-.1, 1.84, .26, .13, trim, .1)
    for wall in m.walls(PLAN):
        wall.box(wall.length/2, DECK, wall.length, .18, .34, "ccc2af", -.1)
    # South-edge roof house. Retain CityGML's relative rise on the BUILDING datum.
    south = m.wall(PLAN[5], SE)
    south.box(18.21, DECK, 9.6, 2.66, 2.47, brick("856053"), -1.5)
    south.box(18.21, DECK+2.47, 9.8, 2.84, .13, lead, -1.5)
    north = m.wall(NE, NW)
    # Cap the open survey cut at the shared plane with a single party face.
    # No volume beyond our north wall. End at the angled rear return.
    seam = m.wall(NW, NE)
    seam.panel(seam.length/2+.045, DECK, seam.length-.09, 25.4-DECK,
               brick("976d5a"), 0)
    for s in (9.1, 16.1):
        north.box(s, DECK, 3.13, 2.64, .29, lead, -2.56)
        def frame(t):
            return [north.xy(s+x*t, -2.56+y*t) for x,y in
                    [(-1.5, 1.25), (1.5, 1.25), (1.5, -1.25), (-1.5, -1.25)]]
        m.prism(frame(1), DECK+.29, DECK+1, glass("52636a"), roof=frame(.47))
        if m.detail:
            for p, q in zip(frame(1), frame(.47)):
                m.beam((*p, DECK+.29), (*q, DECK+1), .052, lead)
        north.box(s+2.44, DECK, 1.22, 1.09, .91, "d6ccba", -1.36)
        m.column(*north.xy(s+2.44, -1.36), DECK+.91, .42, .07, iron, 10)
    south.box(11.96, DECK, 2.35, 2.31, 1.18, lead, -1.54)
    south.box(11.96, DECK+1.18, 1.94, 1.97, .12, glass("566771"), -1.54)
