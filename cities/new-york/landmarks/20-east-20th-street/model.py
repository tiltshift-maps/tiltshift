"""Snook & Sons' four-bay loft on East 20th Street."""
from art import ashlar, brick, glass, metal, room_window

F = 11.425
W = 11.45
PLACE = dict(name="The Gramercy House · 20–24 East 20th Street",
             at=[-73.98922059, 40.73875218], angle=-28.888153, group="building",
             view=[0, 7, 15, 19.85, 49, -139], detail=52,
             replace=[[0, 0, 3, 3]])

stone = ashlar("d3c6ad")
buff = brick("aa9f8d")
iron = metal("434945")
bronze = metal("52665d")
verdigris = metal("66887b")
slate = metal("656661")


def build(m):
    # The slight taper follows the supplied adjoining Broadway mesh.
    plan = [(-W,-F),(W,-F),(W,F),(-W,F),(-11.4326,10.847),(-W,-10.875)]
    m.prism(plan, 0, 27.54, brick("968c80"), cap="bfbcb1")
    box = m.box

    def front(x,z,w,h,paint,out,back=-.06):
        box(x,F+(out+back)/2,z,w,out-back,h,paint)

    def pane(x,z,w,h,tint,d,side=1):
        a,b = x+side*w/2,x-side*w/2
        y = side*(F+d)
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),tint)

    # Brownstone return beside the recessed birthplace.
    box(W-.04,8.755,0,.14,5.33,18.1,ashlar("946e5b"))
    box(W-.07,8.79,18.1,.26,5.26,.18,"816659")

    # Shopfront, with paired entrances at each end.
    front(0,0,22.86,5.12,bronze,.08)
    front(0,.15,11.4,4.78,iron,.53)
    for j in range(4):
        x=(j-1.5)*2.78
        pane(x,.34,2.64,3.15,room_window("6b8586",x,F,.34),.55)
        for k in (-1,1):
            pane(x+k*.685,3.64,1.28,1.12,glass("839495"),.55)
        if m.detail:
            front(x,3.49,2.74,.12,bronze,.62,.5)
            front(x,.05,2.75,.26,bronze,.61,.02)
    for j in range(5):
        front((j-2)*2.78,.32,.12,4.52,bronze,.64,.51)
    for s in (-1,1):
        for x in (6.98,9.76):
            pane(s*x,.12,2.04,3.18,glass("384c50"),.1)
            pane(s*x,3.53,2.04,1.23,glass("657674"),.1)
            if m.detail:
                front(s*x,.1,.088,3.26,iron,.19,.07)
                for sign in (-1,1):
                    front(s*x+sign*.17,1.15,.05,.68,"c1a570",.22,.06)
                front(s*x,3.32,2.14,.17,iron,.24,.07)
        for x in (5.78,8.37,11.04):
            front(s*x,0,.46,4.93,bronze,.38)
            front(s*x,0,.63,.54,iron,.45)
            front(s*x,4.59,.69,.39,"839084",.47)
            if m.detail:
                front(s*x,.62,.24,3.85,"64756c",.41,.36)
    for z,h,out,t in [(4.98,.29,.56,bronze),(5.27,.14,.76,"899384"),
                      (5.41,.27,.37,stone),(13.55,.55,.34,stone),
                      (14.1,.18,.56,"e2d5be"),(14.28,.24,.31,stone)]:
        front(0,z,22.87,h,t,out)

    # Two tiers of giant pilasters flank triplets of double-hung sash.
    for x in (-10.93,-5.465,0,5.465,10.93):
        for z,end in ((5.68,13.55),(14.52,26.05)):
            front(x,z,.81,end-z,buff,.23)
            front(x,z,1,.51,stone,.33)
            front(x,end-.37,1.01,.37,stone,.36)
            if m.detail:
                front(x,end-.49,.91,.12,"b9ac95",.29)
                front(x,end-.15,1.03,.1,"e8dbc4",.42)
                front(x,z+.51,.94,.12,"dfd2bb",.31)
    for i,(z,h) in enumerate(((6.06,3.04),(10.11,3.01),(14.98,2.98),
                              (18.93,2.92),(22.79,2.75))):
        for j in range(4):
            c=(j-1.5)*5.465
            if m.detail:
                front(c,z-.05,4.68,h+.1,iron,.065)
            else:
                pane(c,z-.05,4.68,h+.1,iron,.025)
            if m.detail:
                front(c,z-.23,4.59,.18,stone,.26)
                front(c,z+h+.05,4.59,.23,stone,.18)
            else:
                pane(c,z-.23,4.59,.18,stone,.04)
                pane(c,z+h+.05,4.59,.23,stone,.04)
            for k in (-1,0,1):
                x=c+k*1.51
                tint=room_window(("61777d","53686e","728488")[(i+j+k)%3],x,F,z)
                pane(x,z+.045,1.36,h-.09,tint,.085)
                if m.detail:
                    front(x,z+h*.48,1.4,.072,iron,.132,.06)
            if m.detail:
                for k in (-1,1):
                    front(c+k*.755,z,.108,h,metal("595952"),.16,.055)
                front(c,z-.08,4.61,.08,"e4d7bf",.31)
        # Rear court openings are inferred.
        for n in range(10):
            x=(n-4.5)*2.17
            pane(x,z,1.48,h-.22,room_window("526369",x,-F,z),.02,-1)
            if m.detail:
                box(x,-F,z-.15,1.66,.35,.15,stone)
                box(x,-F,z+h*.48,1.5,.14,.085,iron)

    for z,h,d,t in [(26.05,.19,.32,verdigris),(26.24,.88,.24,bronze),
                    (27.12,.23,.53,iron),(27.35,.32,.79,verdigris),
                    (27.67,.22,.98,bronze),(27.89,.21,1.04,verdigris)]:
        front(0,z,22.89,h,t,d)
    if m.detail:
        for n in range(-16,17):
            x=n*.68
            front(x,26.33,.29,.68,verdigris,.34,.21)
            front(x,27.25,.21,.24,bronze,.69,.43)
            for dx in (-.07,.07):
                front(x+dx,26.41,.032,.51,iron,.36,.32)

    # Copings and the two CityGML elevator heads along the east wall.
    for s in (-1,1):
        box(s*11.32,0,27.54,.25,22.85,.56,"afa694")
    box(0,-11.28,27.54,22.37,.28,.56,"aba391")
    box(0,11.26,27.54,22.37,.2,.56,bronze)
    for y,w,d,top in ((-0.94,3.36,3.86,30.7),(4.43,3.48,2.85,30.8)):
        x=11.43-w/2
        box(x,y,27.54,w,d,top-27.76,brick("998778"))
        box(x,y,top-.22,w+.04,d+.18,.22,"ded6c5",top=slate)
        box(x-w/2,y,27.54,.14,1.08,2.16,iron)
        if m.detail:
            for k in range(5):
                box(x,y+d/2,28.95+k*.13,1.17,.15,.075,slate)

    # A long glazed ridge with opaque end cheeks and standing seams.
    box(-1.5,0,27.54,13.9,3.12,.53,slate)
    for s in (-1,1):
        a,b=-1.5-s*6.9,-1.5+s*6.9
        m.quad((a,-s*1.52,28.07),(b,-s*1.52,28.07),
               (b,0,29.13),(a,0,29.13),glass("a4c9c3"))
        m.tri((b,-s*1.52,28.07),(b,s*1.52,28.07),(b,0,29.13),bronze)
        if m.detail:
            for n in range(21):
                x=-8.4+n*.69
                m.beam((x,0,29.13),(x,s*1.52,28.07),.057,slate)
    box(-1.5,0,29.06,13.91,.16,.14,"dfddcb")
    for x,y in ((-9,-4),(9,-4.4)):
        box(x,y,27.54,1.74,1.68,.68,"837e75",top="cdcdc3")
        m.column(x,y,28.22,.58,.12,iron,10 if m.detail else 6)
    for x in ((-8,-4,1,5,9) if m.detail else (-8,5)):
        m.column(x,8,27.54,.14,.47,slate,6)
