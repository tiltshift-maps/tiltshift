"""Casa 207 · slim stucco pilasters, bell-shaped door hoods and garden court."""
from art import Paint, metal, warm, rectangle, water

PLACE=dict(name='Coqui Coqui · Calzada de los Frailes 207',
           at=[-88.20727718,20.68820918],angle=31.1,group='building',
           view=[0,-2,2.6,20.15,55,323],detail=75,replace=[[0,0,23,10.3]])
PLASTER=Paint('e3c99e')
IVORY=Paint('fff2d8')
SHADOW=Paint('bba58a')
CANE=Paint('77543d')
IRON=metal('423a34')


def hood(m,x,z,w):
    # A diminishing stack of cornice courses, narrowing to a curved tip.
    m.box(x,-5.33,z,w+.47,.55,.18,IVORY)
    for side in (-1,1):
        m.box(x+side*w*.43,-5.24,z-.21,.14,.26,.24,SHADOW)
    profile=[(0,1),(.16,1.02),(.36,.85),(.54,.52),(.72,.33),(1,.19),(1.1,.11)]
    for (h,r),(k,t) in zip(profile,profile[1:]):
        m.prism(rectangle(x,-5.28,r*(w+.37),.4),z+.18+h,z+.18+k,IVORY,
                roof=rectangle(x,-5.28,t*(w+.37),.4))


def build(m):
    m.box(0,-2.68,0,22.94,4.94,6.29,PLASTER,top='caba9e',bottom=False)
    m.box(-9,-2.68,6.29,4.94,4.94,1.11,PLASTER,top='d7ccb4',bottom=False)
    for x,w in [(-8.79,5.35),(9,4.92)]:
        m.box(x,2.45,0,w,5.34,4.21,PLASTER,top=SHADOW,bottom=False)
        m.box(x,5,4.21,w,.24,.38,IVORY)
    m.box(.21,4.91,0,12.71,.39,3.11,PLASTER,bottom=False)
    m.box(.19,2.38,0,12.6,4.94,.13,'ceaf90',bottom=False)
    m.box(2.7,2.91,.13,4.75,1.94,.31,SHADOW,top=water('558e89'))
    m.tree(-3.8,2.8,.13,5.75,'palm')
    for x in (-11.23,-6.51,-.82,5.16,10.98):
        h=7.45 if x<-6.5 else 6.46
        m.box(x,-5.24,0,.45,.37,h,IVORY,bottom=False)
        for z in (.16,h-.52):
            m.box(x,-5.27,z,.59,.46,.31,IVORY)
        if m.detail:
            for t in (-.12,0,.12):
                m.box(x+t,-5.43,.55,.046,.04,h-1.15,SHADOW)
    for x,w,z in [(-9,5,7.4),(2.5,18,6.29)]:
        m.box(x,-5.12,z-.15,w,.51,.22,IVORY)
        m.box(x,-5.11,z+.07,w,.29,.35,PLASTER)
        m.box(x,-5.11,z+.42,w,.44,.13,IVORY)
    for i,x in enumerate((-9.1,-4.13,-2.21,.69,3.78,6.66,9.61)):
        door=i in (0,2,3,5,6)
        sill=.17 if door else 1.09
        h=3.72 if i else 3.02
        w=1.28 if door else 1.13
        m.box(x,-5.19,sill-.1,w+.33,.24,h-sill+.23,IVORY)
        m.box(x,-5.33,sill,w,.12,h-sill,IRON if door else warm('cb9b64'))
        if i:hood(m,x,h+.21,w)
        if m.detail:
            if door:
                for side in (-1,1):
                    m.box(x+side*w*.44,-5.44,.23,.16,.18,h-.28,CANE)
                m.box(x,-5.42,h-.75,w,.13,.09,CANE)
            else:
                for k in range(-4,5):
                    m.box(x+k*.12,-5.46,sill,.047,.11,h-sill,IRON)
                for k in range(3):
                    m.box(x,-5.5,sill+.35+k*.85,w+.09,.06,.053,IRON)
    m.box(-9,-5.23,4.52,1.87,.29,1.98,IRON)
    for j in range(10):
        m.box(-9.9+j*.2,-5.48,4.48,.055,.1,2.11,CANE)
    for x in (-3.22,-1.13):
        m.box(x,-5.57,2.61,.26,.31,.41,warm('ffda94'))
        m.box(x,-5.57,3.02,.38,.38,.11,IRON)
        m.light(x,-5.92,2.74,4.7,'ffcf8b',True)
    for x in (-5.45,2.58,7.96):
        m.column(x,-5.94,0,.28,.71,SHADOW,10,upper=.43)
        m.tree(x,-5.94,.71,1.87,'palm')
