"""Madison and East 29th. Coordinates run along the two street walls."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="99 Madison Avenue", at=[-73.98486564, 40.74467651],
             angle=-28.97, group="building", view=[0, 0, 34, 18.91, 38, 84],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-14, 11), (9.674, 11), (9.674, 11.997), (-14, 11.997)]])

W, E, S, N = -14.299, 15.853, -10.953, 11.998
X, Y = 9.675, 5.178
plan = [(W,S), (E,S), (E,Y), (X,Y), (X,N), (W,N)]
stone = ashlar("d7c9b5")
cream = "ede1cc"
buff = brick("c3ad93")
bronze = metal("473e38")
reveal = "453e3b"
shade = "a4927f"
zinc = metal("929796")


def sash(m, wall, s, z, width, height, color="567080"):
    pane = room_window(color, *wall.pt(s, z))
    if m.detail:
        wall.panel(s, z-.09, width+.22, height+.22, reveal, .043)
        wall.panel(s, z+height*.47, width, .095, bronze, .132)
        wall.box(s, z-.13, width+.26, .24, .115, shade, .08)
    wall.panel(s, z, width, height, pane, .088)


def orders(m, wall, bays, span, avenue):
    pitch = (span-1.28)/bays
    mid = span/2
    # Returns end at the lot line. Only the street corner carries a mitred turn.
    for z, h, depth, color in (
            (5.35,.34,.37,stone), (13.74,.42,.35,stone), (14.16,.23,.76,cream),
            (17.69,.27,.4,cream), (57.37,.33,.44,stone), (64.5,.49,.52,stone),
            (65.23,.38,1.03,cream), (65.61,.39,.56,stone)):
        wall.box(mid, z, span, depth, h, color, depth/2)
        if avenue:
            m.box(W-depth/2, S-depth/2, z, depth, depth, h, color)
    if m.detail:
        for z in (14.01, 65.01):
            for j in range(bays*9):
                wall.box((j+.5)*span/(bays*9), z, .26, .36, .21, stone, .27)
        for z in (5.22,13.57,17.56,57.24,64.37):
            wall.box(mid, z, span, .23, .13, shade, .115)
    for i in range(bays):
        s = .64+(i+.5)*pitch
        # The entrance sits toward 105 Madison. Loading door at the east end.
        lobby = avenue and i == 0
        loading = not avenue and i == bays-1
        width = pitch-1.31
        wall.panel(s, .08, width+.28, 5.13, bronze)
        wall.panel(s, .2, width, 3.16, "968977" if loading else glass("364c56"), .09)
        wall.panel(s, 3.56, width, .64, metal("75938a" if lobby else "315949"), .09)
        wall.panel(s, 4.3, width, .78, glass("65787b"), .09)
        if lobby:
            for t in (-1, 1):
                wall.box(s+t*width/2, 0, .25, .45, 5.24, zinc, .2)
                wall.panel(s+t*.6, .08, 1.11, 2.98, glass("769096"), .145)
                wall.panel(s+t*.12, 1, .07, 1.5, cream, .19)
            wall.box(s, 3.13, width+.32, .48, .27, zinc, .24)
        elif m.detail and not loading:
            wall.panel(s, .1, width, .75, metal("866449"), .14)
            for t in (-1, 1):
                wall.panel(s+t*width/6, .85, .1, 2.5, bronze, .15)
        # Double-height fluted order with dark metal tripartite infill.
        wall.panel(s, 6.08, pitch-.77, 7.41, bronze, .04)
        for z in (6.38,10.42):
            w = (pitch-1.04)/3
            pane = room_window("56666b", *wall.pt(s,z))
            for t in (-1,0,1):
                wall.panel(s+t*w, z, w-.1, 2.86, pane, .094)
            if m.detail:
                wall.panel(s, z+2.16, pitch-.93, .105, bronze, .15)
                wall.box(s, z-.24, pitch-.81, .22, .14, bronze, .11)
        if m.detail:
            for t in (-1,0,1):
                wall.panel(s+t*w, 9.52, w-.24, .51, "68594d", .11)
            wall.box(s, 17.1, pitch-.76, .27, .18, stone, .135)
        for t in (-1,1):
            u = s+t*pitch*.196
            sash(m,wall,u,14.78,1.44,2.22)
            for j in range(11):
                sash(m,wall,u,18.28+j*3.56,1.39,2.38)
            for z in (58.02,61.44):
                sash(m,wall,u,z,1.47,2.48)
        for z, h, c, depth in ((5.83, .43, stone, .44), (6.26,6.79,cream,.29),
                               (13.05,.43,stone,.52),(57.75,6.42,cream,.29)):
            wall.box(s if z>50 else s+pitch/2, z, .62 if depth<.4 else .91,
                     depth, h, c, depth/2)
        if m.detail:
            for t in (-.2,-.065,.065,.2):
                wall.panel(s+pitch/2+t,6.39,.064,6.55,"c5b49f",.32)
            for z in (57.83,63.86):
                wall.box(s,z,.96,.5,.31,stone,.25)
            for t in (-1,1):
                wall.box(s+t*(pitch/2-.43),18,.094,.17,39.2,"d2bda4",.085)
    wall.box(.64,5.83,.82,.32,7.65,stone,.16)


def roof(m):
    for x,y,w,d,h in [(-9.4,10.27,4.46,3.456,68.4),(-3.79,9.34,6.76,5.316,70.2)]:
        m.box(x,y,66,w,d,h-66,shade,top="bebcb4",bottom=False)
    m.prism([(2.46,-1.59),(6.67,-1.59),(6.67,9),(X,9),(X,N),(2.46,N)],
            66,68.7,shade,cap="a7aaa7")
    m.prism([(11.5,-7.68),(14.26,-7.68),(14.26,-8.58),(E,-8.58),
             (E,0),(12,0),(12,-3.76),(11.5,-3.76)],66,69,stone,cap="c3c3bb")
    # Low glazed ridge over the loft.
    for side in (-1,1):
        y = -3.32+side*1.08
        a, b = (-9.9, -.2) if side < 0 else (-.2, -9.9)
        m.quad((a,y,66.12), (b,y,66.12), (b,-3.32,66.81),
               (a,-3.32,66.81), glass("62767b"))
        if m.detail:
            for j in range(12):
                x = -9.86+j*.874
                m.beam((x,y,66.14),(x,-3.32,66.83),.082,zinc)
    m.box(-5.05,-3.32,66,9.82,2.25,.12,bronze,bottom=False)
    m.column(13.62,2.11,66,1.64,3.46,"826550",16,cap=False)
    m.column(13.62,2.11,69.46,1.82,.74,zinc,16,upper=.12)
    if m.detail:
        for z in (66.6,67.7,68.8,69.35):
            m.column(13.62,2.11,z,1.68,.074,bronze,16,cap=False)
        for x,y in [(-3,-7.4),(-6,-7.4),(4.46,1),(4.46,4.3)]:
            z = 66 if x<0 else 68.7
            m.box(x,y,z,2.43,2.62,.59,zinc,bottom=False)
            for t in (-.56,.56):
                m.column(x,y+t,z+.59,.46,.09,bronze,10)


def build(m):
    for low,high,paint in [(0,17.96,stone),(17.96,57.37,buff),(57.37,66,stone)]:
        m.prism(plan,low,high,paint,cap="bdb8ad" if high==66 else False)
    orders(m,m.wall((W,N),(W,S)),4,N-S,True)
    south = m.wall((W,S),(E,S))
    orders(m,south,5,26.97,False)
    south.panel(28.56,.08,1.46,2.76,bronze)
    for z in (3.63,6.38,10.42,14.78,*[18.28+j*3.56 for j in range(11)],58.02,61.44):
        sash(m,south,28.56,z,1.16,1.32 if z<5 else 2.33,"374b56")
    # Above the lower party roof and inside the open rear return.
    for a,b,count,start in [((E,S),(E,Y),5,8),((E,Y),(X,Y),2,0),((X,Y),(X,N),2,0)]:
        wall = m.wall(a,b)
        for j in range(start,13):
            for i in range(count):
                sash(m,wall,(i+.5)*wall.length/count,18.28+j*3.56,1.24,2.21,"53616a")
    roof(m)
