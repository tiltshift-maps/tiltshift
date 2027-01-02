"""Fulton and Elm. Local north faces Fulton, local east looks over the low shop."""
from art import brick, metal, room_window

PLACE = dict(name="472 Fulton Street at Elm Place", group="building",
             at=[-73.98432629, 40.69002683], angle=-26.61028,
             frame=320, view=[.6, 1, 7.5, 20.27, 46, -122],
             replace=[[0, 0, 3, 3]])

iron = metal("344442")
edge = metal("576560")
red = brick("b45c42")
sash = metal("a9afb0")


def build(m):
    d = 10.841
    split = 1.91
    outline = [(-5.327,-d),(5.34,-d),(5.327,d),(-5.34,d)]
    m.prism(outline, -.3, 4.9, "483e39", cap="aca295")
    m.prism([outline[0],(split,-d),(split,d),outline[3]],4.9,15.8,red,cap="dfdbce")
    # Four canted oriels, with the last turning onto the short street face.
    for i,x in enumerate((-8.1,-2.95,2.2,7.94)):
        r = [(split,x-1.78),(2.65,x-1.08),(2.65,x+1.08),(split,x+1.78)]
        m.prism(r,5,15.77,iron,bottom=True)
        for j,z in enumerate((5.32,8.86,12.4)):
            pane = room_window(("808881","727f7d","90948a")[(i+j)%3],2.65,x,z)
            for k in range(3):
                w = m.wall(r[k],r[k+1])
                c = w.length/2
                w.panel(c,z,w.length-.14,2.59,pane,.04)
                if m.detail:
                    w.box(c,z+1.87,w.length,.10,.065,edge,.04)
                    if k == 1:
                        w.box(c,z,.065,.1,2.59,edge,.04)
                    w.box(c,z-.13,w.length,.14,.12,edge,.06)
                    if j:
                        w.panel(c,z-.61,w.length-.22,.34,edge,.04)
            if m.detail and j:
                for sign in (-1,1):
                    m.beam((2.76,x,z-.37),(2.76,x+sign*.95,z-.7),.08,iron,6)
            m.box(2.67,x,z+2.59,.22,2.22,.13,iron)
        m.box(2.28,x,15.77,.94,2.45,.49,iron)
    for x in (-5.52,-.37,5.05):
        # Cast swags between cornice and bay heads.
        m.box(1.98,x,14.78,.19,1.16,.18,iron)
        if m.detail:
            for side in (-1,1):
                m.beam((2.01,x,14.16),(2.01,x+side*.5,14.8),.10,iron,6)
                m.beam((2.02,x,14.38),(2.02,x+side*.47,14.8),.07,edge,5)
    for z,t,h,col in [(15.38,.22,.24,iron),(15.62,.41,.18,edge),(15.8,.56,.46,iron)]:
        m.box(split+.04,0,z,t,21.68,h,col)
        m.box(-1.8,d+.04,z,7.31-t/2,t,h,col)
    m.box(-5.19,0,15.8,.24,21.68,.28,"b7a99b")
    m.box(-1.7,-10.72,15.8,6.6,.22,.28,"b7a99b")

    # Short front, iron escape and rear service lights.
    for face,xs in [(m.wall((0,d),(-1,d)),[-.89,1.41,3.81]),
                    (m.wall((0,-d),(1,-d)),[-3.94,-1.86,.31])]:
        for j,z in enumerate((5.48,9.02,12.56)):
            for x in xs:
                face.box(x,z,1.44,.16,2.4,iron,.025)
                face.panel(x,z+.13,1.18,2.13,room_window("748584",*face.pt(x,z)),.13)
                if m.detail:
                    face.box(x,z+1.18,1.25,.11,.08,edge,.106)
                    face.box(x,z-.12,1.62,.32,.12,"b79a80",.11)
    for z in (5.11,8.65,12.19):
        m.box(-3.18,11.32,z,3.92,1.06,.13,iron)
        m.box(-3.18,11.81,z+1,3.9,.09,.08,iron)
        for x in (-5.09,-1.27):
            m.box(x,11.32,z+1,.08,.9,.08,iron)
        n = 18 if m.detail else 6
        for i in range(n+1):
            m.box(-5.09+i*3.82/n,11.8,z+.13,.05,.055,.87,iron)
    for x in (-4.87,-4.21):
        m.box(x,11.62,5.24,.07,.07,10.6,iron)
    for i in range(31 if m.detail else 16):
        m.box(-4.54,11.62,5.36+i*(.34 if m.detail else .68),.66,.06,.05,iron)

    # Three shopfronts and a deep return on Elm.
    front = m.wall((5.327,d),(-5.34,d))
    elm = m.wall((5.333,-d),(5.333,d))
    for w,a,b,n,color in [(front,0,3.47,2,"bc3830"),(front,3.47,5.91,2,"273038"),
                           (front,5.91,10.66,3,"405781"),(elm,0,21.68,11,"bc3830")]:
        span = (b-a)/n
        mid = (b+a)/2
        w.box(mid,3.03,b-a,.34,1.88,color,.13)
        w.box(mid,2.79,b-a,.78,.24,"347056" if color=="bc3830" else iron,.34)
        for i in range(n):
            s = a+span*(i+.5)
            door = i == (n-2 if n>3 else 0)
            sill = .12 if door else .58
            w.panel(s,sill,span-.12,2.79-sill,room_window("46606a",*w.pt(s,sill)),.05)
            w.box(s,.02,span-.12,.16,sill-.02,color,.04)
            w.box(s-span/2+.06,0,.12,.2,2.79,sash,.06)
            if m.detail:
                w.box(s,2.28,span-.12,.16,.08,sash,.08)
                if door:
                    w.box(s,0,.08,.19,2.28,sash,.09)
                    w.box(s+.16,1,.06,.24,.5,sash,.1)
        if m.detail:
            w.box(mid,4.91,b-a,.4,.12,edge,.15)
            w.box(mid,3.13,b-a,.13,.09,"efdeba",.31)
    m.box(5.49,11,2.79,.32,.32,2.12,"bc3830")
    # Low roof curb, rear flue, patches and small vent caps.
    m.box(5.19,0,4.9,.22,21.66,.26,"ada396")
    m.box(3.52,-10.7,4.9,3.12,.26,.24,"998f80")
    m.box(-2.7,-8.86,15.8,1.6,1.04,.24,"afaaa0")
    for y in (-8,-3,4):
        m.column(3.5,y,4.9,.35,.65,edge,8)
        m.column(3.5,y,5.55,.43,.16,sash,8)
    if m.detail:
        for y in (-6,-1,5,8):
            m.box(-1.6,y,15.8,5.86,.07,.04,"c5c0b7")
        m.box(-.76,-2,15.8,.83,1.22,.07,"c5c0b7")
