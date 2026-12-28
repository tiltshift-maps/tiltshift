"""Church of the Transfiguration. Local X follows East 29th toward Madison."""
from art import brick, metal, standing_seam, shingle, room_window, glass, rectangle

# Keep the five garden trunks. Use smaller crowns around the low chapel.
GARDEN = [(-12.98,-4.86,3.7),(-15.49,-10.39,6.4),(-10.04,-10.16,4.7),
          (-2.58,-18.61,5.3),(5.14,-19.9,3.4)]

PLACE = dict(name="Church of the Transfiguration", at=[-73.98582485,40.74517844],
             angle=-28.97, group="building", frame=320, view=[-5,-4,6,20.09,42,41],
             replace=[[0,0,3,3]], clear=[[x,y,1,1] for x,y,_ in GARDEN],
             buildingCut=[[(-27.56,-.03),(-26.99,-.03),(-26.99,8.94),(-27.56,8.94)],
                          [(-26.68,-.03),(-24.97,-1.22),(-24.97,-.03)],
                          [(-27.56,8.89),(-25,8.89),(-25,9.66),(-27.56,9.66)],
                          [(-13.06,8.89),(9.08,8.89),(9.08,9.66),(-13.06,9.66)]])

red = brick("954f3e")
rust = brick("844436")
cap = "c69773"
trim = "dbc4a2"
iron = metal("413937")
copper = standing_seam("71a696")
slate = shingle("635862")
edge = metal("44776c")


