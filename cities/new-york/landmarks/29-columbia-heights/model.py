"""The Columbia Heights plant, looking across Vine Street."""
from art import brick, glass, metal, room_window, rectangle, pavers

PLACE = dict(name="Panorama Brooklyn — 25 Columbia Heights",
             at=[-73.99387047, 40.70196031], group="building", angle=-19.52,
             view=[-4, 0, 19, 18.64, 58, 45], detail=60, replace=[[0, 0, 4, 4]])

white = brick("e7e6df")
concrete = "d8dad6"
lip = "faf6e9"
roof = pavers("aea69a")
steel = metal("202932")
shadow = "303941"


def build(m):
    # The older west block wraps its recessed Columbia Heights front.
    w, j, e = -49.58, -12.23, 37.38
    west = [(w,-14.36), (j,-14.36), (j,12.69), (w,12.69),
            (w,7.65), (-48.31,7.65), (-48.31,-9.04), (w,-9.04)]
    m.prism(west, 0, 29.3, white, roof)
    crown = [(w,-14.36), (-45.36,-14.36), (-45.36,-12.85), (-17.65,-12.85),
             (-17.65,-14.36), (j,-14.36), (j,12.69), (-17.34,12.69),
             (-17.34,11.08), (-45.22,11.08), (-45.22,12.69)] + west[3:]
    m.prism(crown, 29.3, 40.7, white, roof)
    # Raised terraces and the two independent roof houses
    def block(x, xx, y, yy, z, top, paint=white, cap=roof):
        m.box((x+xx)/2, (y+yy)/2, z, xx-x, yy-y, top-z, paint, top=cap, bottom=False)

    block(-45.2,-40.14,-9.27,7.77,40.7,42.8)
    block(-40.14,-22.71,-9.27,7.77,40.7,46.8)
    block(-22.71,j,-9.27,7.77,40.7,42.9)
    block(-18.15,j,-3.86,2.09,42.9,47.1,concrete)
    for x in (-47.32,-14.93):
        for y in (-11.73,10.18):
            m.prism(rectangle(x,y,4.2,4.68),40.7,41.5,white,lip,
                    roof=rectangle(x,y,1.45,1.6))
    # Doughty terraces step around a mechanical court in the central wing.
    mid = [(j,-11.52),(31.14,-11.52),(31.14,-12.87),(35.34,-12.87),
           (35.34,-8.98),(e,-8.98),(e,12.69),(j,12.69)]
    m.prism(mid,0,19,concrete,roof)
    m.prism(mid[:6]+[(e,6.72),(j,6.72)],19,32,concrete,roof)
    high = [(j,-9.06),(31.14,-9.06)] + mid[2:6]
    m.prism(high+[(e,6.72),(j,6.72)],32,35,concrete,roof)
    m.prism(high+[(e,4.03),(24.85,4.03),(24.85,-1.61),
                  (7.34,-1.61),(7.34,4.03),(j,4.03)],35,41.6,concrete,roof)
    block(e,50.92,-11.52,-9.46,0,24.5)
    block(e,52.10,-9.46,.39,0,28.1)
    block(e,50.92,.39,12.69,0,24.6)
    block(31.44,35.04,-12.55,1.4,41.6,42.2,white,lip)

    def opening(f, s, z, width, h, arch=False, door=False):
        pane = room_window("465e70" if not door else "263844", *f.pt(s,z))
        def face(wid, base, ht, tint, out):
            f.panel(s,base,wid,ht,tint,out)
            if arch:
                for i in range(-3,3):
                    def pt(t,rise):
                        return f.pt(s+wid*t/6,base+ht+rise*(1-(t/3)**2),out)
                    m.quad(pt(i,0),pt(i+1,0),pt(i+1,.38),pt(i,.38),tint)
        if m.detail:
            face(width+.18,z-.09,h+.18,shadow,.05)
        face(width,z,h,pane,.105)
        if m.detail:
            n = 4 if width>3 else 2
            for k in range(1,n):
                f.panel(s+width*(k/n-.5),z,.072,h,steel,.16)
            f.panel(s,z+h*.72,width,.081,steel,.18)
            if not door:
                f.box(s,z-.16,width+.34,.36,.13,concrete,.115)
            else:
                f.box(s,z+h+.13,width+.46,.74,.16,steel,.32)

    def belt(f,z,height=.25):
        if m.detail:
            f.box(f.length/2,z,f.length,.43,height,lip,.15)
        else:
            f.panel(f.length/2,z,f.length,height,lip,.15)

    # Five factory bays flanked by stair lights. The eighth upper head
    # curves under the first setback. Narrower glazing at the roof gallery.
    for north in (False, True):
        a,b = (j,w) if north else (w,j)
        y, upper = (12.69,11.08) if north else (-14.36,-12.85)
        f = m.wall((a,y),(b,y))
        g = m.wall((a,upper),(b,upper))
        belt(f,7.78)
        belt(f,28.97)
        belt(g,39.94)
        for i in range(11):
            z = .76 if not i else 4.95+(i-1)*3.41
            for t in (2.08,35.15):
                door = north and i==0 and t>30
                opening(f,t,.12 if door else z,1.32 if i<9 else .87,
                        3.38 if door else 2.22,door=door)
            for k in range(5):
                s = abs(-42.43+5.51*k-a)
                door = i==0 and k==(3 if north else 2)
                opening(f if i<9 else g,s,.08 if door else z,
                        4.49 if i<9 else 4.21,3.37 if door else
                        2.72 if i==0 else 1.81 if i==8 else 2.13,i==8,door)
        if m.detail:
            for k in range(6):
                s=abs(-45.185+5.51*k-a)
                f.box(s,8.04,.53,.33,20.9,white,.11)
                g.box(s,29.3,.45,.34,10.62,white,.11)
        g.panel(abs(-31.43-a),37.97,26.6,1.77,glass("253b47"),.06)
        if m.detail:
            for k in range(11):
                g.panel(abs(-44.43+2.6*k-a),37.97,.11,1.78,steel,.13)
    # Short elevations and open face above the link to the east wing
    front=m.wall((-48.31,7.65),(-48.31,-9.04))
    belt(front,7.78)
    belt(front,39.95)
    for i in range(11):
        z=.75 if i==0 else 4.95+(i-1)*3.41
        for y in (-11.7,10.15):
            f=m.wall((w,y+2),(w,y-2))
            opening(f,2,z,1.3,2.19)
        for k in range(3):
            s=2.85+5.46*k
            if k==1 and i in (2,3,4):
                continue
            if k==1 and i==0:
                front.box(s,.05,4.34,.19,4.1,steel,.05)
                if m.detail:
                    for r in range(13):
                        front.panel(s,.28+.28*r,4.24,.12,"899095",.18)
            else:
                opening(front,s,z,4.42,2.08,i==8)
    side=m.wall((j,6.72),(j,12.69))
    for i in range(6):
        opening(side,3,20.3+3.41*i,2,2.08)

    # Long, lower concrete plant. Deep horizontal bands and projecting
    # pilasters give way to the high screened Vine Street parapet.
    for f,first,last,n in [
            (m.wall((j,-11.52),(31.14,-11.52)),0,9,8),
            (m.wall((e,12.69),(j,12.69)),0,5,9),
            (m.wall((e,6.72),(j,6.72)),5,10,9)]:
        pitch=f.length/n
        for k in range(n):
            for i in range(first,last):
                door=i==0 and k in (1,n-1)
                z=.08 if door else .83 if not i else 4.95+(i-1)*3.41
                opening(f,(k+.5)*pitch,z,pitch-.89,3.4 if door else 2.19,door=door)
            if m.detail:
                f.box((k+.5)*pitch, (31.56 if last==9 else 18.6 if last==5 else 34.57),
                  pitch-.07,.4,.32,lip,.12)
        if not first:
            belt(f,7.78)
        if m.detail:
            for k in range(1,n):
                base=19 if first else 0
                f.box(k*pitch,base,.51,.4,(31.53 if last==9 else 18.58 if last==5 else 34.54)-base,concrete,.13)
    screen=m.wall((j,-9.06),(31.14,-9.06))
    for k in range(8):
        s=(k+.5)*screen.length/8
        opening(screen,s,32.33,4.57,1.93)
        screen.panel(s,39.43,4.71,1.01,glass("23323a"),.09)
        if not m.detail:
            continue
        screen.box(s,35.16,4.84,.24,3.79,white,.07)
        screen.box(s-2.66,34.89,.43,.49,6.71,lip,.17)
    belt(screen,41.27)
    core=m.wall((31.14,-12.87),(35.34,-12.87))
    for i in range(11):
        opening(core,2.1,1.04+3.61*i,.94,1.84)
    for f,n,levels in [(m.wall((e,-11.52),(50.92,-11.52)),3,6),
                       (m.wall((50.92,12.69),(e,12.69)),3,6),
                       (m.wall((50.92,.39),(50.92,12.69)),2,6),
                       (m.wall((52.10,-9.46),(52.10,.39)),2,7)]:
        belt(f,7.78)
        belt(f,23.87 if levels==6 else 27.45)
        for k in range(n):
            for i in range(levels):
                door=i==0 and k==0
                opening(f,(k+.5)*f.length/n,.1 if door else 1.06+3.79*i,
                        f.length/n-1.24,3.32 if door else 2.22,door=door)
    # Screen at the back of the upper mechanical storey
    for left,right in ((j,7.34),(24.85,e)):
        back=m.wall((right,4.03),(left,4.03))
        belt(back,41.29)
        if m.detail:
            for k in range(3):
                s=back.length*(k+.5)/3
                width=back.length/3-.72
                back.panel(s,37.2,width,2.1,steel,.07)
                for r in range(6):
                    back.panel(s,37.36+r*.32,width,.11,"788389",.12)
    # Two axial fans in the open recess, framed roof house and access lights
    for x in (11.91,20.28):
        m.box(x,1.2,35,4.34,4.1,3.77,steel,top="bcb6a9",bottom=False)
        m.column(x,1.2,38.77,1.67,.31,concrete,16,cap=shadow)
        if m.detail:
            for k in range(3):
                m.box(x,1.2,39.09,3.21,.28,.08,"aea99f",k*1.0472)
            m.column(x,1.2,39.08,.39,.23,steel,10)
    for x,xx,y,yy,z in [(-40.14,-22.71,-9.27,7.77,46.8),
                        (-18.15,j,-3.86,2.09,47.1),(e,50.92,.39,12.69,24.6),
                        (e,52.10,-9.46,.39,28.1)]:
        for a,b in [((x,y),(xx,y)),((xx,y),(xx,yy)),((xx,yy),(x,yy)),((x,yy),(x,y))]:
            f=m.wall(a,b)
            belt(f,z-.31,.31)
    if m.detail:
        for k in range(8):
            m.box(-39+k*2.15,-.73,46.8,.5,.52,.12,lip)
        for x,y,z in [(-20,4,42.9),(-15,-6,42.9),(44,-4,28.1),(46,6,24.6)]:
            m.box(x,y,z,1.3,1.15,.45,concrete,top=steel,bottom=False)
