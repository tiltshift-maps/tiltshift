"""Three banks of loft sash on the east side of Wooster."""
from math import sin, cos, pi
from art import brick, metal, room_window, glass

PLACE = dict(name="64–68 Wooster Street", group="building",
             at=[-74.00160992, 40.72328583], angle=-122.76,
             view=[0, -10, 13, 19.98, 31, 115], frame=350,
             replace=[[0, 0, 2, 2]])


def build(m):
    fine = m.detail
    limestone, ivory, sand = "d7c3a3", "f1e3c7", "b49c80"
    bronze, iron = metal("83694e"), metal("484749")
    front = -11.31
    # South wall meets the grid-rounded generated wall at both ends.
    ring = [(-9.89, front), (9.871, front), (9.892, 11.31), (-9.89, 11.31)]
    m.prism(ring, 0, 36, brick("b68e70"), cap="515158")

    def relief(x, z, w, h, projection, color):
        assert min(w, h, projection) > 0
        face(x,z,w,h,projection,color)
        if projection < (.12 if fine else .24):
            return
        l,r = x-w/2,x+w/2
        y,b = front-projection,front+.01
        t = z+h
        m.quad((l,y,t),(r,y,t),(r,b,t),(l,b,t),color)
        m.quad((l,b,z),(r,b,z),(r,y,z),(l,y,z),color)
        m.quad((l,b,z),(l,y,z),(l,y,t),(l,b,t),color)
        m.quad((r,y,z),(r,b,z),(r,b,t),(r,y,t),color)

    def face(x, z, w, h, out, color, rear=False):
        assert min(w, h) > 0
        y = 11.31+out if rear else front-out
        d = -w/2 if rear else w/2
        m.quad((x-d,y,z), (x+d,y,z), (x+d,y,z+h), (x-d,y,z+h), color)

    def sash(x, z, w, h, rear=False):
        y = -front if rear else front
        tint = room_window("456172" if rear else "365268", x, y, z)
        face(x, z, w, h, .045, tint, rear)
        if fine:
            face(x, z+h*.47, w, .085, .073, bronze, rear)
            face(x, z, .046, h, .103, bronze, rear)
        return tint

    # A short elliptical head with a stone archivolt over each attic sash.
    def arch(x, z, tint):
        steps = 9 if fine else 4
        def p(i, r, out):
            t = pi*i/steps
            return (x+r*cos(t), front-out, z+.68*r*sin(t))
        for i in range(steps):
            m.tri((x,front-.045,z),p(i,.78,.045),p(i+1,.78,.045),tint)
            m.quad(p(i,.78,.11),p(i,.91,.11),p(i+1,.91,.11),p(i+1,.78,.11),ivory)
        if fine:
            relief(x,z+.4,.19,.32,.18,sand)

    relief(0,0,19.72,6.86,.023,limestone)
    relief(0,6.88,19.72,24.15,.022,brick("d6ad83"))
    relief(0,31.04,19.72,4.91,.023,limestone)
    levels = (6.9,11.4,15.35,19.3,23.25,27.2,31.15)
    for x in (-9.35,-3.125,3.125,9.35):
        relief(x,0,.99,5.63,.22,limestone)
        relief(x,5.35,1.03,.22,.31,ivory)
        if fine:
            for i in range(11):
                relief(x,.11+i*.47,1,.404,.275,limestone)
            for z in levels[:-1]:
                for j in range(4):
                    relief(x,z+.24+j*.98,1.01,.116,.082,ivory)

    for center in (-6.25,0,6.25):
        # The lofts have paired intermediate piers and recessed spandrels.
        for i,z in enumerate(levels[:-1]):
            sill = z+.19
            height = levels[i+1]-sill-1.03
            relief(center,z,5.27,.16,.17,ivory)
            relief(center,sill+height,5.24,.88,.089,limestone)
            for j in (-1,0,1):
                x = center+j*1.75
                sash(x,sill,1.54,height)
                if fine:
                    face(x,sill+height+.27,1.55,.43,.122,sand)
                    for dx in (-.54,-.27,0,.27,.54):
                        face(x+dx,sill+height+.36,.145,.25,.15,ivory)
                    for dx in (-.79,.79):
                        relief(x+dx,sill,.055,height,.129,ivory)
                    if (i,x) in ((4,0),(2,4.5),(3,-4.5)):
                        relief(x,sill,.7,.48,.57,"b6b1a1")
                        face(x,sill+.09,.56,.27,.59,iron)
            for dx in (-.875,.875):
                relief(center+dx,sill,.18,height,.146,limestone)
            if fine:
                relief(center,sill+height+.12,5.26,.103,.16,ivory)

        for j in (-1,0,1):
            x = center+j*1.75
            arch(x,33.02,sash(x,31.46,1.56,1.56))
            # Tall service opening at left, two adjoining lobby doors and shop doors.
            lobby = x in (0,1.75)
            door = lobby or x in (-6.25,8)
            service = x == -8
            split = 3.88 if lobby else 2.75
            face(x,.06,1.71,5.29,.05,iron)
            face(x,split+.12,1.56,5.13-split,.084,glass("677575"))
            if not service:
                face(x,.43,1.54,split-.61,.086,room_window("394954",x,front,.43))
            relief(x,split,1.72,.12,.14,bronze)
            if fine:
                relief(x,4.39,1.67,.07,.123,bronze)
                if door or service:
                    relief(x,.1,.069,split-.1,.155,bronze)
                    for offset in (-.14,.14):
                        relief(x+offset,.91,.045,.52,.215,ivory)
                else:
                    for k in range(9):
                        relief(x+(k-4)*.17,.11,.034,.5,.185,bronze)
                    relief(x,.6,1.58,.054,.206,limestone)
        for j in (-1.5,-.5,.5,1.5):
            x = center+j*1.75
            relief(x,31.36,.205,2.52,.196,ivory)
            relief(x,33.65,.32,.24,.26,sand)
            if abs(j)<1:
                relief(x,.04,.14,5.35,.19,bronze)

    for z,h,d,t in ((5.56,.21,.37,ivory),(5.77,.83,.23,sand),(6.6,.29,.49,ivory),
                    (30.97,.39,.41,limestone),(33.89,.24,.35,ivory),
                    (34.13,1.18,.25,limestone),(35.31,.19,.55,ivory),
                    (35.5,.62,.39,sand),(36.12,.38,.91,ivory)):
        relief(0,z,19.71,h,d,t)
    for i in range(24):
        x = (i-11.5)*.81
        relief(x,35.54,.27,.58,.82,limestone)
        if fine:
            relief(x,5.84,.2,.69,.31,ivory)
            face(x+.405,6.02,.32,.32,.27,limestone)
            face(x+.405,6.1,.16,.16,.31,sand)
    if fine:
        for i in range(60):
            relief((i-29.5)*.324,35.03,.145,.28,.423,ivory)
        relief(0,36.21,19.72,.083,.956,limestone)

    # Rear court. Keep the common walls solid.
    for z in (1.2,7.6,12,16,20,24,28,32):
        for j in range(9):
            x = (j-4)*2.13
            sash(x,z,1.34,2.49,True)
            if fine:
                m.box(x,11.37,z-.15,1.59,.18,.14,sand)

    for x in (-9.7,9.7):
        m.box(x,0,35.96,.31,22.6,.54,sand)
    for y in (-11.13,11.13):
        m.box(0,y,35.97,19.1,.32,.53,limestone)
    m.box(-6.4,1.57,35.95,5.46,9.3,2.85,brick("947968"))
    m.box(-6.4,1.57,38.8,5.63,9.46,.2,"676369")
    for j in range(6):
        x = -6.55+2.6*j
        m.box(x,9.12,35.94,1.95,1.7,.87,"b3b3ac")
        if fine:
            for dx in (-.44,.44):
                m.column(x+dx,9.12,36.8,.36,.09,iron,8)
    m.box(6.97,7.04,35.97,2.25,2.11,1.65,"8a8179")
    m.box(-1.31,2.43,35.98,2.24,3.22,.51,metal("85878b"))
    if fine:
        for j in range(4):
            m.box(-1.31,1.32+j*.74,36.48,2,.56,.08,glass("536577"))
        for x in (-8,-6.4,-4.8):
            m.box(x,-3.1,37.1,1.18,.11,1.07,iron)
