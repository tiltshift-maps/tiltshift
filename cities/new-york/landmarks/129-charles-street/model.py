"""Herman Thalmann's former stable on Charles Street."""
from art import brick, glass, metal, room_window

X, F = 4.023, -14.854
PLACE = dict(name="129 Charles Street", at=[-74.00756765, 40.73444737],
             angle=10.37047, group="building", view=[0, -11, 8.4, 20.48, 46, 12],
             frame=320, replace=[[0, 0, 2, 2]],
             # Only the slivers inside the survey, with a rounding allowance.
             buildingCut=[[3.961, 0, .12, 29.704], [0, 14.35, 8.042, 1.002],
                          [-4.001, 11.84, .04, 6.02]])

IRON = metal("292b30")
RIB = metal("464850")
STONE = "dac6a6"
BUFF = brick("ac9077")
BLUE = glass("405764")


def build(m):
    # Three registered roof planes. The terrace wraps around two jogs.
    rear = 5.59
    m.box(0, (F+rear)/2, 0, 2*X, rear-F, 12.7, BUFF, top="907867")
    m.box(0, (rear+14.853)/2, 0, 2*X, 14.853-rear, 10.5,
          brick("866455"), top="484b50")
    m.prism([(-X,-8.02), (-2.09,-8.02), (-2.09,-9.39), (-.83,-9.39),
             (-.83,-10.21), (X,-10.21), (X,rear), (-X,rear)],
            12.7, 16.1, metal("545457"), cap="646669")
    street(m)
    roofs(m, rear)


def street(m):
    def trim(x, z, w, h, color, depth=.14):
        m.box(x, F-depth/2+.015, z, w, depth, h, color)

    def face(x, z, w, h, color, out):
        y = F-out
        m.quad((x-w/2,y,z), (x+w/2,y,z), (x+w/2,y,z+h), (x-w/2,y,z+h), color)

    # Paired carriage bays, east wicket and cast iron transom bar.
    for x,w in [(-2.41,2.95), (.58,2.95), (2.99,1.79)]:
        trim(x, .01, w, 3.87, IRON, .105)
        face(x, .09, w-.23, 2.76, "493a33", .108)
        face(x, 2.99, w-.22, .76, BLUE, .111)
        if m.detail:
            n = 4 if x < 2 else 2
            size = (w-.27)/n
            for i in range(n):
                u = x+size*(i-(n-1)/2)
                for z in (.19,1.04,1.89):
                    face(u,z,size-.09,.76,"695042",.124)
                    face(u,z+.055,size-.20,.65,"503d34",.138)
                if i:
                    face(u-size/2,2.99,.053,.76,RIB,.133)
            trim(x, 2.84, w-.15, .13, RIB, .185)
            trim(x+.12, 1.22, .047, .34, metal("c29760"), .19)
    for x in (-3.91,-.915,2.09,3.91):
        trim(x, 0, .19, 3.88, IRON, .235)
        if m.detail:
            trim(x, .02, .225, .38, RIB, .28)
            trim(x, 3.59, .226, .2, RIB, .29)
    trim(0,3.88,8.04,.31,IRON,.255)
    trim(0,4.19,8.04,.12,STONE,.24)
    trim(0,4.43,3.3,.56,STONE,.09)
    if m.detail:
        face(0,4.49,3.12,.44,"c5af90",.095)
        for x in (-2.91,2.91):
            trim(x,4.54,1.32,.24,"98775d",.065)
    trim(0,5.15,8.04,.16,"ceb598",.16)
    trim(0,9.86,8.04,.13,STONE,.17)
    for x in (-2.36,0,2.36):
        for z,h,w in [(5.4,1.42,1.17),(7.65,1.49,1.17),(10.48,1.94,1.29)]:
            pane = room_window("506572", x, F, z)
            trim(x,z-.08,w+.20,h+.17,IRON,.093)
            face(x,z,w,h,pane,.10)
            trim(x,z-.18,w+.34,.13,STONE,.21)
            if m.detail:
                face(x,z+h*.48,w,.073,RIB,.121)
                face(x,z,.047,h,IRON,.14)
                for sign in (-1,1):
                    trim(x+sign*(w/2+.07),z,w*.044,h,"715a49",.14)
            if z == 7.65:
                # Segmental stone heads and a plain projecting key.
                for i in range(7):
                    a,b = (i-3.5)*.22,(i-2.5)*.22
                    def point(u,top):
                        return (x+u,F-.123,9.17+.17*(1-(u/.77)**2)+top)
                    m.quad(point(a,0),point(b,0),point(b,.27),point(a,.27),
                           STONE if i%2 else "cbb293")
                trim(x,9.29,.28,.39 if x==0 else .31,"e2cdb0",.29)
            else:
                trim(x,z+h+.08,w+.31,.17,STONE,.156)
    # Restored deep metal crown with two scales of brackets.
    for z,h,d,c in [(12.7,.15,.31,RIB),(12.85,.55,.26,IRON),
                    (13.4,.17,.61,RIB),(13.57,.19,.75,IRON)]:
        m.box(0,F+.13-d/2,z,8.04,d,h,c)
    for i in range(13):
        trim((i-6)*.625,13.12,.16,.28,RIB,.47)
    if m.detail:
        for i in range(31):
            trim((i-15)*.25,12.86,.106,.13,"686366",.25)


