"""113–115 Mercer. Local +x runs up Mercer, +y toward Greene."""
from art import brick, metal, glass, window, room_window

PLACE = dict(name="115 Mercer Street", at=[-73.99943448, 40.72399333],
             group="building", angle=57.321514, replace=[[0, 0, 3, 3]],
             view=[0, -14, 17, 20.1, 49, 9], frame=320)

F = -13.684
cream, ivory, sand = "d8c5a9", "f6ebd5", "b39a80"
iron, sash = metal("494441"), metal("36383b")
bays = (-6.17, -3.85, -1.53, 1.53, 3.85, 6.17)


def build(m):
    # Survey stack, split at the lowered back right corner.
    shell = brick("ab8169")
    deck = "cbbaa5"
    m.prism([(-7.704,F),(7.698,F),(7.703,13.684),(-7.699,13.684)],
            0, 19.5, shell, cap="908880")
    m.prism([(-7.704,F),(7.698,F),(7.703,10.68),(.48,10.68),
             (.48,13.684),(-7.699,13.684)],19.5,23.3,shell,cap=deck)
    m.prism([(-7.702,-7.72),(7.699,-7.72),(7.703,10.68),
             (.48,10.68),(.48,13.684),(-7.699,13.684)],
            23.3,24.2,"c4b7a7",cap="ada294")
    m.prism([(-7.702,-7.72),(7.699,-7.72),(7.702,7.92),
             (-4.86,7.92),(-4.86,10.06),(-7.7,10.06)],
            24.2,27.3,"e4dbce",cap=deck)
    m.prism([(-7.702,-7.72),(.29,-7.72),(.29,-4.58),(7.7,-4.58),
             (7.702,7.92),(-4.86,7.92),(-4.86,10.06),(-7.7,10.06)],
            27.3,27.5,"b7aa99",cap=deck)
    m.prism([(-2.98,-7.72),(.29,-7.72),(.29,-4.58),(7.7,-4.58),
             (7.701,2.52),(5.12,2.52),(5.12,.16),(-1.07,.16),
             (-1.07,-4.64),(-2.98,-4.64)],27.5,31.4,"c9c2b7",cap="827e77")
    frontage(m)
    terraces(m)


