"""Paired Pindar houses. Local south is the West 22nd Street frontage."""
from math import cos, sin, pi
from art import metal, glass, room_window, brick

PLACE = dict(name="461–463 West 22nd Street", at=[-74.00356411, 40.74677773],
             angle=-29.063, group="building", view=[0,-3,9,20.1,55,12],
             replace=[[0,0,1,1]])

F = -8.45
iron = metal("302c31")
sash = "352c2a"
stone = "bd8976"
edge = "d4a38c"
shade = "845749"


def build(m):
    box = m.box
    # Roof breaks in the local LiDAR shell. A terraced back and front flank
    # the taller, pale-roofed crosswise volume.
    # Command 330's east edge in this frame. Follow each bend up to its
    # rear corner, then return to the original survey line for the last bay.
    for west,h,top in [
        ([(-4.523,-8.45),(-4.545,-2.813),(-4.545,-2.65)],17.1,"987a68"),
        ([(-4.545,-2.65),(-4.540,2.196),(-4.534,3.343),(-4.531,5.61)],19.9,"d8d4c9"),
        ([(-4.531,5.61),(-4.529,7.708),(-5.0695,7.708),(-5.0695,8.45)],14.2,"93857a")]:
        a,b = west[0][1],west[-1][1]
        m.prism([(5.0695,a),(5.0695,b)]+west[::-1],0,h,brick("946055"),cap=top)
        box(4.98,(a+b)/2,h-.03,.17,b-a,.18,"ad9383")
        # The western coping turns with the wall at the back.
        inner = [(x+.17,y+(.17 if y==7.708 else 0)) for x,y in west]
        m.prism(inner+west[::-1],h,h+.15,"ad9383")
    # Brownstone face and coursed English basement.
    def face(x,z,w,h,color,out=.04,depth=.06):
        left,right = max(-4.52,x-w/2),x+w/2
        assert right>left and h>0 and depth>0
        box((left+right)/2,F-out,z,right-left,depth,h,color)
    face(0,0,10.13,3.69,"9d695a")
    face(0,3.69,10.13,12.45,stone)
    if m.detail:
        for i in range(8):
            face(0,.02+i*.45,10.13,.416,"b98270",.08,.065)
    face(0,3.58,10.136,.21,edge,.15,.31)
    face(0,3.48,10.13,.10,shade,.12,.20)

    def arch(x,z,w,h,r,pane,door=False):
        # Extrados, fanlight and narrow reveal share a curved profile.
        n = (10 if r>.4 else 6) if m.detail else 4
        base = z+h-r
        def arc(i,b,y):
            a = pi*i/n
            u = max(-4.52,x+(w/2+b)*cos(a))
            if b>.3 and r>.4 and x<0:
                # Abutting voussoirs on the narrowed western pier.
                u = min(u,-2.735) if x<-3 else max(u,-2.735)
            return u, F-y, base+(r+b)*sin(a)
        face(x,z,w+.17,h-r,sash,.14,.05)
        face(x,z+.06,w,h-r-.06,pane,.18,.045)
        for i in range(n):
            a,b = arc(i,0,.205),arc(i+1,0,.205)
            m.tri((x,F-.205,base),a,b,pane)
            m.quad(a,arc(i,.09,.205),arc(i+1,.09,.205),b,sash)
            if m.detail and r>.4:
                m.quad(arc(i,.09,.17),arc(i,.38,.17),arc(i+1,.38,.17),
                       arc(i+1,.09,.17),edge if i in (4,5) else "c78f79")
        if door:
            for dx in (-.39,.39):
                face(dx,z,.77,base-z,"995333",.22)
                face(dx,z+.14,.58,.68,"b46c44",.26)
                face(dx,z+.97,.58,1.04,glass("493e36"),.26)
                if m.detail:
                    face(dx*.32,z+.93,.055,.19,metal("dfac62"),.32)
        if m.detail:
            face(x,base-.045,w+.06,.085,sash,.225)
            if not door:
                face(x,z+h*.47,w,.062,sash,.224)
                face(x,z+.06,.045,h-.08,sash,.222)
                face(x,z-.09,w+.29,.11,edge,.20,.24)
                for dx in (-1,1):
                    face(x+dx*(w/2+.115),z,.065,h-r,shade,.115,.06)

    arch(0,.52,1.56,2.90,.78,glass("5a4434"),True)
    for x in (-3.91,-1.83,1.83,3.91):
        arch(max(-3.64,x),.88,1.37,2.46,.69,room_window("524b43",x,F,.88))
    for x in (-3.74,-1.31,1.31,3.74):
        for z,h in [(4.12,2.95),(7.98,2.34),(11.19,2.08),(14.16,1.64)]:
            arch(x,z,1.21,h,.145,room_window("394750",x,F,z))
        box(x,F-.39,4.02,1.53,.6,.105,iron)
        face(x,4.94,1.54,.085,iron,.68)
        # Keep the rail tied into the deck and facade even at map scale.
        for i in range(-5,6) if m.detail else (-5,0,5):
            width = .065 if i in (-5,0,5) else .038
            face(x+i*.142,4.09,width,.88,iron,.675,.045)
        for side in (-.71,.71):
            box(x+side,F-.36,4.93,.06,.67,.08,iron)
        if m.detail:
            face(x,4.32,1.49,.045,iron,.68)
            face(x,4.78,1.49,.045,iron,.68)
    # Two panelled cornices, paired consoles at each house division.
    face(0,16.14,10.139,.93,"674238",.125,.27)
    for z,d,h,c in [(16.08,.39,.12,shade),(16.86,.65,.15,"865848"),
                    (17.01,.83,.14,"ac7962")]:
        face(0,z,10.139,h,c,d*.47,d)
    for x in (-2.535,2.535):
        for dx in (-2.27,-.23,.23,2.27):
            face(max(-4.32,x+dx),16.2,.25,.66,"996551",.32,.43)
            if m.detail:
                face(max(-4.32,x+dx),16.57,.32,.28,"c2876c",.47,.32)
        for dx in (-1.25,1.25):
            face(x+dx,16.33,1.53,.39,"ac725b",.28)
            if m.detail:
                face(x+dx,16.39,1.38,.26,shade,.32)
    # Low approach and flanking iron enclosure.
    for i in range(4):
        box(0,F-.88 if not i else F-1.4-i*.33,0,2.13,1.37 if not i else .34,.52-.13*i,stone)
    for s in (-1,1):
        box(s*1.1,F-1.46,1.34,.065,2.41,.07,iron)
        box(s*3.06,F-2.66,1.04,3.91,.08,.08,iron)
        box(s*3.06,F-2.66,0,3.91,.21,.19,shade)
        for i in range(6):
            box(s*1.1,F-.35-i*.46,0,.06,.06,1.35,iron)
        for i in range(25) if m.detail else range(0,25,6):
            box(s*(1.19+.158*i),F-2.66,.18,.042,.045,.88,iron)
        if m.detail:
            for i in range(2):
                box(s*3.05,F-2.66,.33+i*.56,3.86,.05,.045,iron)

    # Garden elevations and the window walls opening onto the setbacks.
    for y,zs in [(8.45,[.37,4.13,7.98,11.19]),(5.61,[14.55,17.38]),(-2.65,[17.42])]:
        sign = 1 if y>0 else -1
        for z in zs:
            for x in (-3.74,-1.31,1.31,3.74):
                h = 2.7 if z<5 else 2.06
                w = 1.86 if z<1 or z>14 else 1.38
                pane = room_window("425058",x,y,z)
                if abs(y)<8:
                    x = max(-4.52+w/2+.12,x)
                box(x,y+sign*.04,z,w,.07,h,pane)
                if m.detail:
                    box(x,y+sign*.1,z,.065,.06,h,sash)
                    box(x,y+sign*.1,z+h*.55,w,.06,.06,sash)
                    box(x,y+sign*.09,z-.11,w+.24,.21,.11,"bd9882")
    for y,z in [(9.52,4),(9.52,7.85),(8.24,14.2),(-8.1,17.1)]:
        if y>9:
            box(0,9, z-.13,9.16,1.1,.13,iron)
        inset = .10 if y<0 else 0
        box(inset/2,y,z+.92,9.18-inset,.075,.08,iron)
        for i in range(-6,7):
            box(i*.76+(inset if i==-6 else 0),y,z,.044,.05,.94,iron)
        if m.detail:
            box(inset/2,y,z+.39,9.16-inset,.045,.05,iron)
    for x in (-2.45,.68):
        box(x,-.32,19.9,1.53,1.97,.18,"93887e")
        box(x,-.32,20.08,1.34,1.76,.085,glass("667480"))
        if m.detail:
            box(x,-.32,20.165,.05,1.77,.045,"dad2bf")
    for x in (-1.17,2.01):
        box(x,1.65,19.9,.57,.59,.52,"b1a79b")
        box(x,1.65,20.42,.65,.67,.11,"746d68")
    for x in (-2.37,2.37):
        box(x,F+2.41,17.1,3.91,3.91,.07,"aa8871")
        if m.detail:
            for i in range(14):
                box(x,F+.66+i*.27,17.17,3.86,.025,.02,"886754")
