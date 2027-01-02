"""248 Tenth Avenue. Local +x runs down the avenue, +y into the lot."""
from art import brick, glass, metal, room_window, shingle

PLACE = dict(name="248 Tenth Avenue", group="building", at=[-74.00319483, 40.74851835],
             angle=-118.973216, replace=[[0, 0, 2, 2]], frame=320, view=[-.2, -12.4, 10.25, 20.94, 55, 106])

L, R, F = -3.897, 3.467, -13.099
mid = (L + R) / 2
iron = metal("393537")
lead = metal("696361")
stone = "a7998a"
trim = "c2b8a9"
slate = shingle("695e58")
red = brick("b75840")
roof = "948e87"


def build(m):
    box = m.box
    # Correct the registered roof faces to the plan. Each tier carries the next.
    a, b, c = (L, 1.874), (-.02, 3.76), (R, 3.76)
    d, e = (L, 5.39), (-1.98, 7.18)
    tail = [(R, 8.27), (3.29, 8.38), (1.94, 7.71), (1.54, 8.56)]
    street = [(L, F), (R, F)]
    lot = street + [(R, 15.396), (-.724, 15.396), (-.724, 9.231), (L, 9.231)]
    box(mid, F-.035, .02, 7.34, .12, 3.25, iron)
    m.prism(lot, 0, 3.3, brick("845445"), cap=roof)
    m.prism(street + tail + [e, d], 3.3, 12.4, red, cap="b5a898")
    m.prism(street + tail + [e, b, a], 12.4, 15.6, slate, cap="aaa194")
    m.prism(street + [c, b, a], 15.6, 18.4, slate, cap=roof,
            roof=[(L, F+1.24), (R, F+1.24), c, b, a])

    def rail(x, y, z, width, count, paint=iron):
        box(x, y, z+.86, width, .075, .07, paint)
        for j in range(count+1):
            box(x+(width-.06)*(j/count-.5), y, z-.025, .045, .055, .9, paint)

    # Black shopfront with a separate domestic door and a glazed central pair.
    for x, w in [(-2.62, 1.23), (-.74, 1.32), (1, 1.49), (2.67, 1.26)]:
        door = x in (-2.62, 1)
        base = .21 if door else .7
        box(x, F-.12, base, w, .11, 3.03-base, "242228")
        if x != -2.62:
            box(x, F-.18, base+.11, w-.13, .06, 2.81-base,
                room_window("536064", x, F, base))
        if m.detail and door:
            box(x, F-.22, base, .075, .065, 2.42, iron)
            box(x, F-.215, 2.58, w, .07, .09, lead)
            box(x, F-.21, base+.02, w-.07, .08, .44, iron)
            for sign in (-1, 1):
                box(x+sign*.12, F-.23, .97, .035, .09, .34, trim)
        if not door:
            box(x, F-.19, .59, w+.09, .25, .12, lead)
    for x in (-3.75, -1.58, .115, 1.89, 3.36):
        box(x, F-.15, .04, .17, .27, 3.21, iron)
        if m.detail:
            for z in (.06, 3.02):
                box(x, F-.19, z, .21, .31, .14, lead)
    box(1, F-.29, .025, 1.57, .58, .19, "b89354")
    box(mid, F-.15, 3.19, 7.35, .38, .23, iron)
    box(mid, F-.18, 3.42, 7.35, .5, .085, lead)
    box(1, F-.65, 2.92, 2.04, 1.16, .075, "918680",
        angle=0)
    box(1, F-1.23, 2.71, 2.06, .065, .29, "6a6060")
    # Three masonry stories below the paired cornices.
    bays = [-2.68, -.22, 2.23]
    for i, z in enumerate((3.69, 6.48, 9.27)):
        for j, x in enumerate(bays):
            box(x, F-.03, z, 1.2, .13, 1.97, iron)
            box(x, F-.1, z+.09, 1.02, .06, 1.79,
                room_window(("64737b", "839097", "576570")[(i+j)%3], x, F, z))
            box(x, F-.075, z+1.97, 1.42, .22, .17, stone)
            box(x, F-.09, z-.09, 1.34, .26, .09, trim)
            if m.detail:
                box(x, F-.14, z+.96, 1.07, .065, .065, iron)
                if (i,j) in ((0,1), (2,0)):
                    box(x, F-.255, z+.01, .64, .37, .34, trim)
                    for k in range(4):
                        box(x, F-.44, z+.07+k*.055, .48, .045, .025, lead)
        # Stop the shared gallery at the party line.
        box(R-1.17, F-.48, z-.18, 2.34, 1.03, .11, iron)
        rail(R-1.17, F-.96, z-.07, 2.28, 13 if m.detail else 5)
        box(R-2.28, F-.5, z+.79, .06, .95, .07, iron)
        if m.detail:
            for x in (1.32, 2.15, 3.03):
                m.beam((x, F+.02, z-.57), (x, F-.85, z-.15), .04, iron)
    for z, depth, h, paint in [(11.65,.22,.13,stone), (11.78,.35,.39,lead),
                               (12.17,.68,.15,iron), (12.32,.81,.12,trim)]:
        box(mid, F+.04-depth/2, z, 7.36, depth, h, paint)
    for i in range(11):
        box(L+.35+i*.665, F-.31, 11.83, .19, .47, .35, stone)

    # Broad lower oriel and an open gallery under the end dormer.
    box(-1.39, F-.075, 12.44, 3.95, .52, 2.14, "99897b")
    box(-1.39, F-.15, 14.58, 4.09, .68, .13, lead)
    for x,w in [(-2.65,.84), (-1.39,1.53), (-.13,.84), (2.19,1.56)]:
        y = F-(.34 if x<1 else .02)
        box(x, y, 12.64, w, .1, 1.71, iron)
        box(x, y-.055, 12.75, w-.11, .05, 1.5, room_window("71848e", x, F, 12.75))
    box(2.28, F-.53, 15.41, 2.36, 1.42, .19, lead)
    rail(2.28, F-1.18, 15.6, 2.28, 12 if m.detail else 5, trim)
    box(2.28, F-.55, 12.3, 2.36, 1.38, .13, lead)
    for x in (1.17, 3.38):
        box(x, F-1.15, 12.31, .085, .09, 3.12, lead)
        box(x, F-.5, 16.46, .06, 1.36, .07, trim)
    for x in bays:
        y = F+.16
        box(x, y+.55, 15.59, 1.48, 1.23, 1.98, stone)
        box(x, y-.08, 15.66, 1.23, .11, 1.79, iron)
        box(x, y-.14, 15.76, 1.04, .065, 1.58, room_window("788b96", x, y, 15.76))
        if m.detail:
            box(x, y-.18, 16.51, 1.08, .05, .07, iron)
        for dy, w, h, paint in [(-.17,.88,.71,lead), (-.2,.66,.53,trim)]:
            m.tri((x-w,y+dy,17.55), (x+w,y+dy,17.55), (x,y+dy,17.55+h), paint)
        for s in (-1,1):
            m.quad((x,y-.17,18.26), (x+s*.88,y-.17,17.55),
                   (x+s*.88,y+1.15,17.55), (x,y+1.15,18.26), lead)
        box(x, y-.08, 17.49, 1.74, .32, .1, lead)

    # Angled garden elevations and terrace returns.
    for p,q,n,rows in [(e,d,2,3), (tail[-1],e,2,4), (b,e,2,1), (c,b,2,1), (b,a,2,2)]:
        wall = m.wall(p,q)
        for i in range(rows):
            z = (13.14 if p==b else 16.03 if p==c else 4.03)+i*2.89
            for j in range(n):
                s = wall.length*(j+.5)/n
                wall.box(s,z,1.09,.14,1.91,iron,.025)
                wall.box(s,z+.1,.93,.07,1.71,room_window("637782",*wall.pt(s,z)),.1)
                if m.detail:
                    wall.box(s,z-.07,1.23,.27,.09,stone,.08)
                    wall.box(s,z+.98,1,.07,.07,lead,.145)
    for p,q,z in [(e,d,12.4),(tail[-1],e,15.6)]:
        wall = m.wall(p,q)
        wall.box(wall.length/2,z+.87,wall.length,.07,.07,iron,-.06)
        count = 16 if m.detail else 6
        for i in range(count+1):
            wall.box(.09+(wall.length-.18)*i/count,z-.04,.05,.06,.94,iron,-.06)

    # Flat membrane, hatch, vent stacks, parapets and rear service plant.
    for x in (L+.095,R-.095):
        box(x,-5.03,18.37,.18,13.66,.24,stone)
    box(-.65,-4.12,18.36,1.55,3,.41,lead)
    box(-.65,-4.12,18.77,1.67,3.12,.095,trim)
    box(-.65,-4.55,18.85,1.28,1.85,.06,glass("52606b"))
    box(.23,-8.88,18.38,1.09,1.33,.16,lead)
    for x,y in [(-3.29,-3),(-3.29,-2.1),(2.83,1.9),(2.83,2.8)]:
        box(x,y,18.36,.73,.75,.68,"bab5a8")
        m.column(x,y,19.04,.26,.13,iron,10 if m.detail else 6)
    for x,y in [(2.35,12.97),(.68,11.8),(-2.77,8.35)]:
        box(x,y,3.28,1.32,1.42,.8,lead)
        box(x,y,4.08,1.4,1.5,.09,trim)
        if m.detail:
            m.column(x,y,4.17,.46,.07,iron,12)
