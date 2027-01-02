"""559 W 22nd. Local +x follows the long frontage toward Tenth Avenue."""
from art import brick, metal, glass, room_window

PLACE = dict(name="559 West 22nd Street", group="building",
             at=[-74.00715576, 40.74820938], angle=-28.93353,
             replace=[[0, 0, 2, 2]], view=[-1, -1, 7.3, 19.85, 57, 64])

X, Y = 12.0727, 4.1363
iron, patina, edge = metal("253e39"), metal("406454"), metal("668673")
wood, reveal = "705349", "452f30"


def sash(m, wall, s, z, row, bay):
    h = (2.03, 1.92, 1.82)[row]
    tint = ("597583", "526875", "66808a")[(row+bay*2) % 3]
    wall.panel(s, z, 1.22, h, reveal, .024)
    wall.panel(s, z+.08, 1.04, h-.16, room_window(tint, *wall.pt(s, z+.08)), .053)
    wall.box(s, z-.115, 1.36, .24, .115, "e8d9bd", .09)
    # Shallow peaked stone hoods above a straight sash head.
    stone = ("edd6ac", "dbb989", "e8cda3")[bay % 3]
    head = z+h
    wall.box(s, head, 1.53, .22, .215, stone, .085)
    if m.detail:
        a, b = s-.765, s+.765
        z0 = head+.215
        m.tri(wall.pt(a,z0,.195), wall.pt(b,z0,.195), wall.pt(s,z0+.092,.195), stone)
        for l,r,u,v in [(a,s,0,.092),(s,b,.092,0)]:
            m.quad(wall.pt(l,z0+u,.195),wall.pt(r,z0+v,.195),
                   wall.pt(r,z0+v,0),wall.pt(l,z0+u,0),stone)
        for side in (-.551,.551):
            wall.box(s+side,z,.062,.11,h,wood,.047)
        wall.box(s,z+h*.49,1.05,.099,.066,wood,.05)
        wall.box(s,head-.09,1.16,.115,.09,wood,.05)
        wall.box(s,head-.034,1.24,.16,.034,reveal,.071)


def storefront(m, wall, avenue):
    length = wall.length
    # A narrow passage door near the east end and a glazed corner shop.
    divisions = ([.37, 2.06, 5.04, 7.91] if avenue else
                 [.38, 3.28, 6.48, 9.56, 12.58, 15.71, 18.81, 21.83, 23.76])
    for j,(a,b) in enumerate(zip(divisions, divisions[1:])):
        door = (j == 0 if avenue else j in (0,6))
        s,w = (a+b)/2,b-a-.25
        bottom = .14 if door else .64
        assert w > .3 and 2.92 > bottom
        wall.box(s,.07,w+.12,.12,3.38,iron,.045)
        wall.panel(s,bottom,w,2.92-bottom,glass("364d54" if door else "485f66"),.125)
        wall.panel(s,3,w,.36,glass("687979"),.125)
        wall.box(s,2.92,w+.05,.17,.08,patina,.079)
        wall.box(s,.04,w+.09,.21,bottom-.04,"393936",.087)
        if m.detail:
            n = 2 if door else 3
            for k in range(1,n):
                wall.box(s+w*(k/n-.5),bottom,.062,.183,3.4-bottom,iron,.084)
            if door:
                for dx in (-.135,.135):
                    wall.box(s+dx,.95,.035,.22,.48,"af9263",.11)
            else:
                wall.box(s,1.76,w,.15,.052,iron,.082)
                wall.box(s,bottom-.08,w+.16,.25,.08,edge,.133)
    for s in divisions:
        wall.box(s,.03,.22,.27,3.47,iron,.1)
        if m.detail:
            wall.box(s,.035,.31,.32,.43,patina,.135)
            wall.box(s,3.28,.34,.31,.2,patina,.13)


def build(m):
    ring = [(-X,-Y),(X,-Y),(X,Y),(-X,Y)]
    m.prism(ring,0,4.05,"493d3b",cap=False)
    m.prism(ring,4.05,15.24,brick("a24e42"),cap="bbb8ae")

    # Continuous corner mouldings, with both arms ending flush at party walls.
    def band(z, depth, height, paint):
        m.box(-depth/2,-Y-depth/2,z,2*X+depth,depth,height,paint)
        m.box(-X-depth/2,0,z,depth,2*Y,height,paint)

    band(3.45,.22,.52,iron)
    band(3.94,.35,.15,patina)
    band(4.09,.25,.07,edge)
    band(14.18,.17,.09,edge)
    band(14.27,.12,.56,patina)
    band(14.78,.25,.12,iron)
    band(14.9,.53,.2,patina)
    band(15.1,.59,.14,edge)
    for avenue,wall,count in [(False,m.wall(*ring[:2]),32),
                              (True,m.wall(ring[3],ring[0]),11)]:
        storefront(m,wall,avenue)
        bays = ([1.71,4.13,6.55] if avenue else
                [1.43,4.17,6.64,9.06,11.91,14.74,17.01,19.53,22.58])
        for row,z in enumerate([4.95,8.3,11.65]):
            for bay,s in enumerate(bays):
                sash(m,wall,s,z,row,bay)
        for i in range(count):
            s = (i+.5)*wall.length/count
            wall.box(s,14.59,.165,.39,.31,iron,.206)
            if m.detail:
                wall.box(s,14.78,.236,.47,.10,edge,.23)
                wall.box(s,14.53,.117,.27,.075,patina,.126)
                wall.box(s,14.345,.124,.18,.128,edge,.085)
                wall.box(s,14.37,.066,.195,.072,iron,.09)
    # Low flashings, paired roof curbs and a central raised cover.
    for y in (-Y+.095,Y-.095):
        m.box(0,y,15.24,2*X,.19,.19,"d8d2c4")
    for x in (-X+.095,X-.095):
        m.box(x,0,15.24,.19,2*Y-.38,.19,"d8d2c4")
    m.box(-2.5,0,15.24,5.25,3.87,.19,"797b78")
    m.box(-.75,.04,15.43,1.64,3.36,1.25,"918d83")
    m.box(-.75,.04,16.68,1.8,3.49,.1,"d2cdc1")
    for y in (-.84,.84):
        m.box(-3.28,y,15.43,2.66,1.19,.34,"696966")
        m.box(-3.28,y,15.77,2.74,1.27,.09,"dad7c9")
        if m.detail:
            for x in (-4.16,-3.28,-2.4):
                m.box(x,y,15.86,.72,1.05,.055,glass("8c9d9e"))
    for x,y in [(3.7,1.5),(6.2,-.86),(-9.3,2.21)]:
        m.column(x,y,15.24,.21,.55,iron,8)
        m.column(x,y,15.79,.28,.09,"cac4b6",8)
