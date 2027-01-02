"""Washington Place, looking southwest. Depth runs from street to garden."""
from art import brick, metal, glass, window

PLACE = dict(name="78 Washington Place", group="building",
             at=[-73.999931, 40.73184004], angle=147.1806,
             replace=[[0, 0, 1.2, 1.2]], view=[0, -6.7, 7.25, 20.94, 47, -154])

F = -9.049
iron = metal("29262b")
zinc = metal("525661")
stone = "794b40"
edge = "926355"
wall = brick("bf6450")


def build(m):
    def box(x, y, z, w, d, h, color):
        assert min(w, d, h) > 0
        m.box(x, F+y, z, w, d, h, color)

    def panel(x, y, z, w, h, color, back=False):
        assert w > 0 and h > 0
        a = w/2 * (-1 if back else 1)
        m.quad((x-a,F+y,z), (x+a,F+y,z), (x+a,F+y,z+h), (x-a,F+y,z+h), color)

    def rod(a, b, r=.019, color=iron):
        def point(x, y, z):
            return x, F+y, z
        m.wire(point(*a), point(*b), r, color)

    # The lower rear wing shares the full width of the house.
    box(0, 9.049, 0, 6.62, 18.098, 1.63, "70483e")
    box(0, 6.592, 1.63, 6.62, 13.184, 11.17, wall)
    m.box(0, F+15.641, 1.63, 6.62, 4.914, 7.17, brick("99604b"), top="696361")
    m.prism([(-3.31,F),(3.31,F),(3.31,4.135),(-3.31,4.135)],
            12.8, 15.94, "767984", roof=[(-3.31,F+.94),(3.31,F+.94),
                                         (3.31,4.135),(-3.31,4.135)], cap="888683")

    def sash(x, y, z, w, h, back=False, ac=None):
        assert w > .24 and h > .3
        s = 1 if back else -1
        # Keep the same two street rooms and three garden rooms at both scales.
        occupied = {(0, 9.63), (-2.12, 6.19)} if not back else {
            (-2.07, 12.96), (0, 9.54), (2.07, 2.66)}
        paint = window if (x, z) in occupied else glass
        pane = paint("526372" if x < 1 else "485361")
        box(x,y+s*.037,z,w,.09,h,iron)
        panel(x,y+s*.10,z+.08,w-.16,h-.16,pane,back)
        box(x,y+s*.099,z+h*.48,w-.10,.064,.061,iron)
        if m.detail:
            for side in (-1,1):
                box(x+side*(w/2-.047),y+s*.085,z+.025,.066,.08,h-.05,"373136")
            if z < 2.1:
                for i in (-.16,.16):
                    rod((x+i,y+s*.111,z+.07),(x+i,y+s*.111,z+h-.07),.013)
        if ac is not None:
            base = z+h-.48 if ac else z+.10
            box(x,y+s*.245,base,.52,.37,.36,"dbd3c4")
            panel(x,y+s*.44,base+.04,.44,.28,"424851",back)
            if m.detail:
                for i in range(5):
                    rod((x-.21,y+s*.45,base+.065+i*.048),
                        (x+.21,y+s*.45,base+.065+i*.048),.009,"a29f97")

    for level,(z,h) in enumerate(((1.94,2.77),(6.19,2.22),(9.63,1.89))):
        for bay,x in enumerate((-2.12,0,2.11)):
            if not level and not bay:
                continue
            air = {(0,1):True,(0,2):True,(1,1):True,(2,0):True,(2,1):False,(2,2):False}
            sash(x,0,z,1.12,h,ac=air.get((level,bay)))
            box(x,-.097,z-.13,1.24,.23,.13,edge)
            box(x,-.063,z+h,1.28,.18,.21,stone)
            box(x,-.114,z+h+.21,1.46,.26,.085,edge)
            if m.detail:
                box(x,-.10,z+h+.155,1.37,.21,.055,"603e36")
            if level == 0:
                box(x,-.23,1.77,1.18,.26,.22,"775545")
                for i in range(6):
                    a = x-.5+i*.2
                    rod((a,-.24,1.98),(a,-.24,2.43))
                    if m.detail:
                        for sign in (-1,1):
                            rod((a,-.24,2.04),(a+.097*sign,-.24,2.22))
                            rod((a+.097*sign,-.24,2.22),(a,-.24,2.4))
                rod((x-.51,-.24,2.42),(x+.51,-.24,2.42),.027)
                sash(x,0,.12,1.04,1.18)
                if m.detail:
                    for i in range(6):
                        rod((x-.4+i*.16,-.155,.1),(x-.4+i*.16,-.155,1.34))
    rod((3.19,-.065,0),(3.19,-.065,12.58),.052)

    # Deep pilasters and dentilled lintel above a paneled pair of doors.
    door = -2.04
    box(door,-.043,1.62,1.74,.12,3.12,"342422")
    panel(door,-.12,4.16,1.46,.46,glass("66594a"))
    for side in (-1,1):
        x = door+side*.996
        box(x,-.15,1.62,.31,.36,2.91,stone)
        box(x,-.17,4.53,.42,.42,.2,edge)
        box(x,-.18,1.62,.39,.41,.21,"59372f")
        if m.detail:
            for z,h in ((1.86,.61),(2.6,.2),(2.92,1.03)):
                panel(door+side*.36,-.12,z,.61,h,"81513a")
                panel(door+side*.36,-.135,z+.054,.5,h-.108,"482b22")
            box(door+side*.068,-.145,2.57,.04,.09,.32,metal("bd904c"))
    box(door,-.137,4.73,2.31,.34,.79,stone)
    box(door,-.185,5.41,2.48,.49,.13,edge)
    box(door,-.174,5.03,2.37,.38,.08,"583832")
    if m.detail:
        for i in range(20):
            box(door-1.09+i*.115,-.33,5.30,.061,.14,.11,edge)
    box(door,-.49,0,2.22,.98,1.62,"795247")
    for i in range(8):
        box(door,-1.12-i*.28,0,2.22,.28,(8-i)*.18,"886151")
        if m.detail:
            box(door,-1.251-i*.28,(8-i)*.18-.044,2.24,.09,.052,"aa8070")
    for side in (-1,1):
        x = door+side*1.03
        rod((x,-.24,2.55),(x,-.98,2.55),.049)
        rod((x,-.98,2.55),(x,-3.22,1.11),.049)
        for i in range(9):
            y,z = -.98-.28*i,1.62-.18*i
            rod((x,y,z-.22),(x,y,z+.94),.029)
            if m.detail and i < 8:
                for a,b in ((.08,.72),(.72,.08)):
                    rod((x,y,z+a),(x,y-.28,z+b-.18),.016)
        box(x,-3.22,0,.22,.22,1.13,iron)
        m.ellipsoid(x,F-3.22,1.22,.14,.14,.14,iron,n=8,rows=4)
    for z in (.18,1.05):
        rod((-1,-3.22,z),(3.26,-3.22,z),.037)
    for i in range(25):
        x = -1+i*.1775
        rod((x,-3.22,.03),(x,-3.22,1.19),.023)
        if m.detail:
            for side in (-1,1):
                rod((x,-3.22,1.04),(x+side*.055,-3.22,1.14),.014)

    # Paneled eaves and a slate mansard with two pedimented dormers.
    box(0,-.065,12.18,6.60,.18,.48,iron)
    box(0,-.18,12.66,6.61,.46,.14,zinc)
    box(0,.94,15.76,6.60,.24,.21,iron)
    for i in range(8):
        x = -3.115+i*.89
        box(x,-.21,12.23,.116,.27,.43,"37343a")
        if m.detail:
            box(x,-.273,12.52,.17,.226,.14,zinc)
            if i < 7:
                panel(x+.445,-.163,12.28,.62,.25,"403f45")
    if m.detail:
        for i in range(13):
            z = 12.94+i*.211
            y = (z-12.8)*.94/3.14-.016
            rod((-3.28,y,z),(3.28,y,z),.012,"555962")
            for j in range(19):
                x = -3.21+j*.34+.17*(i%2)
                rod((x,y,z),(x,y+.063,z+.211),.008,"626571")
    for x in (-1.38,1.38):
        box(x,.455,12.8,1.39,1.01,2.21,iron)
        sash(x,-.05,12.91,1.01,1.91,ac=True)
        box(x,.41,15.01,1.63,1.29,.14,"36353a")
        a,b,c = (x-.81,F-.215,15.15),(x+.81,F-.215,15.15),(x,F-.215,15.54)
        m.tri(a,b,c,iron)
        for u,v in ((a,c),(c,b)):
            m.quad(u,v,(v[0],F+.99,v[2]),(u[0],F+.99,u[2]),zinc)
            m.wire(u,v,.046,"494951")
        if m.detail:
            for side in (-1,1):
                box(x+side*.61,-.067,12.83,.112,.175,2.16,zinc)

    for y,rows in ((18.098,(.33,2.66,5.94)),(13.184,(9.54,12.96))):
        for z in rows:
            for x in (-2.07,0,2.07):
                sash(x,y,z,.97,1.57,back=True)
                box(x,y+.084,z-.102,1.09,.204,.102,stone)
    # Low roof fittings and garden wing coping.
    for side in (-1,1):
        box(side*3.225,15.641,8.8,.17,4.914,.24,"77675f")
    box(0,18.015,8.8,6.28,.166,.24,"77675f")
    box(1.14,6.6,15.94,.14,6.16,.074,"b9b9b3")
    for x,y in ((-2.71,10.6),(2.62,11.85)):
        box(x,y,15.94,.66,.84,.64,"83503e")
        box(x,y,16.58,.76,.94,.11,"a28876")
        if m.detail:
            panel(x,y-.425,16.33,.42,.15,"403838")
    box(-1.85,15.9,8.8,1.12,1.64,.32,zinc)
    box(-1.85,15.9,9.12,.95,1.46,.07,glass("637583"))
