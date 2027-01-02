"""861 Broadway, the tapered infill between 859 and 863."""
from art import brick, glass, metal, window

south = (7.33861, -7.35939)
north = (8.87435, .53687)
back = (-10.26490, 6.10067)
heel = (-11.17512, 2.96956)
plan = [south, north, back, heel]

def along(a, b, t):
    return tuple(x + (y-x)*t for x, y in zip(a, b))


PLACE = dict(name="861 Broadway", at=[-73.99045501, 40.7374562],
             angle=0, group="building", view=[6,-2.6,8.6,20.1,60,-67],
             detail=52, replace=[[0,0,2,2]])

iron = metal("302e31")
edge = metal("51494a")
brown = "935f4c"
sash = "28292b"


def build(m):
    f = m.wall(south, north)
    mid = f.length/2
    m.prism(plan, 0, 17.08, brick("bc6248"), "48464a")
    # Low coping with mitred corners around the dark membrane.
    inner = [along(p,(1,0),.069) for p in plan]
    for i, p in enumerate(plan):
        j = (i+1)%4
        ring = [p,plan[j],inner[j],inner[i]]
        m.prism(ring,17.08,17.42,"78534a","928581")

    # One occupied room in each of the two larger window groups.
    for row,z in enumerate((9.57,13.13)):
        for bay,s in enumerate((1.48,mid,6.56)):
            tint = window("778587") if (row,bay)==(1,0) else glass(
                ("617482","52626d","839195")[bay])
            f.panel(s,z,1.32,2.64,sash,.038)
            f.panel(s,z+.105,1.12,2.43,tint,.075)
            f.panel(s,z+1.27,1.15,.075,iron,.116)
            f.box(s,z-.13,1.54,.25,.14,brown,.102)
            f.box(s,z+2.64,1.49,.21,.16,brown,.08)
            if m.detail:
                f.box(s,z+2.80,1.65,.31,.08,"ad7961",.13)
                for dx in (-.63,.63):
                    f.box(s+dx,z+.04,.056,.15,2.55,edge,.063)

    # Panelled frieze with two interior pairs of stepped consoles.
    f.box(mid,16.16,7.97,.19,1.04,iron,.07)
    f.box(mid,17.20,8.02,.72,.22,iron,.33)
    f.box(mid,16.12,7.98,.31,.10,edge,.13)
    for s in (.32,2.48,3.03,5.01,5.56,7.72):
        f.box(s,16.32,.33,.41,.83,iron,.18)
        f.box(s,16.85,.37,.38,.31,edge,.36)
        if m.detail:
            f.box(s,16.29,.39,.22,.16,edge,.32)
            f.box(s,16.53,.21,.18,.35,"40383a",.35)
    if m.detail:
        for s in (1.42,mid,6.62):
            f.panel(s,16.38,1.50,.60,edge,.187)
            f.panel(s,16.44,1.38,.48,iron,.22)

    # The tall iron shop surround continues around the second floor.
    f.box(mid,0,7.98,.15,9.25,iron,.045)
    for s in (.245,7.80):
        f.box(s,.01,.37,.30,8.62,edge,.13)
        for z in (.08,3.47,4.91,8.39):
            f.box(s,z,.43,.4,.15,iron,.19)
        if m.detail:
            for dx in (-.105,0,.105):
                f.panel(s+dx,5.12,.045,3.22,"776052",.32)
            f.panel(s,.43,.24,2.9,iron,.32)
    for i in range(5):
        s = 1.18+1.42*i
        tint = window("9e9f94") if i==3 else glass(
            ("91958e","657580","9ba29e","85949c","71838a")[i])
        f.panel(s,5.15,1.26,3.31,tint,.16)
        for h in (6.38,7.58):
            f.panel(s,h,1.28,.083,iron,.208)
        if m.detail and i<4:
            f.box(s+.71,5.09,.12,.19,3.46,iron,.179)
    for z in (3.59,5.00,8.54,9.17):
        f.box(mid,z,7.12,.24,.10,edge,.20)
    f.panel(mid,3.73,6.92,1.22,"403638",.165)
    # Left apartment entry, split display glass and paired shop doors.
    for s,w in ((.47+.65,1.04),(6.57,1.75)):
        f.panel(s,2.71,w,.78,glass("556163"),.17)
    for s,w in ((1.12,.78),(6.1,.66),(7.03,.66)):
        f.panel(s,.43,w,2.10,glass("485560"),.18)
        if m.detail:
            f.panel(s,.12,w,.23,edge,.18)
            f.box(s+(.29 if s<6.5 else -.29),.91,.055,.15,.39,
                  metal("ab9477"),.174)
    for s,paint in ((2.73,glass("705e51")),(4.52,window("877562"))):
        f.panel(s,.62,1.73,2.90,paint,.17)
    f.box(3.625,.52,3.57,.2,.09,edge,.184)
    if m.detail:
        for s in (3.31,4.73):
            m.beam(f.pt(s,4.73,.09),f.pt(s,4.51,.62),.046,iron,6)
            m.column(*f.xy(s,.59),4.4,.12,.16,iron,8,.07)
        f.box(5.56,2.95,.075,.56,.52,edge,.37)

    # Rear service cluster along the angled party walls.
    m.box(-8.85,3.72,17.06,1.83,1.46,1.08,"897b73",-.35,metal("ada7a2"))
    for x,y in ((-6.63,2.84),(-5.12,2.10),(-2.35,1.94)):
        m.box(x,y,17.055,1.13,.89,.48,"a6a3a0",-.39)
        m.column(x,y,17.53,.345,.09,iron,10)
        if m.detail:
            m.column(x,y,17.61,.13,.045,"a09b91",8)
    for x,y in ((-7.4,4.43),(-7.05,4.33)):
        m.column(x,y,17.06,.105,1.58,metal("c5bfaf"),8)
        m.column(x,y,18.63,.15,.11,edge,8)
    rear = m.wall(back,heel)
    for z in (5.65,9.7,13.26):
        rear.panel(1.63,z,1.25,2.05,sash)
        rear.panel(1.63,z+.1,1.05,1.85,window("727c81") if z==9.7 else glass("54616b"),.08)
        rear.panel(1.63,z+1,.99,.08,iron,.12)
