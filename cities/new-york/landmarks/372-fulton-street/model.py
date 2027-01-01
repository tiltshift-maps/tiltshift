"""Gage & Tollner. Local north points out onto Fulton."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="Gage & Tollner", at=[-73.98783432, 40.69132678],
             angle=-26.79, group="building", replace=[[0, 0, 3, 3]],
             frame=320, view=[0, 18, 9, 20.43, 48, -158])

W = 5.32
F = 20.11
ivory = "fff1d8"
linen = "dacbb5"
stone = "b68a70"
shadow = "694b40"
wood = "693729"
brass = metal("d9a561")
iron = metal("51473f")


def build(m):
    # Preserve the short dogleg at the back of the upper floors.
    party = brick("986150")
    low = [(-W,-F),(W,-F),(W,F),(-W,F)]
    mid = [(-W,-8.95),(W,-8.95),(W,F),(-W,F)]
    high = [(-W,6.05),(-3.88,6.05),(-3.88,3.71),(W,3.71),(W,F),(-W,F)]
    m.prism(low, 0, 7.7, party, "646266")
    m.prism(mid, 7.7, 10.7, party, "777674")
    m.prism(high, 10.7, 17.4, party, "c6c3b9")
    front = m.wall((W,F),(-W,F))
    front.panel(W,5.48,2*W,11.9,ashlar("a87962"))
    storefront(m, front)

    for j,(z,h) in enumerate([(5.85,2.94),(10.0,2.48),(13.66,2.04)]):
        for k,x in enumerate((2.03,W,8.61)):
            tint = room_window(("435363","556571","394855")[(j+k)%3],*front.pt(x,z))
            front.panel(x,z-.12,2.04,h+.25,shadow,.07)
            front.panel(x,z,1.56,h,tint,.115)
            front.panel(x,z+h*.49,1.58,.095,"372d2b",.16)
            for s in (x-.898,x+.898):
                front.box(s,z,.205,.19,h,stone,.12)
                if m.detail:
                    front.panel(s,z,.062,h,"d1a184",.242)
                    front.box(s,z-.44,.18,.245,.29,shadow,.135)
            front.box(x,z-.18,2.18,.34,.18,"d4a788",.15)
            front.box(x,z+h,2.1,.27,.21,stone,.12)
            if m.detail:
                front.box(x,z+h+.21,2.26,.46,.115,"d5aa8d",.2)
                front.panel(x,z+h-.18,1.55,.18,"322c2a",.145)
    front.box(W,16.29,10.64,.31,.86,"785143",.14)
    front.box(W,16.22,10.64,.43,.13,stone,.2)
    front.box(W,17.15,10.64,.83,.25,"bb9379",.39)
    if m.detail:
        for i in range(18):
            front.box(.39+.58*i,16.66,.25,.55,.49,"c69b7d",.29)
            front.box(.39+.58*i,16.97,.31,.73,.18,stone,.36)

    # Limited openings on the two exposed rear elevations.
    for y,base,n in [(3.71,11.36,2),(-8.95,8.26,1)]:
        rear = m.wall((-W,y),(W,y))
        for i in range(n):
            for x in (2.62,5.48,8.29):
                z = base+i*3.05
                rear.panel(x,z,1.28,1.9,"493733")
                rear.panel(x,z+.1,1.07,1.7,room_window("4c5860",*rear.pt(x,z)),.08)
                if m.detail:
                    rear.panel(x,z+.94,1.1,.09,iron,.12)
                    rear.box(x,z-.1,1.46,.24,.11,linen)
    for ring,z in [(low,7.7),(mid,10.7),(high,17.4)]:
        end = {7.7:-8.95,10.7:3.71,17.4:F}[z]
        for sign in (-1,1):
            start = ring[0][1] if sign < 0 else ring[-3][1]
            m.box(sign*(W-.09),(start+end)/2,z,.18,end-start,.24,iron)
        if ring is high:
            m.box(-4.60,6.14,z,1.08,.18,.24,iron)
            m.box(-3.79,4.97,z,.18,2.52,.24,iron)
            m.box(.72,3.8,z,8.84,.18,.24,iron)
        else:
            m.box(0,ring[0][1]+.09,z,10.27,.18,.24,iron)
    for x,y,z,w,d,h in [(-2.64,7.85,17.4,1.8,2.9,1.04),(-3.74,11,17.4,1.45,1.7,.92),
                        (-3.74,13.3,17.4,1.45,1.7,.92),(1,-16.5,7.7,3.2,2.8,1.46),
                        (3.8,-18.1,7.7,1.15,1.24,.86)]:
        m.box(x,y,z,w,d,h,metal("928f85"),top="dcd7ca")
        if m.detail or z == 17.4:
            m.column(x,y,z+h,.36*w,.065,iron,10)
            m.column(x,y,z+h+.065,.12*w,.04,"a4a299",8)
            for i in range(4):
                m.box(x,y-d/2,z+.16+i*.13,w*.84,.06,.055,iron)
    for y in (-1,-5.45):
        m.box(1.5,y,10.7,2.55,2.21,.38,iron,top=glass("80949b"))
        if m.detail:
            for x in (.9,1.5,2.1):
                m.box(x,y,11.08,.07,2.2,.055,linen)


def storefront(m,f):
    # 374 stair door at the left. Offset 372 portico between two plate windows.
    f.panel(W,0,10.64,5.55,ivory)
    for x in (3.53,9.03):
        f.panel(x,.48,2.14,4.08,glass("39474c"),.09)
        f.panel(x,.48,2.14,1.06,linen,.14)
        f.panel(x,3.44,2.16,.08,ivory,.14)
        f.box(x,.36,2.28,.32,.12,ivory,.15)
        if m.detail:
            for i in range(10):
                f.panel(x-.96+i*.21,.5,.065,1,"fff7de",.176)
            f.panel(x,2.95,.6,.17,warm("ffd389"),.16)
            f.panel(x,3.12,.035,1.35,brass,.17)
    for x in (.26,2.32,4.75,7.8,10.37):
        f.box(x,.02,.225,.31,4.55,ivory,.14)
        f.box(x,0,.35,.4,.63,linen,.2)
        f.box(x,4.14,.38,.4,.4,linen,.19)
    f.panel(1.29,3.45,1.82,1.01,glass("443f3c"),.1)
    f.panel(6.28,.1,2.68,3.24,"321f1c",.075)
    for x in (.83,1.75,5.73,6.83):
        main = x>4
        f.box(x,.14,1.07 if main else .88,.12,3.15,wood if main else linen,.125)
        f.panel(x,1.03,.81 if main else .63,2.04,glass("3d3430"),.22)
        if m.detail:
            f.panel(x,.33,.62,.54,"52291e" if main else ivory,.22)
            f.panel(x,1.21,.74 if main else .12,.068,brass,.26)
    for i in range(6):
        f.panel(6.28,3.56+i*.15,2.42,.068,iron,.11)
    f.box(6.28,.01,3.43,1.39,.13,linen,.68)
    for x in (4.86,7.7):
        for z,r,h in ((.14,.32,.71),(.85,.245,3.29),(4.14,.34,.23),(4.37,.39,.19)):
            m.column(*f.xy(x,.97),z,r,h,ivory,12 if m.detail else 7)
    for x,w,out,z,n in [(W,10.64,.44,4.56,23),(6.28,3.73,1.46,4.59,8)]:
        f.box(x,z,w,out,.79,linen,out/2)
        f.box(x,z+.79,w,out+.16,.18,ivory,out/2+.08)
        if m.detail:
            f.box(x,z+.14,w,.11,.1,ivory,out+.05)
            for i in range(n):
                s=x-w/2+(i+.5)*w/n
                if n==23 and 4.28<s<8.29:
                    continue
                f.box(s,z+.37,.17,.24,.42,ivory,out+.07)
                f.box(s,z+.63,.23,.32,.16,ivory,out+.1)
