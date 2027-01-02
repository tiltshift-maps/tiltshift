"""Gila Building. Local north (+Y) looks out onto Broadway."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="Gila Building", group="building", at=[-74.00006647, 40.72110462],
             angle=57.794, replace=[[0, 0, 2, 2]], view=[-.25, 14.3, 11.9, 20.04, 55, 111],
             frame=335)

ivory = "efdabb"
shade = "bc9b78"
cream = "fff0d6"
sash = metal("736952")
bronze = metal("554839")
iron = metal("9b7250")
red = brick("994b3d")
roof = "79736d"
cx = -.26


def build(m):
    # Preserve the low rear end beyond both party walls.
    base = [(-2.964,-15.884),(2.975,-15.884),(2.975,-13.58),
            (2.229,-13.58),(2.249,-6.09),(2.30,15.884),
            (-2.976,15.884),(-2.976,14.04),(-2.969,14.04)]
    m.prism(base, 0, 6.3, red, roof)
    m.prism([(-2.82,-9.87),(2.239,-9.87),(2.30,15.884),(-2.82,15.884)],
            6.3,24.3,red,"998171")
    rooftop(m)
    returns(m)
    broadway(m)


def broadway(m):
    # Distances out from the masonry backing. Positive x is left as seen from the street.
    def trim(x,z,w,h,color,depth=.25,out=0):
        assert min(w,h,depth)>0
        m.box(cx+x,15.884+out+depth/2,z,w,depth,h,color)

    # Bronze shopfront, separate residential entrance and split display.
    trim(0,.02,4.48,4.98,bronze,.09)
    for i,(x,w) in enumerate(((1.5,1.15),(-.01,1.52),(-1.52,1.24))):
        tint = glass("41525a") if not i else room_window("607987",x,16,.25)
        trim(x,.39,w,2.68,tint,.06,.075)
        trim(x,3.24,w,1.06,glass("4d6067"),.06,.075)
        if m.detail:
            trim(x,.09,w,.23,sash,.14,.06)
            if i != 1:
                trim(x-.42,1.02,.055,.65,cream,.085,.13)
    for x in (-.83,.78):
        trim(x,0,.105,4.42,sash,.21)
    trim(0,3.09,4.49,.115,sash,.2)
    trim(0,4.47,4.47,.42,"453d35",.16)
    trim(0,4.93,5,.31,ivory,.32)
    for row,(lo,hi,n) in enumerate(((5.24,9.76,2),(10.77,13.79,2),
                                    (14.21,17.43,2),(18.45,21.64,4))):
        step = 4.32/n
        trim(0,lo,4.44,hi-lo,sash,.085)
        for i in range(n):
            x = (i-(n-1)/2)*step
            tint = room_window(("526b78","607988","465d6b")[(row+i)%3],cx+x,15.99,lo)
            trim(x,lo+.08,step-.17,hi-lo-.16,tint,.054,.07)
            trim(x,lo+(hi-lo)*(.64 if row<3 else .46),step-.10,.108,sash,.17)
            if m.detail:
                for sign in (-1,1):
                    trim(x+sign*(step/2-.074),lo+.04,.042,hi-lo-.08,shade,.175)
                trim(x,hi-.14,step-.18,.062,shade,.18)
            if i:
                trim(x-step/2,lo,.123,hi-lo,ivory,.237)
        trim(0,hi,4.55,.165,cream,.31)
    trim(0,13.955,4.54,.255,ivory,.23)

    for sign in (-1,1):
        x = sign*2.36
        trim(x,.01,.43,21.8,ivory,.185)
        trim(x,0,.5,.85,cream,.37)
        for lo,hi in ((.85,8.42),(10.7,17.53)):
            m.column(cx+x,16.077,lo,.161,hi-lo,cream,10 if m.detail else 6)
            for z in (lo,hi-.18,(lo+hi)/2):
                m.column(cx+x,16.077,z,.202,.118,shade,10 if m.detail else 6)
            if m.detail:
                for z in (lo+.14,hi-.31,hi-.055):
                    m.column(cx+x,16.077,z,.223,.05,ivory,12)
        for z,h in ((8.42,2.28),(17.53,4.35)):
            trim(x,z,.475,h,ivory,.365)
            if m.detail:
                trim(x,z+.2,.30,h-.4,shade,.035,.35)
                trim(x,z+.26,.24,h-.52,cream,.05,.37)
    for z in (9.76,17.43):
        trim(0,z+.165,4.43,.845,ivory,.27)
        trim(0,z+.815,4.61,.19,cream,.325)
        # Shallow elliptical iron arch and a row of paired scrolls.
        count = 18 if m.detail else 8
        def arch(t):
            return (cx+2.19*cos(t),16.166,z-1.36+1.45*sin(t))
        for i in range(count):
            m.beam(arch(pi*i/count),arch(pi*(i+1)/count),.072,iron,5)
        if m.detail:
            for i in range(4):
                for s in (-1,1):
                    root = (cx+(i-1.5)*1.07,16.18,z+.27)
                    for j in range(1,12):
                        t = j*.54
                        r = .275-.016*j
                        end = (cx+(i-1.5)*1.07+s*(.262-r*cos(t)),16.18,
                               z+.46+r*sin(t))
                        m.beam(root,end,.037,iron,4)
                        root = end
            for s in (-1,1):
                for j in range(1,6):
                    p = arch(j*.19 if s>0 else pi-j*.19)
                    m.beam(p,(p[0]+s*.14,16.163,z+.17),.032,shade,4)

    # Projecting ribbed soffit and broken-pitch crown with urns.
    for z,w,h,d,c in ((21.805,5.21,.35,.36,ivory),(22.155,5.3,.145,.48,shade),
                      (22.30,5.36,.17,.56,cream),(22.47,5.11,.86,.315,ivory),
                      (23.33,5.4,.45,1.04,ivory),(23.78,5.52,.16,1.15,cream),
                      (23.94,5.32,.36,1,ivory)):
        trim(0,z,w,h,c,d)
    for i in range(4):
        trim((i-1.5)*1.1,22.58,1,.55,shade,.055,.3)
        if m.detail:
            trim((i-1.5)*1.1,22.64,.9,.43,cream,.06,.34)
    for i in range(15):
        trim((i-7)*.354,23.04,.145,.29,cream,.978)
    for s in (-1,1):
        trim(2.43*s,22.47,.37,.56,ivory,.89)
        x = cx+2.43*s
        trim(2.43*s,24.3,.405,.33,cream,.56,.42)
        m.lathe(x,16.59,[(.12,24.63),(.21,24.84),(.17,25.27),
                          (.075,25.37),(.02,25.57)],cream,10 if m.detail else 6)
    for y in (16.46,16.84):
        m.quad((cx+2.2,y,24.3),(cx-2.2,y,24.3),(cx-.55,y,24.97),
               (cx+.55,y,24.97),ivory)
    for a,b in ((-2.2,-.55),(-.55,.55),(.55,2.2)):
        za = 24.3 if abs(a)>1 else 24.97
        zb = 24.3 if abs(b)>1 else 24.97
        m.quad((cx+a,16.46,za),(cx+b,16.46,zb),
               (cx+b,16.84,zb),(cx+a,16.84,za),cream)


def rooftop(m):
    m.prism([(-.2,-3.32),(2.21,-3.32),(2.21,5.37),(-.2,5.37),
             (-.2,3.7),(-1.35,3.7),(-1.35,.26),(-.2,.26)],
            24.3,26.7,"87786f","575457")
    for x in (-2.725,2.16):
        m.box(x,3,24.3,.16,25.7,.48,"c4ac98")
    m.box(-.27,-9.76,24.3,4.7,.2,.48,shade)
    for y in (10.63,12.01,13.39,14.77,-6.25,-7.64):
        m.box(-2.04,y,24.3,.84,1.09,.54,metal("ada9a0"))
        m.column(-2.04,y,24.84,.31,.11,"514e49",10 if m.detail else 6)
    for y in (5.41,-3.36):
        m.box(.92,y,24.45,1.92,.11,1.97,glass("445359"))
    if m.detail:
        for i in range(17):
            m.box(.13,6+i*.53,24.3,3.28,.045,.03,"78645a")


def returns(m):
    for z in (6.84,11.19,15.18,19.37):
        for x in (-1.65,-.31,1.03):
            m.box(x,-9.9,z,1,.11,2.51,room_window("445963",x,-9.9,z))
            m.box(x,-9.98,z-.14,1.16,.24,.14,shade)
            if m.detail:
                m.box(x,-9.97,z+1.42,1.03,.09,.085,bronze)
        if z<10:
            continue
        for y in (11.6,7.9,1.45,-4.32,-7.84):
            m.box(-2.846,y,z,.078,1.12,2.39,room_window("41545c",-2.85,y,z))
            m.box(-2.91,y,z-.13,.21,1.29,.13,"ad7b63")
            if m.detail:
                m.box(-2.895,y,z+1.31,.09,1.15,.089,bronze)
                m.box(-2.88,y,z+2.4,.14,1.32,.17,brick("753a34"))
