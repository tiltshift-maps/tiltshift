"""Broome frontage runs along local X, with the low rear court at upper left."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="492–494 Broome Street", group="building",
             at=[-74.00247468, 40.72332073], angle=-32.676601,
             view=[0,-6.8,12.1,19.73,41,45], replace=[[0,0,4,5]])

F = -11.375
iron = metal("51403c")
edge = metal("856456")
shade = "312c30"
rose = ashlar("b47660")
cream = "e6d7be"
wall = brick("aa8b70")
zinc = metal("807e78")


def build(m):
    # City survey corners, including the slight shear along the lot.
    a,b,c,d = (-6.109,F),(6.114,F),(6.109,11.375),(-6.114,11.375)
    e,f,g = (-6.113,7.79),(-.14,7.79),(-.14,11.375)
    m.prism([a,b,c,d],0,10.2,wall,cap=False)
    m.cap([e,f,g,d],10.2,"867e73")
    m.prism([a,b,c,g,f,e],10.2,24.4,wall,cap="dedcd0")

    def box(x,y,z,w,t,h,p):
        assert min(w,t,h) > .019
        m.box(x,y,z,w,t,h,p)

    def relief(x,z,w,h,out,p,base=-.04):
        box(x,F-(base+out)/2,z,w,out-base,h,p)

    def panel(x,z,w,h,out,p):
        assert min(w,h)>.019
        l,r,y=x-w/2,x+w/2,F-out
        m.quad((l,y,z),(r,y,z),(r,y,z+h),(l,y,z+h),p)

    # Rear light court is open above the two-storey extension.
    for i in range(4):
        for x in [-5,-3.15,-1.3]:
            z=10.8+i*3.34
            box(x,7.81,z,1.04,.12,2.14,room_window("51606a",x,7.79,z))
            if m.detail:
                box(x,7.87,z-.1,1.23,.22,.13,"907364")
                box(x,7.9,z+1,1.06,.08,.06,iron)
    # Salvaged brick flank, with a red return and restrained horizontal courses.
    if m.detail:
        box(-6.088,F+.28,10.2,.12,.56,14.19,brick("a34e3a"))
        for z in [13.3,16.8,20.4,23.2]:
            box(-6.105,-1.75,z,.09,19.12,.12,"94755c")

    # A narrow pair on either side of four wider lights.
    breaks=[-5.16,-4.07,-2.96,-1.48,0,1.48,2.96,4.07,5.16]
    for floor,(sill,head) in enumerate([(5.06,8.47),(9.54,12.24),(13.05,15.75),
                                         (16.56,19.26),(20.42,23.12)]):
        relief(0,sill-.06,10.46,head-sill+.15,.055,shade)
        for i,(u,v) in enumerate(zip(breaks,breaks[1:])):
            x=(u+v)/2
            w=v-u-(.26 if i in (1,2,5,6) else .19)
            p=room_window(["506473","647985","415565","768895"][(i*3+floor)%4],x,F,sill)
            spring=head-w/2 if floor==4 else head
            panel(x,sill,w,spring-sill,.083,p)
            if floor==4:
                n=10 if m.detail else 6
                for j in range(n):
                    def pt(k,r,out):
                        return (x+r*cos(k*pi/n),F-out,spring+r*sin(k*pi/n))
                    r=w/2
                    m.tri((x,F-.083,spring),pt(j,r,.083),pt(j+1,r,.083),p)
                    m.quad(pt(j,r,.14),pt(j,r+.08,.14),pt(j+1,r+.08,.14),pt(j+1,r,.14),edge)
                    if m.detail:
                        m.quad(pt(j,r,.14),pt(j+1,r,.14),pt(j+1,r,.05),pt(j,r,.05),iron)
            if m.detail:
                panel(x,sill+(head-sill)*.49,w+.05,.066,.118,shade)
                for sign in [-1,1]:
                    panel(x+sign*w/2,sill,.054,spring-sill,.105,iron)
                if (floor,i) in [(0,1),(1,0),(1,5),(2,1),(4,1)]:
                    relief(x,sill,.66,.38,.51,"c7c1ae",.025)
                    panel(x,sill+.055,.51,.25,.535,zinc)
        for j,x in enumerate(breaks[1:-1],1):
            main=j in (2,6)
            relief(x,sill-.09,.32 if main else .155,head-sill+.18,.235 if main else .17,iron)
            if m.detail:
                if main:
                    for k in [-.098,0,.098]:
                        relief(x+k,sill+.08,.045,head-sill-.21,.278,edge,.205)
                elif 0<floor<4:
                    relief(x,head-.15,.27,.17,.213,edge,.09)
                    relief(x,sill,.218,.39,.205,"634c42",.1)
        if floor in (1,2):
            for u,v in zip([-5.17,-2.96,-1.48,0,1.48,2.96],[-2.96,-1.48,0,1.48,2.96,5.17]):
                panel((u+v)/2,head+.1,v-u-.14,.57,.064,brick("8e7563"))
            for x in breaks[2:7]:
                relief(x,head+.04,.26 if abs(x)>2 else .13,.74,.182,iron)
        relief(0,sill-.135,10.48,.14,.29,iron)
        relief(0,head-.02,10.41,.155,.21,iron)
    for z,h,out,p in [(8.64,.62,.15,"94634f"),(9.23,.18,.41,iron),
                      (19.42,.6,.19,edge),(20.02,.2,.43,iron),(20.22,.08,.50,edge),
                      (23.26,.18,.28,edge),(23.44,.94,.095,"baa59a")]:
        relief(0,z,10.48,h,out,p)
    if m.detail:
        for j in range(34):
            x=(j-16.5)*.3
            relief(x,19.52,.205,.22,.26,iron,.165)
            relief(x,19.88,.125,.15,.32,"684e40",.14)
            relief(x,9.09,.12,.145,.25,iron,.115)

    # Paired rows of projecting bosses lead up to the two crown finials.
    for side in [-1,1]:
        x=side*5.63
        relief(x,0,.94,9.38,.32,rose)
        relief(x,9.38,.91,15.66,.355,"765749",-.38)
        if m.detail:
            for j in range(16):
                panel(x,.32+j*.56,.94,.038,.344,"654136")
            for k in [-.36,0,.36]:
                relief(x+k,9.49,.089,15.5,.414,edge,.28)
        for k in [-.2,.2]:
            for j in range(19 if m.detail else 10):
                z=10.14+j*(.81 if m.detail else 1.62)
                m.beam((x+k,F-.32,z),(x+k,F-.555,z),.164,iron,6 if m.detail else 4,.087)
        m.column(x,F,25.04,.375,.32,iron,8,.19)
        m.column(x,F,25.36,.19,.37,edge,8,.32)
        m.column(x,F,25.73,.32,.16,iron,8,.22)

    # Cream shop posts, recessed sash doors, raised entry and a flush service bay.
    posts=[-5.12,-3.05,-1.54,-.02,1.47,3,5.12]
    for x in posts:
        relief(x,0,.18,4.91,.305,cream)
    for j,(l,r) in enumerate(zip(posts,posts[1:])):
        x=(l+r)/2
        w=r-l-.18
        relief(x,3.51,w,1.4,.186,"c38f77")
        relief(x,0,w,3.51,.08,shade)
        panel(x,.81,w-.12,2.57,.107,room_window("435257",x,F,.81))
        if j in (3,5):
            relief(x,2.49,w,.125,.223,iron)
            if m.detail:
                relief(x+.35,1.28,.055,.55,.25,cream,.065)
        else:
            relief(x,0,w,.79,.18,"a98f76")
        if m.detail:
            for z in [3.63,4.74]:
                panel(x,z,w-.15,.055,.207,"8e5846")
            for dx in [-1,1]:
                panel(x+dx*(w/2-.1),3.67,.047,1.07,.209,"8e5846")
            if j==5:
                for k in range(-5,6):
                    panel(x+k*.15,2.63,.032,.79,.132,zinc)
        if j<3:
            y=F-(.96 if j==2 else 1.46)
            z=2.94 if j==2 else 2.54
            m.quad((l+.05,y,z),(r-.05,y,z),(r-.05,F-.07,3.42),(l+.05,F-.07,3.42),"554943")
            m.quad((l+.05,y,z-.22),(r-.05,y,z-.22),(r-.05,y,z),(l+.05,y,z),"423836")
    relief(0,3.41,10.31,.12,.338,cream)
    relief(0,4.87,10.37,.085,.349,cream)
    for j in range(3):
        relief(1.39,j*.158,2.86,.158,1.16-j*.31,"917969")
    for x in [.06,2.72]:
        m.beam((x,F-.99,.15),(x,F-.99,.94),.036,iron)
        m.beam((x,F-.99,.94),(x,F-.06,1.39),.043,iron)

    # Pale membrane, low curbs, small front hatch and rear plant cluster.
    for x in [-5.97,5.97]:
        box(x,-1.8 if x<0 else 0,24.4,.24,19.1 if x<0 else 22.7,.26,"bdaFA0")
    box(0,F+.15,24.4,12.21,.3,.12,zinc)
    box(-3.13,7.62,24.4,5.89,.24,.28,zinc)
    box(2.99,11.19,24.4,6.16,.26,.28,zinc)
    box(4.98,-9.93,24.4,1.61,2.28,1.05,"baad99")
    box(4.98,-9.93,25.45,1.74,2.4,.12,zinc)
    for x,y,w,t in [(4.91,-4.5,1.12,2.66),(-3.9,6.34,1.39,1.51),
                    (1.22,9.2,1.56,1.4),(3.2,9.2,1.59,1.4),(4.95,9.2,1.33,1.4)]:
        box(x,y,24.4,w,t,.52,"a9a49b")
        box(x,y,24.92,w-.16,t-.16,.09,zinc)
        if m.detail:
            m.column(x,y,25.01,.37,.08,shade,10)
            m.column(x,y,25.09,.13,.04,"b4afa5",8)
    for x,y in [(-1,-6),(2.5,3),(-2,5)]:
        m.column(x,y,24.4,.21,.32,zinc,8)
