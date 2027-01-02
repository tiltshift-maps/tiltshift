"""Greene House. X runs up Greene Street, Y runs back towards Wooster."""
from art import brick, glass, room_window

PLACE = dict(name="Greene House – 93–99 Greene Street",
             at=[-74.00017803, 40.72436162], angle=57.73852, group="building",
             view=[0, -3, 17, 19.45, 39, -48], replace=[[0, 0, 3, 3]],
             buildingCut=[[-15.255, -1.05, .054, 23.88]])

outline = [(-15.287,-13.011),(15.282,-13.011),(15.286,9.948),
           (15.287,13.011),(-15.282,13.011),(-15.282,10.891),(-15.285,-5.361)]
ivory, cream, relief, shadow = 'e8d9bb','f1e3c9','fff2db','b8a281'
bronze, slate = '644339','45434a'


def build(m):
    b = m.box
    close = m.detail

    def panel(x, y, z, w, h, paint):
        l, r = x-w/2, x+w/2
        if y > 0:
            l,r = r,l
        m.quad((l,y,z),(r,y,z),(r,y,z+h),(l,y,z+h),paint)

    m.prism(outline, 0, 28.4, brick('a77762'), cap='ae9481')
    # Cast front in three runs, with broader piers at the seams.
    bays = []
    for start, end, count in [(-15.04,-3.49,5),(-3.49,5.77,4),(5.77,15.04,4)]:
        pitch = (end-start)/count
        for i in range(count):
            bays.append(start+(i+.5)*pitch)
        panel((start+end)/2,-13.04,0,end-start,28.21,ivory)
    edges = [-15.04]+[(a+d)/2 for a,d in zip(bays,bays[1:])]+[15.04]
    for i,x in enumerate(edges):
        major = i in (0,5,9,13)
        width = .47 if major else .38
        b(x,-13.22,0,width,.62,5.05,cream)
        b(x,-13.25,5.05,width+.14,.66,.39,relief)
        if close:
            for z,h in [(.4,.1),(1.97,.1),(2.22,.12),(4.77,.12)]:
                b(x,-13.32,z,width+.09,.54,h,ivory)
            panel(x,-13.55,.61,width-.13,1.23,shadow)
            panel(x,-13.57,.67,width-.2,1.11,ivory)
            for dx in (-.105,0,.105):
                panel(x+dx,-13.56,2.46,.047,2.2,shadow)
            for dx in (-.19,.19):
                b(x+dx,-13.56,5.08,.15,.19,.2,ivory)
        for floor,(z,h) in enumerate([(6.18,5.17),(11.35,4.8),(16.15,4.41),
                                        (20.56,3.94),(24.5,3.19)]):
            if major or not close:
                b(x,-13.17,z,width if major else .29,.37,h,cream)
            else:
                m.column(x,-13.22,z,.185,h,cream,8,upper=.148)
            if close:
                b(x,-13.24,z+.1,width,.43,.46,ivory)
                b(x,-13.22,z+h-.48,width+.08,.45,.25,relief)
                if floor<3:
                    b(x,-13.25,z+1.25,width-.025,.38,.105,ivory)
        # Paired brackets under the projecting entablature.
        for dx in (-.105,.105) if close else (0,):
            b(x+dx,-13.45,27.49,.15 if close else .32,.98,.78,cream)
            if close:
                b(x+dx,-13.39,27.23,.13,.77,.28,shadow)

    for i,x in enumerate(bays):
        door = i in (0,3,4,7,9,12)
        trim = cream if i<9 else 'e3d3bc'
        sill = .19 if door else .76
        panel(x,-13.09,sill,1.94,5.33-sill,room_window('42545a',x,-13,1))
        b(x,-13.21,.01,2.01,.55,sill-.01,ivory)
        b(x,-13.19,3.93,1.97,.29,.14,trim)
        if door:
            b(x,-13.2,.19,.104,.24,3.74,trim)
            b(x,-13.16,.2,1.91,.22,.39,trim)
            if close:
                for dx in (-.125,.125):
                    b(x+dx,-13.29,1.25,.045,.09,.62,bronze)
        if close:
            for dx in (-.89,.89):
                b(x+dx,-13.16,sill,.105,.21,3.93-sill,trim)
            if i in (5,6,7):
                b(x,-13.49,4.12,1.84,.95,.12,'599991')
        for j,(z,head) in enumerate([(6.65,10.95),(11.89,15.71),(16.68,20.14),
                                     (21.03,24.12),(24.92,27.17)]):
            w = 1.68 if j<3 else 1.59
            panel(x,-13.078,z-.09,w+.19,head-z+.18,bronze)
            panel(x,-13.11,z,w,head-z,room_window(
                ('516875','405968','627782')[(i*7+j*j+i*j)%3],x,-10,z))
            panel(x,-13.14,(z+head)/2,w,.099,bronze)
            if close:
                panel(x,-13.135,z,.052,head-z,'76544a')
                b(x,-13.15,z-.18,w+.18,.39,.16,relief)
                b(x,-13.14,head+.04,w+.12,.33,.13,shadow)
                for side in (-1,1):
                    b(x+side*(w/2+.025),-13.14,head-.145,.12,.3,.2,ivory)

    for z,d,h,col in [(5.43,.59,.47,ivory),(5.9,.81,.28,relief),
                      (11.26,.56,.18,cream),(16.03,.62,.22,relief),
                      (20.5,.56,.16,cream),(24.41,.6,.17,cream),
                      (27.34,.59,.17,relief),(27.51,.53,.7,shadow),
                      (28.21,1.24,.29,cream),(28.5,1.04,.3,ivory),
                      (28.8,1.34,.15,relief)]:
        b(0,-12.96-d/2,z,30.53,d,h,col)
    if close:
        for i in range(65):
            x=(i-32)*.46
            b(x,-13.62,5.7,.19,.27,.22,cream)
            b(x,-13.63,28.04,.22,.41,.185,ivory)

    # Plain rear loft masonry above the service court.
    for j,z in enumerate((7.1,12.3,17,21.4,25.15)):
        for i in range(12):
            x=(i-5.5)*2.46
            h=(3.2,2.96,2.79,2.51,2.14)[j]
            panel(x,13.05,z,1.37,h,room_window('415361',x,13,z))
            if close:
                panel(x,13.08,z+h*.52,1.38,.1,slate)
                b(x,13.09,z-.16,1.59,.23,.16,'d1b999')
                b(x,13.06,z+h,1.58,.18,.2,'835442')

    # Registered roof returns. Long northern penthouse and stepped centre.
    def tier(ring, z, top, cap):
        m.prism(ring,z,top,'938479',cap=cap)
    tier([(-15.285,-6.14),(-9.19,-6.14),(-9.19,-1.32),(-15.285,-1.32)],28.4,32,'efe6d6')
    tier([(-15.282,4.48),(-12.63,4.48),(-12.63,13.011),(-15.282,13.011)],28.4,29.1,'928276')
    tier([(-15.282,2.12),(-9.8,2.12),(-9.8,3.62),(-10.32,3.62),
          (-10.32,7.7),(-3.43,7.7),(-3.43,10.13),(-2.74,10.13),
          (-2.74,13.011),(-12.63,13.011),(-12.63,4.48),(-15.282,4.48)],28.4,31.4,'caba9f')
    tier([(-2.97,-6.73),(6.07,-7),(15.284,-7),(15.287,13.011),
          (6.07,13.011),(6.07,-4.12),(1.13,-4.12),(1.13,-2.42),
          (1.9,-2.42),(1.9,3.6),(-3.47,3.6),(-3.47,-2.05),(-2.97,-2.05)],28.4,32,'b4a194')
    b(12.15,4.54,32,6.26,14.84,3.6,'665f5b',top=slate,bottom=False)
    # Deck edge copings, terrace glazing and service screen.
    for x,y,w,d,z in [(-7.7,12.88,9.8,.23,31.4),
                      (10.69,12.88,9.12,.22,32),
                      (6.22,4.41,.24,16.7,32),
                      (1.59,-6.62,8.91,.22,32),
                      (10.68,-6.86,9.22,.21,32)]:
        b(x,y,z,w,d,.23,'d7cbbb')
    for x in (7.42,9.48,11.54,13.6):
        panel(x,-7.045,28.75,1.8,2.65,glass('586367'))
        if close:
            b(x,-7.12,31.49,1.99,.32,.12,'c9bfaa')
    for x in (-2.7,-1.1,.5):
        panel(x,-6.81-.03*(x+2.7),28.8,1.35,2.48,glass('53606a'))
    for x in (-11.22,-9.51,-7.8,-6.09,-4.38):
        panel(x,13.065,28.76,1.42,2.26,glass('48565c'))
    b(-.12,6.64,28.4,4.33,1.31,.38,'d0c8b2',top=glass('778788'))
    if close:
        for i in range(5):
            b(-2.1+i*.98,6.64,28.78,.06,1.32,.08,cream)
    for i in range(3):
        x=10.2+i*1.91
        panel(x,-2.92,32.32,1.63,2.62,room_window('52646f',x,-2.9,33))
    for x in (-15.14,15.14):
        b(x,-9.83,28.4,.26,6.3,.49,'aa9383')
    b(0,-12.82,28.4,30.3,.35,.49,'cab7a6')
    b(12.11,4.57,35.6,.73,3.15,.19,'918e84',top=glass('8ca4a9'))
    for x,y,z in [(-8,10.9,31.4),(-6.2,10.9,31.4),(-.8,.2,32),
                  (-12,-3.5,32),(12.2,9.25,35.6)]:
        b(x,y,z,1.42,1.57,.6,'bcb6a6',top='d7cfc3')
        m.column(x,y,z+.6,.44,.09,slate,10 if close else 6)
    if close:
        for x in (9.28,10.9,13.35,15.02):
            b(x,4.54,35.6,.065,14.8,.07,'7d7774')
        for i in range(7):
            y=-1.7+2.05*i
            m.quad((8.99,y,32.4),(8.99,y,34.98),(8.99,y+1.71,34.98),
                   (8.99,y+1.71,32.4),glass('485969'))
        for i in range(8):
            b(-5.55,-5.4+i*1.46,28.4,5.95,.055,.055,'806450')
