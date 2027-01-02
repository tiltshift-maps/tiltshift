"""Grove Street looking into the block. Positive local x runs toward No. 30."""
from art import brick, glass, metal, room_window

PLACE = dict(name="32 Grove Street", at=[-74.00471944, 40.73251599],
             angle=-156.72, group="building", replace=[[0, 0, 1, 1]],
             view=[0, -5.2, 6.85, 20.78, 56, 145])

RED = brick("ae5340")
STONE = "987160"
EDGE = "bc9680"
HOOD = "69483c"
SASH = "f2e3c6"
IRON = metal("272b30")
F = -8.085
B = 8.085
T = 3.35


def build(m):
    def box(x, y, z, w, d, h, color):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, color)

    front = [(-3.330, -8.086), (3.330, -8.085), (3.331, -2.219),
             (3.332, T), (-3.332, T), (-3.331, -1.410)]
    back = [front[4], front[3], (3.333, 8.085), (-3.333, 8.084)]
    m.prism(front, 0, 13.9, RED, cap="c7bcaa")
    m.prism(back, 0, 7.5, brick("975744"), cap="c4b9a2")
    box(0, F-.044, 0, 6.62, .10, 2.30, STONE)
    box(0, F-.083, 2.30, 6.62, .18, .12, EDGE)

    def sash(x, y, z, h, w, guard=False):
        street = y < 0
        out = -1 if street else 1
        pad = .10 if z < 1 and street else 0
        def trim(dx, depth, up, width, thick, height, paint):
            box(x+dx, y+out*(pad+depth), z+up, width, thick, height, paint)

        frame = SASH if street else "d6c6ad"
        tint = room_window("455967" if street else "506269", x, y, z)
        trim(0, .038, 0, w, .09, h, frame)
        trim(0, .091, .085, w-.16, .03, h-.17, tint)
        trim(0, .12, -.115, w+.18, .26, .115, STONE)
        trim(0, .083, h, w+.22, .18, .18, HOOD if street else STONE)
        if street and z > 2:
            trim(0, .127, h+.18, w+.37, .27, .095, HOOD)
            if m.detail:
                trim(0, .16, h+.275, w+.46, .34, .055, "563e36")
                trim(0, .105, h+.13, w+.30, .23, .05, STONE)
        if m.detail:
            trim(0, .116, h*.49, w-.12, .036, .065, frame)
            if guard or z < 1 or not street:
                trim(0, .129, .07, .047, .032, h-.14, frame)
            for side in (-1, 1):
                trim(side*(w/2-.035), .091, 0, .05, .039, h, frame)
        if guard:
            trim(0, .22, .55, w, .05, .05, IRON)
            for k in range(5):
                xx = x+(k-2)*w*.225
                m.wire((xx,y-.22,z-.04),(xx,y-.22,z+.56),.019,IRON)
                if m.detail and k < 4:
                    for sign in (-1,1):
                        p = (xx+w*.1125, y-.22, z+.27+sign*.20)
                        for end in (xx,xx+w*.225):
                            m.wire(p,(end,y-.22,z+.27),.016,IRON)

    for i,x in enumerate((-2.19, -.23, 2.02)):
        if i < 2:
            sash(x,F,.32,1.49,1.08)
            sash(x,F,2.54,3.10,1.16,True)
        sash(x,F,7.13,2.18,1.11)
        sash(x,F,10.83,1.69,1.06)
        sash(x,T,7.72,2.10 if i else 2.56,1.13)
        sash(x,T,10.83,1.66,1.08)
        sash(x,B,.12,2.13,1.65)
        sash(x,B,3.49,2.55,1.33)

    # Pediment with a shallow ridge, recessed panel door and transom.
    x = 2.02
    box(x,F-.10,2.34,1.56,.22,3.13,SASH)
    box(x,F-.218,2.38,1.16,.045,2.43,"192724")
    box(x,F-.22,4.94,1.16,.048,.36,glass("503830"))
    for side in (-1,1):
        box(x+side*.89,F-.237,2.30,.27,.49,3.23,STONE)
        box(x+side*.89,F-.269,5.37,.35,.55,.16,EDGE)
        if m.detail:
            for z,h in [(2.59,.56),(3.42,.77),(4.36,.31)]:
                box(x+side*.269,F-.248,z,.43,.035,h,"31403a")
    box(x,F-.263,5.53,2.16,.55,.27,STONE)
    if m.detail:
        box(x,F-.25,3.23,.32,.04,.078,metal("c09d50"))
        m.beam((x,F-.39,5.54),(x,F-.39,5.05),.018,IRON)
        m.column(x,F-.39,4.87,.092,.22,"e1bd7c",6,upper=.13)
    left, right = x-1.16, x+1.16
    for y in (F-.61, F):
        m.tri((left,y,5.8),(right,y,5.8),(x,y,6.10),STONE)
    for a,b,h,k in [(left,x,5.8,6.10),(x,right,6.10,5.8)]:
        m.quad((a,F-.61,h),(b,F-.61,k),(b,F,k),(a,F,h),EDGE)
    box(x,F-.30,5.79,2.36,.64,.08,HOOD)

    # Projecting nosings, cast iron balusters with open lozenges, area fence.
    box(x,F-.54,0,2.11,1.10,2.34,STONE)
    for k in range(11):
        y = F-1.09-(k+.5)*.27
        z = (11-k)*.195
        w = 2.11 if k < 10 else 2.49
        box(x,y,0,w,.27,z-.05,STONE)
        box(x,y-.02,z-.05,w+.055,.31,.05,EDGE)
    for side in (-1,1):
        u = x+side*.953
        a,b,c = (u,F-.39,3.15),(u,F-1.09,3.15),(u,F-3.79,1.20)
        for p,q in [(a,b),(b,c)]:
            m.beam(p,q,.05,IRON,6)
        for k in range(-2,11):
            y = F-1.09-k*.27
            z = 3.15-max(k,0)*.195
            m.wire((u,y,z-.94),(u,y,z),.03,IRON)
            if m.detail:
                for s in (-1,1):
                    mid = (u,y+s*.092,z-.43-s*.066)
                    for h in (.24,.62):
                        m.wire((u,y,z-h),mid,.024,IRON)
        m.column(u,F-3.79,.18,.088,1.06,IRON,8)
        m.ellipsoid(u,F-3.79,1.26,.117,.117,.13,IRON,8,4)
    for z in (.14,1.01):
        box(-1.12,F-3.78,z,4.39,.066,.058,IRON)
    for k in range(19):
        u = -3.29+k*.239
        m.wire((u,F-3.78,0),(u,F-3.78,1.06),.024,IRON)
        if m.detail and k < 18:
            for s in (-1,1):
                for end in (u,u+.239):
                    m.wire((u+.12,F-3.78,.58+s*.27),(end,F-3.78,.58),.018,IRON)

    # Painted wood cornice, shaped corbels and leader.
    box(0,F-.072,13.02,6.62,.16,.63,"837e69")
    box(0,F-.25,13.65,6.65,.53,.25,"514e43")
    box(0,F-.31,13.86,6.65,.66,.115,"918d79")
    for k in range(11):
        u = -3.05+k*.61
        box(u,F-.27,13.39,.125,.43,.26,"b1ab90")
        if m.detail:
            box(u,F-.18,13.13,.115,.16,.26,"a39e87")
            box(u,F-.435,13.32,.15,.128,.095,"cec7a7")
            box(u,F-.26,13.56,.17,.5,.09,"cdc5a6")
    if m.detail:
        m.column(3.222,F-.164,0,.061,13.31,metal("73948c"),8)
        m.column(3.222,F-.164,13.31,.061,.29,metal("73948c"),8,upper=.104)

    for s in (-1,1):
        box(s*3.218,-2.366,13.90,.20,11.43,.29,STONE)
        box(s*3.22,5.715,7.50,.20,4.73,.34,STONE)
    box(0,T-.10,13.9,6.24,.19,.23,STONE)
    box(0,B-.10,7.50,6.24,.19,.30,STONE)
    for z in (7.95,8.49):
        box(0,7.98,z,6.32,.055,.052,IRON)
    for k in range(13):
        u = (k-6)*.52
        m.wire((u,7.98,7.77),(u,7.98,8.52),.027,IRON)
    for u,y,w,d,h in [(2.42,-3.42,.85,4.13,.57),(-1.83,-6.1,1.21,1.47,.41),
                       (-2.71,.83,.59,1.12,.84)]:
        box(u,y,13.90,w,d,h,"948879")
        box(u,y,13.90+h,w+.09,d+.09,.115,"d2c9b5")
    for y in (-4.52,-3.43,-2.34):
        box(2.42,y,14.585,.63,.85,.05,glass("65767b"))
    for u,y in [(-.51,-5.85),(-1.46,1.75),(.22,6.85)]:
        z = 7.5 if y > T else 13.9
        box(u,y,z,.81,.87,.50,metal("aea995"))
        m.column(u,y,z+.50,.309,.048,IRON,10)
        if m.detail:
            for dx in (-.15,0,.15):
                box(u+dx,y,z+.548,.033,.52,.03,"c9c9ba")
