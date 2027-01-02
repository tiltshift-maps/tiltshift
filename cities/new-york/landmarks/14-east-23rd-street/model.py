"""The little five-light loft between the taller fronts on East 23rd."""
from art import brick, glass, metal, room_window

PLACE = dict(name="14 East 23rd Street", at=[-73.98839035, 40.74074262],
             angle=-28.93, group="building", view=[0, 12, 10.4, 20.58, 40, -179],
             replace=[[0, 0, 2, 2]])

W, F, R = 3.954, 14.238, -14.237
cream, honey, ochre, shade = "f3dfb4", "dfb473", "bd874f", "855736"
iron = metal("37363b")
coping = metal("847c71")


def build(m):
    # Use the same outer rectangle across the lower and upper party walls.
    masonry = brick("a47a64")
    def mass(left, right, back, front, bottom, top, paint, roof):
        m.prism([(left, back), (right, back), (right, front), (left, front)],
                bottom, top, paint, cap=roof)

    mass(-W, W, R, -4.78, 0, 6.5, masonry, "625f5b")
    mass(-W, W, -4.78, F, 0, 16.8, masonry, "807970")
    mass(-1.38, W, 4.30, 9.31, 16.8, 19.8, "95826c", "aba69b")
    mass(-2.23, W, 11.83, F, 16.8, 20.03, "a58b6b", "ddd7c9")
    m.box(.862, 13.02, 20.03, 6.28, 2.59, .17, coping, top="ddd7c9", bottom=False)
    # Shallow glazed monitor behind the projecting cornice.
    monitor = m.wall((W,F), (-2.23,F))
    monitor.panel(3.09, 17.06, 5.9, 2.77, glass("627477"))
    for j in range(8):
        monitor.box(.16+j*.837, 17, .083, .095, 2.92, honey, .065)
    monitor.box(3.09, 18.95, 5.97, .11, .079, iron, .08)

    for x in (-3.83, 3.83):
        m.box(x, -9.51, 6.5, .22, 9.45, .31, masonry)
        m.box(x, -.25, 16.8, .22, 9.06, .28, coping)
    m.box(-3.83, 9.47, 16.8, .22, 10.38, .28, coping)
    m.box(0, R+.12, 6.5, 7.4, .22, .28, coping)
    # Service duct and low fan housings on the back addition.
    m.box(-2.87, -8, 6.5, .68, 6.43, .49, metal("9b978c"))
    for x,y in [(-2.64,-11.86),(1.38,-6.89)]:
        m.box(x,y,6.5,1.65,1.93,.83,metal("aca69a"))
        m.column(x,y,7.33,.54,.085,iron,12)
        if m.detail:
            m.column(x,y,7.415,.16,.07,coping,8)
            for j in range(5):
                m.box(x,y-.97,6.67+j*.103,1.36,.05,.05,iron)
    for x in (-.7, 2.86):
        m.box(x,5.48,19.8,.69,.91,.26,coping)

    rear = m.wall((-W,-4.78),(W,-4.78))
    for z in (7.05,10.34,13.62):
        for s in (1.22,3.28,4.63,6.69):
            rear.panel(s,z,1.06,2.01,room_window("485865",*rear.pt(s,z)))
            if m.detail:
                rear.box(s,z-.12,1.31,.23,.12,"c09c7a",.06)
                rear.panel(s,z+1,1.07,.09,iron,.075)

    f = m.wall((W,F),(-W,F))
    def trim(s,z,w,h,d,color):
        f.box(s,z,w,d,h,color,d/2+.018)
    def band(z,h,d,color):
        trim(W,z,2*W,h,d,color)

    f.panel(W,5.26,2*W,11.54,cream,.016)
    f.panel(W,0,2*W,5.26,"3b4141",.018)
    # Separate upper-floor door at the west jamb. Shop entrance between displays.
    for s,w in [(1.32,2.06),(3.31,1.64),(5.31,2.09),(7.16,1.03)]:
        door = s in (3.31,7.16)
        z = .12 if door else .44
        f.panel(s,z,w,3.8-z,room_window("39565c",*f.pt(s,z)),.069)
        trim(s,3.01,w,.12,.13,iron)
        if m.detail:
            trim(s,z,w,.09,.14,coping)
            trim(s,3.13,.076,.66,.12,coping)
            if door:
                trim(s,z,.08,2.88,.15,iron)
                trim(s+.16,1,.045,.21,.51,honey)
            else:
                trim(s,0,w,.43,.12,"777975")
    for s in (.16,2.42,4.2,6.49,7.81):
        trim(s,0,.17,3.83,.19,iron)
    trim(3.32,3.83,6.39,1.29,.22,"c6592d")
    trim(3.32,3.74,6.47,.12,.49,"793e30")
    trim(7.14,0,1.19,.12,.31,"b7b1a3")
    # Panelled apron, followed by five tall three-pane lights.
    band(5.15,.17,.45,ochre)
    band(5.32,.12,.35,honey)
    band(5.44,.72,.105,honey)
    if m.detail:
        for j in range(8):
            s = .59+j*.96
            f.panel(s,5.55,.81,.48,ochre,.15)
            f.panel(s,5.56,.78,.41,"e7c58d",.18)
    band(6.16,.16,.29,ochre)
    for j in range(5):
        s = 1.05+j*1.45
        f.panel(s,6.43,1.41,2.96,iron,.055)
        f.panel(s,6.54,1.24,2.74,room_window("637684",*f.pt(s,6.54)),.09)
        for z in (7.43,8.33):
            trim(s,z,1.3,.092,.127,iron)
    for j in range(6):
        s = .325+j*1.45
        trim(s,6.32,.135,3.12,.18,honey)
        if m.detail:
            trim(s,9.19,.24,.17,.235,ochre)
            trim(s,6.32,.2,.19,.24,ochre)
    band(9.39,.19,.19,honey)
    band(9.58,.12,.31,ochre)
    band(9.7,.12,.41,honey)

    # Two tiers of individual hood moulds with shorter attic sash.
    for j,s in enumerate((1.48,W,6.428)):
        for z,h in ((9.94,2.29),(13.41,1.73)):
            f.panel(s,z,1.36,h,shade,.05)
            f.panel(s,z+.045,1.25,h-.09,iron,.083)
            f.panel(s,z+.135,1.09,h-.27,room_window("566b7e",*f.pt(s,z)),.115)
            trim(s,z+h*.48,1.19,.097,.15,iron)
            trim(s,z-.11,1.56,.13,.27,honey)
            trim(s,z+h+.12,1.71,.17,.23,ochre)
            trim(s,z+h+.29,1.91,.125,.36,honey)
            if m.detail:
                trim(s,z+h+.07,1.51,.082,.155,shade)
                for a in (-.6,.6):
                    trim(s+a,z-.21,.16,.11,.18,ochre)
                if (j==1 and z>13) or j==2:
                    trim(s,z+.045,.71,.39,.45,"aba9a1")
                    for k in range(3):
                        f.panel(s,z+.126+.085*k,.54,.042,iron,.49)
    if m.detail:
        for s in (2.72,5.19):
            for a,b in ((-.13,0),(.13,0),(0,.13),(0,-.13)):
                m.tri(f.pt(s+a,12.65+b,.1),f.pt(s-b*.33,12.65+a*.33,.1),
                      f.pt(s,12.65,.19),ochre)

    band(15.73,.14,.26,ochre)
    band(15.87,.56,.165,honey)
    for s in (.38,2.52,3.03,4.88,5.39,7.53):
        trim(s,15.67,.24,.77,.33,ochre)
        trim(s,16.02,.29,.43,.55,honey)
        trim(s,16.29,.35,.19,.74,ochre)
        if m.detail:
            trim(s,15.63,.29,.19,.41,honey)
            trim(s,16.23,.22,.19,.63,cream)
    band(16.43,.17,.81,honey)
    band(16.6,.09,.87,shade)
    band(16.69,.11,.91,cream)
