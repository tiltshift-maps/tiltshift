"""Grove House. Local positive Y runs back from Grove toward the garden."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Grove House · 22 Grove Street", group="building",
             at=[-74.00513438, 40.73235827], angle=-156.70558,
             replace=[[0, 0, 1.4, 1.4]], frame=320, view=[-.45, -12.5, 8.8, 20.48, 32, 167])

PLAN = [(-7.130,-12.503), (6.192,-12.503), (6.194,10.654),
        (4.056,10.654), (4.056,12.724), (-7.189,12.724),
        (-7.189,4.012), (-2.823,4.012), (-2.824,-4.568), (-7.129,-4.568)]
BUFF = brick("c69d70")
BROWN = "80523e"
SASH = metal("e9dfca")
IRON = metal("c3bfad")
LIME = ashlar("b69882")
GREEN = metal("345b56")


def opening(m, wall, s, z, width, count, street):
    h = 1.78 if street else 1.59
    step = width / count
    assert step > .22 and h > .25
    pane = room_window(("455866", "536874", "364855")[int(s+z) % 3], *wall.pt(s,z))
    wall.panel(s,z-.08,width+.16,h+.18,BROWN,.028)
    wall.panel(s,z,width,h,SASH,.052)
    if m.detail:
        for j in range(count):
            x = s+(j-(count-1)/2)*step
            wall.panel(x,z+.06,step-.12,h-.12,pane,.078)
            wall.panel(x,z+.88,step-.1,.055,SASH,.10)
            if street:
                for d in (-1,1):
                    wall.panel(x+d*step*.143,z+.9,.027,h-.96,SASH,.11)
                wall.panel(x,z+1.32,step-.1,.03,SASH,.12)
    else:
        wall.panel(s,z+.06,width-.12,h-.12,pane,.078)
        for j in range(1,count):
            wall.panel(s-width/2+j*step,z,.095,h,SASH,.11)
    if street or m.detail:
        wall.box(s,z-.135,width+.24,.23,.115,BROWN,.085)
    if street and m.detail:
        wall.box(s,z+h+.025,width+.25,.18,.105,"976447",.059)
        for i in range(-count*2,count*2+1):
            wall.panel(s+i*width/(4*count+1),z+h+.14,.033,.16,"976b50",.04)


def escape(m, f):
    # The flights all climb left. Keep the top and end rails even at distance.
    for k in range(5):
        z = 3.82+3.08*k
        f.box(8.18,z,4.94,1.17,.115,IRON,.56)
        f.box(8.18,z+1.04,4.96,.083,.075,IRON,1.10)
        n = 26 if m.detail else 6
        for j in range(n+1):
            f.box(5.74+4.88*j/n,z+.115,.05,.05,.925,IRON,1.10)
        for x in (5.74,10.62):
            f.box(x,z+1.04,.068,1.06,.075,IRON,.53)
            if m.detail:
                for i in range(1,6):
                    f.box(x,z+.115,.04,.04,.925,IRON,i*.18)
                m.beam(f.pt(x,z-.61),f.pt(x,z,1),.048,IRON,4)
        if k == 4:
            break
        for out in (.31,.92):
            m.beam(f.pt(9.24,z+.09,out),f.pt(7.04,z+3.13,out),.065,IRON,4)
        if m.detail:
            for i in range(1,13):
                f.box(9.24-2.2*i/13,z+.06+3.04*i/13,.22,.68,.055,IRON,.615)
        else:
            for i in (3,6,9):
                f.box(9.24-2.2*i/13,z+.06+3.04*i/13,.15,.68,.07,IRON,.615)


def portal(m, f):
    s = 4.85
    f.box(s,0,2.5,.7,.16,"bcb3a6",.33)
    f.box(s,.16,1.57,.17,2.69,GREEN,.067)
    f.panel(s,.45,1.32,1.87,glass("263737"),.17)
    f.panel(s,2.43,1.32,.33,glass("805b39"),.17)
    f.box(s,2.85,2.44,.34,.55,LIME,.15)
    for sign in (-1,1):
        x = s+sign*1.00
        f.box(x,.16,.45,.38,2.69,LIME,.18)
        if m.detail:
            f.box(x-sign*.18,.16,.11,.15,2.73,"cfb5a0",.405)
            f.panel(s+sign*.47,.45,.048,1.87,GREEN,.195)
            f.box(x,2.46,.31,.083,.32,"c7ab96",.391)
            f.box(x,2.55,.14,.07,.14,"997968",.46)
    if m.detail:
        f.box(s,.19,1.27,.05,.2,metal("b29255"),.174)
        f.box(s,2.82,.59,.13,.7,"b19279",.38)
        for i in range(3):
            f.box(s+(i-1)*.13,2.9,.072,.065,.45-.09*abs(i-1),GREEN,.461)


def build(m):
    m.prism(PLAN,0,19.47,BUFF,cap="cdc6b5")
    walls = list(m.walls(PLAN))
    f = walls[0]
    # Buff street brick with brown patterned end piers and raised shoulders.
    for s in (1.22,11.94):
        f.box(s,19.47,2.31,.38,.62,BUFF,-.19)
        f.box(s,20.09,2.34,.43,.095,"b4a087",-.18)
        for dx in (-.25,.25):
            f.panel(s+dx,18.43,.21,1.62,BROWN,.045)
    f.box(6.58,19.47,8.45,.31,.19,"b19b7f",-.14)
    f.box(6.65,.02,13.19,.12,.39,"99816e",.048)
    portal(m,f)
    for k in range(6):
        z = 1.04+3.08*k
        for s,w,n in ((2.01,2.94,3),(4.85,.88,1),(8.18,3.75,3),(11.94,.92,1)):
            if k or s != 4.85:
                opening(m,f,s,z,w,n,True)
        if k:
            f.panel(11.94,z-.99,.53,.59,BROWN,.03)
            if m.detail:
                f.panel(11.94,z-.91,.37,.43,"a47a56",.063)
                if k in (1,3,5):
                    f.box(4.85,z+.04,.71,.48,.41,"b6b4a9",.229)
                    f.panel(4.85,z+.11,.58,.24,"555859",.48)
        # Glazing returns in the court, garden elevation and Bedford light slots.
        for i,centres in ((4,(1.1,3.1,5.3,7.7,9.9)), (5,(1.55,4,6.45)),
                          (6,(1.22,3.04)), (7,(1.16,3.23,5.36,7.41)),
                          (8,(1.16,3.04)), (1,(7.96,14.13,16.33))):
            for x in centres:
                opening(m,walls[i],x,z,1.08,1,False)
    escape(m,f)
    for i,w in enumerate(walls[1:],1):
        if i != 9:
            w.box(w.length/2,19.47,w.length,.16,.24,"af9981",-.08)
    # Pale membrane with a core near the west side and dark elongated curbs.
    m.box(4.04,-2.25,19.47,3.31,4.78,2.28,brick("96735d"))
    m.box(4.04,-2.25,21.75,3.48,4.94,.16,"716f67")
    for x,y,d in ((-3.42,-10.21,2.78),(-.78,-7.34,3.52),
                  (-5.49,8.87,3.62),(-.62,5.36,1.55)):
        m.box(x,y,19.47,1.12,d,.32,"958775")
        m.box(x,y,19.79,.94,d-.17,.13,glass("53585b"))
        if m.detail:
            for j in (-1,0,1):
                m.box(x,y+j*d*.24,19.92,1,.055,.035,IRON)
