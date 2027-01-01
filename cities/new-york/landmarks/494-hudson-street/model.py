"""494 Hudson. Local x runs south along the shopfront, y into the block."""
from math import cos, sin, pi
from art import lit, glass, metal, brick, room_window

L, R = -3.594, 2.930
F, B = -8.498, 5.092
C = (L + R) / 2
PLACE = dict(name="494 Hudson Street", group="building",
             at=[-74.00617657, 40.73281769], angle=-97.22592,
             view=[C, -4.65, 7.25, 20.94, 61, 108],
             replace=[[0, 0, 1, 1]],
             # Projected 496 south edge lies at -2.666 to -2.689.
             buildingCut=[[(L, -8.29), (-2.65, -8.29),
                           (-2.67, B), (L, B)]])

cream = "e6e2d6"
stone = "bcb7aa"
iron = metal("29272a")
wood = "322829"
sash = "a3a096"
brass = metal("c1965c")


def build(m):
    box = m.box
    box(C, (F+B)/2, 0, R-L, B-F, 13.56, cream, top="bbb8af", bottom=False)
    box((.417+R)/2, (B+12.087)/2, 0, R-.417, 6.995, 4.5,
        brick("947161"), top="797572", bottom=False)

    def front(x, z, w, h, color, depth=.06, out=0):
        box(x, F-out-depth/2, z, w, depth, h, color)

    def rod(a, b, r=.021, paint=iron):
        m.beam(a, b, r, paint, 5)

    # Narrow six-over-six lights, shorter toward the parapet.
    def light(x, z, w, h, y, side, tint, divisions=3):
        pane = room_window(tint, x, y, z)
        def trim(u, v, width, height, color, d):
            box(u, y+side*d/2, v, width, d, height, color)
        trim(x, z-.06, w+(.07 if w<.8 else .13), h+.13, "514944", .045)
        trim(x, z, w, h, pane, .078)
        trim(x, z-.105, w+(.08 if w<.8 else .24), .105, stone, .18)
        trim(x, z+h*.5, w, .055, sash, .118)
        if m.detail:
            for i in range(divisions+1):
                trim(x-w/2+w*i/divisions, z, .032, h, sash, .104)
            for i in (0, .25, .75, 1):
                trim(x, z+h*i-.017, w, .034, sash, .112)
            trim(x, z+h+.07, w+(.08 if w<.8 else .19), .085, "d3ccbc", .10)

    for level, (z, h) in enumerate(((4.62, 2.05), (8.13, 1.65), (11.05, 1.39))):
        light(-2.49, z, .99, h, F, -1, "63747b")
        if level == 2:
            # Wide multipane group over the two shop bays.
            for x in (.06, .92, 1.78):
                light(x, z, .762, h, F, -1, "718792")
        else:
            for x in (-.21, 1.91):
                light(x, z, .99, h, F, -1, "5e7682")
        for x in (-2.06, -.42, 1.79):
            light(x, z, .91, h-.08, B, 1, "687a7e", 2)
    for x in (-2.06, -.42):
        light(x, 1.09, .91, 1.86, B, 1, "52656c", 2)
    if m.detail:
        for x,z in [(-.21,4.62), (1.91,8.13)]:
            front(x, z, .59, .36, "c4bfb2", .38)
            for k in range(4):
                front(x-.05, z+.06+k*.069, .38, .034, "716f68", .03, .38)

    # Semicircular heads with separate curved casing and radial glazing bars.
    def fan(x, z, radius, out, spokes, color):
        def point(a, r, d):
            return (x+r*cos(a), F-d, z+r*sin(a))
        n = 16 if m.detail else 8
        for i in range(n):
            a,b = pi*i/n, pi*(i+1)/n
            m.tri((x,F-out,z), point(a,radius,out), point(b,radius,out), color)
            m.quad(point(a,radius,out), point(a,radius+.09,out),
                   point(b,radius+.09,out), point(b,radius,out), wood)
            if m.detail:
                rod(point(a,radius+.04,out),point(b,radius+.04,out),.039,wood)
        for k in range(1,spokes):
            rod((x,F-out-.02,z),point(pi*k/spokes,radius,out+.02),.022,wood)

    entry = -2.54
    front(entry, 0, 1.88, .16, stone, .48)
    front(entry, .16, 1.72, 2.55, "1f1c20", .095)
    fan(entry, 2.71, .77, .1, 6, glass("8f9996"))
    front(entry, .19, 1.04, 2.30, wood, .12)
    front(entry, 2.54, 1.69, .155, wood, .19)
    for x in (entry-.615,entry+.615):
        m.column(x,F-.14,.18,.082,2.34,wood,8)
        for z in (.18,2.38):
            front(x,z,.216,.15,wood,.24)
    for x in (entry-.734,entry+.734):
        m.column(x,F-.245,2.29,.073,.20,lit("ebd7ad"),8)
    if m.detail:
        fan(entry, 1.94, .359, .14, 4, glass("acaaa0"))
        for dx in (-.22,.22):
            for z,h in ((.38,1.04),(1.51,.31)):
                front(entry+dx,z,.385,h,"493932",.145)
                front(entry+dx,z+.044,.31,h-.088,"261f20",.17)
        front(entry,.21,.96,.14,brass,.15)
        front(entry+.392,.94,.042,.30,brass,.217)
        for x in (entry-.734,entry+.734):
            m.column(x,F-.245,2.49,.105,.105,iron,8,upper=.03)
        front(entry+.738,1.23,.113,.36,brass,.127)

    # Shop window and glazed door sit under a single sloping fabric awning.
    for x,z in ((-.27,.61),(1.92,.13)):
        front(x,z,1.68,2.71-z,wood,.09)
        front(x,z+.116,1.46,2.42-z,glass("43545a"),.13)
        fan(x,2.71,.75,.10,1,glass("34434a"))
        front(x,2.55,1.68,.16,wood,.152)
    front(1.92,0,1.87,.13,stone,.49)
    front(1.92,.13,1.28,.29,wood,.17)
    front(1.29,.42,.085,2.11,wood,.162)
    front(1.41,1.04,.05,.34,brass,.235)
    front(-.27,.55,1.81,.115,stone,.204)
    fabric = "28242a"
    m.quad((-1.39,F-.93,3.04),(2.86,F-.93,3.04),
           (2.86,F,3.75),(-1.39,F,3.75),fabric)
    front(.735,2.78,4.25,.26,fabric,.06,.88)
    if m.detail:
        front(.735,2.79,4.25,.032,"885347",.034,.94)
        for x in (-1.35,.76,2.82):
            rod((x,F,2.49),(x,F-.91,3.02))
        for y in (.22,.51,.80):
            m.column(2.821,F-y,.105,.026,.87,iron,6)
        rod((2.821,F-.82,.975),(2.821,F,.975),.032)

    # Only the southern portion of the shared iron escape belongs to 494.
    for z in (4.27,7.77,10.71):
        box(-2.72,F-.52,z,1.74,1.04,.105,iron)
        box(-2.72,F-1.02,z+1.03,1.74,.056,.061,iron)
        box(-1.88,F-.51,z+1.03,.052,1.02,.061,iron)
        for x in (-3.51,-1.93):
            rod((x,F,z-.51),(x,F-.86,z),.041)
        for k in range(11 if m.detail else 4):
            x = -3.56 + 1.68*k/(10 if m.detail else 3)
            box(x,F-1.02,z+.1,.032,.034,.93,iron)
        for k in range(1,6):
            box(-1.88,F-1.02+.168*k,z+.1,.033,.033,.93,iron)
        if z<10:
            rise = 2.94 if z>7 else 3.5
            for y in (.24,.83):
                rod((-2.34,F-y,z+.1), (L,F-y,z+rise*.61),.048)
            if m.detail:
                for k in range(1,9):
                    box(-2.34-.146*k,F-.535,z+.1+(rise*.61-.1)*k/8,.173,.62,.046,iron)

    # Shallow raised parapet, light membrane, twin flue banks and low roof lights.
    front(C,13.23,R-L,.074,"d3cfc3",.08)
    box(C,F+.10,13.56,R-L,.20,.24,cream)
    box(C,F+.10,13.8,R-L,.245,.07,stone)
    for x in (L+.068,R-.068):
        box(x,(F+B)/2,13.56,.13,B-F-.4,.14,stone)
    box(C,B-.075,13.56,R-L,.15,.15,stone)
    for y in (-5.18,.73):
        box(R-.44,y,13.56,.79,1.24,.56,brick("966c59"))
        box(R-.44,y,14.12,.861,1.31,.107,"b6a99b")
        for dy in (-.41,0,.41):
            m.column(R-.445,y+dy,14.227,.145,.54,"a46f57",8)
            m.column(R-.445,y+dy,14.767,.174,.091,"605653",8)
    for x,y,w,d in [(.18,-1.63,1.07,1.28),(-1.37,-2.01,.62,.88),(-2.95,1.6,.65,1.43)]:
        box(x,y,13.56,w,d,.215,"837e76")
        box(x,y,13.775,w-.09,d-.09,.126,"dcdacf")
        if m.detail:
            box(x,y,13.901,w-.17,d-.19,.035,glass("83959a"))
            box(x,y,13.936,.047,d-.19,.04,"e0dfd5")
    for y in (-7,-2.23,3.72):
        m.column(1.59,y,13.56,.093,.42,iron,7)
    for x in (.5,R-.083):
        box(x,8.59,4.5,.16,6.99,.18,stone)
