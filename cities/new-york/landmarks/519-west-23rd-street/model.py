"""High Line 519. Local x runs east along West 23rd."""
from art import metal, glass, clear_glass, room_window

PLACE = dict(name="High Line 519", at=[-74.00475034, 40.74825195],
             group="building", angle=-28.905148, view=[0,-10,25,19.58,39,27],
             replace=[[0,0,2,2]],
             buildingCut=[[(-3.506,-14.6),(-2.88,-14.6),(-2.88,13.86),(-3.503,13.86)]])
SILVER = metal("d3d6d5")
EDGE = metal("f1eee4")
FRAME = metal("9daaad")
DARK = metal("384552")
WALL = "78797b"
ROOF = "969795"
FRONT = -14.601
BACK = 6.24


def ribbon(m, y, z, left, right, low, high, north=False):
    # Vertical sections through a folded sheet. Two independent shoulders
    # let the sill and the lintel change levels in different places.
    w = right-left
    def rise(t, a, b, pivot):
        u = min(1,max(0,(t-pivot)*w/.64+.5))
        return a+(b-a)*u*u*(3-2*u)

    def section(t, inset):
        return (left+w*t, z+rise(t,*low)+inset, z+rise(t,*high)-inset)

    curve = [(.0,.21),(.035,.095),(.10,.03),(.21,0)] if m.detail else [(0,.16),(.19,0)]
    cuts = [(u/w,v) for u,v in curve]+[(1-u/w,v) for u,v in curve]
    for a,b,p in [low,high]:
        if a!=b:
            cuts += [(p+u/w,0) for u in ((-.32,-.16,0,.16,.32) if m.detail else (-.28,.28))]
    sections = [section(*c) for c in sorted(set(cuts))]
    inner = y+(-.09 if north else .09)
    for (a,l,h),(b,r,k) in zip(sections,sections[1:]):
        face = [(a,y,l),(b,y,r),(b,y,k),(a,y,h)]
        m.quad(*(face[::-1] if north else face),SILVER)
        if m.detail:
            m.quad((a,y,h),(b,y,k),(b,inner,k),(a,inner,h),EDGE)
            m.quad((a,inner,l),(b,inner,r),(b,y,r),(a,y,l),DARK)
            m.quad((a,y-.012,h-.045),(b,y-.012,k-.045),(b,y-.012,k),(a,y-.012,h),EDGE)
    if m.detail:
        for x,l,h in (sections[0],sections[-1]):
            m.quad((x,y,l),(x,inner,l),(x,inner,h),(x,y,h),FRAME)


