"""Casa de los Venados · restored street range, shaded court and pool bridge."""
from math import cos, sin, pi
from art import glass, lit, metal, pavers, turf, water

PLACE = dict(
    name="Casa de los Venados",
    at=[-88.20070510,20.68916671], angle=2.9, group="attraction",
    view=[-3,0,2.3,19.26,53,61], detail=119,
    # The two outer survey polygons include neighboring shops or rear rooms.
    replace=[[-1.42,.32,27.27,20.61]],
    buildingCut=[[-21.44,1.17,13.52,23.78],[20.82,.25,16.36,21.44]],
    clear=[[.22,.54,55.64,22.02]],
)
LIME="f4dec1"
PINK="c87855"
OCHRE="da8e39"
STONE="bb9571"
DOOR="5e3626"
STEEL=metal("474340")
BLUE=glass("315461")


def front(m):
    m.box(-21.78,1.22,0,11.2,23.48,6.43,PINK,bottom=False,top="beb099")
    m.box(-27.41,1.22,5.98,.34,23.44,.21,LIME)
    m.box(-27.24,1.22,6.42,.48,23.48,.39,PINK)
    m.box(-27.26,1.22,6.78,.62,23.52,.12,LIME)
    m.box(-27.38,1.22,0,.24,23.47,.51,STONE)
    # The main entrance is the northernmost opening.
    for i in range(5):
        y=10.23-4.61*i
        if i==0:
            m.box(-27.59,y,.08,.36,2.34,3.63,DOOR)
            for s in (-1,1):
                m.box(-27.59,y+s*1.31,.11,.44,.39,3.38,STONE)
                m.box(-27.57,y+s*1.31,3.32,.51,.58,.24,LIME)
                m.box(-27.78,y+s*.24,1.43,.13,.08,.44,STEEL)
            n=10 if m.detail else 4
            for j in range(n):
                def edge(k,r):
                    a=k*pi/n
                    return (-27.79,y+r*cos(a),3.56+.44*r*sin(a))
                m.tri((-27.79,y,3.56),edge(j,1.15),edge(j+1,1.15),DOOR)
                m.quad(edge(j,1.15),edge(j+1,1.15),edge(j+1,1.49),edge(j,1.49),LIME)
            m.box(-27.78,y,0,1.01,3.42,.16,"b99c7d")
            m.box(-27.82,y,.09,.12,.055,3.67,"402b21")
            m.light(-28,y,3.87,5.22,"ffcd93",True)
        else:
            m.box(-27.38,y,.91,.25,2.11,3.49,LIME)
            m.box(-27.55,y,1.14,.19,1.74,3.04,BLUE)
            m.box(-27.61,y,.89,.53,2.31,.16,STONE)
            m.box(-27.51,y,4.37,.46,2.42,.22,STONE)
            if m.detail:
                for j in range(-4,5):
                    m.box(-27.81,y+j*.21,1.01,.051,.051,3.22,STEEL)
                for z in (1.43,2.75,3.79):
                    m.box(-27.81,y,z,.065,1.93,.065,STEEL)


def build(m):
    front(m)
    m.box(5.97,.22,.01,44.36,21.18,.14,pavers("deb993"),bottom=False)
    # Light metal gallery roofs around the courtyard.
    for s in (-1,1):
        m.box(-4.54,s*8.73,0,23.31,3.48,4.21,OCHRE,bottom=False,top="cba984")
        m.box(-4.52,s*5.89,3.29,23.44,2.62,.21,STEEL)
        for j in range(0,7,1 if m.detail else 2):
            x=-15.46+j*3.59
            m.column(x,s*4.73,.15,.074,3.14,STEEL,6)
            m.box(x,s*6.96,.21,.99,.2,2.64,DOOR)
            if m.detail:
                m.box(x,s*5.91,3.16,.1,2.47,.14,LIME)
                m.box(x,s*6.8,2.53,1.02,.1,.16,lit("ffda8e"))
        m.box(7.95,s*5.97,.15,4.57,8.95,5.04,OCHRE,top=STONE)
        m.box(-14.9,s*2.31,3.3,2.96,4.66,.21,STEEL)
        m.column(-13.55,s*2.32,.15,.074,3.14,STEEL,6)
        m.light(-5.47,s*5.73,3.09,6.61,"ffcb92",True)
    m.box(7.95,0,3.69,4.57,3.21,1.5,OCHRE,top=STONE)
    for x in (-10.07,1.62):
        m.column(x,.13,.16,1.19,.34,STONE,10)
        m.column(x,.13,.5,1.04,.08,turf("78a44d"),10)
        m.tree(x,.13,.58,6.46,"palm")
    # The raised bridge crosses the pool into the tall rear opening.
    m.box(18,.08,.15,13.92,11.39,.33,"498895")
    m.box(18,.08,.48,13.61,11,.06,water("309398"))
    m.box(17.72,0,.69,15.38,1.91,.21,glass("86aaa1"))
    m.box(26.33,0,.15,3.46,19.82,6.05,OCHRE,top=STONE)
    m.box(24.53,0,.85,.24,3.07,3.36,DOOR)
    n=10 if m.detail else 4
    for i in range(n):
        def rim(j):
            a=pi*j/n
            return (24.39,1.54*cos(a),4.16+1.16*sin(a))
        m.tri((24.39,0,4.16),rim(i),rim(i+1),DOOR)
    for s in (-1,1):
        m.box(17.78,s*.95,1.81,15.63,.08,.074,STEEL)
        m.box(17.78,s*.95,.66,15.63,.13,.17,STEEL)
        m.box(17.29,s*9.81,.13,14.62,.4,2.96,OCHRE)
        for i in range(0,7,1 if m.detail else 2):
            m.box(10.64+i*2.29,s*.95,.61,.085,.085,1.22,STEEL)
        if m.detail:
            for i in range(10):
                m.box(10.4+i*1.48,s*.47,.92,.079,.94,.04,LIME)
            for i in range(3):
                m.box(24.34,s*(3.2+1.86*i),4.88,.67,.18,.2,STONE)
            m.light(21.48,s*3.33,.74,5.84,"67c7d8")
    m.box(17.51,-7.9,3.51,13.91,3.94,.21,"9b6345")
    for i in range(5):
        m.column(10.89+i*3.21,-6.13,.15,.104,3.36,STEEL,6)

    for i in range(5):
        m.box(8.46+.34*i,0,.15,.35,2.09,.15*(i+1),LIME)
    if m.detail:
        # Planters, thin pergola rafters and shaded garden seating.
        for i in range(18):
            m.box(10.78+.78*i,-7.91,3.72,.1,4.02,.09,STONE)
        for s in (-1,1):
            for x in (-10.29,-3.6,1.55):
                m.box(x,s*3.35,.15,2.33,.65,.42,STONE)
                m.box(x,s*3.35,.56,2.4,.76,.14,LIME)
            for i in range(3):
                x=-14.34+8.44*i
                m.column(x,s*4.18,.15,.31,.61,"a75538",8,upper=.49)
                m.column(x,s*4.18,.76,.51,.12,STONE,8)
                m.column(x,s*4.18,.88,.39,.94,turf("6c8543"),7,upper=.18)
            for j in range(5):
                y=s*(1.4+1.92*j)
                m.box(-16.12,y,1.14,.24,1.13,2.29,DOOR)
                m.box(-16.02,y,3.44,.28,1.26,.13,LIME)
