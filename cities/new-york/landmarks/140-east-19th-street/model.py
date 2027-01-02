"""Gramercy row house with a sunken entry court and garden salon."""
from art import glass, metal, room_window, warm, leaf, brass

PLACE = dict(name="140 East 19th Street", group="building",
             at=[-73.98563704, 40.73646946], angle=-28.59,
             replace=[[0, 0, 3, 4]], view=[0, 6.1, 7.3, 20.55, 49, -161])

F, T, R = 9.08, -6.40, -10.56
iron = metal("242730")
shutter = "303947"
ivory = "fff2dc"
render = "c8b8a8"


def build(m):
    fine = m.detail
    # West flank follows the adjoining custom face forward from its rear corner.
    def west(y):
        return -3.736 - max(0, y+5.10)*.00214

    def slab(a, b, z, top, color, cap):
        m.prism([(west(a), a), (3.737, a), (3.737, b), (west(b), b)],
                z, top, color, cap=cap)

    slab(T, F, 0, 14.2, render, "e2dfd2")
    slab(R, T, 0, 6.9, "ab9080", "ae9883")
    slab(F, 10.56, 0, .09, "726960", "817974")
    box = m.box

    def panel(x, y, z, w, h, color, out):
        assert w > 0 and h > 0
        sign = 1 if y > 0 else -1
        a, b, v = x+sign*w/2, x-sign*w/2, y+sign*out
        m.quad((a,v,z), (b,v,z), (b,v,z+h), (a,v,z+h), color)

    def sash(x, y, z, w, h, cols, rows, trim, tint):
        assert w > .24 and h > .24 and cols > 0 and rows > 0
        panel(x,y,z-.09,w+.20,h+.20,"685e55",.024)
        panel(x,y,z-.065,w+.14,h+.14,trim,.052)
        panel(x,y,z,w,h,room_window(tint,x,y,z),.08)
        if fine:
            for i in range(1, cols):
                panel(x+w*(i/cols-.5),y,z,.034,h,trim,.104)
            for i in range(1, rows):
                panel(x,y,z+h*i/rows-.02,w,.07 if i*2 == rows else .034,trim,.13)
            box(x,y+.07*(1 if y>0 else -1),z-.14,w+.24,.22,.10,trim)

    # Three ranks of six-over-six lights and paired louvred leaves.
    for i,x in enumerate((-2.45,0,2.45)):
        for j,(z,h) in enumerate(((4.05,2.24),(8.14,1.87),(11.52,1.80))):
            sash(x,F,z,1.04,h,3,4,ivory,("536978","657b88","4a6274")[(i+j)%3])
            for side in (-1,1):
                u = x+side*.862
                box(u,F+.07,z-.1,.39,.16,h+.22,shutter)
                if fine:
                    for k in range(2):
                        base = z-.035+k*(h+.08)/2
                        panel(u,F,base,.31,h/2,"19222b",.174)
                        for slat in range(6):
                            panel(u,F,base+.05+slat*h/12,.29,.042,"49505a",.198)
        panel(x,F,3.24,1.30,.52,ivory,.03)
        panel(x,F,3.29,1.20,.42,render,.058)

    box(0,F+.04,2.98,7.39,.12,.065,"88786e")
    for z,d,h,c in [(13.68,.19,.10,iron),(13.78,.32,.27,shutter),
                    (14.05,.49,.15,iron),(14.2,.54,.075,metal("525358"))]:
        box(0,F+d/2-.07,z,7.43,d,h,c)
    # Two unequal doorways, guarded central window and wall lanterns.
    sash(0,F,.89,1.05,1.52,2,3,ivory,"425767")
    if fine:
        for k in range(-3,4):
            box(k*.15,F+.18,.85,.034,.047,1.61,iron)
        for z in (.95,1.62,2.36):
            box(0,F+.15,z,1.18,.08,.045,iron)
    for x,w in ((-2.45,1.18),(2.42,1.04)):
        panel(x,F,.09,w+.34,2.54,iron,.036)
        panel(x,F,.09,w+.18,2.42,ivory if x<0 else "544941",.065)
        panel(x,F,.09,w,2.32,"201f24",.095)
        box(x,F+.18,.09,w+.31,.38,.08,"978e81")
        if fine:
            if x>0:
                panel(x,F,.99,.72,1.22,glass("504849"),.12)
                for k in range(3):
                    panel(x+.2*(k-1),F,.99,.04,1.22,iron,.15)
            else:
                for u in (-.23,.23):
                    for base,height in ((.29,.64),(1.15,1.04)):
                        panel(x+u,F,base,.36,height,"363338",.124)
                box(x,F+.16,1.02,.09,.16,.14,brass("c19857"))
    for x,z in ((-3.4,2.22),(-1.48,2.22),(2.42,2.72)):
        box(x,F+.09,z,.09,.24,.21,iron)
        box(x,F+.23,z,.16,.16,.23,warm("ffcc82"))
        box(x,F+.23,z+.23,.25,.24,.055,iron)
        if fine:
            m.column(x,F+.23,z+.285,.13,.15,iron,4,upper=.02)

    def fence(y,z,width,height,n):
        for i in range(n+1):
            w = .068 if i%(n//4)==0 else .032
            box(width*(i/n-.5),y,z,w,w,height,iron)
        for dz in (.18,height-.12):
            box(0,y,z+dz,width,.058,.047,iron)

    fence(10.46,.09,7.28,2.35,48 if fine else 16)
    for x in (-3.31,-1.59,1.61,3.30):
        box(x,10.46,.09,.09,.09,2.42,iron)
        if fine:
            m.column(x,10.46,2.51,.078,.15,iron,6,upper=.02)
    for x in (-3.64,3.64):
        box(x,9.76,.09,.06,1.44,.14,iron)
        box(x,9.76,2.32,.05,1.44,.05,iron)
        box(x,9.14,.09,.08,.08,2.35,iron)
    for x in (-.59,.72,2.02):
        box(x,10.43,1.02,1.17,.32,.27,iron)
        for i in range(3):
            m.ellipsoid(x+.37*(i-1),10.44,1.31,.29,.22,.22 if i==1 else .16,
                        leaf("49673d" if i else "699050"),7,4)

    # Double-height garden glazing below the stepped-back bedroom wall.
    for i,x in enumerate((-2.52,-1.26,0,1.26,2.52)):
        sash(x,R,.36,1.05,5.94,2,6,iron,"475f6a")
    for x in (-2.24,0,2.24):
        sash(x,T,7.01 if not x else 7.64,1.40,2.62 if not x else 1.99,2,3,ivory,"526974")
        sash(x,T,11.46,1.28,1.79,2,3,ivory,"556775")
    fence(-10.43,6.9,7.18,1.10,36 if fine else 12)
    for side in (-1,1):
        box(3.59*side,-8.46,6.9,.16,4.12,1.04,"b89f8b")
        box(3.59*side,1.34,14.2,.17,15.48,.21,"b6aa9d")
    box(0,T+.09,14.2,7,.18,.21,"b6aa9d")
    # Pale membrane, low roof lights, service hatch and vent group.
    for x,y,w,d in ((0,6.74,4.53,1.41),(-1.78,1.84,1.23,1.61)):
        box(x,y,14.2,w,d,.23,metal("797777"))
        box(x,y,14.43,w-.14,d-.14,.09,glass("728794"))
        if fine:
            for s in (-1,0,1):
                box(x+w*s/4,y,14.52,.056,d-.14,.05,ivory)
    box(1.83,-.42,14.2,1.61,2.14,1.33,"88776c",top="655f59")
    for i in range(2):
        x = .61+i*1.31
        box(x,-3.85,14.2,1.1,1.32,.73,"b1afa5")
        m.column(x,-3.85,14.93,.40,.08,metal("555659"),10)
        if fine:
            for j in range(4):
                box(x,-4.52,14.32+j*.13,.9,.05,.05,iron)
    for y in (-2.52,2.47):
        box(3.19,y,14.2,.59,.89,1.09,"a08371")
        box(3.19,y,15.29,.73,1.01,.15,"625b54")
