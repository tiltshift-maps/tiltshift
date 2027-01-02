"""53 Greene. X runs up Greene and Y runs into the block."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="53 Greene Street", at=[-74.00185962, 40.72242335],
             angle=56.8961, group="building", replace=[[0, 0, 3, 3]],
             view=[-.35, -14.9, 12.4, 20.36, 26, -64], frame=340)

stone = ashlar("ebdfcc")
edge = "fff2d9"
shadow = "bdab96"
sash = metal("392d2b")
iron = metal("e4dac5")
slate = metal("495561")
F = -15.415
C = -.36


def build(m):
    def box(x, y, z, w, d, h, paint):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint)

    def panel(x, y, z, w, h, paint):
        assert min(w, h) > 0
        a, b = x-w/2, x+w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # The generated north wall steps back at its inner end. Retain the
    # full surveyed width there and the 51 Greene line all the way down.
    rim = [(-5.311,F), (4.58,F), (4.6,-7.46), (4.61,-.85),
           (5.29,-.85), (5.29,10.64), (-5.305,10.64)]
    m.prism(rim, 0, 25.2, brick("a47f6b"), cap="c5b49d")
    m.prism([(-5.305,10.64),(5.29,10.64),(5.29,14.79),(-5.304,14.79)],
            0, 3.7, brick("947669"), cap="827e79")
    box(0,7.58,25.2,10.52,6.12,.2,"c9b599")
    box(C,F+.06,0,9.86,.17,25.19,stone)
    centers = [C+i*2.41 for i in (-1.5,-.5,.5,1.5)]

    # Shop windows, paired doors and separate lobby bay.
    for i,x in enumerate(centers):
        box(x,F-.055,.16,2.22,.1,4.96,sash)
        tint = room_window(["876753","987763","755945","435059"][i],x,F,.76)
        panel(x,F-.115,3.51,1.96,1.37,tint)
        panel(x,F-.116,.86 if i<2 else .56,1.96,2.4 if i<2 else 2.7,tint)
        box(x,F-.15,3.27,2.12,.11,.16,"553e32")
        if i>=2:
            box(x,F-.158,.2,.11,.1,3.1,sash)
            if m.detail:
                for dx in [-.13,.13]:
                    box(x+dx,F-.19,1.07,.045,.18,.58,metal("c69f63"))
        elif m.detail:
            for dx in [-.65,0,.65]:
                box(x+dx,F-.127,.32,.53,.07,.35,"604739")
            box(x,F-.15,.74,2.11,.14,.1,sash)
    for j in range(5):
        x=C+(j-2)*2.36
        box(x,F-.17,.05,.44,.55,.27,edge)
        m.column(x,F-.16,.32,.192,4.8,iron,12 if m.detail else 6,.166)
        for z in [.32,4.53,5.0]:
            box(x,F-.15,z,.415,.46,.115,stone)
        if m.detail:
            for dx in [-.11,-.055,0,.055,.11]:
                m.wire((x+dx,F-.32,.43),(x+dx,F-.32,4.55),.013,shadow)
    box(C,F-.31,0,9.87,.85,.18,slate)

    def ledge(z, depth, h, tint):
        box(C,F-depth/2+.03,z,9.87,depth,h,tint)

    ledge(5.1,.36,.48,stone)
    ledge(5.58,.56,.14,shadow)
    ledge(5.72,.65,.19,edge)
    floors = [5.94,10.45,14.62,18.32,21.66]
    for level,(z,end) in enumerate(zip(floors,floors[1:]+[24.72])):
        ledge(z,.31,.13,edge)
        spring=end-.82
        for i,x in enumerate(centers):
            h=spring-z-.19
            tint=room_window(["465763","63747a","50616a"][(i+level)%3],x,F,z)
            panel(x,F-.07,z+.13,1.86,h+.06,sash)
            panel(x,F-.086,z+.19,1.68,h,tint)
            # Segmental light, dark sash and projecting voussoir band.
            n=8 if m.detail else 4
            for k in range(n):
                a,b=2*k/n-1,2*(k+1)/n-1
                def arc(t,r,y,up):
                    return (x+t*r,F-y,spring+up+.235*(1-t*t))
                for lo,hi,r,s,y,paint in [
                        (0,0,.84,.84,.086,tint),
                        (0,.09,.84,.93,.09,sash),
                        (.09,.27,.93,1.04,.19,stone)]:
                    l,rp=arc(a,r,y,lo),arc(b,r,y,lo)
                    u,v=arc(a,s,y,hi),arc(b,s,y,hi)
                    if paint==tint:
                        l,rp=(l[0],l[1],spring),(rp[0],rp[1],spring)
                    if l == u:
                        m.tri(l,rp,v,paint)
                    elif rp == v:
                        m.tri(l,rp,u,paint)
                    else:
                        m.quad(l,rp,v,u,paint)
                m.quad(u,v,arc(b,1.04,.02,.27),arc(a,1.04,.02,.27),edge)
                m.quad(l,rp,arc(b,.93,.02,.09),arc(a,.93,.02,.09),shadow)
            panel(x,F-.102,z+.19+h*.52,1.72,.095,sash)
            if m.detail:
                panel(x,F-.108,z+.19,.044,h+.23,sash)
                for side in (-1,1):
                    box(x+side*.955,F-.08,z+.13,.097,.2,h+.15,edge)
        for j in range(5):
            x=C+(j-2)*2.34
            box(x,F-.095,spring-.055,.48,.28,.14,edge)
            if m.detail:
                box(x,F-.06,spring-.18,.37,.23,.125,shadow)
                box(x,F-.08,z-.16,.38,.22,.16,stone)

    ledge(24.66,.41,.17,shadow)
    ledge(24.83,.54,.43,stone)
    ledge(25.26,.88,.19,edge)
    ledge(25.45,.77,.14,shadow)
    ledge(25.59,.96,.14,edge)
    for k in range(21):
        x=C+(k-10)*.468
        box(x,F-.37,24.92,.19,.62,.34,edge)
        if m.detail:
            box(x,F-.25,24.77,.15,.42,.16,stone)
            box(x,F-.28,5.39,.14,.44,.19,edge)
    if m.detail:
        for j in range(65):
            box(C+(j-32)*.15,F-.284,24.81,.082,.15,.13,edge)

    # Five projecting escape galleries. Open grating, cross braces,
    # straight flights rising to the right and a short drop ladder.
    y=F-1.34
    for k,z in enumerate(floors):
        box(C,y+.59,z+.145,4.94,1.24,.09,metal("aa9d89"))
        for dz in [.23,1.15]:
            box(C,y,z+dz,4.98,.065,.067,iron)
        for j in range(7):
            x=C+(j-3)*.816
            box(x,y,z+.22,.057,.057,.96,iron)
            if j in (0,6):
                box(x,y+.64,z+1.15,.063,1.33,.067,iron)
                box(x,y+1.23,z+.22,.06,.06,.96,iron)
            if m.detail and j<6:
                for a,b in [(.29,1.14),(1.14,.29)]:
                    m.wire((x,y,z+a),(x+.816,y,z+b),.017,iron)
            if j%2==0:
                m.beam((x,F,z-.51),(x,y+.08,z+.17),.047,iron,4)
        if k:
            low=floors[k-1]+.22
            for yy in [y+.19,y+.97]:
                m.beam((C-1.35,yy,low),(C+1.45,yy,z+.2),.077,iron,4)
                if m.detail:
                    m.wire((C-1.35,yy,low+.8),(C+1.45,yy,z+.98),.03,iron)
                    for x,h in [(C-1.35,low),(C+1.45,z+.2)]:
                        m.wire((x,yy,h),(x,yy,h+.8),.029,iron)
            for j in range(1,14 if m.detail else 7):
                t=j/(14 if m.detail else 7)
                x,h=C-1.35+2.8*t,low+t*(z+.2-low)
                if m.detail:
                    box(x,y+.58,h,.19,.88,.055,iron)
                else:
                    m.wire((x,y+.16,h),(x,y+.99,h),.054,iron)
    for x in [C+1.98,C+2.42]:
        box(x,y-.036,5.18,.047,.05,6.46,iron)
    for i in range(17):
        m.wire((C+1.98,y-.036,5.3+i*.37),(C+2.42,y-.036,5.3+i*.37),.024,iron)

    for z in floors:
        for x in (-3.84,-1.28,1.28,3.84):
            pane = room_window("54646a",x,10.64,z)
            if m.detail:
                box(x,10.67,z+.27,1.55,.12,2.23,pane)
                box(x,10.72,z+.14,1.79,.28,.13,shadow)
                box(x,10.74,z+1.41,1.59,.07,.08,sash)

            else:
                panel(x,10.71,z+.27,1.55,2.23,pane)

    # Setback duplex, terrace and lift return. The long service leg
    # follows the north wall beyond the glazed living area.
    ph=[(-5.27,-8.81),(-2.16,-8.81),(4.52,-8.26),(4.52,4.57),
        (3.13,4.57),(3.13,.02),(-5.27,1.52)]
    m.prism(ph,25.2,29.5,slate,cap="b4b1a8")
    box(.19,-8.61,25.24,6.63,.73,4.15,slate)
    for i in range(4):
        x=-2.14+i*1.54
        panel(x,-9,25.44,1.46,3.48,room_window("63808a",x,-9,25.44))
    box(.19,-8.85,29.11,6.88,.67,.32,"37424c")
    box(3.78,-.34,29.5,1.35,5.64,3.29,"92948f")
    box(-.3,-12,25.2,9.43,5.8,.095,"627650")
    for x in (-5.18,4.45):
        box(x,-12,25.2,.19,6.8,.81,"c7bfab")
        box(x,6.03,25.2,.18,9.16,.87,"cabfa8")
    box(0,10.48,25.4,10.4,.19,.73,shadow)
    for x in (-2.65,.32,2.09):
        box(x,-12.05,25.295,1.04,2.26,.32,"414a48")
        if m.detail:
            box(x,-11.38,25.615,.98,.51,.15,"aba997")
    for row in range(2):
        for col in range(3):
            x,y=-3.36+col*1.87,-6.12+row*1.72
            box(x,y,29.5,1.54,1.36,.86,metal("777974"))
            m.column(x,y,30.36,.49,.075,slate,12 if m.detail else 5)
            if m.detail:
                m.column(x,y,30.435,.17,.06,"cac9bd",8)
                for i in range(5):
                    m.wire((x-.41,y+(i-2)*.14,30.445),(x+.41,y+(i-2)*.14,30.445),.023,"adaba1")
    box(-1.66,7.5,25.4,5.44,1.12,.57,"876f57")
    box(-1.66,7.5,25.97,5.38,1.05,.49,"526341")
