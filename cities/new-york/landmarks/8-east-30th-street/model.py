"""Paired six-bay walk-up behind a single two-storey shopfront."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="6–8 East 30th Street", group="building",
             at=[-73.98588738, 40.74545654], angle=-28.98,
             replace=[[0, 0, 2, 2]],
             frame=320, view=[0, 12.4, 8.6, 21.05, 29, -144])

iron = metal("39363b")
bronze = metal("58473f")
stone = ashlar("d2bda5")
trim = "965c47"
sash = "ede0c7"
roof = "c7c2b7"


def build(m):
    # Split across the lot at the back of the residential floors.
    # Follow command 158 through its roof step. Restore the full width
    # past its street end, leaving the surveyed frontage untouched.
    corner = (-5.485, -3.1)
    m.prism([(-5.44,-14.798),(6.014,-14.797),(6.013,-3.1),corner,
             (-5.485,-3.223)],
            0, 6.23, brick("95715c"), "b8ac98")
    m.prism([corner,(6.013,-3.1),(6.011,14.798),(-6.014,14.796),
             (-6.014,13.74),(-5.445,13.74),(-5.43,2.738)],
            0, 16.27, brick("ab7058"), roof)
    front = m.wall((6.011,14.798),(-6.014,14.796))
    back = m.wall((-6.013,-3.1),(6.013,-3.1))

    def panel(x, z, w, h, color, offset):
        assert min(w,h) > 0
        front.panel(x, z, w, h, color, offset)

    def ledge(x, z, w, depth, h, color):
        assert min(w,depth,h) > 0
        front.box(x,z,w,depth,h,color,depth*.38)

    # Limestone grid, dark metal shop portals and the raised central tablet.
    panel(6.01,0,12.01,6.95,stone,.025)
    ledge(6.01,6.92,5.35,.17,.44,stone)
    for x in (2.53,9.49):
        panel(x,.06,4.34,3.15,iron,.056)
        panel(x,.25,4.12,2.47,glass("45616a"),.082)
        panel(x,2.81,4.12,.29,glass("283f49"),.082)
        if m.detail:
            for dx in (-1.14,1.14):
                ledge(x+dx,.21,.067,.14,2.56,bronze)
            ledge(x,.08,4.22,.18,.14,bronze)
    panel(6.01,.01,2.58,3.58,iron,.063)
    for x in (5.45,6.57):
        panel(x,.12,.91,2.44,glass("3d494e"),.099)
        panel(x,2.69,.91,.62,glass("846c50"),.099)
        if m.detail:
            ledge(x+.31,.87,.046,.19,.62,"d6b482")
            ledge(x,.17,.93,.13,.18,bronze)
            ledge(x,2.57,.98,.16,.082,bronze)
    ledge(6.01,3.49,2.81,.44,.16,iron)
    for side in (-1,1):
        m.beam(front.pt(6.01+side*1.4,3.66,.34),
               front.pt(6.01,3.91,.34),.1,bronze)
    m.tri(front.pt(4.6,3.6,.32),front.pt(7.42,3.6,.32),
          front.pt(6.01,3.91,.32),iron)
    for center in (3.19,8.83):
        panel(center,4.05,5.57,2.46,iron,.061)
        for dx,w in ((-2.07,1.18),(0,2.77),(2.07,1.18)):
            x=center+dx
            panel(x,4.16,w,2.21,room_window("66828a",*front.pt(x,4.16)),.087)
            if m.detail and dx:
                ledge(x,5.95,w,.146,.074,iron)
    if m.detail:
        for x in (1.52,3.0,4.48,7.54,9.02,10.5):
            panel(x,3.22,.022,.82,"928476",.05)
        for x in (4.71,7.31):
            ledge(x,0,.11,.215,3.53,bronze)
        for x in (5.94,6.08):
            ledge(x,2.17,.062,.17,.28,"f2daac")

    # Segmental lintels above the pale replacement sashes on both trios.
    for level in range(3):
        z=7.26+2.86*level
        for bay in range(6):
            x=1.06+bay*1.98
            panel(x,z,1.18,1.95,"593e35",.036)
            panel(x,z+.06,1.04,1.81,sash,.06)
            panel(x,z+.15,.89,1.58,room_window("536674",*front.pt(x,z+.15)),.086)
            ledge(x,z-.08,1.33,.235,.125,trim)
            if m.detail:
                ledge(x,z+.9,.96,.135,.055,sash)
                for j in range(6):
                    a,b=(j-3)*.223,(j-2)*.223
                    za,zb=[z+1.89+.15*(1-(u/.669)**2) for u in (a,b)]
                    m.quad(front.pt(x+a,za,.124),front.pt(x+b,zb,.124),
                           front.pt(x+b,zb+.17,.124),front.pt(x+a,za+.17,.124),trim)
                    m.quad(front.pt(x+a,za,0),front.pt(x+b,zb,0),
                           front.pt(x+b,zb,.124),front.pt(x+a,za,.124),"714838")
            else:
                ledge(x,z+1.96,1.34,.14,.15,trim)
            back.panel(x,z+.07,1.04,1.69,room_window("56646b",*back.pt(x,z)),.05)
            if m.detail:
                # Stop the outer sill and meeting rail at the party face.
                inset = .08 if bay == 0 else 0
                back.box(x+inset/2,z-.04,1.21-inset,.17,.1,"c7ae91",.055)
                back.panel(x+inset/2,z+.9,1.09-inset,.075,bronze,.082)

    # Continuous safety railing with main posts retained at map scale.
    ledge(6.01,6.85,11.8,.42,.1,stone)
    front.box(6.01,7.82,11.72,.075,.07,iron,.34)
    count=84 if m.detail else 12
    for i in range(count+1):
        front.box(.17+11.68*i/count,6.93,.045,.052,.92,iron,.34)

    for z,d,h,c in ((15.45,.19,.13,bronze),(15.6,.125,.52,iron),
                    (16.08,.45,.16,bronze),(16.22,.52,.17,iron)):
        ledge(6.01,z,12,d,h,c)
    for i in range(15):
        x=.27+.82*i
        ledge(x,15.59,.164,.353,.52,bronze)
        if m.detail:
            ledge(x,15.88,.23,.395,.17,"695549")
            for dx in (.31,.52):
                if i<14:
                    ledge(x+dx,15.95,.092,.214,.126,"977860")

    # Roof divide, paired stair heads, exhausts and lower service deck.
    for x in (-5.32,0,5.9):
        m.box(x,5.83,16.25,.16,17.79,.29,"988475")
        if x:
            m.box(x,-8.96,6.21,.17,11.52,.32,"958272")
    for x in (-2.86,2.86):
        cover = x + .19 if x < 0 else x
        width = 4.94 if x < 0 else 5.32
        m.box(cover,12.3,16.24,width,4.03,.16,"e1ddd1")
        for y in (11.22,12.48,13.74):
            m.box(cover,y,16.38,width-.34,.135,.11,"979187")
        m.box(x*.53,3.3,16.21,1.94,3.75,1.96,brick("96705d"),top="e2dbcb")
        m.box(x*.53,3.3,18.15,2.09,3.91,.15,"b2a697")
        for y in (6.36,7.48,8.6):
            m.column(x*.44,y,16.24,.29,.88,metal("756f6b"),8)
            if m.detail:
                m.column(x*.44,y,17.09,.35,.126,iron,8)
        for y in (-11.9,-9.9):
            m.box(x,y,6.2,1.69,1.43,.82,metal("93928c"),top="dedacc")
            if m.detail:
                m.column(x,y,7.01,.5,.07,iron,12)
                m.column(x,y,7.07,.18,.05,"99968a",8)
    if m.detail:
        for x in (-4.7,4.7):
            m.box(x,2.82,16.25,.22,9.78,.14,"aaa298")
            for y in (-1.6,.25,2.1):
                m.column(x,y,16.35,.17,.55,metal("766b61"),8)
