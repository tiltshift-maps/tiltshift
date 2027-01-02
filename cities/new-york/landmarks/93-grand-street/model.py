"""93 Grand. Local +Y runs from the shop toward the low rear roof."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="93 Grand Street", group="building",
             at=[-74.00210231, 40.72137906], angle=147.145,
             replace=[[0, 0, 2, 3]], frame=320, view=[0, -10.45, 8.65, 21.5, 34, -155])

F = -11.161
iron = metal("53555a")
rail = metal("53565b")
ivory = "efe5d4"
stone = "d0bda7"
shadow = "948579"
sash = "393838"


def build(m):
    # Keep the surveyed frontage. Return onto command 80 at its front corner.
    x = 2.859
    step = 5.36
    front = [(-x,F), (x,F), (x,-10.433), (2.270,-10.433),
             (2.252,step), (-x,step)]
    rear = [(-x,step), (2.252,step), (2.251,6.076), (2.265,10.51),
            (x,10.51), (x,-F), (-x,-F)]
    m.prism(front, 0, 15.9, brick("ab7964"), "736963")
    m.prism(rear, 0, 7.2, brick("987363"), "847973")
    # Shallow relief ashlar courses, with shadow joints.
    def face(cx, z, w, h, paint, out, back=0):
        assert w > 0 and h > 0 and out > back
        m.box(cx, F-(out+back)/2, z, w, out-back, h, paint)

    face(0, 4.23, 5.70, 11.64, "b7a894", .035)
    if m.detail:
        for i in range(29):
            face(0,4.24+i*.4,5.68,.373,ivory,.080,.026)
    else:
        face(0,4.24,5.68,11.57,ivory,.080,.026)

    # Three-part shop with independent double hall doors on the left.
    face(0,0,5.71,4.23,iron,.065)
    face(0,0,5.68,.15,"9c938b",.36)
    for p in (-2.71,-.94,.94,2.71):
        face(p,.15,.195,3.49,iron,.23,.05)
        face(p,.15,.256,.39,"484449",.27,.04)
        face(p,3.50,.277,.14,"777375",.28,.04)
        if m.detail:
            face(p,.64,.117,2.69,"777679",.25,.22)
            face(p,.70,.075,2.57,iron,.27,.24)
    for p,w in [(-1.825,1.54),(0,1.65),(1.825,1.54)]:
        face(p,2.71,w,.79,glass("766963"),.098,.055)
        face(p,2.56,w,.115,"393739",.164,.05)
        if p>1:
            face(p,.57,w,1.99,window("82766a"),.10,.056)
            face(p,.23,1.36,.26,"6a6666",.12,.05)
        else:
            for side in (-1,1):
                d = p+side*w/4
                face(d,.18,w/2-.03,2.37,"696668",.114,.05)
                face(d,.58,w/2-.147,1.86,glass("534f50") if p==0 else iron,.137,.10)
                if m.detail:
                    face(d,.27,w/2-.16,.19,iron,.15,.10)
                    face(d-side*.26,1.01,.042,.34,metal("be9a65"),.21,.10)
    for z,h,out,c in [(3.64,.39,.22,iron),(4.03,.08,.27,"363438"),
                      (4.11,.12,.35,"737173")]:
        face(0,z,5.71,h,c,out,.04)

    # Segmental window crowns. The pane and its curved head share one light.
    def strip(cx, z, half, rise, depth, color, height, base=None):
        n = 8 if m.detail else 4
        def point(i):
            t = 2*i/n-1
            return cx+half*t, z+rise*(1-t*t)
        for i in range(n):
            a,b = point(i)
            c,d = point(i+1)
            y = F-depth
            m.quad((a,y,b-height if base is None else base),
                   (c,y,d-height if base is None else base),(c,y,d),(a,y,b),color)
            if base is None:
                m.quad((a,y,b),(c,y,d),(c,F-.06,d),(a,F-.06,b),color)
                m.quad((a,y,b-height),(a,F-.06,b-height),
                       (c,F-.06,d-height),(c,y,d-height),color)
                for u,v in [(a,b)] if i==0 else ([(c,d)] if i==n-1 else []):
                    m.quad((u,y,v),(u,F-.06,v),(u,F-.06,v-height),(u,y,v-height),color)

    levels = [(4.85,2.51),(8.7,2.10),(12.2,1.91)]
    for j,(z,h) in enumerate(levels):
        for k,p in enumerate((-1.74,-.02,1.69)):
            pane = room_window(("576570","465565","66717a")[k],p,-11.16,z)
            strip(p,z+h+.08,.51,.10,.112,sash,0,z)
            strip(p,z+h,.443,.095,.14,pane,0,z+.055)
            face(p,z+h*.49,.99,.066,sash,.173,.09)
            if m.detail:
                face(p,z+.05,.03,h+.032,"928e86",.199,.14)
                for s in (-1,1):
                    face(p+s*.477,z,.055,h+.013,sash,.156,.08)
                    face(p+s*.478,z-.30,.131,.21,stone,.192,.07)
                    face(p+s*.478,z-.207,.17,.065,ivory,.225,.06)
            face(p,z-.144,1.17,.144,stone,.244,.06)
            face(p,z-.06,1.245,.06,ivory,.283,.055)
            strip(p,z+h+.36,.671,.119,.227,stone,.235)
            if m.detail:
                strip(p,z+h+.296,.699,.119,.259,ivory,.065)
            strip(p,z+h+.419,.738,.119,.311,ivory,.072)
        landing(m,z-.09,j)

    for z,h,depth,col in [(14.99,.105,.19,stone),(15.095,.50,.16,ivory),
                          (15.595,.12,.355,stone),(15.715,.185,.48,ivory),
                          (15.9,.60,.205,"d3c4b1")]:
        face(0,z,5.71,h,col,depth,-.17 if z>=15.9 else .02)
    if m.detail:
        for i in range(14):
            face(-2.6+.4*i,15.24,.148,.355,ivory,.309,.12)
    # Parapet, roof services and a lower back addition.
    for p in (-2.77,2.155):
        m.box(p,-2.82,15.9,.15,16.25,.37,"b9aba0")
        m.box(p,8.25,7.2,.15,5.70,.24,"b9aba0")
    m.box(-.31,5.27,15.9,4.71,.16,.34,"ab9886")
    for a,b,w,d,z in [(.96,-9.2,1.72,1.16,15.9),(.98,-7.65,1.18,1.1,15.9),
                      (-1.33,8.72,1.2,1.48,7.2)]:
        m.box(a,b,z,w,d,.17,"564f4a")
        m.box(a,b,z+.17,w-.13,d-.12,.48,metal("bbb6a8"))
        m.column(a,b,z+.65,.35,.059,iron,10)
        m.column(a,b,z+.709,.091,.03,"938e85",8)
    m.box(.96,.1,15.9,.45,7,.22,metal("a79f91"))
    for p in (-1.9,-.32,1.25):
        for z in (8.68,12.14):
            m.box(p,step,z,.97,.15,2.09,sash)
            m.box(p,step+.08,z+.08,.83,.06,1.90,room_window("58636a",p,step,z))
            m.box(p,step+.11,z+1,.89,.057,.06,iron)
            m.box(p,step,z-.13,1.1,.39,.13,stone)


def landing(m, z, floor):
    # Cross-braced iron cages with projecting drop ladder and sloping flights.
    y = F-1.12
    wire = m.wire
    m.box(0,F-.57,z-.074,1.82,1.12,.074,rail)
    for a in (-.88,0,.88):
        m.box(a,y,z,.046,.046,.89,rail)
        wire((a,y,z-.07),(a,F,z-.6),.026,rail)
    for a in (-.88,.88):
        m.box(a,F-.57,z+.89,.05,1.14,.055,rail)
        m.box(a,F-.112,z,.05,.05,.89,rail)
        if m.detail:
            for t in (.31,.56,.81):
                wire((a,F-t,z),(a,F-t,z+.89),.014,rail)
    m.box(0,y,z+.89,1.84,.052,.055,rail)
    for a in (-.88,0):
        for u in (0,.88):
            wire((a+u,y,z+.10),(a+.88-u,y,z+.81),.018,rail)
    high = (3.85,3.5,3.43)[floor]
    for a in (.04,.68):
        wire((a,y,z),(a,F-.14,z+high),.036,rail)
    n = 12 if m.detail else 6
    for i in range(1,n):
        t = i/n
        wire((.04,y+.98*t,z+high*t),(.68,y+.98*t,z+high*t),.024,rail)
    if floor==0:
        for a in (-.43,-.04):
            wire((a,y-.03,z-.98),(a,y-.03,z+3.85),.023,rail)
        for i in range(15):
            wire((-.43,y-.03,z-.95+.32*i),(-.04,y-.03,z-.95+.32*i),.018,rail)