def frontage(m):
    # Project from a common plane. Bands have separate returns and soffits.
    def trim(x,z,w,h,out,color):
        a,b,y,t = x-w/2,x+w/2,F-out,z+h
        m.quad((a,y,z),(b,y,z),(b,y,t),(a,y,t),color)
        if out > .22 or m.detail and out > .15:
            m.quad((a,y,t),(b,y,t),(b,F,t),(a,F,t),color)
            m.quad((a,F,z),(b,F,z),(b,y,z),(a,y,z),color)
        if out > .22 or w > 1 or m.detail and out > .12:
            for u in (a,b):
                m.quad((u,y,z),(u,F,z),(u,F,t),(u,y,t),color)

    trim(0,0,15.39,5.12,.055,iron)
    trim(0,5.12,15.39,17.5,.07,cream)
    for i,x in enumerate(bays):
        door = i in (1,2,3)
        z = .16 if door else .5
        pane = glass("736c60" if i == 2 else "40505a")
        trim(x,z,1.96,3.81-z,.095,pane)
        trim(x,3.96,1.96,.74,.095,glass("52626a"))
        if door:
            trim(x,z,.09,3.81-z,.14,iron)
            if m.detail:
                for dx in (-.13,.13):
                    trim(x+dx,1.21,.036,.63,.2,metal("ceaa70"))
                trim(x,z,2,.33,.15,sash)
        if m.detail:
            for dx in (-1,1):
                trim(x+dx,.12,.08,4.61,.13,sash)
            trim(x,3.81,2.1,.15,.18,sash)
    for x in (-5.01,-2.69,2.69,5.01):
        trim(x,0,.62,.32,.78,"645c55")
        m.column(x,F-.42,.32,.25,4.13,ivory,9 if m.detail else 6,upper=.19)
        trim(x,4.45,.62,.28,.78,ivory)
        if m.detail:
            for z,r in ((.32,.31),(.46,.28),(4.31,.24)):
                m.column(x,F-.42,z,r,.14,cream)
            for dx in (-.22,.22):
                m.beam((x+dx,F-.68,4.52),(x+dx,F-.87,4.52),.135,ivory,10)
    trim(0,4.73,15.4,.41,.56,ivory)
    trim(0,5.14,15.4,.18,.79,ivory)
    if m.detail:
        for j in range(24):
            trim((j-11.5)*.615,4.94,.16,.2,.72,cream)
    for x in (-7.36,0,7.36):
        trim(x,0,.66,4.73,.65,ivory)
        trim(x,5.32,.49,16.68,.22,sand)
        if m.detail:
            for j in range(32):
                trim(x,5.32+j*.52,.6,.46,.36,cream)
            trim(x,.04,.68,.49,.76,cream)
            trim(x,4.29,.68,.44,.81,ivory)
    for row,(z,h) in enumerate(((5.36,3.32),(9.89,3.05),(14.27,2.77),(18.39,2.43))):
        for mid in (-3.85,3.85):
            trim(mid,z-.1,7.05,.14,.31,sand)
        for i,x in enumerate(bays):
            paint = window if (row,i) in {(0,4),(1,1),(2,5),(3,2)} else glass
            color = paint(("495967","586672","475664")[(i+row)%3])
            # Segmental heads with a darker reveal, a projecting archivolt
            # and a single room material shared across the curved glazing.
            trim(x,z+.04,1.69,h-.04,.118,color)
            n = 5 if m.detail else 2
            def curve(j,depth,base):
                t = 2*j/n-1
                return (x+.845*t,F-depth,z+h+base+.19*(1-t*t))
            for j in range(n):
                a,b = curve(j,.118,0),curve(j+1,.118,0)
                m.quad((a[0],a[1],z+h),(b[0],b[1],z+h),b,a,color)
                edges = ((.118,.31,sand),(.31,.31,cream),(.31,.05,cream))
                for d,e,c in (edges if m.detail else edges[:2]):
                    lo = .24 if e == .05 else 0
                    hi = 0 if d == .118 else .24
                    m.quad(curve(j,d,lo),curve(j+1,d,lo),
                           curve(j+1,e,hi),curve(j,e,hi),c)
            trim(x,z+h*.46,1.7,.091,.168,sash)
            for dx in (-.89,.89):
                trim(x+dx,z+.04,.09,h-.04,.18,iron)
                if m.detail:
                    trim(x+dx,z+h-.06,.31,.15,.34,sand)
                if m.detail:
                    trim(x+dx*1.14,z+.05,.12,h-.13,.19,"e7d6b9")
            if m.detail:
                trim(x,z+.04,.038,h+.13,.15,iron)
                trim(x,z+h-.04,1.68,.08,.155,iron)
                if i < 3 and row == 0:
                    trim(x,z+.05,1.37,.19,.45,iron)
                    for dx in (-.47,0,.47):
                        m.column(x+dx,F-.29,z+.24,.22,.25,"52623c",7,upper=.15)

    trim(0,21.68,15.4,.24,.46,ivory)
    trim(0,21.92,15.4,.72,.42,cream)
    trim(0,22.64,15.4,.34,1.08,ivory)
    trim(0,22.98,15.4,.32,.89,cream)
    for x in (-7.35,-5.01,-2.69,0,2.69,5.01,7.35):
        trim(x,21.35,.34,.88,.62,ivory)
        trim(x,22.23,.46,.41,.96,ivory)
        if m.detail:
            trim(x,21.56,.19,.56,.68,sand)
            m.beam((x,F-.9,22.38),(x,F-1,22.38),.15,cream,10)
    if m.detail:
        for x in bays:
            for dx in (-.58,0,.58):
                trim(x+dx,22.43,.145,.21,.97,cream)
    # Two separate broken segmental pediments, including the inner cut faces.
    for mid in (-3.85,3.85):
        for sign in (-1,1):
            prev = None
            for j in range(7 if m.detail else 4):
                t = j/(6 if m.detail else 3)
                x = mid+sign*(.32+1.86*t)
                z = 24.67-.36*t-.94*t*t
                section = [(x,F-d,v) for d,v in ((.04,23.3),(.49,23.3),
                           (.49,z),(.69,z),(.69,z+.18),(.04,z+.18))]
                if prev:
                    for k in range(6):
                        m.quad(prev[k-1],section[k-1],section[k],prev[k],ivory)
                if j == 0 or t == 1:
                    for k in (0,2):
                        m.quad(section[k],section[k+1],section[k+2],section[5],cream)
                prev = section
                if m.detail and t < 1:
                    trim(x,23.32,.12,z-23.32,.54,cream)


