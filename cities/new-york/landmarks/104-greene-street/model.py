"""The SoHo Building. Local x runs up Greene, y points toward Greene."""
from art import brick, glass, metal, room_window
from math import pi, sin, cos

PLACE = dict(name="The SoHo Building", at=[-73.9994076, 40.7243756],
             group="building", angle=57.308, view=[0, 21, 26, 19.18, 46, 147],
             detail=80, replace=[[0, 0, 3, 3]])

stone = 'd6c2a4'
iron = metal('35353a')
rail = metal('857664')
red = brick('a25f4d')
light = brick('c4ad91')
slate = metal('808787')


def sash(w, x, z, width, h, arch=False, split=False, keep_frame=False):
    pane = room_window('506071', *w.pt(x, z))
    if arch and w.model.detail:
        w.arch(x, z, width, h, iron, .045, 7)
        w.arch(x, z+.09, width-.18, h-.18, pane, .08, 7)
    else:
        if w.model.detail or keep_frame:
            w.panel(x, z, width, h, iron, .04)
        w.panel(x, z+.09, width-.18, h-.18, pane, .075)
    if w.model.detail:
        if split:
            for dx in (-.17, .17):
                w.panel(x+dx*width, z+.08, .085, h-.16, iron, .11)
        else:
            w.panel(x, z+h*.51, width-.14, .095, iron, .11)


def belt(w, z, h, d, paint):
    w.box(w.length/2, z, w.length, d, h, paint, d*.44)


def greene(w):
    # Three pairs flanked by two isolated shaft windows.
    for i in range(11):
        z = 8.52+i*3.36
        for j,x in enumerate((3.03, 7.58, 9.55, 12.15, 14.12, 16.72, 18.69, 23.24)):
            sash(w, x, z, 1.52, 2.18 if i<10 else 1.93, keep_frame=True)
            if w.model.detail:
                w.box(x, z-.12, 1.68, .24, .13, stone, .1)
                if (j,i) in [(3,3),(5,7),(1,8),(7,5),(2,1)]:
                    w.box(x, z+.02, .91, .58, .42, slate, .26)
            else:
                w.panel(x, z-.12, 1.68, .13, stone, .13)
    for z,h,d,c in [(7.15,.72,.34,stone),(7.87,.17,.56,'b49d84'),
                    (38.15,.24,.23,'bb886b'),(41.07,.55,.32,red),
                    (41.62,.24,.65,'ca9575'),(45.12,.38,.28,'ad7057')]:
        belt(w,z,h,d,c)
    for i in range(36):
        w.box(.36+i*.73,41.13,.24,.38,.49,'834939',.29)
    for x in (3.03,23.24):
        # Raised shallow pediments at either end
        for sign in (-1,1):
            w.model.quad(w.pt(x,45.32,.12),w.pt(x+sign*2.96,45.32,.12),
                         w.pt(x+sign*2.96,45.54,.12),w.pt(x,46.32,.12),red)
            w.model.beam(w.pt(x,46.33,.13),w.pt(x+sign*2.96,45.55,.13),.115,'b67b61',4)
        w.arch(x,.1,2.72,4.52,iron,.055)
        sash(w,x,4.91,1.4,2.19)
        for dx in (-.55,.55):
            w.panel(x+dx,.23,.98,2.83,glass('454d54'),.12)
            if w.model.detail:
                w.box(x+dx*2,.16,.19,.3,3.19,iron,.13)
        if w.model.detail:
            for k in range(9):
                a,b = k*pi/9+.015,(k+1)*pi/9-.015
                def vous(t,r):
                    return w.pt(x+r*cos(t),3.16+r*sin(t),.17)
                w.model.quad(vous(a,1.36),vous(a,1.72),vous(b,1.72),vous(b,1.36),'af6951')
    for x in (8.56,13.135,17.71):
        w.panel(x,.06,3.39,7.06,iron,.055)
        for dx in (-.81,.81):
            w.panel(x+dx,.21,1.54,3.79,room_window('70635a',*w.pt(x,0)),.09)
            w.panel(x+dx,5.1,1.54,1.91,glass('847a6c'),.09)
        w.box(x,4.06,3.46,.24,.99,'a49c92',.11)
        if w.model.detail:
            for dx in (-1,0,1):
                w.panel(x+dx,4.24,.86,.61,'bfb9ae',.26)
            if x==13.135:
                w.box(x,3,3.34,.24,.18,iron,.1)
                for dx in (-.99,.99):
                    w.box(x+dx,.1,.11,.25,2.92,iron,.1)
    if w.model.detail:
        for lo,hi in [(0,1.52),(4.54,6.82),(10.3,11.4),(14.87,15.97),(19.45,21.73),(24.75,26.27)]:
            for i in range(11):
                w.box((lo+hi)/2,.09+i*.64,hi-lo,.2,.53,red,.08)


