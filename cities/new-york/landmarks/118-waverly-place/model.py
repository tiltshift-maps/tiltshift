"""118 Waverly Place. Local +X runs right along the street elevation."""
from art import brick, metal, glass, room_window, warm

F, R = -10.244, 11.051
# Keep the full survey frontage until the first corner of command 405.
# Follow its three registered tiers to the interpolated garden intersection.
plan = [(-3.493,F), (3.126,F), (3.126,-9.5607), (2.5024,-9.5609),
        (2.5136,1.8289), (2.4942,4.0482), (2.5179,R), (-2.533,R),
        (-2.532,4.095), (-2.345,2.728), (-3.495,1.819)]
PLACE = dict(name="118 Waverly Place", at=[-73.99951795,40.73245676],
             angle=147.15113, group="building", view=[-.18,-9.4,8.1,20.83,51,-141],
             replace=[[0,0,2,2]])

iron = metal("333139")
stone = "735651"
cream = "eddfbf"
rim = "563f41"


def sash(m, wall, x, z, w, h, front=True, bars=False):
    pane = room_window("587382", *wall.pt(x,z))
    # The western garden jamb meets the party wall. Stop the projecting
    # surround and sill just inside it without moving the sash or its glass.
    def trim(base, width, depth, height, paint, out):
        left = x-width/2
        if not front:
            left = max(left, -2.50)
        right = x+width/2
        assert right > left
        wall.box((left+right)/2,base,right-left,depth,height,paint,out)

    assert w > .12 and h > .128
    trim(z-.05,w+.16,.08,h+.12,rim,.025)
    wall.box(x,z,w,.09,h,cream,.05)
    wall.panel(x,z+.064,w-.12,h-.128,pane,.106)
    wall.box(x,z+h*.49,w,.055,.065,cream,.101)
    trim(z-.105,w+.21,.23,.105,stone,.075)
    if front and not bars:
        wall.box(x,z+h+.03,w+.19,.19,.18,stone,.06)
        if m.detail:
            wall.box(x,z+h+.21,w+.29,.26,.056,rim,.08)
            wall.box(x,z+h+.155,w+.23,.23,.055,"926f60",.075)
    if m.detail:
        for s in (-1,1):
            wall.box(x+s*w*.16,z+.04,.028,.035,h-.08,cream,.113)
        for t in (.25,.75):
            wall.box(x,z+t*h,w-.10,.038,.029,cream,.112)
    if bars:
        for k in range(3):
            wall.box(x,z+.02+k*(h-.08)/2,w+.14,.22,.045,iron,.1)
        n = 10 if m.detail else 4
        for k in range(n+1):
            wall.box(x+w*(k/n-.5),z,.032,.048,h,iron,.18)


def entry(m, wall):
    x = 1.94
    wall.box(x,0,1.66,.15,2.54,iron,.05)
    wall.box(x,.04,1.17,.09,2.32,"502f29",.115)
    wall.panel(x,2.07,1.03,.22,warm("ffc879"),.18)
    for s in (-1,1):
        a = x+s*.79
        wall.box(a,0,.21,.37,2.49,"52494b",.15)
        wall.box(a,0,.29,.43,.26,iron,.18)
        wall.box(a,2.33,.3,.42,.13,rim,.18)
        if m.detail:
            wall.box(a,.26,.1,.045,2.07,"706367",.345)
            wall.box(x+s*.275,.17,.45,.07,.54,"381f21",.16)
            wall.panel(x+s*.275,.81,.46,1.1,glass("42545a"),.18)
            for t in (1.16,1.56):
                wall.box(x+s*.275,t,.49,.06,.036,iron,.184)
    wall.box(x,2.46,2.04,.54,.15,"5a5051",.225)
    # Low triangular hood above the paired pilasters.
    def peak(d):
        return [wall.pt(x-1,2.61,d),wall.pt(x+1,2.61,d),wall.pt(x,2.98,d)]
    a,b,c = peak(.43)
    u,v,w = peak(0)
    m.tri(a,b,c,"675a58")
    m.quad(a,c,w,u,iron)
    m.quad(c,b,v,w,iron)
    if m.detail:
        for end in (a,b):
            m.beam(end,c,.051,iron,6)
        wall.box(x,.94,.066,.09,.19,metal("bf9255"),.18)


def roof(m):
    for a,b in zip(plan, plan[1:]+plan[:1]):
        ledge = m.wall(a,b)
        ledge.box(ledge.length/2,15.72,ledge.length,.16,.39,
                  "d6c7ac" if a==plan[0] else "baaca1",-.082)
    # Low glazed roof light with a raised curb and sloping sides.
    m.box(-.64,-.92,15.72,2,2.28,.22,"978e80")
    m.prism([(-1.56,-1.98),(.28,-1.98),(.28,.14),(-1.56,.14)],
            15.94,16.49,metal("666464"),glass("65777b"),
            [(-1.32,-1.74),(.04,-1.74),(.04,-.1),(-1.32,-.1)])
    if m.detail:
        for x in (-1.32,-.87,-.41,.04):
            m.box(x,-.92,16.47,.047,1.69,.055,iron)
        for y in (-1.74,-.92,-.1):
            m.box(-.64,y,16.48,1.39,.046,.055,iron)
    for x,y in ((-3,-5.3),(1.96,-2.7),(1.96,4.6)):
        m.box(x,y,15.72,.63,1.12,.78,brick("916353"))
        m.box(x,y,16.5,.74,1.23,.11,"b8a693")
        for dy in (-.25,.25):
            m.column(x,y+dy,16.61,.135,.39,iron,8)
    for x,y in ((.98,-1.14),(-.55,6.36)):
        m.box(x,y,15.72,.79,1.34,.26,metal("918d83"))
        m.box(x,y,15.98,.84,1.39,.08,"bdbcb2")
        if m.detail:
            for i in range(6):
                m.box(x,y-.5+.2*i,16.06,.61,.086,.025,iron)


def build(m):
    m.prism(plan,0,2.68,"594e50",False)
    m.prism(plan,2.68,15.72,brick("995e4b"),"e6e1d4")
    street = m.wall((0,F),(1,F))
    garden = m.wall((0,R),(-1,R))
    street.box(-.184,2.68,6.61,.052,12.76,brick("b35449"),.024)
    street.box(-.184,15.44,6.61,.063,.59,"dbc8aa",.029)
    street.box(-.184,16.03,6.61,.21,.08,"ecdec2",.01)
    street.box(-.184,2.61,6.61,.125,.07,stone,.044)
    entry(m,street)
    for x in (-2.33,-.2):
        sash(m,street,x,.26,1.09,1.93,bars=True)
    for z,h in ((3.21,2.72),(6.93,2.24),(10.25,1.87),(13.18,1.64)):
        for x in (-2.33,-.2,1.94):
            sash(m,street,x,z,1.04,h)
    # The suspended left parlor unit sits across the lower sash.
    street.box(-2.33,3.32,.86,.61,.44,metal("acada2"),.28)
    if m.detail:
        for i in range(6):
            street.box(-2.33,3.38+i*.052,.71,.06,.026,iron,.58)
        for x in (-2.63,-2.03):
            m.beam(street.pt(x,2.99),street.pt(x,3.32,.48),.04,iron)
    for z,h in ((.42,1.69),(3.38,2.18),(6.97,1.98),(10.22,1.77),(13.21,1.53)):
        for x in (-2.03,-.29,1.46):
            sash(m,garden,x,z,.89,h,False)
    roof(m)