def terraces(m):
    # Rear loft openings, terrace doors and glazed upper returns.
    def lights(xs,y,z,w,h,side):
        for x in xs:
            col = room_window("455966",x,y,z)
            a,b,f,t = x-w/2,x+w/2,y+side*.06,z+h
            m.quad((a,f,z),(b,f,z),(b,f,t),(a,f,t),col)
            if not m.detail:
                m.quad((a,y,z),(b,y,z),(b,f,z),(a,f,z),iron)
            if m.detail:
                m.quad((x-.04,f,z),(x+.04,f,z),(x+.04,f+side*.05,t),(x-.04,f+side*.05,t),iron)
                m.quad((a,f,z+h*.71),(b,f,z+h*.71),(b,f+side*.06,z+h*.71+.08),(a,f+side*.06,z+h*.71+.08),iron)
                m.quad((a,y,z),(b,y,z),(b,y+side*.22,z),(a,y+side*.22,z),cream)
    for z in (1,5.6,10,14.4,18.65):
        lights(bays[:3],13.684,z,1.48,2.85,1)
        lights(bays[3:],10.68 if z>18 else 13.684,z if z<18 else 19.74,1.5,2.87,1)
    lights(bays,-7.72,23.55,1.93,3.34,-1)
    lights((-3.6,-1.45,.7,2.85,5),7.92,24.45,1.84,2.6,1)
    lights((-2.15,-.57),-7.72,27.71,1.39,3.18,-1)
    lights((1.5,3.77,6.04),-4.58,27.57,2.05,3.43,-1)
    lights((.12,2,3.88),.16,27.63,1.75,3.26,1)
    for x in (-7.57,7.57):
        m.box(x,-10.7,23.3,.21,5.96,.77,cream)
    for y,z,l,r in ((-13.56,23.3,-7.5,7.5),(13.53,19.5,.54,7.58),
                    (7.78,27.5,-4.8,7.56),(-7.59,27.3,.38,7.54)):
        m.box((l+r)/2,y,z+.96,r-l,.09,.08,iron)
        for j in range(9):
            m.box(l+(r-l)*j/8,y,z,.07,.07,.96,iron)
    # Inclined roof glazing above the open deck.
    a,b,c,d = (1,3.18,27.5),(5,3.18,27.5),(5,6.12,29.52),(1,6.12,29.52)
    tint = glass("476175")
    m.quad(a,b,c,d,tint)
    u,v = (1,6.12,27.5),(5,6.12,27.5)
    m.tri(a,d,u,tint)
    m.tri(b,v,c,tint)
    m.quad(v,u,d,c,iron)
    for j in range(6 if m.detail else 2):
        x = 1+4*j/(5 if m.detail else 1)
        m.beam((x,3.18,27.5),(x,6.12,29.52),.05,cream,4)
    for x,y,z in ((6.31,5.4,27.5),(-6.31,11.8,24.2)):
        m.box(x,y,z,1.92,3.08,.84,"a6a299",top="ded9cb")
        for dy in (-.88,0,.88):
            m.column(x,y+dy,z+.84,.4,.11,iron,7 if m.detail else 4)
    m.box(2.92,-2.31,31.4,1.79,1.64,.48,"aea89d")
    m.box(2.92,-2.31,31.88,1.46,1.31,.11,iron)
