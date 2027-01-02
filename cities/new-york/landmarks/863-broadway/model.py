"""863 Broadway. Sections run from the sidewalk back to the diagonal lot end."""
from art import brick, glass, metal, room_window, window

S = [(12.155,-6.793), (5.672,-4.908), (-5.324,-1.712),
     (-8.199,-.876), (-14.330,.906)]
N = [(13.390,-.524), (7.434,1.194), (-2.562,4.078),
     (-6.445,5.198), (-11.235,6.580)]
PLACE = dict(name="863 Broadway", at=[-73.99049101,40.73752158],
             group="building", angle=0, view=[12,-3.45,10.4,20.43,64,-64], frame=360,
             detail=52, replace=[[0,0,2,2]])

iron = metal("303038")
trim = metal("53525a")
stone = "a17559"
clay = brick("c67556")


def build(m):
    heights = [17.48,20.2,18.1,11.3]
    def face(a,b,base,top,paint):
        m.quad((*a,base), (*b,base), (*b,top), (*a,top), paint)

    for i,h in enumerate(heights):
        a,b,c,d = S[i],N[i],N[i+1],S[i+1]
        m.cap([a,b,c,d],h,["c7b39a","545359","817c76","636062"][i])
        for u,v in [(b,c),(d,a)]:
            face(u,v,0,h,brick("966451"))
            side = m.wall(u,v)
            side.box(side.length/2,h-.12,side.length,.14,.13,"918379",-.077)
        if i:
            low = heights[i-1]
            if low<h:
                face(a,b,low,h,metal("746e68"))
            else:
                face(b,a,h,low,brick("995f48"))
    face(N[-1],S[-1],0,11.3,brick("936353"))
    face(S[0],N[0],0,4.96,iron)
    face(S[0],N[0],4.96,17.48,clay)
    street(m,m.wall(S[0],N[0]))
    terraces(m)


def street(m,w):
    mid = w.length/2
    # Separate house entry, shop door and paired plate glass.
    for k,(x,width) in enumerate([(1,1.32),(2.54,1.26),(4.02,1.25),(5.35,1.25)]):
        sill = .56 if k>=2 else .35 if k==0 else .11
        pane = window("7c9093") if k==2 else glass("637883")
        w.panel(x,sill,width,3.39-sill,pane,.065)
        w.panel(x,3.49,width,.43,glass("60717b"),.065)
        if m.detail:
            w.box(x,3.37,width,.13,.11,trim,.085)
            if k<2:
                w.box(x,2.69,width,.12,.11,iron,.11)
                w.box(x+.47,1.03,.045,.09,.56,metal("bb9775"),.165)
            else:
                w.box(x,.09,width-.09,.09,.37,trim,.07)
                w.panel(x,.145,width-.2,.26,iron,.13)
    for x in [.17,1.78,6.18]:
        w.box(x,0,.24,.21,4.1,iron,.085)
        if m.detail:
            w.box(x,0,.3,.32,.31,trim,.14)
            w.box(x,3.78,.3,.31,.23,trim,.14)
    w.box(mid,3.99,6.35,.25,.88,iron,.1)
    w.box(mid,4.86,6.36,.44,.16,trim,.18)
    if m.detail:
        for z in (4.06,4.76,5.03):
            w.box(mid,z,6.34,.33,.055,iron,.16)

    for floor,(z,h) in enumerate([(5.42,3.47),(10.21,2.46),(14.26,2.21)]):
        for j,x in enumerate([mid-2.12,mid,mid+2.12]):
            tint = room_window(["7996a4","96a8ab","647f90"][(floor+j)%3],*w.pt(x,z))
            w.panel(x,z,1.16,h,"483637",.034)
            w.panel(x,z+.10,.98,h-.19,tint,.074)
            w.box(x,z-.085,1.24,.24,.11,stone,.083)
            w.box(x,z+h,1.33,.19,.13,stone,.06)
            w.panel(x,z+h*.5-.033,1.04,.066,iron,.119)
            if m.detail:
                for dx in (-.533,.533):
                    w.box(x+dx,z,.068,.12,h,iron,.066)
                w.box(x,z+h+.125,1.43,.3,.062,"c39975",.087)
                w.box(x,z+h-.045,1.2,.16,.055,"694836",.06)
                w.panel(x,z+.085,.99,.05,trim,.112)

    # Three recessed frieze panels between paired corbels.
    w.box(mid,16.75,6.35,.25,.87,iron,.09)
    for z,d,h,t in [(16.67,.26,.09,trim),(16.82,.32,.08,trim),
                    (17.5,.49,.16,trim),(17.66,.68,.13,iron),(17.79,.75,.09,trim)]:
        w.box(mid,z,6.36,d,h,t,d/2-.016)
    for x in [.23,2.13,4.25,6.14]:
        for dx in ((-.115,.115) if .3<x<6 else (0,)):
            u=x+dx
            w.box(u,16.77,.16,.36,.77,iron,.29)
            if m.detail:
                for z,r,out in [(16.84,.09,.46),(17.36,.15,.53)]:
                    m.beam(w.pt(u-.094,z,out),w.pt(u+.094,z,out),r,trim,8)
                w.box(u,16.97,.09,.08,.36,trim,.47)
    w.box(mid,17.48,6.34,.16,.40,iron,-.095)


def terraces(m):
    loft=m.wall(S[1],N[1])
    for x in (1.18,3.16,5.14):
        loft.panel(x,17.56,1.82,2.31,iron,.04)
        loft.panel(x,17.62,1.64,2.16,room_window("546774",*loft.pt(x,17.62)),.08)
        if m.detail:
            loft.panel(x,17.62,.065,2.16,trim,.12)
    rear=m.wall(N[3],S[3])
    for z in [12.03,15.14]:
        for x in (1.36,3.18,5):
            rear.panel(x,z,1.12,2.1,iron,.04)
            rear.panel(x,z+.09,.96,1.91,room_window("657886",*rear.pt(x,z)),.08)
    for i,h in [(0,17.48),(2,18.1),(3,11.3)]:
        for a,b in [(N[i],N[i+1]),(S[i+1],S[i])]:
            edge=m.wall(a,b)
            edge.box(edge.length/2,h,edge.length-.08,.13,.33,"a79381",-.095)
    # Small service clusters in the roof steps, separate from the high membrane.
    for x,y,z in [(-6.47,.58,18.1),(-6.1,1.86,18.1),(-10.2,3.13,11.3),
                  (-11.7,2.14,11.3),(9.41,-.55,17.48)]:
        m.box(x,y,z,1.23,1.03,.68,metal("b0aca2"),-.282)
        m.column(x,y,z+.68,.39,.055,iron,10)
        if m.detail:
            m.column(x,y,z+.735,.13,.04,trim,8)
            for dy in (-.17,0,.17):
                m.box(x,y+dy,z+.75,.66,.028,.032,"838685")
    m.box(10.53,-3.24,17.48,1.53,1.81,.20,"645655",-.282)
    m.box(11.73,-1.82,17.48,.66,1.75,.51,"dfd2bb",-.282)
    if m.detail:
        for i in range(1,11):
            loft.box(3.13+i*.04,17.484,5.91,.027,.028,"9e917f",i*.52)
        for x,y in [(8.54,-3.52),(-10.83,1.15),(-9.4,2.16)]:
            z=17.48 if x>0 else 11.3
            m.column(x,y,z,.19,.81,trim,8)
            m.column(x,y,z+.81,.26,.12,"aaa499",8)
