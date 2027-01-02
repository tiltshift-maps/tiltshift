"""NYU Languages and Literature Building, University Place at East Eighth."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="NYU Languages and Literature Building",
             at=[-73.99473231, 40.73129696], angle=-32.74,
             group="building", replace=[[0, 0, 4, 4]],
             view=[-2, 2, 14.8, 18.92, 42, 151])

# Rotated city survey, retaining the dogleg behind the south end.
NW, SW = (-11.986, 18.927), (-11.976, -18.493)
NE, SE = (11.628, 18.931), (14.233, -18.489)
plan = [SW, SE, (14.232, -13.902), (11.636, -13.902), NE, NW]
stone = ashlar("dbceb6")
buff = brick("bfa688")
edge, shade = "eee0c5", "ac9477"
bronze, patina = metal("354945"), metal("638a7b")
iron = metal("303736")
tar = "847972"


def peak(m, w, z, span, rise, face, lip):
    c = w.length/2
    for d in (.04, .47):
        a, b = w.pt(c-span/2,z,d), w.pt(c+span/2,z,d)
        apex = w.pt(c,z+rise,d)
        m.tri(a,b,apex,face)
    for sign in (-1,1):
        foot = c+sign*span/2
        m.quad(w.pt(foot,z,.04),w.pt(foot,z,.47),
               w.pt(c,z+rise,.47),w.pt(c,z+rise,.04),face)
        m.beam(w.pt(foot,z,.49),w.pt(c,z+rise,.49),.17,lip,6)
        if m.detail:
            m.beam(w.pt(foot,z+.13,.35),w.pt(c,z+rise+.13,.35),.09,lip,5)
    m.tri(w.pt(c-span*.32,z+.08,.49),w.pt(c+span*.32,z+.08,.49),
          w.pt(c,z+rise*.72,.49),shade if face==stone else buff)


def portal(m, w):
    c = w.length/2
    w.box(c,0,4.12,.34,5.03,shade,.09)
    w.box(c,.08,3.85,.29,4.83,edge,.16)
    w.panel(c,.13,3.04,4.18,iron,.33)
    for i in (-1,1):
        w.panel(c+i*.59,.48,.95,2.42,glass("486068"),.36)
        w.panel(c+i*1.34,.3,.21,3.8,glass("657478"),.36)
        w.box(c+i*2.1,4.24,.36,.52,.91,stone,.16)
    w.panel(c,3.23,2.36,.85,glass("56666b"),.36)
    w.box(c,5.02,4.72,.7,.32,stone,.22)
    w.box(c,5.34,5,.81,.14,edge,.26)
    for dx in (-2.55,0,2.55):
        w.arch(c+dx,5.94,.92,2.36,shade,.09)
        w.panel(c+dx,5.98,.79,1.76,stone,.12)
        w.box(c+dx,5.78,1.12,.26,.18,edge,.09)
    peak(m,w,9.89,6.4,1.13,stone,edge)


def street(m,w,long):
    c = w.length/2
    # Each tuple describes a separate opening or group behind one stone sill.
    banks = [(-14.2,3),(-8.16,3),(-3.42,1),(-1.14,1),
             (1.14,1),(3.42,1),(8.16,3),(14.2,3)] if long else [
                 (-8.55,2),(-4.17,1),(0,1),(4.17,1),(8.55,2)]
    for z,h,d,paint in [(9.31,.34,.43,shade),(9.65,.25,.84,stone),
                        (21.88,.32,.38,shade),(22.2,.16,.53,edge),
                        (26.22,.32,.54,stone),(26.54,.53,.86,bronze),
                        (27.07,.33,1.32,patina)]:
        w.box(c,z,w.length,d,h,paint)
    if m.detail:
        for i in range(round(w.length/.42)):
            w.box((i+.5)*.42,21.91,.22,.19,.21,stone,.177)
        for z,depth in [(9.2,.28),(26.8,.98),(27.23,1.41)]:
            w.box(c,z,w.length,depth,.082,edge if z<10 else patina)
    peak(m,w,27.31,12.4 if long else 11.1,2.37,bronze,patina)
    for dx,n in banks:
        s = c+dx
        pitch = 1.72 if long else 2.08
        width = 1.19 if long else (1.38 if n==2 else 1.72)
        total = width+(n-1)*pitch
        center = abs(dx)<4.5
        if not (long and abs(dx)<2):
            door = long and dx>12
            wide = total+.24 if n>1 else (1.65 if long else 2.55)
            base = .06 if door or not long else .72
            w.panel(s,base,wide,4.38-base,iron,.055)
            count = 5 if n==3 else 4 if n==2 else 2
            bay = wide/count
            for i in range(count):
                x = s+bay*(i+.5-count/2)
                w.panel(x,base+.14,bay-.096,4.1-base,
                        room_window("455960",*w.pt(x,base)),.093)
            w.panel(s,3.27,wide,.136,iron,.118)
            if door:
                w.panel(s,4.44,wide,.68,stone,.06)
        for floor,(z,h) in enumerate([(5.6,2.88),(10.14,3.23),(14.33,3.01),
                                      (18.5,2.95),(22.69,3.17)]):
            niche = long and abs(dx)<2 and floor==0
            col = center and floor==4
            for j in range(n):
                x = s+pitch*(j-(n-1)/2)
                ht = 2.16 if niche else h
                pane = room_window(("627987","516776","70818a")[(floor+j)%3],*w.pt(x,z))
                w.panel(x,z,width,ht,pane,.086)
                if m.detail:
                    w.panel(x,z-.11,width+.24,ht+.21,shade,.029)
                    w.panel(x,z-.035,width+.1,ht+.08,iron,.055)
                    w.panel(x,z+ht*(.73 if floor==4 else .51),width,.092,iron,.12)
                    if not long and n==1:
                        w.panel(x,z,.083,ht,iron,.12)
                if niche:
                    w.panel(x,z+ht+.08,width,.59,shade,.057)
                if col:
                    for side in (-1,1):
                        t = x+side*(width/2+.15)
                        w.box(t,22.41,.236,.34,3.59,stone,.103)
                        w.box(t,25.68,.46,.46,.26,edge,.165)
                        if m.detail:
                            w.box(t,22.42,.39,.4,.26,edge,.16)
                            w.panel(t,22.72,.06,2.92,shade,.29)
            if m.detail or floor in (0,4):
                w.box(s,z-.16,total+.33,.31,.14,edge,.063)
            if floor in (0,4):
                w.box(s,z+h+.1,total+.38,.26,.16,stone,.048)
    if long:
        portal(m,w)


def build(m):
    m.prism(plan,0,9.76,stone,cap=False)
    # The light well bottoms out on the second-storey roof.
    upper = plan[:4]+[(11.634,-2.37),(8.62,-2.37),(8.62,1.87),(11.633,1.87)]+plan[4:]
    m.prism(plan,9.76,10.4,buff,cap=tar)
    m.prism(upper,10.4,27.4,buff,cap=tar)
    street(m,m.wall(NW,SW),True)
    street(m,m.wall(NE,NW),False)
    for a,b in [(upper[3],upper[4]),(upper[7],NE)]:
        w = m.wall(a,b)
        for s in (2.2,4.1,7.02,8.92):
            for z in (14.34,18.51,22.7):
                w.panel(s,z,1.04,2.56,room_window("5b686f",*w.pt(s,z)))
                if m.detail:
                    w.panel(s,z+1.29,1.04,.09,iron,.075)
                    w.box(s,z-.14,1.29,.2,.14,stone,.05)
    # Surveyed rooftop projections, registered to the shared lot edges.
    for x,y,w,d,h in [(-.8,-7.31,17.58,6.61,31.6),(.11,-14.02,5.64,6.78,30.2),
                      (9.43,-16.56,9.04,3.8,32.3),(-1.61,-.08,5.55,4.31,30.4)]:
        m.box(x,y,27.4,w,d,h-27.62,brick("95735e"),top="cdc3ae")
        m.box(x,y,h-.22,w+.06,d+.06,.22,metal("afa99b"),top="d5cab7")
        if m.detail:
            m.box(x,y+d/2,h-2,w*.65,.09,1.25,bronze)
    m.box(-2,11.91,27.4,18.6,13.24,.18,"d4c7aa")
    m.box(2,9.24,27.58,4.77,4.18,.27,shade,top="bdb6a1")
    m.box(-1.6,-.08,30.4,3.33,2.31,.26,bronze,top="799091")
    for i in range(8):
        y = 3.5+i*1.9
        m.box(10.05,y,27.4,1.25,1.41,.78,"a69d8e",top="645f57")
        if m.detail:
            m.column(10.05,y,28.18,.47,.08,bronze,8)
