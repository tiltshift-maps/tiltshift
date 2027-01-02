"""Dixon store and loft. Local +x looks out toward Greenwich."""
from art import brick, glass, metal, room_window

PLACE = dict(name="458 Greenwich Street", group="building",
             at=[-74.00974415, 40.72372611], angle=-7.716964,
             frame=320, view=[11, 0, 9.3, 20.4, 39, -75], replace=[[0, 0, 2, 2]])

# South wall follows the standing hotel's slight taper toward the alley.
FRONT = 11.29
PLAN = [(-11.29, -3.762), (FRONT, -3.87), (FRONT, 3.872), (-11.29, 3.872)]
IRON = metal("363336")
CREAM = "e2ccb0"
STONE = "d2aa86"
RED = brick("a35742")
WOOD = "79513d"


def storefront(w, fine):
    mid = w.length / 2
    w.box(mid, 0, 7.67, .12, 4.24, CREAM, .035)
    # Deep central entrance, transomed display windows and paneled aprons.
    for i, s in enumerate((1.34, mid, 6.4)):
        base = .18 if i == 1 else .64
        w.box(s, base, 2.05, .09, 3.83-base, WOOD, .13)
        w.panel(s, base+.1, 1.82, 3.62-base, glass("34494c"), .186)
        w.box(s, 2.77, 1.89, .072, .105, WOOD, .19)
        if i == 1:
            w.box(s, .28, .095, .07, 2.49, WOOD, .19)
            w.box(s, .03, 2.13, .55, .15, "918478", .31)
            if fine:
                for dx in (-.13, .13):
                    w.box(s+dx, 1, .04, .06, .42, "b49a64", .25)
        else:
            w.box(s, .56, 2.12, .23, .09, STONE, .18)
            if fine:
                for j in range(12):
                    w.panel(s-.88+.16*j, .09, .035, .43, "b69979", .109)
    for s, width in ((.16,.28), (2.59,.42), (5.15,.42), (7.58,.28)):
        w.box(s, 0, width, .21, 3.85, CREAM, .16)
        for z in (.12, 1.28, 3.54):
            w.box(s, z, width+.04, .29, .12, "c4a789", .177)
        if fine:
            for j in (-1, 0, 1):
                w.panel(s+j*.057, .28, .024, .93, "ac9176", .278)
    for z, d in ((3.83,.34), (4.16,.405), (4.31,.47)):
        w.box(mid, z, 7.68, d, .105, CREAM, .18)


def lofts(w, fine, rear=False):
    mid = w.length/2
    for k, z in enumerate((4.56, 8.05, 11.45, 14.73)):
        h = (2.38, 2.29, 2.17, 2.09)[k]
        for i, s in enumerate((mid-2.42, mid, mid+2.42)):
            escape = i == 2 and not rear
            sill = z-.31 if escape else z
            height = h+z-sill
            width = 1.24 if rear else 1.39
            paint = room_window(("455660", "394955", "52626b")[i], *w.pt(s, sill))
            w.box(s, sill, width, .085, height, "412e2a", .03)
            w.panel(s, sill+.07, width-.16, height-.14, paint, .086)
            w.panel(s, sill+height*.48, width-.12, .081, IRON, .099)
            if fine:
                w.panel(s, sill+.06, .04, height-.12, IRON, .11)
                for dx in (-1, 1):
                    w.box(s+dx*(width/2+.05), sill, .095, .16, height, RED, .067)
            if rear:
                w.box(s, z-.12, 1.44, .19, .12, "a68672", .075)
        if rear:
            continue
        for level, thick, color in ((z-.16,.16,STONE), (z+h,.32,CREAM)):
            w.box(mid, level, 7.66, .24, thick, color, .112)
        for dx in (-3.43, -1.21, 1.21, 3.43):
            s = mid+dx
            w.box(s, z, .56, .18, h, RED, .08)
            w.panel(s, z+.18, .34, h-.36, brick("874332"), .182)
            if fine:
                for side in (-.21,.21):
                    w.box(s+side, z+.13, .059, .08, h-.26, "b56a4c", .181)
        if k < 3:
            w.panel(mid, z+h+.39, 6.81, .32, brick("843f32"), .045)
            if fine:
                for dz in (.34,.71):
                    w.box(mid, z+h+dz, 7.08, .125, .05, "b7694d", .054)


def crown(w, fine):
    mid = w.length/2
    for z, d, h, tint in ((17.26,.32,.12,"864333"), (18.12,.46,.17,"804032"),
                          (18.29,.57,.2,"ac5c40"), (18.49,.68,.15,IRON)):
        w.box(mid, z, 7.69, d, h, tint, d/2-.02)
    for j in range(7):
        s = mid+(j-3)*1.18
        w.box(s, 17.39, .22, .36, .73, "904531", .165)
        if fine:
            w.box(s, 17.91, .29, .44, .2, "b56846", .204)
        if j < 6:
            w.panel(s+.59, 17.48, .83, .46, "7a382c", .04)
            if fine:
                for a in range(5):
                    w.box(s+.25+a*.17, 17.97, .087, .22, .15, "bd7452", .098)


def escape(w, fine):
    # Only the landings on 458. Flights rise on the 460 side of the seam.
    for z in (4.22, 7.71, 11.11, 14.39):
        w.box(6.69, z-.125, 2.08, 1.41, .125, IRON, .69)
        for out in (.23, .79, 1.34):
            w.box(5.69, z, .055, .055, .965, IRON, out)
        for j in range(1, 13 if fine else 5):
            w.box(5.69+2*j/(12 if fine else 4), z, .044, .044, .965, IRON, 1.34)
        for h in (.24, .965):
            w.box(6.69, z+h, 2.06, .06, .055, IRON, 1.34)
            w.box(5.69, z+h, .061, 1.12, .055, IRON, .75)
        if fine:
            for s in (5.78, 7.53):
                w.model.beam(w.pt(s,z-.84,.015), w.pt(s,z-.09,1.19), .049, IRON, 4)


def build(m):
    m.prism(PLAN, 0, 18.53, RED, "aaa9a3")
    front = m.wall(*PLAN[1:3])
    storefront(front, m.detail)
    lofts(front, m.detail)
    lofts(m.wall(PLAN[3], PLAN[0]), m.detail, True)
    crown(front, m.detail)
    escape(front, m.detail)
    for a, b in zip(PLAN, PLAN[1:]+PLAN[:1]):
        edge = m.wall(a,b)
        edge.box(edge.length/2, 18.53, edge.length, .18, .48, "8b6556", -.095)
    # Low rectangular roof lights and service covers in the hotel shadow.
    for x, y, size in ((-7.8,.22,2.45), (-2.75,1.65,1.66), (2.56,.7,2.52)):
        m.box(x,y,18.53,size,1.74,.21,IRON)
        m.box(x,y,18.74,size-.12,1.62,.14,glass("657983"))
        if m.detail:
            for j in (-1,0,1):
                m.box(x+j*size/4,y,18.88,.049,1.61,.035,IRON)
    m.box(8.42,-1.84,18.53,3.35,2.38,.42,"827874")
    m.box(8.42,-1.84,18.95,3.46,2.49,.06,"c1bcb3")
    if m.detail:
        for x in (-5.54, 5.22):
            m.column(x,2.96,18.53,.14,.4,IRON,8)
