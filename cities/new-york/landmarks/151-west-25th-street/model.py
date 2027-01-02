"""West 25th Street loft. Local south faces the sidewalk."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window, ashlar

PLACE = dict(name="151 West 25th Street", at=[-73.99373085, 40.74521342],
             angle=-28.98111, group="building", replace=[[0, 0, 4, 5]],
             frame=320, view=[0, -13.5, 24, 19.52, 21, 34])

F = 13.613
stone = ashlar("cebb9d")
cream = "ead8b6"
buff = brick("d2ba99")
iron = metal("3c4045")
slate = metal("62646a")
terra = "b29576"


def build(m):
    m.box(0, 0, 0, 18.096, 2*F, 48, brick("a3816e"), top="545459")
    face = m.wall((0, -F), (9, -F))
    back = m.wall((0, F), (-9, F))

    def trim(x, z, w, h, d, color):
        assert min(w, h, d) > 0
        face.box(x, z, w, d+.02, h, color, (d-.02)/2)

    trim(0, 0, 18.08, 9.45, .055, stone)
    trim(0, 9.45, 18.08, 38.54, .055, buff)
    for z, h, d in [(9.15,.33,.42),(12.96,.16,.32),(34.95,.43,.52),
                    (38.68,.18,.3),(46.16,.26,.44),(47.29,.49,1.04)]:
        trim(0,z,18.09,h,d,stone)
        if m.detail:
            trim(0,z+h,18.092,.09,d+.09,cream)
            trim(0,z-.105,18.04,.105,d-.075,terra)

    # Rusticated showroom piers, then long shafts terminating at the ninth.
    for x in (-8.55,-2.85,2.85,8.55):
        trim(x,0,.89,8.77,.23,stone)
        trim(x,8.77,.99,.38,.36,cream)
        trim(x,13.21,.87,21.58,.18,buff)
        trim(x,34.46,1.03,.45,.35,stone)
        trim(x,35.55,.79,8.39,.19,stone)
        trim(x,43.94,.98,.36,.31,cream)
        if m.detail:
            for j in range(1,14):
                face.panel(x,j*.625,.89,.045,terra,.245)
            for dx in (-.28,.28):
                trim(x+dx,35.61,.095,8.3,.24,cream)
                trim(x+dx,34.03,.16,.87,.38,cream)
        m.beam((x,-F-.03,45.57),(x,-F-.31,45.57),.43,stone,10)
        if m.detail:
            m.beam((x,-F-.29,45.57),(x,-F-.37,45.57),.29,terra,10)

    for i in range(15):
        x = (i-7)*1.19
        trim(x,46.55,.45,.74,.85,cream)
        if m.detail:
            trim(x,46.42,.37,.13,.57,stone)
            trim(x,47.09,.54,.2,.99,stone)

    for i,x in enumerate((-5.7,0,5.7)):
        trim(x,.02,4.81,8.53,.088,iron)
        trim(x,4.21,4.82,.93,.215,slate)
        for j in range(3):
            u = x+(j-1)*1.56
            door = (i,j) in ((1,0),(2,2))
            face.panel(u,.14 if door else .59,1.48,3.99 if door else 3.54,
                       room_window("394e55",u,-F,.5),.11)
            face.panel(u,5.23,1.48,3.15,room_window("708686",u,-F,5.23),.11)
            if m.detail:
                trim(u,7.72,1.49,.07,.14,iron)
                if door:
                    trim(u,2.93,1.49,.11,.16,iron)
                    trim(u,.14,.07,2.79,.15,iron)
                    for off in (-.115,.115):
                        trim(u+off,1.02,.04,.68,.19,cream)
        if m.detail:
            for j in range(16):
                face.panel(x+(j-7.5)*.285,4.24,.035,.85,iron,.24)
        for j in range(10):
            z = 10.03+j*3.65
            h = 2.6 if j==0 else (1.2 if j==9 else 2.37)
            w = 4.37 if j==0 else 4.72
            tint = room_window(("617787","586c7b","708491")[(i+2*j)%3],x,-F,z)
            face.panel(x,z,w,h,tint,.117)
            trim(x,z-.14,w+.1,.14,.22,stone)
            if m.detail:
                trim(x,z+h,w,.085,.15,iron)
                face.panel(x,z+h*.53,w,.065,iron,.145)
                for dx in (-1,1):
                    face.panel(x+dx*(w/2-.04),z,.08,h,iron,.155)
                if (i,j) in ((0,0),(1,0),(1,1),(2,4),(0,8),(2,8)):
                    trim(x+.39,z+.09,.81,.45,.46,slate)
                    for k in range(3):
                        face.panel(x+.39,z+.16+k*.115,.69,.046,iron,.48)
            for dx in (-w/6,w/6):
                trim(x+dx,z,.19,h,.175,stone if j else iron)
        # Segmental heads share the occupancy of the rectangular lights below.
        spring = z+h
        n = 16 if m.detail else 8
        def arc(k,r,out):
            a = k*pi/n
            return face.pt(x+(2.36+r)*cos(a),spring+(1.47+r)*sin(a),out)
        for k in range(n):
            m.tri(face.pt(x,spring,.117),arc(k,0,.117),arc(k+1,0,.117),tint)
            m.quad(arc(k,0,.26),arc(k,.31,.26),arc(k+1,.31,.26),arc(k+1,0,.26),cream)
            for r in (0,.31):
                m.quad(arc(k,r,.05),arc(k+1,r,.05),arc(k+1,r,.26),arc(k,r,.26),stone)
        for dx in (-.787,.787):
            trim(x+dx,spring,.19,1.39,.175,stone)
        trim(x,spring-.05,4.73,.1,.2,iron)
    m.box(7.26,-F-.52,3.78,1.87,1.08,.16,slate)

    for j in range(12):
        z = (1,5.6)[j] if j<2 else 10.03+(j-2)*3.65
        for k in range(9):
            x = (k-4)*1.88
            back.panel(x,z,1.32,2.38,room_window("51616a",-x,F,z),.035)
            if m.detail:
                back.panel(x,z-.11,1.51,.11,terra,.055)
                back.panel(x,z+1.26,1.33,.085,iron,.057)
    roof(m)


def roof(m):
    for x,y,w,d,h in [(-6.88,-4.51,4.16,4.35,4.7),(6.62,-4.86,4.71,4.63,3.4),
                      (-6.71,7.75,3.41,10,3.4)]:
        m.box(x,y,48,w,d,h-.1,brick("806960"),top="656469")
        m.box(x,y,48+h-.16,w+.09,d+.09,.16,slate)
        if m.detail:
            for j in (-1,0,1):
                m.box(x+j*.73,y-d/2,48.74,.58,.13,1.19,iron)
    for x in (-8.93,8.93):
        m.box(x,0,48,.2,27.2,.39,terra)
    for y in (-13.49,13.49):
        m.box(0,y,48,17.66,.22,.59,stone)
    m.box(-1.67,8,48,4.46,7.95,.52,slate,top=glass("485663"))
    if m.detail:
        for j in range(8):
            m.box(-1.67,4.25+j*1.06,48.51,4.5,.075,.08,iron)
        for x in (-2,0,2):
            m.box(x,2,48,1.29,1.5,.78,slate)
            m.column(x,2,48.78,.51,.09,iron,10)
    for y,r,h in [(9.95,2.02,4.1),(5.58,1.56,3.16)]:
        x = 6.38
        n = 16 if m.detail else 10
        for dx in (-1,1):
            for dy in (-1,1):
                m.box(x+dx*r*.59,y+dy*r*.59,48,.24,.24,2.72,iron)
        m.column(x,y,50.68,r+.1,.26,iron,n)
        m.cap(list(reversed([(x+(r+.1)*cos(2*pi*j/n),y+(r+.1)*sin(2*pi*j/n))
                             for j in range(n)])),50.68,iron)
        m.column(x,y,50.94,r,h,"986c4c",n)
        m.column(x,y,50.94+h,r+.13,.84,"c59164",n,upper=.09)
        if m.detail:
            for j in range(5):
                m.column(x,y,51.15+j*(h-.48)/4,r+.035,.064,iron,n)
