"""Marquee. Local +x points out of the lobby onto Tenth Avenue."""
from art import metal, glass, lit, window, brick

PLACE = dict(name="Marquee New York", at=[-74.0028303, 40.75010073],
             angle=-29.37, group="building", replace=[[0, 0, 2, 2]],
             frame=420, view=[12.5, 1.35, 4.35, 20.32, 65, -41])

ink = metal("232432")
iron = metal("474450")
zinc = metal("a6acaf")
shell = metal("c5c2b4")
felt = "46434b"
black = "171722"
brass = metal("c89060")


def build(m):
    b = m.box
    # Two registered survey planes. The front apron stops behind the reveals.
    edge = 7.413
    step = 9.13
    b(-2.995, 0, 0, 24.25, 2*edge, 8.8, brick("52474b"), top=felt)
    b(11.72, 0, 0, 5.18, 2*edge, 4.8, ink, top="68636a")
    b(14.715, 0, 2.43, .81, 2*edge, 3.83, ink)
    # Left service door, two pairs of entry leaves, and the right exit.
    openings = [(-6.46, 1.18), (1.31, 2.22), (3.8, 2.22), (6.27, 1.42)]
    start = -edge
    for i, (y, width) in enumerate(openings):
        end = y-width/2
        b(14.715, (start+end)/2, 0, .81, end-start, 2.43, ink)
        start = y+width/2
        b(14.69, y, 0, .76, width, .08, iron)
        b(14.37, y, .08, .12, width, 2.35, black)
        # Occupied vestibule shows light through one transom only.
        b(14.46, y, 2.19, .06, width-.14, .17,
          window("715862") if i == 1 else glass("363342"))
        leaves = 2 if i in (1, 2) else 1
        for j in range(leaves):
            cy = y + (j-(leaves-1)/2)*(width-.09)/leaves
            b(14.48, cy, .1, .1, (width-.09)/leaves-.035, 2.03,
              "604036" if leaves == 2 else metal("32313b"))
            if m.detail:
                pull = cy + (1 if j == 0 else -1)*(width/leaves/2-.16)
                b(14.57, pull, .83, .08, .045, .51, brass)
                b(14.55, cy, .13, .04, width/leaves-.16, .13, iron)
    b(14.715, (start+edge)/2, 0, .81, edge-start, 2.43, ink)

    # Fine horizontal joints on the graphite rainscreen.
    for row in range(1, 13):
        z = row*.48
        spans = [(-edge, edge)] if row > 5 else [(-5.87, .2), (4.91, 5.56), (6.98, edge)]
        for a, c in spans:
            b(15.14, (a+c)/2, z, .04, c-a, .04, black)
    b(14.74, 0, 6.26, .89, 14.82, .09, iron)
    # Blanked changeable attraction board with return panels and six stays.
    b(16.32, 1.2, 3.32, 2.4, 12.2, 1.05, ink, top="41414b")
    for j in range(5):
        b(17.55, 1.2+(j-2)*2.41, 3.41, .06, 2.37, .86, "eee6d7")
    for sign in (-1, 1):
        b(16.34, 1.2+sign*6.13, 3.41, 2.24, .06, .86, "e3dfd6")
    for j in range(6):
        y = -4.54+j*2.29
        m.beam((15.09,y,5.75), (17.26,y,4.32), .039, brass, 6)
        b(15.18,y,5.65,.12,.15,.19,iron)
    for i in range(12):
        b(17.56, -4.3+i, 3.28, .14, .13, .105, lit("ffce94"))
    for y in (-.45, 1.2, 2.85):
        b(15.23, y, 6.01, .22, .28, .13, ink)
        b(15.28, y, 5.93, .11, .2, .08, lit("bb80ff"))
        m.light(15.52, y, 5.8, 1.58, "a055ff", False)
    if m.detail:
        for z in (3.7, 3.99):
            b(17.6, 1.2, z, .04, 12.04, .028, metal("9a938b"))
        for y in (-6.9, -6.03, -.3, 5.25):
            b(15.2,y,2.66,.16,.17,.15,iron)
            b(15.24,y,2.59,.09,.11,.07,lit("c092ff"))
    m.light(16, 2.4, 3.12, 4.1, "fcb578", False)

    # Raised perimeter coping and vertical folds on the hall.
    for side in (-1, 1):
        b(-2.995,side*7.31,8.8,24.25,.2,.21,iron)
    for x in (-15.02,9.03):
        b(x,0,8.8,.2,14.42,.21,iron)
    b(9.16,0,4.81,.06,14.78,3.97,metal("514c55"))
    if m.detail:
        for j in range(30):
            b(9.22,-6.96+.48*j,4.81,.06,.055,3.97,iron)
        for j in range(4):
            b(-15.16,-5.4+j*3.6,0,.08,.24,8.77,"453d44")

    # Supply trunk turns at the west end. Short branch and couplings.
    b(-3.55,-1.48,8.8,18.4,1.06,.73,zinc)
    b(-12.23,-3.03,8.8,1.04,2.04,.73,zinc)
    b(-7.3,-2.75,8.8,.74,1.48,.53,shell)
    if m.detail:
        for j in range(9):
            b(-11.73+j*2,-1.48,9.53,.065,1.06,.055,iron)
    for x,y,w,d,z,h in [(6.63,-2,3.18,2.5,8.8,1.28),
                         (11.53,-4.5,3.58,2.37,4.8,2.34),
                         (11.44,.32,3.27,3.94,4.8,1.95),
                         (11.16,5,2.8,2,4.8,1.72)]:
        b(x,y,z,w,d,.29,iron)
        b(x,y,z+.29,w-.13,d-.13,h-.29,shell)
        b(x+w/2-.02,y,z+.44,.09,d*.76,h-.6,iron)
        for k in (-1,1):
            m.column(x,y+k*d*.22,z+h,min(.58,d*.19),.11,ink,12)
        if m.detail:
            for j in range(5):
                b(x+w/2+.05,y,z+.52+j*(h-.78)/4,.05,d*.72,.055,zinc)
    for y in (-4.5, .32, 5):
        b(9.73,y,5.54,1.08,.84,.75,zinc)
    for x,y in [(-12.3,-4.49),(-8.05,-5.68),(7.49,5.94)]:
        m.column(x,y,8.8,.24,.61,iron,8)
        m.column(x,y,9.41,.33,.12,zinc,8)