def build(m):
    box = m.box
    def pane(a,b,y,z,h,c,back=False):
        pts = [(a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h)]
        m.quad(*(pts[::-1] if back else pts),c)

    # Projected OTI corners, retaining the slight skew of the party walls.
    sw,se,ne,nw = (-3.50738,FRONT),(3.50326,FRONT),(3.50675,14.60114),(-3.50382,14.60114)
    m.prism([sw,se,ne,nw],0,7.6,WALL,ROOF)
    m.prism([sw,se,(3.5057,BACK),(-3.50484,BACK)],7.6,32.7,WALL,"bfc0b9")
    box(0,(-11.75+BACK)/2,32.7,7.01,BACK+11.75,6.6,WALL,top="b6b7af",bottom=False)
    box(0,(-9.44+BACK)/2,39.3,7.01,BACK+9.44,4.6,"777a7c",top=ROOF,bottom=False)
    m.prism([(-3.5,-8.8),(-.99,-8.8),(-.99,-9.44),(1.21,-9.44),
             (1.21,-6.09),(-3.5,-6.09)],43.9,47.2,"777473","aaa8a0")

    # Tessellated lobby, narrow service leaf and paired entrance beside the window.
    pane(-3.38,3.38,FRONT-.03,.02,3.98,DARK)
    for a,b in [(-3.16,-2.34),(-2.03,-.77),(-.55,.46),(.7,1.98),(2.04,3.22)]:
        pane(a,b,FRONT-.08,.12,2.92,glass("405260" if a<0 else "869fae"))
    for x in [-3.33,-2.18,-.66,.58,3.36]:
        box(x,FRONT-.13,0,.21,.26,3.65,FRAME)
    box(0,FRONT-.1,3.11,6.92,.21,.82,FRAME)
    if m.detail:
        for x in [-.92,-.43]:
            box(x,FRONT-.19,.86,.055,.1,1.13,EDGE)
        box(1.95,FRONT-.16,0,2.51,.29,.62,SILVER)
        box(-1.37,FRONT-.32,3.02,2.29,.66,.09,DARK)
        for i in range(7):
            box(-2.95+i*.98,FRONT-.216,3.13,.024,.035,.78,DARK)

    # Eight full-width living rooms, two stepped levels and a recessed top.
    doors = [-1.45,.44,-.99,1.39,.49,-1.56,1.19,-1.29,1.33,-.35,2.34]
    for i,x in enumerate(doors):
        z,h,y = ((3.94+i*3.595,3.595,FRONT) if i<8 else
                 (32.7+(i-8)*3.3,3.3,-11.75) if i<10 else (39.3,4.6,-9.44))
        a = -3.24 if i<10 else 1.26
        pane(a,3.24,y-.03,z,h-.05,DARK)
        for j,(u,v) in enumerate([(a,x-.74),(x-.74,x+.74),(x+.74,3.24)]):
            if v-u<.17:
                continue
            tint = ("7196ac","536f81","86a2af","66869b")[(i*3+j)%4]
            pane(u+.04,v-.04,y-.069,z+.09,h-.32,room_window(tint,(u+v)/2,y,z))
            if m.detail:
                count = 2 if j==1 else max(1,round((v-u)/1.07))
                for k in range(count):
                    box(u+k*(v-u)/count,y-.09,z+.05,.092 if j==1 else .052,.09,h-.17,SILVER)
        box(0,y-.084,z-.095,6.98,.18,.19,SILVER)
        if m.detail:
            box(x,y-.11,z+h-.69,1.53,.16,.41,DARK)
            for u in (x-.7,x+.7):
                box(u,y-.13,z+.04,.085,.1,h-.65,EDGE)
        if i<10:
            prev = doors[i-1] if i and i!=8 else x
            lo,hi = sorted([x,prev])
            p = .5 if x==prev else .42 if x<prev else .58
            ribbon(m,y-.34,z,lo-.78,hi+.78,
                   (-.77 if prev==lo else -.14,-.77 if prev==hi else -.14,p),
                   (1.20 if x==lo else .18,1.20 if x==hi else .18,1-p))
        # Charcoal north wall with recessed ribbon windows and staggered balconies.
        if i:
            pane(-3.49,3.49,BACK+.026,z,h-.01,DARK,True)
            pane(-3.1,3.14,BACK+.059,z+.98,1.87,FRAME,True)
            for j in range(4):
                u=-3.05+1.55*j
                sill = .11 if j==2 and i>1 else 1.04
                pane(u,u+1.48,BACK+.095,z+sill,2.79-sill,room_window("688599",u,BACK,z),True)
                if m.detail:
                    box(u+.74,BACK+.12,z+sill,.045,.07,2.8-sill,SILVER)
            if i>1:
                c=.69+(i%2)*.41
                box(c,BACK+.84,z-.13,3.95,1.68,.18,FRAME)
                p=.38 if i%2 else .62
                ribbon(m,BACK+1.72,z,c-2,c+2,
                       (-.62 if i%2 else -.12,-.12 if i%2 else -.62,p),(1.1,1.1,p),True)
                for u in (c-1.95,c+1.95):
                    box(u,BACK+.85,z,.07,1.67,1.09,clear_glass("b3c1c9"))
                    if m.detail:
                        box(u,BACK+.85,z+1.06,.08,1.72,.06,EDGE)

    for y,z,d in [(FRONT,32.7,2.85),(-11.75,39.3,2.3)]:
        box(0,y+.06,z,6.99,.1,1.0,clear_glass("a1bac4"))
        box(0,y+.06,z+1,7,.11,.075,SILVER)
        for x in [-3.4,3.4]:
            box(x,y+d/2,z,.13,d,1.04,FRAME)
        if m.detail:
            for x in range(-3,4):
                box(x,y+.09,z,.043,.06,1,SILVER)
    for x in [-3.37,3.37]:
        box(x,FRONT-.06,3.89,.26,.17,28.8,SILVER)
        box(x,-1.56,43.9,.17,15.6,.38,FRAME)
        box(x,10.42,7.6,.17,8.3,.39,WALL)
    box(0,14.48,7.6,7,.22,.39,WALL)
    box(0,6.1,43.9,7,.23,.38,FRAME)
    box(-1.55,-2.63,43.9,2.62,4.17,1.62,"8e9189",top="afb4ac")
    box(-1.56,1.38,43.9,2.18,2.43,1.36,"88958f",top="aab6af")
    for y in [-3.57,-1.72]:
        m.column(-1.54,y,45.52,.81,.12,DARK,12)
        if m.detail:
            m.column(-1.54,y,45.64,.24,.08,FRAME)
            for i in range(-2,3):
                box(-1.54+i*.25,y,45.65,.04,1.15,.05,FRAME)
    if m.detail:
        for i in range(9):
            box(-1.95,-8.85,44.45+i*.19,2.13,.12,.07,DARK)
        box(1.7,-1,43.9,.57,9,.29,SILVER)
        for y in [-4,2,3]:
            box(1.7,y,44.19,.72,.68,.36,FRAME)
        for i in range(3):
            pane(-3+i*2.06,-1.15+i*2.06,14.65,4.41,1.9,glass("475d68"),True)
