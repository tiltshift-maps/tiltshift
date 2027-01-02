"""The two street elevations and the later west wing of the corner house."""
from art import brick, metal, room_window, glass

PLACE = dict(name="49 Irving Place (122 East 17th Street)",
             at=[-73.98766898, 40.73588406], angle=-29.06, group="building",
             replace=[[0, 0, 3, 2]], frame=320, view=[1.5, .8, 5.6, 20.45, 42, -92])

iron = metal("302a32")
ivory = "fff2d9"
wood = "583b36"
stone = "98685b"
slate = metal("596275")
tin = metal("98a7ba")


def build(m):
    fine = m.detail
    e, w, n, s = 9.135, -9.133, 2.742, -2.73
    split = -1.665
    ir = m.wall((e, s), (e, n))
    st = m.wall((e, n), (w, n))
    m.prism([(w,s),(e,s),(e,n),(w,n)], 0, 11.58, brick("af5743"), "716d69")
    ir.box(2.73, 0, 5.45, .08, 1.76, "805349")
    st.box(9.13, 1.54, 18.24, .14, .23, stone)
    st.box(10.79, 0, .09, .15, 11.2, iron, .11)
    ir.box(5.42, 0, .09, .14, 11.3, iron, .07)

    def sash(f, a, z, width, h, trim=iron, divisions=1, base=False):
        assert width > .2 and h > .2
        f.box(a,z,width,.12,h,trim,.035)
        f.panel(a,z+.08,width-.16,h-.16,room_window("536175",*f.pt(a,z+.6)),.117)
        if not base:
            f.box(a,z-.105,width+.16,.23,.105,stone,.055)
            f.box(a,z+h,width+.19,.19,.17,stone,.04)
        if fine:
            if divisions > 1:
                f.box(a,z+.05,.046,.07,h-.1,trim,.128)
            for i in range(1,divisions+1):
                f.box(a,z+h*i/(divisions+1),width-.09,.07,.046,trim,.14)
            if not base:
                f.box(a,z+h+.17,width+.26,.245,.05,wood,.06)

    for f, bays in [(ir,[.91,2.74,4.56]), (st,[5.43,12.02,14.54,17.06])]:
        for a in bays:
            wing = a > 11
            sash(f,a,6.04,1.11,2.06)
            sash(f,a,9.03,1.12,1.52 if wing else 1.18,divisions=1)
            if wing and fine:
                f.box(a,9.11,.042,.07,1.36,iron,.128)
        # Fascia, modillions and the projecting blocks under the dormer bases.
        f.box(f.length/2,10.86,f.length,.19,.52,wood,.05)
        f.box(f.length/2,11.38,f.length,.56,.21,wood,.23)
        f.box(f.length/2,11.59,f.length,.61,.07,slate,.26)
        if fine:
            for j in range(round(f.length/.46)):
                f.box(.24+j*.46,11.18,.16,.41,.2,"714d40",.21)
        for a in ([2.74] if f is ir else [5.43,14.54]):
            f.box(a,11.27,1.91,.25,.37,"644136",.54)
            for side in (-.71,.71):
                f.box(a+side,10.62,.14,.36,.75,wood,.16)
                f.box(a+side,11.04,.17,.37,.23,wood,.31)
    for f,a,z in [(ir,.91,6.1),(st,12.02,6.1),(st,14.54,9.1)]:
        if fine:
            f.box(a,z,.62,.42,.37,"c4bbab",.25)
            f.panel(a,z+.06,.51,.25,slate,.48)

    # West hip with a flaring skirt and a single round-headed dormer.
    def hip(d):
        return [(w+d,s+d),(split-d,s+d),(split-d,n-d),(w+d,n-d)]
    m.prism(hip(0),11.58,11.99,slate,False,hip(.69))
    m.prism(hip(.69),11.99,13.81,slate,"74787f",hip(1.85))
    st.box(14.54,11.58,1.64,2.2,1.98,wood,-.6)
    st.box(14.54,13.56,1.91,2.3,.19,"78514a",-.59)
    st.arch(14.54,11.74,.95,1.58,room_window("6a778d",*st.pt(14.54,11.74)),.525)
    st.box(14.54,11.7,.055,.07,1.65,wood,.54)
    st.box(14.54,12.45,1,.07,.06,wood,.55)
    m.box(-5.4,0,13.81,3.84,1.8,.27,slate)
    m.box(5.93,-2.29,11.58,1.4,.62,1.4,brick("994638"))
    m.box(5.93,-2.29,12.98,1.54,.75,.16,stone)
    m.box(1.1,-1.6,11.58,1.27,1.42,.27,slate)
    m.box(1.1,-1.6,11.85,1.07,1.22,.14,glass("869299"))
    for x in (-.28,8.98):
        m.box(x,0,11.58,.16,5.43,.18,"887770")

    def rod(a,b,r=.032,color=iron):
        m.beam(a,b,r,color,4)

    def rail(a,b,count,h=.92):
        def point(t,d):
            return tuple(v+(u-v)*t for v,u in zip(a,b))[:2]+(a[2]+(b[2]-a[2])*t+d,)
        for d in ([h,.39,.08] if fine else [h,.18]):
            rod(point(0,d),point(1,d),.041)
        for i in range(count+1):
            rod(point(i/count,0),point(i/count,h),.025)

    # Irving Place porch, with three pairs of casements and a swept tin hood.
    for a in (.91,2.74,4.56):
        sash(ir,a,1.84,1.12,2.99,ivory,3,True)
        ir.box(a,.3,.94,.19,1.03,glass("444750"),.074)
    ir.box(2.74,1.67,5.31,1.14,.15,iron,.56)
    rail((e+1.1,-2.62,1.82),(e+1.1,2.61,1.82),32 if fine else 10)
    for y in (-2.62,2.61):
        rail((e,y,1.82),(e+1.1,y,1.82),5 if fine else 2)
    ir.box(2.74,4.97,5.35,1.44,.17,ivory,.71)
    for a in (.18,1.56,2.09,3.39,3.92,5.29):
        rod(ir.pt(a,3.98),ir.pt(a,5,1.3),.072,ivory)
        rod(ir.pt(a,1.02),ir.pt(a,1.7,.94),.052)
        if fine:
            rod(ir.pt(a,4.42,.56),ir.pt(a,5,.11),.048,ivory)
    def hood(d):
        return [(e,-2.65+d),(e+1.42-d,-2.65+d),(e+1.42-d,2.67-d),(e,2.67-d)]
    m.prism(hood(0),5.14,5.34,tin,False,hood(.57))
    m.prism(hood(.57),5.34,5.86,tin,tin,hood(1.05))
    if fine:
        for j in range(11):
            y=(j-5)*.52
            rod((e+1.42,y,5.15),(e+.85,y*.78,5.35),.023,slate)
            rod((e+.85,y*.78,5.35),(e+.37,y*.6,5.87),.023,slate)

    # Canted oriel on two iron supports.
    def bay(d):
        return [st.xy(a,b) for a,b in [(1.05-d,0),(1.55-d,.86+d),(2.88+d,.86+d),(3.38+d,0)]]
    ring = bay(0)
    m.prism(ring,1.69,4.94,ivory,bottom=True)
    m.prism(bay(.1),4.94,5.14,ivory)
    m.prism(bay(.1),5.14,5.55,tin,tin,bay(-.52))
    for a in (1.62,2.81):
        st.box(a,0,.069,.07,1.69,iron,.72)
    for j in range(3):
        f=m.wall(ring[j],ring[j+1])
        a=f.length/2
        assert f.length > .4
        f.panel(a,2,f.length-.27,2.68,glass("756965"),.026)
        if j==1:
            f.box(a,1.96,.08,.11,2.76,ivory)
        for z in (2.65,3.3,3.95):
            f.box(a,z,f.length-.16,.1,.065,ivory)

    # Raised entrance and cast-iron portico facing East 17th Street.
    st.box(5.43,1.8,1.65,.14,3.12,wood,.04)
    for a in (5.08,5.78):
        st.panel(a,2.35,.56,1.97,glass("3b3942"),.13)
        st.panel(a,4.47,.56,.33,glass("675554"),.13)
    st.box(5.43,0,2.04,1.22,1.8,stone,.6)
    for i in range(8):
        st.box(5.43,0,1.86,.264,(8-i)*.2,stone,1.342+i*.264)
    for a in (4.55,6.31):
        st.box(a,1.8,.093,.1,3.05,iron,1.08)
        rail(st.pt(a,1.8,1.08),st.pt(a,.16,3.18),9 if fine else 4)
        rail(st.pt(a,1.8,.14),st.pt(a,1.8,1.08),4 if fine else 1)
        if fine:
            for k in (-1,1):
                rod(st.pt(a,4.08,1.08),st.pt(a+.64*k,4.79,1.08),.04)
            rod(st.pt(a,4,1.08),st.pt(a,4.79,.14),.04)
    st.box(5.43,4.77,2.34,1.42,.24,ivory,.7)
    m.prism([st.xy(a,b) for a,b in [(4.26,0),(4.26,1.41),(6.6,1.41),(6.6,0)]],
            5.01,5.42,tin,tin,[st.xy(a,b) for a,b in [(5.27,0),(5.27,.44),(5.59,.44),(5.59,0)]])
    for a in (7.77,9.57,13.41):
        st.box(a,.27,1.18,.12,1.02,glass("41414a"),.02)
    sash(st,14.54,1.8,2.33,3.24,iron,2,True)
    st.box(14.54,5.1,3.44,.18,.2,stone,.04)
    if fine:
        st.box(14.54,1.81,2.28,.14,.08,iron,.14)
        for side in (-1,1):
            for j in range(1,10):
                rod(st.pt(14.54+side*1.1,1.85,.19),
                    st.pt(14.54+side*max(0,1.1-j*.19),1.85+min(2.26,j*.47),.19),.021)
    for start,end,out in [(.05,4.25,1.48),(6.65,10.66,1.37),(10.89,18.12,.79)]:
        st.box((start+end)/2,0,end-start,.15,.1,stone,out)
        rail(st.pt(start,.1,out),st.pt(end,.1,out),int((end-start)* (6 if fine else 1.6)))
