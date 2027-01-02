"""La Sultana · narrow passage between the Calzada and the garden."""
from art import rectangle, Paint, metal, warm
PLACE=dict(name='La Sultana · Calzada de los Frailes',
           at=[-88.20852891,20.68746112],angle=16.76,group='building',
           view=[0,-1.4,1.5,20.6,48,340],detail=60,replace=[[0,0,3.62,8.92]])
LIME=Paint('f2e8d6')
MORTAR=Paint('c8bca4')
PINE=Paint('885436')
IRON=metal('423931')
CANE=Paint('ab8251')


def build(m):
    m.box(0,0,0,3.56,8.8,.13,'bca58a',bottom=False)
    for side in (-1,1):
        x=side*1.67
        m.box(x,0,0,.22,8.75,3.09,MORTAR,bottom=False)
        m.box(side*1.39,-4.23,0,.77,.44,3.41,LIME,bottom=False)
        m.box(side*1.17,4.19,0,1.17,.45,3.04,LIME,bottom=False)
        m.box(side*1.02,-4.26,.13,.1,.39,2.59,PINE)
        if m.detail:
            for k in range(12):
                for j in range(3):
                    m.box(side*(1.35+j*.13),-4.48,.24+k*.22,.096,.052,.173,
                          LIME if (j+k)%4 else Paint('e2dacb'))
            for k in range(12):
                m.box(side*1.54,-3.2+k*.61,.66+k%3*.43,.13,.48,.27,LIME)
    m.box(0,-4.22,2.71,3.55,.48,.71,LIME)
    m.box(0,-4.23,3.4,3.64,.56,.12,MORTAR)
    for z,h in [(1.37,.54),(2.13,.29)]:
        m.box(1.4,-4.56,z,.59,.08,h,PINE)
    m.prism(rectangle(0,0,3.7,8.31),3.02,4.22,CANE,roof=rectangle(0,0,.31,5.33))
    m.box(0,0,4.22,.4,5.61,.11,PINE)
    for y in (-3,-.6,1.8,3.9):
        m.box(0,y,2.91,3.44,.15,.16,PINE)
        m.light(0,y,2.68,2.48,'ffd486')
    if m.detail:
        for side in (-1,1):
            for i in range(19):
                y=-2.57+i*.283
                m.beam((side*1.86,y,3.04),(side*.16,y,4.23),.033,
                       PINE if i%3==1 else Paint('c2a26e'),n=4)
        m.box(-1.16,0,1.79,.06,4.54,.08,IRON)
        for i in range(15):
            fabric=('b2ccbd','f1e3c8','969db4','b87742')[i%4]
            m.box(-1.14,-1.94+i*.27,.48,.45,.18,1.21,Paint(fabric))
        m.box(1.17,.2,.13,.61,3.12,.87,PINE,top=LIME)
        m.box(.63,-3.73,.14,.43,.32,.54,warm('ffb87e'))
    m.column(-1.4,-4.96,0,.22,.41,PINE,8,upper=.29)
    m.tree(-1.4,-4.96,.41,1.58,'palm')
