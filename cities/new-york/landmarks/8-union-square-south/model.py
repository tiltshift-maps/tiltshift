"""University Place and East 14th Street. Local north faces the square."""
from art import glass, metal, room_window, clear_glass

PLACE = dict(name="8 Union Square South", at=[-73.99207728, 40.73504475],
             angle=-29.8, group="building", view=[0,0,28,19.05,59,-101],
             detail=55, replace=[[0,0,3,3]])

stone = "eeeae1"
joint = "c6c4bf"
sash = metal("98aab5")
shadow = "344452"
deck = "978f83"
roof = "62676a"


def lights(w, start, end, z, h, count, fine, punched=False):
    """Group operable lights and fixed panes into room-width units."""
    step = (end-start)/count
    mid = (start+end)/2
    w.panel(mid,z,end-start,h,shadow,.045)
    for j in range(count):
        x = start + (j+.5)*step
        tint = room_window("36576c" if punched else "406984", *w.pt(x,z))
        w.panel(x,z+.09,step-.12,h-.18,tint,.095)
        if fine:
            w.panel(x,z+.06,.056,h-.12,sash,.14)
            if j:
                w.panel(x-step/2,z,.08,h,sash,.14)
    if fine:
        if not punched:
            w.panel(mid,z+.54,end-start,.065,sash,.15)
            w.panel(mid,z+h-.12,end-start,.08,sash,.15)
        else:
            w.box(mid,z-.025,end-start+.12,.18,.08,joint,.07)


def railing(w, left, right, z, fine, out=0):
    mid = (left+right)/2
    w.panel(mid,z,right-left,1.01,clear_glass("7aa5b5"),out)
    w.box(mid,z+1,right-left,.075,.075,sash,out)
    if fine:
        n = int((right-left)/1.35)+1
        for i in range(n+1):
            w.box(left+(right-left)*i/n,z,.06,.07,1.02,sash,out)


