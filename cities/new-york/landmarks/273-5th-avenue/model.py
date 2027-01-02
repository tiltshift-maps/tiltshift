"""273 Fifth Avenue. Local -X faces Fifth, +Y points uptown."""
from art import glass, metal, room_window

PLACE = dict(name="273 Fifth Avenue", at=[-73.98632857, 40.74545908],
             angle=-28.98, group="building", replace=[[0, 0, 2, 2]],
             view=[-14.6, -.37, 10, 20.1, 62, 116])

silver = metal("90989d")
edge = metal("626d78")
sash = metal("394653")
slate = metal("495463")
roof = "b4b4ae"


def build(m):
    # Survey +/-3.80, fitted along the uptown party wall only.
    mid = -.37
    m.box(-9.71, mid, 0, 11, 6.86, 20.42, "a19c98", top=roof)
    m.prism([(-4.21,-3.8), (15.49,-3.8), (15.49,3.03),
             (6.33,3.06), (-4.21,3.06)], 0, 5, "a19c98", cap=roof)

    def front(y, z, w, h, paint, relief=.28, start=0):
        assert w > 0 and h > 0 and relief > start
        m.box(-15.21-(relief+start)/2, mid+y, z, relief-start, w, h, paint)

    # Recessed shopfront with two single entries, paired doors and sidelights.
    for side in (-1, 1):
        front(3.08*side, 0, .70, 4.15, slate)
    front(0, 0, 5.46, 4.15, sash, .045)
    divisions = [-2.72, -2.22, -1.38, -.54, .02, .96, 1.34, 1.89, 2.72]
    for i, (a, b) in enumerate(zip(divisions, divisions[1:])):
        y = (a+b)/2
        sill = 1.12 if i == 3 else .17
        tint = room_window("476577", -15.25, mid+y, sill)
        front(y, sill, b-a-.085, 2.85-sill, tint, .075, .045)
        front(y, 2.96, b-a-.085, 1.12, glass("638290"), .075, .045)
        if m.detail and i in (1, 2, 4, 7):
            front(y+(.29 if i == 1 else -.29), 1, .045, .49, silver, .15, .075)
    if m.detail:
        front(-.26, .72, .34, .19, metal("bc9158"), .09, .045)
        for y in (.02, 1.89):
            front(y, 0, .11, 4.15, edge, .16, .045)

    # Folded cladding courses surround a taller central pair and mirrored casements.
    for z, h, count in ((4.15,.85,3), (19,1.42,5)):
        front(0, z, 6.86, h, edge, .20)
        for j in range(count):
            front(0, z+j*h/count+.019, 6.86, h/count-.019,
                  silver, .28+.015*j, .20)
        if m.detail:
            for i in (-2,-1,1,2):
                front(i*1.372-.686*(1 if i > 0 else -1), z, .023, h, edge, .35, .20)
    for side in (-1, 1):
        front(side*3, 5, .86, 14, silver)
        front(side*1, 5, .36, 14, silver)
        if m.detail:
            for y in (1, 2.86, 3.15):
                front(side*y, 5, .026, 14, edge, .30, .28)
            for k in range(1, 8):
                for y, w in ((1,.36), (3,.86)):
                    front(side*y, 5+1.75*k, w, .028, edge, .32, .28)

    for floor in range(4):
        z = 5+3.6*floor
        for y, w, split in ((-1.875,1.39,.22), (0,1.64,0), (1.875,1.39,-.22)):
            front(y, z, w, 3.2, sash, .065)
            tint = room_window("64899f" if y else "55768d", -15.3, y+mid, z)
            front(y, z+.055, w-.11, 3.08, tint, .09, .065)
            front(y+split, z+.055, .065, 3.08, edge, .18, .09)
            if floor < 3:
                front(y, z+3.2, w, .4, metal("818b94"), .225)
            if m.detail:
                for dz in ([.76, 2.37] if y else [2.37]):
                    front(y, z+dz, w-.11, .075, sash, .145, .09)
                front(y, z+3.13, w, .07, slate, .21, .065)
            if not y:
                front(0, z+.055, 1.53, .96, glass("83a5b5"), .205, .18)
                front(0, z+1.015, 1.53, .04, silver, .21, .18)

        # Rear doors and shallow guarded terraces above the shop roof.
        for y in (-2, 0, 2):
            m.box(-4.15, mid+y, z, .12, 1.78, 2.94, sash)
            m.box(-4.07, mid+y, z+.1, .04, 1.62, 2.72,
                  room_window("547383", -4.05, mid+y, z))
            if m.detail:
                m.box(-4.02, mid+y, z+.1, .06, .07, 2.72, edge)
        if floor:
            m.box(-3.51, mid, z-.17, 1.4, 5.94, .17, "bcb8ad")
            for j in range(-4, 5):
                m.box(-2.9, mid+j*.72, z, .055, .055, 1, sash)
            m.box(-2.9, mid, z+1, .08, 5.84, .065, sash)
            for side in (-1, 1):
                m.box(-3.575, mid+side*2.88, z+1, 1.27, .08, .065, sash)
            if m.detail:
                for j in range(-16, 17):
                    if j % 4:
                        m.box(-2.9, mid+j*.18, z, .035, .035, 1, edge)

    for side in (-1, 1):
        m.box(5.55, mid+side*3.29, 5, 19.52, .17, .93, "999591", top=edge)
        m.box(-9.8, mid+side*3.29, 20.42, 10.82, .17, .32, edge)
    m.box(15.4, mid, 5, .18, 6.75, .93, "999591", top=edge)
    m.box(-4.3, mid, 20.42, .18, 6.75, .32, edge)
    m.box(-15.1, mid, 20.42, .22, 6.75, .32, silver)
    m.box(-6.6, 1, 20.42, 3.4, 2.8, 2.15, "929292", top="d4d4cf")
    m.box(-6.6, 1, 22.57, 3.58, 2.98, .12, edge)
    m.box(.04, mid, 5, 8.5, 6.34, .06, "aa9079")
    for x, y, z in ((-7,-2,20.42), (-9,-2,20.42), (12,1,5), (12,-1,5)):
        m.box(x, y, z, 1.53, 1.23, .19, slate)
        m.box(x, y, z+.19, 1.42, 1.12, .84, "bbc0be")
        m.column(x, y, z+1.03, .44, .08, sash, 12)
        if m.detail:
            m.column(x, y, z+1.11, .14, .045, silver, 8)
            for j in range(5):
                m.box(x, y-.56, z+.31+.13*j, 1.27, .06, .065, edge)