def mercer(w):
    for i in range(12):
        z=5.18+i*3.56
        for j,x in enumerate((1.61,3.5,5.59,6.92,8.25,9.58,11.72,13.61)):
            sash(w,x,z,1.22,2.32,i==9)
            if w.model.detail:
                w.box(x,z-.13,1.34,.26,.14,stone,.11)
                if j in (0,6) and i in (2,4,6):
                    w.box(x+.94,z+1,.72,.24,1.2,red,.09)
    for z,h,d in [(4.25,.65,.44),(7.86,.44,.42),(11.43,.25,.34),
                  (36.36,.27,.27),(40,.29,.28),(47.66,.51,.85)]:
        belt(w,z,h,d,stone)
    for i in range(20):
        w.box(.39+.76*i,47.11,.25,.66,.55,'b79973',.27)
    for x in (1.97,4.79,7.61,10.43,13.25):
        w.arch(x,.09,2.74,4.15,iron,.05,6)
        for dx in (-.61,.61):
            w.panel(x+dx,.19,1.11,2.46,glass('484749'),.09)
        if w.model.detail:
            for j in range(1,6):
                t=j*pi/6
                w.model.beam(w.pt(x,2.78,.1),w.pt(x+1.29*cos(t),2.78+1.29*sin(t),.1),.034,rail,4)
    for x in (.29,14.93):
        w.box(x,0,.56,.4,8,stone,.14)
    # Central iron escape. Every flight lands inside the platform edges.
    for i in range(11):
        z=5.02+i*3.56
        w.box(7.61,z,4.87,1.24,.14,rail,.58)
        for x in (5.23,9.99):
            w.model.wire(w.pt(x,z+1.16),w.pt(x,z+1.16,1.16),.048,rail)
        w.box(7.61,z+1.1,4.86,.105,.095,rail,1.16)
        for k in range(17 if w.model.detail else 5):
            x=5.23+4.76*k/(16 if w.model.detail else 4)
            w.model.wire(w.pt(x,z+.11,1.16),w.pt(x,z+1.16,1.16),.037,rail)
        if i<10:
            for d in (.34,1.04):
                w.model.beam(w.pt(6,z+.09,d),w.pt(9.22,z+3.65,d),.083,rail,4)
            if w.model.detail:
                for k in range(1,14):
                    w.box(6+3.22*k/14,z+.08+3.56*k/14,.27,.78,.07,rail,.69)
    for x in (6.08,6.74):
        w.box(x,2.45,.085,.1,3.68,rail,1.24)
    for i in range(11):
        w.box(6.41,2.5+i*.34,.65,.075,.06,rail,1.23)


