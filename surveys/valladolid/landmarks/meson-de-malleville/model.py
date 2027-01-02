"""Mesón de Malleville · shaded vermilion house on the approach to Sisal."""
from art import metal, Paint, warm

TAIL=[(-10,-6.6),(-1,-6.6),(-4.7,12.8),(-.8,13.6),(-3.2,25.2),(-14.8,22.8)]
ROW=[(-2,-14.6),(12,-12.4),(28,-10.5),(27.5,-6.8),(13.5,-9.7),
     (11.1,2.2),(-2.1,-.5)]
PLACE=dict(name='Mesón de Malleville · Calzada de los Frailes 225',
           at=[-88.20936589,20.68701502],angle=35.4,group='building',
           view=[-4,-7,2.6,19.58,53,312],detail=94,
           replace=[TAIL,ROW,[-9,-10.7,14.4,8.5]])
RED=Paint('af4533')
BLOOD=Paint('793326')
SAND=Paint('ead9bd')
CHALK=Paint('fff4dd')
STONE=Paint('ab9272')
BARS=metal('342e29')
CEDAR=Paint('704536')


def parasol(m,x,y):
    m.column(x,y,0,.056,2.61,CEDAR,6)
    m.column(x,y,2.34,1.5,.36,CHALK,8,upper=.27)
    if not m.detail:
        return
    m.column(x,y,2.71,.29,.12,SAND,8,upper=.1)
    m.column(x,y,0,.18,.72,STONE,8)
    m.column(x,y,.72,.64,.09,CHALK,8)
    for side in (-1,1):
        m.box(x+.91*side,y,0,.41,.48,.45,CEDAR)
        m.box(x+1.09*side,y,.43,.07,.48,.49,CEDAR)


def build(m):
    m.prism(TAIL,0,4.36,RED,cap='ccb797')
    m.prism(ROW,0,4.06,SAND,cap='cdb899')
    for poly,z in [(TAIL,4.36),(ROW,4.06)]:
        for f in m.walls(poly):
            if m.detail: f.box(f.length/2,z,f.length,.23,.37,STONE)
            if f.length>5:
                f.row(max(1,round(f.length/4)),1.17,1.95,1.06,BARS)
                if m.detail:
                    f.box(f.length/2,z-.31,f.length,.31,.15,CHALK)
    m.box(-9,-10.7,0,14.4,8.5,5.32,RED,top='dabd9b',bottom=False)
    for x in (-16.07,-1.93):
        m.box(x,-10.7,5.32,.26,8.5,.65,RED)
    for z,d,h,paint in [(0,.28,.35,BLOOD),(4.98,.34,.14,CHALK),
                        (5.12,.32,.43,RED),(5.55,.58,.22,SAND),
                        (5.77,.47,.21,CHALK)]:
        m.box(-9,-14.91,z,14.51,d,h,paint)
    for x in (-13.74,-9.1,-4.5):
        door=x==-9.1
        z=.14 if door else .72
        m.box(x,-15,z,2.13,.22,3.83-z,CHALK)
        m.box(x,-15.14,z+.08,1.82,.13,3.52-z,BARS)
        m.box(x,-15.23,z+.16,1.55,.12,3.32-z,CEDAR if door else warm('cea072'))
        if m.detail:
            for k in range(-4,5):
                m.box(x+k*.18,-15.36,z+.12,.04,.09,3.4-z,CEDAR if door else BARS)
            for k in range(3):
                m.box(x,-15.42,z+.4+k*.85,1.76,.06,.066,BARS)
        m.box(x,-15.21,3.84,2.27,.49,.12,CHALK)
    m.box(-9.1,-15.05,3.99,1.5,.22,.93,CHALK)
    m.box(-9.1,-15.18,4.05,1.39,.15,.81,BARS)
    for side in (-1,1):
        x=-9.1+side*1.51
        m.box(x,-15.21,2.72,.22,.54,.54,BARS)
        m.box(x,-15.35,2.58,.32,.35,.39,warm('ffd599'))
        m.light(x,-15.67,2.82,5.7,'ffc579',True)
        m.column(x,-15.83,0,.31,.73,STONE,8,upper=.47)
        m.tree(x,-15.83,.73,1.35,'palm')
    m.box(-9,-16.28,0,14.41,2.65,.13,'cfad89',bottom=False)
    for x in (-14.17,-4.05):
        parasol(m,x,-16.14)
    for x,y in [(-13,1),(-15,13),(20,-4)]:
        m.tree(x,y,0,5.41,'palm')
    if m.detail:
        for y in (6,10,15):
            m.box(-9,y,4.36,2.18,1.47,.67,SAND,top=STONE,bottom=False)
