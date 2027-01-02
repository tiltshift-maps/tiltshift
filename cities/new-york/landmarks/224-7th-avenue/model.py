"""Seventh at West 23rd. Local x follows 23rd toward the avenue."""
from art import brick, metal, room_window, glass

W, J, E = -12.98, -4.313, 12.121
S, L, N = -4.108, -2.978, 3.756
PLACE = dict(name="224 Seventh Avenue", group="building",
             at=[-73.99581689, 40.74436872], angle=-29,
             view=[1, -1, 7.4, 20.25, 42, -21],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[1.906, 3.365, 20.418, .775]])

iron = metal("393739")
lip = metal("68645e")
earth = brick("ac5d4a")
tar = "524f52"


def build(m):
    # The library end is one storey with its own recessed building line.
    m.prism([(W,L),(J,L),(J,N),(W,N)], 0, 4.8, brick("ae6851"), "bbb4a6")
    m.prism([(J,S),(E,S),(E,N),(J,N)], 0, 13.82, earth, tar)
    street = m.wall((J,S),(E,S))
    ave = m.wall((E,S),(E,N))
    shop = m.wall((W,L),(J,L))
    west = m.wall((J,N),(J,S))

    def sash(f, x, z, w=1.23, h=2.05, divisions=1):
        tint = room_window("597180", *f.pt(x,z))
        f.panel(x,z,w,h,tint,.057)
        f.box(x,z-.11,w+.2,.22,.115,lip,.075)
        f.box(x,z+h,w+.19,.15,.16,"814739",.052)
        f.panel(x,z+h*.54,w,.068,iron,.105)
        for k in range(1,divisions):
            f.panel(x-w/2+k*w/divisions,z,.104,h,iron,.127)
        if m.detail:
            for side in (-1,1):
                f.box(x+side*(w/2-.04),z,.08,.115,h,iron,.071)
            for y in (z+.04,z+h-.11):
                f.panel(x,y,w-.16,.07,iron,.1)
            for k in range(-2,3):
                f.panel(x+k*.21,z+h+.01,.024,.135,"b2765a",.143)

    # Blank painted panel breaks the brick rhythm before the corner bay.
    street.panel(11.98,4.36,4.05,8.83,"ad5148",.031)
    for i,z in enumerate((4.95,8.09,11.12)):
        for x in (2.02,5.34,8.68,15.04):
            sash(street,x,z,h=2.01 if i<2 else 1.89)
        if i:
            for x in (1.41,3.94,6.45):
                sash(ave,x,z,h=2.01 if i==1 else 1.89)
        else:
            sash(ave,3.93,z,6.15,2.05,3)
        for x in (1.85,5.7):
            sash(west,x,z+.15,1.05,1.68)
    if m.detail:
        for f,x,z in ((ave,3.94,9.57),(street,15.04,6.43),(ave,1.41,9.57)):
            f.box(x,z,.87,.44,.43,metal("b4afa1"),.25)
            for k in range(4):
                f.panel(x,z+.07+.085*k,.68,.04,iron,.487)

    # Gunmetal shopfront, with the stair door at the west end.
    for f,bays,door in ((street,[.99,3.79,7.53,11.15,14.66],0),
                        (ave,[1.98,5.88],1),(shop,[2.35,6.37],0)):
        length = f.length
        f.box(length/2,0,length,.085,4.29,iron,.048)
        f.box(length/2,4.29,length,.23,.12,lip,.101)
        for k,x in enumerate(bays):
            w = 1.31 if f is street and k==0 else (3.0 if f is street else 3.28)
            base = .05 if k==door else .33
            f.panel(x,base,w,3.23-base,room_window("486477",*f.pt(x,base)),.133)
            f.panel(x,2.49,w,.104,iron,.17)
            if w>2:
                f.panel(x,base,.095,3.23-base,iron,.196)
            if m.detail:
                for side in (-1,1):
                    f.box(x+side*(w/2+.038),base,.076,.106,3.23-base,lip,.136)
                if k==door:
                    f.box(x+.27,.84,.051,.13,.7,metal("d7c7a4"),.213)
                else:
                    f.box(x,.17,w,.18,.16,"857e71",.116)
        f.box(length/2,3.26,length-.13,.36,.129,iron,.215)
        f.box(length*.57,3.52,length*.52,.117,.48,metal("504a4b"),.144)
    shop.box(4.33,4.8,8.63,.21,.18,lip,-.11)

    # Stepped wraparound cornice and regularly spaced modillions.
    for z,h,d,c in ((13.19,.14,.16,iron),(13.33,.49,.21,lip),
                    (13.82,.23,.44,iron),(14.05,.15,.52,lip)):
        m.box((E+J)/2,S-d/2+.018,z,E-J+2*d,d,h,c)
        m.box(E+d/2-.018,(N+S)/2+.009,z,d,N-S-.018,h,c)
    if m.detail:
        for f,count in ((street,14),(ave,7)):
            for k in range(count):
                x=(k+.5)*f.length/count
                f.box(x,13.39,.23,.21,.43,iron,.277)
                f.box(x,13.67,.32,.14,.13,lip,.38)

    # Iron escape with flights across the two middle windows.
    for i,z in enumerate((4.77,7.91,10.94)):
        street.box(7,z,5.49,1.03,.115,iron,.51)
        a,b=4.31,9.69
        for u in (a,b):
            m.wire(street.pt(u,z-.86),street.pt(u,z,.97),.047,iron)
            m.wire(street.pt(u,z+1.04),street.pt(u,z+1.04,1),.04,iron)
        for h in ([.45,1.04] if m.detail else [1.04]):
            m.wire(street.pt(a,z+h,1),street.pt(b,z+h,1),.04,iron)
        n=31 if m.detail else 8
        for j in range(n+1):
            u=a+(b-a)*j/n
            m.wire(street.pt(u,z+.1,1),street.pt(u,z+1.04,1),.021,iron)
        if i<2:
            rise=(3.14,3.03)[i]
            for out in (.22,.86):
                m.wire(street.pt(7.65,z+.1,out),street.pt(5.52,z+rise,out),.071,iron)
            if m.detail:
                for j in range(1,13):
                    street.box(7.65-2.13*j/13,z+.07+rise*j/13,.21,.68,.054,iron,.54)

    # Dark membrane, flashing, vent curbs and short elbow duct.
    for x,y,w,d in ((J+.1,-.17,.2,7.86),(E-.1,-.17,.2,7.86),
                    (3.9,N-.1,16.02,.2),(3.9,S+.1,16.02,.2)):
        m.box(x,y,13.82,w,d,.29,"815048")
    for x,y,w,d in ((-.1,1.22,1.75,1.25),(5.22,1.94,1.51,1.06),
                    (9,-3.16,1.66,.72),(3.26,-3.2,1.16,.74),
                    (-9.86,1.71,2.6,1.94),(-6.26,-1.1,1.56,1.53)):
        z=4.8 if x<J else 13.82
        m.box(x,y,z,w,d,.23,lip)
        m.box(x,y,z+.23,w-.12,d-.12,.45,metal("d3cec1"))
        m.column(x,y,z+.68,d*.31,.054,iron,12 if m.detail else 6)
        m.column(x,y,z+.734,.099,.026,lip,8 if m.detail else 4)
    for x,y,w,d in ((-1.86,1.95,3.12,.41),(-.51,2.66,.42,1.01)):
        m.box(x,y,13.82,w,d,.39,metal("b5b2ab"))
    if m.detail:
        for x,y in ((2,2.35),(2.56,2.35),(7,.37),(-7.33,2.53)):
            z=4.8 if x<J else 13.82
            m.column(x,y,z,.135,.5,lip,8)
            m.column(x,y,z+.5,.215,.08,iron,8)