def build(m):
    # Coplanar survey vertices collapsed along the party walls.
    a,b,c,d=(-13.868,26.533),(-13.863,-4.097),(12.405,-4.111),(12.404,26.533)
    e,f,g,h=(-6.343,-4.095),(-6.346,-34.694),(8.874,-34.693),(8.866,-4.113)
    m.prism([a,b,e,h,c,d],0,45.5,light,'bba993')
    m.prism([e,f,g,h],0,48.4,light,'afa393')
    for u,v,t,col in [(d,a,45.5,brick('965846')),(f,g,48.4,red)]:
        w=m.wall(u,v)
        w.panel(w.length/2,0,w.length,t,col,.018)
        (greene if u==d else mercer)(w)
    for u,v,start,step in [(a,b,3,3.36),(c,d,6,3.36),(e,f,6,3.56),(g,h,8,3.56)]:
        w=m.wall(u,v)
        for i in range(start,11 if step==3.36 else 12):
            z=(8.52 if step==3.36 else 5.18)+i*step
            for x in (3.45,7,12.4,16,21.6,25.2):
                sash(w,x,z,2.39,1.92,split=True)
    roof=[(-9.98,-4.1),(8.23,-4.1),(8.23,2.1),(8.93,2.1),(8.93,2.68),
          (12.4,2.68),(12.4,15.3),(8.65,15.3),(8.65,14.31),(4.08,14.31),
          (4.08,16.68),(-5.19,16.68),(-5.19,14.7),(-9.85,14.7),(-9.85,7.16),
          (-7.96,7.16),(-7.96,2.85),(-9.98,2.85)]
    m.prism(roof,45.5,50.7,metal('949893'),'a5adab')
    m.box(10.36,-.71,45.5,4.04,6.72,.2,slate)
    m.box(6.92,-29.46,48.4,3.89,10.44,4.4,'98897a',top='b9b6ac')
    m.box(5.75,9.38,50.7,5.26,9.52,.47,'dbd6c6')
    for i in range(4):
        y=6.2+2.1*i
        m.box(5.18,y,51.17,1.86,1.58,.92,slate)
        m.column(5.18,y,52.09,.59,.1,iron,10 if m.detail else 6)
        if m.detail:
            m.box(7.19,y,51.17,.89,1.11,.57,'b6afa6')
    for x in (-7.63,-6.82,-6.01):
        m.box(x,12.42,50.7,.68,2.9,.31,glass('c4d3cf'))
    for x in (-3.81,2.42):
        m.box(x,-16,48.4,3.9,9.25,.44,slate)
        for y in (-18.4,-13.6):
            m.box(x,y,48.84,1.33,2.81,.37,glass('b6b8af'))
    for x in (-5.6,-1.8,2):
        m.box(x,-27,48.4,1.34,2.2,1.19,slate)
    for x,y,width,depth,z in [(0,26.38,24,.26,45.5),(-13.72,11.2,.27,30.6,45.5),
                              (12.24,20.91,.27,11.19,45.5),(-6.19,-19.4,.27,30.5,48.4),
                              (8.71,-14.12,.27,19.95,48.4)]:
        m.box(x,y,z,width,depth,.52,'9f8b78')

    # Terrace edge, deck joints, service doors and standing seams.
    for x in (-10.8, 9.63):
        m.box(x,25.42,45.5,4.33,1.07,.56,'7a6759')
        m.box(x,25.42,46.06,4.17,.88,.34,'636f49')
    for x,y in [(-11.7,20.1),(8.9,18.2)]:
        m.box(x,y,45.5,1.52,2.7,.42,'9c8772')
    if m.detail:
        for j in range(10):
            x=-4.78+j*.94
            m.box(x,6.24,50.7,.052,20.72,.052,'879595')
    for x in (-3.8,-2.43,-1.06,.31,1.68,3.05):
        if m.detail:
            m.box(x,16.7,45.68,1.29,.12,3.19,iron)
            m.box(x,16.78,45.85,1.1,.075,2.87,glass('57636a'))
        else:
            m.wall((x+1,16.68),(x-1,16.68)).panel(1,45.68,1.29,3.19,iron,.08)
    if m.detail:
        for j in range(8):
            m.box(0,17.62+j*.93,45.5,20,.048,.034,'a6927f')
        for y in (-31.6,-29.3,-27):
            m.box(4.97,y,49.32,.16,1.72,1.91,slate)
            for j in range(6):
                m.box(4.89,y,49.52+.27*j,.12,1.63,.07,iron)