def build(m):
    box = m.box
    for x,y,h in GARDEN:
        m.tree(x,y,0,h)

    def lancet(w,s,z,b,h,door=False,vent=False):
        paint = "75452b" if door else "332c2a" if vent else room_window("354a57",*w.pt(s,z))
        rise = min(.72*b,.42*h)
        def layer(width,base,peak,out,color):
            spring = z+h-rise
            w.panel(s,base,width,spring-base,color,out)
            for sign in (-1,1):
                a = w.pt(s,spring,out)
                last = w.pt(s+sign*width/2,spring,out)
                for u,v in ((.87,.42),(.56,.76),(0,1)):
                    p = w.pt(s+sign*width*u/2,spring+(peak-spring)*v,out)
                    m.tri(a,last,p,color)
                    last = p
        if m.detail:
            layer(b+.4,z-.12,z+h+.24,.045,"623d32")
            layer(b+.24,z-.06,z+h+.14,.082,cap)
        layer(b,z,z+h,.122,paint)
        if not m.detail:
            return
        if vent:
            for i in range(6):
                w.panel(s,z+i*(h-rise)/6,b,.055,"867065",.17)
        else:
            w.box(s,z-.13,b+.36,.24,.12,cap,.1)
            w.panel(s,z,.062,h-.12,trim if door else iron,.16)
            for f in (() if door else (.33,.68)):
                w.panel(s,z+(h-rise)*f,b,.055,iron,.16)
            if door:
                spring = z+h-rise
                w.panel(s,spring,b,.11,trim,.17)
                w.panel(s,spring-.18,b,.15,cap,.18)
                for j in (-1,1):
                    u = s+j*b*.24
                    w.panel(u,z+.97,b*.35,h-rise-1.29,"583326",.18)
                    for k in (-1,1):
                        w.panel(u+k*b*.08,z+1.06,b*.12,h-rise-1.48,"895236",.22)
                    w.box(s+j*.115,z+1.08,.055,.08,.34,trim,.24)
                    m.beam(w.pt(u,spring+.12,.19),w.pt(s,spring+rise*.68,.19),.048,trim,4)
                w.panel(s,spring+.15,b*.45,rise*.28,glass("374552"),.175)
                for sign in (-1,1):
                    w.panel(s+sign*b*.24,z+.23,b*.34,.58,"573321",.18)

    def cross(x,y,z):
        box(x,y,z,.14,.14,1.16,trim)
        box(x,y,z+.72,.72,.14,.13,trim)

    def peak(ring,z,tip,paint):
        for a,b in zip(ring,ring[1:]+ring[:1]):
            m.tri((*a,z),(*b,z),tip,paint)
            if m.detail:
                m.beam((*a,z),tip,.05,edge,4)

    def gable(x0,x1,y0,y1,z,high,paint,along_y=False):
        if along_y:
            x0,x1,y0,y1 = y0,y1,x0,x1
        def pt(a,b,h):
            return (b,a,h) if along_y else (a,b,h)
        mid = (y0+y1)/2
        for x in (x0,x1):
            m.tri(pt(x,y0,z),pt(x,y1,z),pt(x,mid,high),red)
            if m.detail:
                for y in (y0,y1):
                    m.beam(pt(x,y,z),pt(x,mid,high),.093,edge,4)
        for y in (y0,y1):
            m.quad(pt(x0,y,z),pt(x1,y,z),pt(x1,mid,high),pt(x0,mid,high),paint)
            if m.detail:
                m.beam(pt(x0,y,z),pt(x1,y,z),.095,edge,4)
        m.beam(pt(x0,mid,high),pt(x1,mid,high),.085,edge,4)

    # Ground course follows the photogrammetric steps and rounded chapel.
    arc = [(6.66,-18.21),(6.61,-18.57),(6.63,-18.93),(6.7,-19.28),
           (6.84,-19.62),(7.04,-19.92),(7.29,-20.18),(7.58,-20.4),
           (7.91,-20.56),(8.26,-20.65),(8.62,-20.69),(8.98,-20.66),
           (9.33,-20.56),(9.66,-20.4),(9.96,-20.19),(10.21,-19.93),
           (10.41,-19.62),(10.43,-19.59),(10.43,-18.09)]
    west = [(-27.56,-.03),(-26.68,-.03),(-24.97,-1.22),(-24.97,-1.74),
            (-22.42,-1.74),(-22.42,-2.66),(-17.24,-2.66),(-17.24,-3.23)]
    bell = [(-6.52,-8.6),(-6.52,-10.03),(-3.15,-12.61),(.84,-10.02),
            (.86,-9.95),(-.55,-6.8),(-4.66,-6.8)]
    east = [(11.98,-18.09),(11.98,-5.52),(22.62,-5.52),(22.62,8.16),
            (18.91,8.16),(18.91,9.66),(-27.56,9.66)]
    outline = west+[(-4.29,-3.23),(-4.29,-6.8)]+bell[-1:]+bell[:5]+[
        (2.92,-11.31),(5.48,-11.48),(5.51,-14.56),(3.5,-14.63),(3.5,-18.3)]+arc+east
    m.prism(outline,0,.48,"715040",cap=False)
    # Back range stays below the Sky House cantilever.
    rear = west+[(-4.29,-3.23),(-4.29,-5.52)]+east[1:]
    m.prism(rear,.48,5.25,red,slate)
    box(17.30,1.32,5.25,10.64,13.68,4.69,rust,top="786b66")
    box(15.445,8.91,5.25,6.93,1.5,4.69,rust,top="786b66")
    for x in (13.5,15.7,17.9,20.1,21.7):
        lancet(m.wall((12,-5.52),(22.62,-5.52)),x-12,2,.93,4.9)
    for x in (14.4,19.6):
        box(x,3,9.94,2.2,2.5,.62,metal("726966"))
        if m.detail:
            box(x,3,10.56,2.36,2.66,.14,"aa9c87")
    # Nave, shallow south aisle and the paired clerestory dormers.
    box(-7.79,4.1,5.25,39.54,11.12,1.45,red,top=False)
    gable(-27.56,11.98,-1.46,9.66,6.7,11.85,copper)
    w = m.wall((-17.24,-3.23),(-4.29,-3.23))
    for i in range(4):
        s = 1.61+i*3.24
        for j in (-.66,.66):
            lancet(w,s+j,1.03,1.09,3.48)
        if m.detail:
            w.box(s-1.58,.48,.41,.42,4.38,rust,.12)
            w.box(s-1.58,4.55,.5,.55,.24,cap,.15)
    m.quad((-17.24,-3.45,5.24),(-4.29,-3.45,5.24),(-4.29,-1.45,6.7),
           (-17.24,-1.45,6.7),slate)
    for x in (-17.24,-4.29):
        m.tri((x,-3.45,5.24),(x,-1.45,5.24),(x,-1.45,6.7),red)
    for x in (-14.05,-7.54):
        for side,y in ((1,-2.27),(-1,9.6)):
            box(x,y+side*1.92,5.26,2.24,3.84,2.35,"b9a899",top=False)
            gable(x-1.12,x+1.12,min(y,y+side*3.84),max(y,y+side*3.84),7.61,9.17,copper,True)
            wall = m.wall((x-side*1.12,y),(x+side*1.12,y))
            for s in (.65,1.59):
                lancet(wall,s,6.08,.78,1.85)
            if m.detail:
                m.column(x,y,7.98,.13,.22,edge,6)
    # West entry tower with open-looking belfry, rooflets and finial.
    box(-19.83,-.07,5.25,5.18,5.18,7.35,rust)
    for z in (6.46,8.1,12.42):
        box(-19.83,-.07,z,5.46,5.46,.22,cap)
    for wall in m.walls(rectangle(-19.83,-.07,5.18,5.18)):
        for s in (1.73,3.45):
            lancet(wall,s,8.65,1.38,3.27,vent=True)
    lancet(m.wall((-22.42,-2.66),(-17.24,-2.66)),2.59,.14,2.69,5.98,door=True)
    peak(rectangle(-19.83,-.07,5.64,5.64),12.64,(-19.83,-.07,18.3),copper)
    for x,y,side in [(-19.83,-2.36,1),(-19.83,2.22,-1)]:
        box(x,y+side*.69,12.64,1.24,1.38,1.19,rust,top=False)
        gable(x-.62,x+.62,min(y,y+1.38*side),max(y,y+1.38*side),13.83,14.62,copper,True)
        lancet(m.wall((x-.62*side,y),(x+.62*side,y)),.62,12.79,.74,1.03)
    cross(-19.83,-.07,18.25)
    for x in (-24.08,-18.72):
        box(x,6.4,9.1,.74,.94,3.44,rust)
        box(x,6.4,12.54,.87,1.07,.19,cap)
    # Transept roof and canted tower facing the garden.
    wing = [(-4.29,-6.8),(-.55,-6.8),(.86,-9.95),(2.92,-11.31),
            (5.48,-11.48),(5.51,-14.56),(11.98,-14.56),(11.98,-5.52),(-4.29,-5.52)]
    m.prism(wing,.48,6.12,red,slate)
    box(3.845,-.5,5.25,16.27,10.04,.87,rust,top=False)
    peak([(-4.29,-6.8),(.86,-9.95),(2.92,-11.31),(11.98,-10.9),
          (11.98,4.52),(-4.29,4.52)],6.12,(4,-3,12.7),slate)
    m.prism(bell,.48,10.88,rust)
    m.prism(bell,10.88,11.08,cap)
    peak(bell,11.08,(-2.97,-9.38,15.05),shingle("566566"))
    if m.detail:
        # Shallow open crest on the truncated pavilion.
        m.column(-2.97,-9.38,14.58,.66,.18,edge,8)
        for i in (-1,1):
            for j in (-1,1):
                box(-2.97+i*.4,-9.38+j*.4,14.66,.065,.065,.76,iron)
        m.edge(rectangle(-2.97,-9.38,.87,.87),15.4,.055,iron,4)
    for wall in m.walls(bell):
        if wall.length<3.9:
            continue
        for f in (.24,.5,.76):
            lancet(wall,wall.length*f,7.56,.78,2.34,vent=True)
        lancet(wall,wall.length/2,.99,2.52,5.85)
    if m.detail:
        for x,y in bell[:4]:
            m.beam((x,y,11.08),(-2.97,-9.38,15.05),.09,copper,4)
    for wall in [m.wall((.86,-9.95),(2.92,-11.31)),m.wall((2.92,-11.31),(5.48,-11.48))]:
        for f in (.26,.74):
            lancet(wall,wall.length*f,.76,.94,4.37)
    bay = [(.78,-10.12),(2.87,-11.58),(5.51,-11.71),(5.48,-8.2),(1,-8.2)]
    peak(bay,5.56,(3,-9.33,6.86),copper)
    for a,b in zip(bay[:2],bay[1:3]):
        wall = m.wall(a,b)
        wall.box(wall.length/2,5.29,wall.length,.24,.27,cap)
        if m.detail:
            for f in (.02,.5,.98):
                wall.box(wall.length*f,.54,.12,.16,4.76,trim,-.06)
    # Chapel, transverse gabled porch, wooden doors and cylindrical apse.
    m.prism([(5.48,-18.24),(11.98,-18.09),(11.98,-11.4),(5.48,-11.4)],.48,4.56,red)
    gable(5.48,11.98,-18.24,-10.7,4.56,8.9,copper,True)
    cross(8.73,-18.24,8.85)
    porch = [(3.5,-18.3),(5.48,-18.24),(5.51,-14.56),(3.5,-14.63)]
    m.prism(porch,.48,4.48,red)
    gable(3.5,7.33,-18.3,-14.63,4.48,7.53,copper)
    cross(3.5,-16.46,7.5)
    lancet(m.wall(porch[-1],porch[0]),1.84,.1,1.94,4.88,door=True)
    lancet(m.wall(porch[0],porch[1]),1,1.05,1.02,2.82)
    m.prism(arc,.48,4.42,red)
    m.quad((6.66,-18.21,4.42),(10.43,-18.09,4.42),(10.43,-18.09,4.54),(6.66,-18.21,4.54),red)
    peak(arc,4.42,(8.58,-18.37,6.71),copper)
    for i in range(0,15,3):
        wall = m.wall(arc[i],arc[i+3])
        lancet(wall,wall.length/2,3,.64,.95)
    lancet(m.wall((5.48,-11.48),(5.51,-14.56)),1.54,1.1,1.8,4.1)
    if m.detail:
        m.edge(arc,4.4,.09,edge,5)
        for y in (-12.75,-9.84,-6.91):
            lancet(m.wall((11.98,-18.09),(11.98,-5.52)),y+18.09,1.1,1.1,3.95,vent=True)