def roofs(m, rear):
    # Penthouse windows on the terrace and the garden elevation.
    def lights(xs,y,z,h,w,side):
        for x in xs:
            m.box(x,y+side*.035,z,w+.12,.095,h+.14,IRON)
            m.box(x,y+side*.092,z+.07,w,.04,h,room_window("526875",x,y,z+.07))
            if m.detail:
                m.box(x,y+side*.125,z+.07,.045,.045,h,RIB)
    lights([-3.1],-8.02,12.83,2.51,1.45,-1)
    lights([-.02,1.58,3.18],-10.21,12.83,2.51,1.36,-1)
    for z in (10.89,13.39):
        lights([-2.88,-.96,.96,2.88],rear,z,1.92,1.62,1)
    lights([-2.4,0,2.4],14.853,9.04,1.07,1.28,1)
    for sign in (-1,1):
        x = sign*3.91
        end = -8.02 if sign<0 else -10.21
        m.box(x,(F+end)/2,12.7,.19,end-F,.95,"897263")
        m.box(x,10.22,10.5,.18,9.25,.35,"766961")
        m.box(x,(rear+end)/2,16.1,.16,rear-end,.17,RIB)
    # Front deck, screening and roof plant.
    m.box(0,-13.96,12.7,7.51,.62,.6,"4b463f")
    m.box(0,-13.96,13.3,7.48,.59,.52,"495338")
    if m.detail:
        for i in range(13):
            m.box(0,-13.5+i*.24,12.7,7.53,.207,.028,"a1846e")
    for x,y,w,d in [(0,-7.14,2.2,4.32),(-2.47,-3.17,1,7.42),(2.55,-2.66,1.19,9.55)]:
        m.box(x,y,16.1,w,d,.24,metal("aba9a0"))
        if m.detail:
            for i in range(4):
                m.box(x,y+(i-1.5)*d/4,16.34,w-.16,d/4-.1,.055,"7b807e")
    for x in (-.98,.98):
        m.column(x,1.9,16.1,.44,.57,"d4d1bc",12)
        m.column(x,1.9,16.67,.48,.09,RIB,12)
    # Ribbed glazed roof over the lower rear section.
    m.box(0,7.74,10.5,7.32,4.12,.21,BLUE)
    for i in range(-3,4):
        m.box(i*1.19,7.74,10.71,.092,4.12,.09,"999e9e")
    if m.detail:
        for y in (5.74,7.74,9.74):
            m.box(0,y,10.71,7.32,.072,.065,RIB)
        for i in range(4):
            m.box(2.53,3+i*.48,16.1,1.1,.38,.39,"969286")