def build(m):
    fine = m.detail
    plan = [(-5.47,-16.34),(4.89,-16.11),(6.56,15.22),(-5.98,15.23)]
    s,e,n,w = m.walls(plan)
    m.prism(plan,0,6.4,"676f74",cap=False)
    m.prism(plan,6.4,38.2,stone,cap=deck)
    # Close only the low party joint to the two registered southern roofs.
    for a,b,y1,y2,h in [(-5.45,.24,-17.10,-16.94,24.65),
                         (.24,4.84,-16.94,-16.85,20.65)]:
        m.prism([(a,y1),(b,y2),(b,-16.10),(a,-16.10)],0,h,"adaaa3",cap=roof)

    for face,start,count in [(e,9.0,9),(n,.12,5)]:
        length = face.length
        lights(face,start,length-.2,.16,4.04,count,fine)
        face.box((start+length)/2,4.16,length-start,.26,1.15,"a63f39",.1)
        face.box(length/2,5.31,length,.23,1.06,shadow,.08)
        if fine:
            for i in range(5):
                face.box(length/2,5.4+i*.2,length,.36,.065,sash,.14)
            for i in range(count+1):
                face.box(start+i*(length-start-.2)/count,.04,.19,.3,4.13,"919696",.13)
    # Doorman entrance towards the south end, separate from the corner store.
    lights(e,1,6.55,.09,3.65,3,fine)
    e.box(3.8,3.69,6.55,2.15,.24,metal("505e68"),1)
    e.panel(7.8,.2,1.55,3.46,shadow,.08)
    for face,x in [(e,3.8),(n,3.67)]:
        face.panel(x,.12,2.32,3.16,glass("293e4b"),.19)
        for d in [-1.15,0,1.15]:
            face.box(x+d,.1,.09,.13,3.2,sash,.23)

    for i in range(9):
        z = 6.95+3.43*i
        # Interlocking panel edges alternate at the two curtain wall stacks.
        jog = .51*(i%2)
        for face,x in [(e,2.67),(e,7.62),(e,19.42),(n,10.23)]:
            lights(face,x-1.23,x+1.23,z+.62,1.99,1,fine,True)
        for face,l,r,c in [(e,10.32-jog,16.04,3),(e,22.67-jog,e.length,4),
                           (n,0,7.22+jog,3)]:
            lights(face,l,r,z,3.15,c,fine)
            face.panel((l+r)/2,z-.19,r-l,.21,sash,.08)
            if fine:
                face.box(l+.04,z,.12,.18,3.16,sash,.09)
                face.box(r-.04,z,.12,.18,3.16,sash,.09)
        if fine:
            for face in [e,n,w,s]:
                for dz in [.29,2.93]:
                    face.panel(face.length/2,z+dz,face.length,.033,joint,.019)
        if i>=2:
            for x in [3.7,7.3,24.5,28.3]:
                lights(w,x-.84,x+.84,z+.58,2.07,1,fine,True)
        if i>=5:
            lights(s,6.1,9.16,z+.57,2.1,2,fine,True)

    # Each successive survey terrace shares its western spine with the next.
    upper = [(-5.47,-16.34),(.26,-16.16),(1.30,10.53),(-5.9,10.43)]
    ribbon = [upper[0],upper[1],(.57,-7.82),(-.49,-7.86),(-.09,9.30),(-5.88,9.22)]
    plant = ribbon[:3]+[(-1.69,-7.90),(-1.24,4.53),(-5.81,4.44)]
    m.prism(upper,38.2,49.2,stone,cap=deck)
    m.prism(ribbon,49.2,53.4,stone,cap=roof)
    m.prism(plant,53.4,56.8,"d9d7d2",cap=roof)
    core = [(-5.55,-11.61),(-3.10,-11.59),(-3.28,-2.11),(-5.7,-2.13)]
    m.prism(core,56.8,60.1,"b3b4b1",cap="525b5e" if not fine else "798284")
    a,b,c,d = m.walls(upper)
    for i in range(3):
        z = 38.52+3.48*i
        lights(b,15.3,b.length,z,3.22,5,fine)
        lights(c,0,6.18,z,3.22,3,fine)
        lights(b,10.28,13.25,z,3.2,2,fine)
        lights(b,1.09,5.53,z,3.14,2,fine)
        lights(a,.8,4.55,z+.35,2.48,2,fine)
        for x in [4.4,9.1,22.8]:
            lights(d,x-1.27,x+1.27,z+.36,2.42,1,fine,True)
        if i:
            x = 21.32 if i==2 else 19.54
            b.box(x,z-.1,5.12,1.49,.17,sash,.73)
            railing(b,x-2.53,x+2.53,z+.07,fine,1.44)
            for side in [-2.53,2.53]:
                rail = m.wall(b.xy(x+side),b.xy(x+side,1.44))
                railing(rail,0,1.44,z+.07,fine)
    for face in (e,n):
        face.box(face.length/2,38.2,face.length,.21,.22,stone,-.11)
    for face in m.walls(ribbon)[3:5]:
        lights(face,.09,face.length-.73,50.63,1.23,round(face.length/2),fine)
    # South return with the dark rectangular opening above the duplex.
    m.walls(ribbon)[1].panel(3.28,49.81,4,2.64,shadow,.05)
    screen = [(-5.86,5.27),(-.42,5.35),(-.35,9.23),(-5.86,9.16)]
    m.prism(screen,53.4,56.73,metal("81898d"),cap="555f62")
    m.box(-3.16,7.21,56.73,2.9,2.8,.31,"9aa3a2")
    m.column(-3.16,7.21,57.04,1.17,.19,shadow,12)
    if fine:
        for face in m.walls(screen):
            for j in range(13):
                face.panel(face.length/2,53.58+.24*j,face.length,.065,shadow,.04)
        for y in [-1.2,1.2,3.3]:
            m.box(-3.47,y,56.8,1.7,1.55,.72,"929899")
            m.column(-3.47,y,57.52,.55,.12,shadow,10)
        for y in [-13.1,-14.6]:
            m.box(-3.84,y,56.8,1.8,.86,.59,"c4c3bd")
