"""139 Montague. Local north is toward the back gardens."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="139 Montague Street (The Custom House)", group="building",
             at=[-73.9937089, 40.69486798], angle=-19.60966,
             replace=[[0, 0, 2, 2]], view=[0, -10.6, 9.2, 20.52, 47, 12])

F, B, R = -12.524, 4.84, 12.523
W = 5.986
rose, lip, reveal = "c1846c", "d99e81", "885344"
iron, sash = metal("262630"), "805946"


def build(m):
    box = m.box
    # The extension fills the width even past the end of the western house.
    box(0, (F+B)/2, 0, W, B-F, 17.35, brick("925e50"), top="706d6b", bottom=False)
    box(0, (B+R)/2, 0, W, R-B, 6.3, brick("81584b"), top="626365", bottom=False)

    def front(x, z, width, h, depth, color, start=0):
        box(x, F-start-depth/2, z, width, depth, h, color)

    front(0, 4.65, W-.02, 12.7, .055, rose)
    # Shallow segment heads above the upper sashes and round parapet bosses.
    def fan(x, z, rx, rz, offset, paint, full=False):
        n = (12 if m.detail else 6) * (2 if full else 1)
        points = [(x+rx*cos(i*pi*(1+full)/n), F-offset,
                   z+rz*sin(i*pi*(1+full)/n)) for i in range(n+1)]
        for a, b in zip(points, points[1:]):
            m.tri((x,F-offset,z), a, b, paint)
            back = F-(.082 if full and paint == lip else .05)
            m.quad(b, a, (a[0],back,a[2]), (b[0],back,b[2]), paint)

    for row, (z, h) in enumerate([(5.54,2.66), (9.6,2.32), (13.25,1.57)]):
        for x in (-1.46, 1.46):
            pane = room_window("53606a" if x < 0 else "495767", x, F, z)
            front(x, z-.17, 1.53, .17, .285, lip)
            front(x, z, 1.23, h, .084, "523d39", .045)
            front(x, z+.07, 1.065, h-(.07 if row==2 else .15), .04, pane, .12)
            if row == 2:
                fan(x,z+h,.615,.53,.13,"523d39")
                fan(x,z+h,.532,.45,.16,pane)
            front(x,z+h*.5,1.1,.078,.066,sash,.11)
            front(x,z+.06,.054,h+(.36 if row==2 else -.12),.043,sash,.15)
            if m.detail:
                front(x,z-.225,1.35,.055,.19,reveal)
                for dx in (-.57,.57):
                    front(x+dx,z,.055,h,.07,sash,.09)
                if row==2:
                    front(x,z+h-.03,1.09,.06,.055,sash,.119)
                if (row,x) in [(1,-1.46),(0,1.46)]:
                    front(x,z,.77,.4,.39,"bfb7a6",.08)
                    for j in range(4):
                        front(x-.08,z+.07+.075*j,.49,.038,.03,"605f59",.46)

    front(0,16.18,W-.03,.13,.17,lip)
    front(0,17.35,W-.02,.56,.055,rose)
    box(0,F+.14,17.35,W,.28,.56,rose)
    for x, w in [(-2.45,1.08),(0,1.86),(2.45,1.08)]:
        box(x,F+.105,17.91,w,.32,.205,rose)
        box(x,F+.09,18.115,w,.38,.085,lip)
        fan(x,17.29,.33,.33,.082,reveal,True)
        fan(x,17.32,.30,.30,.105,lip,True)
    for x in (-1.42,1.42):
        box(x,F+.09,17.91,.98,.38,.08,lip)

    # Separate apartment door, bar entrance and folding storefront.
    front(0,0,W-.04,3.53,.093,iron)
    front(0,3.53,W-.06,1.12,.18,"30313a")
    front(0,4.65,W-.01,.075,.245,iron)
    front(-2.13,.09,1.06,2.6,.07,"353038",.08)
    front(-2.13,1.64,.78,.65,.05,glass("534946"),.13)
    for j in range(4):
        x = -.845 + j*1.012
        front(x,.29,.924,2.49,.07,warm("645047") if j==0 else glass("39434a"),.08)
        if m.detail:
            front(x,2.37,.94,.065,.05,iron,.13)
            front(x,.09,.94,.15,.055,"52423a",.085)
    if m.detail:
        for x in (-2.27,-1.99):
            front(x,1.62,.043,.69,.06,iron,.15)
        front(-2.13,1.96,.81,.05,.04,iron,.15)
        for x in (-1.76,-.50):
            front(x,.94,.058,.4,.14,metal("d0a36a"),.12)
        for x in (-2.86,-1.41,2.68):
            front(x,0,.15,3.26,.21,"26222a")

    # Sloping canvas with closed cheeks, drop valance and sidewalk screens.
    near, far = F-.12, F-2.72
    def canopy(x, high):
        return [(x,far,3.04+high), (x,near,3.54+high)]
    a,b = canopy(-2.96,0)
    c,d = canopy(2.96,0)
    e,f = canopy(-2.96,-.09)
    g,h = canopy(2.96,-.09)
    m.quad(a,c,d,b,"33333b")
    m.quad(e,f,h,g,iron)
    m.quad(a,b,f,e,iron)
    m.quad(c,g,h,d,iron)
    box(0,far,2.73,5.92,.105,.31,"21222a")
    for x in (-2.87,2.87):
        box(x,far,.0,.085,.085,2.73,iron)
        box(x,F-1.42,.22,.06,2.55,.68,"292832")
        box(x,F-1.42,.94,.085,2.6,.065,iron)
        for y in (F-.17,F-1.43):
            box(x,y,0,.09,.09,.94,iron)
        if m.detail:
            for j in range(7):
                y = far+.19+j*.36
                box(x,y,2.91+.192*(y-far),.074,.075,.09,warm("ffd692"))
    box(1.38,far,.2,2.9,.055,.7,"302d34")
    box(1.38,far,.95,2.9,.08,.065,iron)
    for x in (-.07,1.38,2.81):
        box(x,far,0,.09,.09,.95,iron)

    for y, floors in [(B, (7.12,10.42,13.78)), (R,(1.06,))]:
        for z in floors:
            for x in (-1.52,1.52):
                box(x,y+.04,z,1.27,.08,2.11,"594439")
                box(x,y+.09,z+.1,1.08,.045,1.9,room_window("52616b",x,y,z))
                box(x,y+.08,z-.11,1.47,.24,.11,"c0997c")
                if m.detail:
                    box(x,y+.11,z+1.02,1.13,.055,.077,"baa68e")
                    box(x,y+.125,z+.1,.055,.05,1.9,"baa68e")

    for start,end,z in [(F+.28,B,17.35),(B,R,6.3)]:
        for x in (-2.89,2.89):
            box(x,(start+end)/2,z,.19,end-start,.31,"a17c6c")
        box(0,end-.1,z,5.59,.2,.24,"948580")
    # Roof exhaust cluster, access cover and a perimeter flue.
    for x,y,w,d,h in [(-1.82,-8.5,1.2,1.9,.34),(.94,-4.4,1.48,2.12,.94),
                      (-.86,-3,.85,1.13,.64),(1.87,1.38,.83,1.58,.72)]:
        box(x,y,17.35,w,d,h,"898584",top="b8b3a9")
        if m.detail:
            for j in range(4):
                box(x,y-d/2,17.42+j*.06,w*.68,.05,.03,"524f50")
    for x,y in [(.94,-4.4),(-.86,-3)]:
        m.column(x,y,18.29 if x>0 else 17.99,.31,.095,iron,10)
    box(-2.47,-4.67,17.35,.6,1.16,1.1,brick("966556"))
    box(-2.47,-4.67,18.45,.64,1.2,.12,"b8a295")
