"""John Brandt's stable on West 28th, with its later roof garden."""
from art import brick, glass, metal, window

PLACE = dict(name="The Eagle NYC", group="building",
             at=[-74.00435488, 40.75162507], angle=-29.0594,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, 14.45, 6.2, 21.64, 34, -157])

F = 15.333
W = 3.69
red = brick("a45340")
pier = brick("924332")
stone = "b18a70"
iron = metal("292930")
zinc = metal("888b89")


def build(m):
    # The front 24 cm are laid up around the recessed sashes and gates.
    b = m.box
    b(0, -.12, 0, 2*W, 2*F-.24, 9.7, red, top="574c47")

    def face(x, z, width, height, paint, back=-.24, front=0):
        assert width > 0 and height > 0 and front > back
        b(x, F+(front+back)/2, z, width, front-back, height, paint)

    def band(z, height, paint, out):
        face(0, z, 6.74, height, paint, 0, out)

    for side in [-1, 1]:
        face(side*3.53, 0, .32, 9.7, pier, front=.065)
    for x, w in [(-3.135, .47), (-1.84, .24), (1.89, .34), (3.235, .27)]:
        face(x, 0, w, 3.52, red)
    for x, w, h in [(-2.48, .84, 2.77), (0, 3.44, 3.52), (2.58, 1.04, 2.77)]:
        if h < 3:
            face(x, h, w, 3.52-h, red)
            face(x, 2.94, w+.15, .26, stone, 0, .05)
        face(x, 0, w, h, metal("96938e"), front=-.09)
        for edge in (x-w/2+.045, x+w/2-.045):
            face(edge, 0, .09, h, iron, -.09, .045)
        face(x, h-.19, w+.12, .29, iron, -.09, .23)
        face(x, .015, w-.18, .085, iron, -.09, -.035)
        if m.detail:
            for i in range(1, int((h-.2)/.105)):
                face(x, i*.105, w-.18, .027, metal("646564"), -.09, -.061)
            face(x, h+.10, w+.15, .05, zinc, 0, .245)
            if h < 3:
                face(x, .83, .21, .055, iron, -.09, -.045)
                face(x, 3.23, .09, .22, iron, 0, .33)
                m.column(x, F+.27, 3.18, .15, .12, iron, 8, upper=.055)
                m.column(x, F+.27, 3.12, .07, .06, "efd1a1", 8)

    face(0, 3.52, 6.74, .55, red)
    band(3.76, .09, pier, .09)
    band(3.91, .16, stone, .115)
    # Viewed from the street, the smaller right-hand gate is west.
    for x, w in [(-3.06, .62), (-1.16, 1.68), (1.16, 1.68), (3.06, .62)]:
        face(x, 4.07, w, 2.12, red)
        face(x, 5.17, w, .13, stone, 0, .036)
    for x, tint in [(-2.32, glass("465460")), (0, window("57616a")),
                    (2.32, glass("384956"))]:
        face(x, 4.07, .86, 2.12, iron, front=-.085)
        face(x, 4.16, .7, 1.94, tint, -.085, -.055)
        face(x, 5.04, .7, .074, iron, -.055, -.012)
        if m.detail:
            for dx in [-.39, .39]:
                face(x+dx, 4.07, .08, 2.12, metal("434044"), -.085, -.02)
            face(x, 6.19, 1.02, .19, pier, 0, .03)

    face(0, 6.19, 6.74, 3.51, red)
    band(6.65, .09, pier, .06)
    band(6.87, .10, pier, .105)
    if m.detail:
        for i in range(35):
            x = (i-17)*.19
            face(x, 3.85, .095, .06, pier, 0, .075)
            face(x, 6.74, .105, .13, brick("ac5940"), 0, .085)
    # Recess the deck behind a high street parapet.
    terrace(m)


def terrace(m):
    b = m.box
    b(0, F-.085, 9.7, 7.36, .36, .11, "b8aba1")
    for s in (-1, 1):
        b(s*3.57, -.2, 9.7, .19, 30.14, .55, pier)
        b(s*3.57, -.2, 10.25, .23, 30.14, .075, zinc)
        b(s*3.51, .1, 10.325, .07, 29.4, 1.26, metal("41403f"))
        b(s*3.51, .1, 11.585, .1, 29.4, .07, zinc)
        for y in range(-14, 15, 2):
            b(s*3.42, y, 10.32, .12, .1, 1.33, iron)
    b(0, -15.19, 9.7, 6.95, .22, 1.3, pier)
    # Six screened panels and the line of planting visible above them.
    b(0, 14.84, 9.7, 7.04, .08, 1.90, metal("484944"))
    for i in range(7):
        b((i-3)*1.16, 14.905, 9.81, .058, .062, 1.79, zinc)
    for z in [9.81, 11.6]:
        b(0, 14.9, z, 7.06, .14, .06, zinc)
    if m.detail:
        for i in range(1, 16):
            b(0, 14.89, 9.87+i*.1, 6.94, .025, .023, metal("656964"))
    b(0, 14.26, 9.7, 6.72, .85, 1.14, "493932")
    for i in range(9):
        h = [.99, .81, 1.13, .95][i%4]
        m.ellipsoid((i-4)*.73, 14.23, 11.05, .55, .46, h,
                    ["636636", "727942", "515f35"][i%3], 8 if m.detail else 5, 4)

    # Estimated stair head and covered service counter toward the rear.
    b(-1.91, -10.72, 9.7, 2.92, 7.9, 2.64, brick("74463a"))
    b(-1.91, -10.72, 12.34, 3.03, 8.02, .13, metal("696765"))
    b(-1.45, -6.74, 9.7, 1.12, .08, 2.19, iron)
    b(-1.45, -6.69, 10.72, .68, .04, .91, glass("384348"))
    b(2.95, -4, 9.7, .79, 10, 2.39, iron)
    b(1.44, -4, 9.7, .59, 9.75, 1.04, "664635")
    b(1.44, -4, 10.74, .78, 9.88, .09, zinc)
    for y in [-8.72, -4, .72]:
        b(1.44, y, 10.83, .1, .1, 1.26, iron)
    b(2.15, -4, 12.09, 2.54, 10.18, .15, metal("545354"))
    if m.detail:
        for j in range(12):
            b(1+j*.21, -4, 12.24, .04, 10.13, .045, zinc)
        for y in [4, 7, 10]:
            for x in [-2.17, 2.17]:
                m.column(x, y, 9.7, .28, .08, iron)
                m.column(x, y, 9.78, .06, .94, iron)
                m.column(x, y, 10.72, .48, .08, "866352")
