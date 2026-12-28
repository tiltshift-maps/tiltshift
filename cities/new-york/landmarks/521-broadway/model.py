"""Broadway looks into +Y. The narrow court is beyond the low back roof."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="521 Broadway", at=[-73.99933217, 40.72291883],
             angle=56.492, group="building", view=[0, -15, 11, 20.32, 32, -65],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(3.34,-18.59),(4.165,-18.59),(4.165,9.17),(3.34,9.17)]])

F = -18.593
IRON = metal("333237")
CREAM = "f1e9da"
STONE = "bea28f"
TRIM = "d1b8a0"
SHADE = "876e63"
BAYS = (-2.68, 0, 2.68)
SILLS = (5.85, 10.25, 14.28, 17.99)


def build(m):
    # Both party lines continue through the change of roof level.
    b = m.box
    wall = brick("967361")
    b(0, (F+.30)/2, 0, 8.331, .30-F, 21.6, wall, top="c4beb3", bottom=False)
    b(0, (.30-F)/2, 0, 8.331, -F-.30, 17.4, wall, top="bfbcb5", bottom=False)
    for y, h, length in (((F+.30)/2,21.6,.30-F), ((.30-F)/2,17.4,-F-.30)):
        for x in (-4.05,4.05):
            b(x,y,h,.22,length,.38,"99877d",top="d4cabc")
    b(0,.19,21.6,7.88,.22,.38,"9f8b7e")
    b(0,-F-.11,17.4,7.88,.22,.38,"9f8b7e")
    for x,y,w,d,h in ((0,-10,2.3,2.65,21.6),(-.25,11.9,3.25,3.25,17.4)):
        b(x,y,h,w,d,.23,"675f57")
        b(x,y,h+.23,w-.22,d-.22,.13,glass("48545a"))
        if m.detail:
            for i in (-1,0,1):
                b(x+w*i/4,y,h+.36,.055,d,.045,"a69887")
            b(x,y,h+.36,w,.06,.05,"a69887")
    for y,h in ((-4,21.6),(4,17.4)):
        b(2.65,y,h,1.62,5,.16,"706761")
        for dy in (-1.55,0,1.55):
            b(2.65,y+dy,h+.16,1.22,1.28,.43,"a49d91",top="d2cdc2")
            if m.detail:
                m.column(2.65,y+dy,h+.59,.42,.035,"494742",10)
    # High windows at the step and plainer openings looking into the rear court.
    for y,rows in ((.3,(18.2,)),(-F,(1,5.7,10,14))):
        for z in rows:
            for x in BAYS:
                b(x,y+.035,z,1.48,.09,2.42,room_window("535e64",x,y,z))
                b(x,y+.10,z-.12,1.7,.23,.13,"c2b09b")
                if m.detail:
                    b(x,y+.1,z+1.23,1.5,.07,.09,"4e4340")
    frontage(m)
    escape(m)


def frontage(m):
    def block(x,z,w,h,out,depth,color):
        m.box(x,F-out,z,w,depth,h,color)

    block(0,5.38,8.326,16.25,.022,.06,STONE)
    if m.detail:
        for i in range(1,32):
            block(0,5.38+i*.5,8.31,.025,.055,.02,"ab8f7e")
    for row,(z,h) in enumerate(zip(SILLS,(3.38,3.02,2.66,2.15))):
        for x in BAYS:
            pane = room_window("51606a",x,F,z)
            block(x,z,1.62,h,.09,.08,"554741")
            block(x,z+.065,1.39,h-.13,.14,.04,pane)
            block(x,z-.14,2.05,.15,.19,.32,TRIM)
            block(x,z+h,2.02,.15,.18,.31,TRIM)
            block(x,z+h+.15,1.69,.095,.2,.31,TRIM)
            if m.detail:
                for side in (-1,1):
                    block(x+side*.85,z,.18,h,.15,.21,TRIM)
                    block(x+side*.94,z,.045,h,.18,.14,SHADE)
                    block(x+side*.79,z-.24,.26,.1,.17,.21,SHADE)
                block(x,z,.053,h,.18,.04,"403938")
                block(x,z+h*.49,1.44,.085,.18,.05,"403938")
                if row < 3:
                    block(x,z+h*.75,1.44,.038,.18,.04,"403938")
                for k in range(3):
                    block(x,z+h+.24+k*.054,1.34-.32*k,.055,.24,.31,TRIM)
                block(x,z+h-.07,.17,.26,.345,.15,"e0c6ac")
    # Projecting dark cornice with pendant brackets.
    for z,w,d,h,c in ((20.69,8.32,.31,.13,SHADE),(20.82,8.32,.21,.94,"66534a"),
                      (21.58,8.33,.71,.22,"50433d"),(21.8,8.33,.88,.23,"756156"),
                      (22.03,8.33,.95,.20,"948070")):
        block(0,z,w,h,d/2,d,c)
    for x in (-3.76,-1.35,1.35,3.76):
        block(x,20.43,.28,1.17,.29,.49,"594b45")
        if m.detail:
            block(x,21.23,.37,.36,.46,.49,"796457")
            block(x,20.54,.34,.25,.32,.54,"887164")
    if m.detail:
        for i in range(-13,14):
            block(i*.29,21.46,.14,.15,.42,.38,"8f7866")

    block(0,0,8.32,5.38,.04,.12,CREAM)
    for x in (-3.99,-1.34,1.34,3.99):
        block(x,0,.33,4.85,.23,.34,CREAM)
        block(x,0,.36,.36,.26,.4,"d6cdbd")
        if m.detail:
            block(x,.46,.18,3.63,.41,.035,"d9d0c4")
            block(x,4.58,.4,.19,.29,.44,CREAM)
    for i,x in enumerate(BAYS):
        block(x,.53 if i!=1 else .18,2.25,3.36 if i!=1 else 3.71,.13,.045,
              window("957862") if i==1 else glass("6b6860"))
        if i!=2:
            mid = x+(.19 if i==0 else 0)
            block(mid,0,.115,3.9,.19,.11,CREAM)
            if m.detail:
                for sign in ((1,) if i==0 else (-1,1)):
                    block(mid+sign*.16,1,.045,1.26,.31,.09,IRON)
        # Chocolate and ivory canvas with an unlettered valance.
        n = 17 if m.detail else 9
        for j in range(n):
            l = x-1.15+2.3*j/n
            r = x-1.15+2.3*(j+1)/n
            m.quad((l,F-1.13,3.93),(r,F-1.13,3.93),(r,F-.14,4.76),
                   (l,F-.14,4.76),CREAM if j%2 else "392525")
        block(x,3.61,2.3,.33,1.11,.06,"392525")
    for z,d,h in ((4.78,.36,.15),(4.93,.27,.36),(5.29,.51,.17)):
        block(0,z,8.325,h,d/2,d,CREAM)
    if m.detail:
        for i in range(-10,11):
            block(i*.39,5.13,.15,.17,.36,.2,CREAM)


def escape(m):
    y = F-1.39
    for i,sill in enumerate(SILLS):
        z = sill-.16
        left,right = (-3.85 if i==0 else -1.58),3.83
        mid = (left+right)/2
        m.box(mid,y+.64,z-.115,right-left,1.28,.115,IRON)
        m.box(mid,y,z+.96,right-left,.055,.06,IRON)
        for x in (left,right):
            m.box(x,y+.64,z+.96,.055,1.32,.06,IRON)
            m.box(x,y,z,.07,.07,1,IRON)
        count = round((right-left)/(.21 if m.detail else .84))
        for j in range(1,count):
            x = left+(right-left)*j/count
            m.wire((x,y,z),(x,y,z+.98),.018,IRON)
        if i==3:
            continue
        rise = SILLS[i+1]-sill
        for v in (y+.13,y+.88):
            for dz,r in ((0,.092),(.87,.033)):
                m.beam((-1.06,v,z+dz),(2.99,v,z+dz+rise),r,IRON,4)
        if m.detail:
            for k in range(1,18):
                t = k/18
                x,h = -1.06+4.05*t,z+rise*t
                m.box(x,y+.5,h,.247,.77,.048,IRON)
                if k%4==1:
                    m.wire((x,y+.13,h),(x,y+.13,h+.88),.026,IRON)
    for x in (2.47,3.12):
        m.box(x,y-.08,4.24,.06,.06,5.2,IRON)
    for j in range(16):
        m.box(2.795,y-.08,4.31+.33*j,.65,.054,.048,IRON)
