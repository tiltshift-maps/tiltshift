"""Kuttroff warehouse, looking across North Moore toward the three arcades."""
from math import cos, sin, pi, degrees
from art import brick, metal, glass, room_window

# Local x runs east along the street. Retain the slight skew of surveyed walls.
plan = [(-11.135,-14.078), (-.693,-14.081), (-.692,-9.762),
        (3.033,-9.763), (3.032,-14.074), (11.189,-14.077),
        (11.195,13.460), (-11.129,13.449)]
PLACE = dict(name="20 North Moore Street", at=[-74.00732777,40.71963012],
             group="building", angle=degrees(-.128), view=[-2,11,18,20.05,38,154], frame=320,
             replace=[[0,0,3,3]],
             buildingCut=[[(-11.135,-11.93),(-11,-11.93),(-11,13.448),(-11.129,13.448)],
                          [(11,-5.475),(11.191,-5.475),(11.195,13.459),(11,13.459)]])

iron = metal("384043")
stone = "d6c7b0"
clay = brick("ac634a")
sills = "daa980"
shade = "533f37"
bays = [-6.03, 0, 6.03]
levels = [1.02,5.83] + [9.78+3.68*i for i in range(6)] + [32.18]


def sash(w, s, z, width, h, depth, fine):
    pane = room_window("54707a", *w.pt(s,z))
    w.panel(s,z,width,h,pane,depth)
    if fine:
        w.panel(s,z+h*.53,width,.076,iron,depth+.032)
        w.panel(s,z,.046,h,iron,depth+.055)


def street(m):
    w = m.wall(plan[6],plan[7])
    mid = w.length/2
    # Stone podium with three broad loading openings and a narrow light at each end.
    w.box(mid,0,22.30,.20,9.22,"c8bfb1",.072)
    for z,h,d,t in [(0,.52,.28,"aaa398"),(5.12,.21,.33,stone),
                    (9.03,.24,.43,"978b7c"),(9.27,.19,.62,stone),
                    (31.45,.23,.5,sills),(31.68,.14,.58,stone),
                    (34.66,.16,.33,sills),(34.82,.62,.48,iron),
                    (35.44,.16,.82,metal("535654"))]:
        w.box(mid,z,22.32,d,h,t,d*.48)
    if m.detail:
        for i in range(1,17):
            z = .53*i
            w.panel(mid,z,22.29,.038,"847a70",.19)
        for j in range(31):
            w.box(mid+(j-15)*.71,34.94,.23,.41,.49,"75695c",.44)
    for sign in (-1,1):
        s = mid+9.75*sign
        for i,z in enumerate(levels[:-1]):
            h = (3.32,2.75)[i] if i<2 else 2.17
            d = .21 if i<2 else .05
            w.panel(s,z,.93,h+.14,shade,d)
            sash(w,s,z+.07,.73,h,d+.025,m.detail)
            w.box(s,z-.05,1.12,d+.12,.12,stone,(d+.1)/2)
        # Circular end windows with radial terracotta surrounds.
        for j in range(16):
            def point(k,r,d):
                a = k*pi/8
                return w.pt(s+r*cos(a),33.2+r*sin(a),d)
            m.tri(w.pt(s,33.2,.06),point(j,.62,.06),point(j+1,.62,.06),glass("373e44"))
            m.quad(point(j,.61,.09),point(j,.88,.09),point(j+1,.88,.09),
                   point(j+1,.61,.09),stone if j%4==0 else sills)
        if m.detail:
            w.panel(s,32.6,.08,1.2,iron,.11)
            w.panel(s,33.16,1.2,.08,iron,.13)

    for x in (-9.77,-3.015,3.015,9.77):
        # Inner piers stand proud of the recessed spandrels.
        if abs(x)<5:
            w.box(mid+x,9.46,1.26,.27,21.99,clay,.11)
    for x in bays:
        s = mid+x
        for i,z in enumerate(levels):
            if i<2:
                h = 3.42 if not i else 2.76
                w.panel(s,z-.1,4.64,h+.2,iron,.222)
                if i:
                    for j in (-1,0,1):
                        sash(w,s+1.49*j,z,1.32,h,.26,m.detail)
                else:
                    for j in (-1,1):
                        p = s+1.125*j
                        sash(w,p,z,2.09,h,.26,False)
                        if x==-6.03 and j==-1:
                            w.panel(p,z,2.1,2.27,metal("626f70"),.3)
                            for k in (-1,1):
                                w.panel(p+k*.47,z+1.03,.28,1.02,glass("435154"),.33)
                            w.panel(p,z,.055,2.27,iron,.35)
                    w.panel(s,z+2.32,4.52,.15,iron,.305)
                    w.box(s,.54,4.7,.42,.38,"938e84",.19)
                    if x==-6.03:
                        for j in range(4):
                            w.box(s-1.14,j*.23,2.37,1.46-.29*j,.23,stone,.84-.145*j)
                if m.detail:
                    for j in range(-6,7):
                        a,b = (j-.46)/13,(j+.46)/13
                        y = z+h+.13
                        w.model.quad(w.pt(s+a*4.66,y,.24),w.pt(s+b*4.66,y,.24),
                                     w.pt(s+b*5.22,y+.49,.24),w.pt(s+a*5.22,y+.49,.24),stone)
                continue
            crown = i==8
            h = 2.05 if crown else 2.55
            w.panel(s,z-.05,4.64,h+.13,shade,.027)
            for k in (-1,0,1):
                p = s+k*1.62
                sash(w,p,z,1.29,h,.06,m.detail)
                if m.detail and (i*3+k+int(x))%13==0 and not crown:
                    w.box(p,z,.71,.39,.4,"bbb7a9",.17)
                    w.panel(p,z+.07,.56,.23,iron,.385)
            for k in (-1,1):
                w.box(s+k*.81,z-.06,.32,.17,h+.15,sills if crown else clay,.063)
            w.box(s,z-.17,4.76,.31,.17,stone,.137)
            if i==7 or crown:
                w.box(s,z+h,4.82,.32,.19,sills,.14)
            if i==7 and m.detail:
                for j in range(-5,6):
                    w.box(s+j*.416,30.78-.012*j*j,.36,.38,.48,sills,.18)


def courtyard(m):
    # Paired ranks on the rear wings, fewer openings in exposed flank masonry.
    for a,b,positions,first in [
            (0,1,[1.5,3.5,6.85,8.85],1),(4,5,[1.31,3.25,5.1,6.94],1),
            (2,3,[1.86],1),(5,6,[2,5.3,12,15,21,24],5),
            (7,0,[3.3,6.4,13.1,16.2,22.7,25.5],1)]:
        w = m.wall(plan[a],plan[b])
        for z in levels[first:]:
            for s in positions:
                sash(w,s,z,1.24,2.03,.045,m.detail)
                if m.detail:
                    w.box(s,z-.12,1.48,.21,.12,"bc9377",.08)
                    w.panel(s,z+2.03,1.47,.2,"824737",.052)


def roof(m):
    deck = "938a7d"
    for a,b in zip(plan,plan[1:]+plan[:1]):
        w = m.wall(a,b)
        w.box(w.length/2,35.4,w.length-.16,.18,.32,"98725b",-.1)
    west = [(-11.13,-5.09),(-7.04,-5.09),(-7.04,2.82),(-7.57,2.82),
            (-7.57,12.43),(-11.13,12.43)]
    m.prism(west,35.4,38.7,brick("885646"),deck)
    m.box(9.63,9.71,35.4,3.08,5.46,3.3,"ad8269",top="b7b4a9")
    m.box(-7.06,-11.62,35.4,8.12,4.91,4.8,brick("955a45"),top="c7c3b9")
    for x,y,z in [(0,6.9,35.4),(6.7,-4.6,35.4),(-9.2,7,38.7),
                  (-9.2,3.7,38.7),(9.6,10,38.7),(6,-12.4,35.4),(8.5,-12.4,35.4)]:
        m.box(x,y,z,2.02,1.52,.59,"696664",top="bbb9ae")
        if m.detail:
            m.column(x,y,z+.59,.57,.1,iron,10)
            m.column(x,y,z+.69,.19,.06,"94948d",8)
    for x,y in [(-.8,.4),(.05,.45),(-.39,1.2)]:
        m.column(x,y,35.4,.29,1.31,iron,8,cap="c2beb0")
    # Tank on solid curb with continuous seat under the staves.
    x,y = -7.0,-11.62
    n = 18 if m.detail else 10
    m.column(x,y,40.2,1.88,.51,iron,n)
    m.column(x,y,40.71,1.78,3.18,"a87d55",n)
    if m.detail:
        for z in (40.9,41.46,42.23,43.14,43.72):
            m.column(x,y,z,1.82,.075,iron,n)
    m.column(x,y,43.89,1.94,.78,"876348",n,upper=.09)
    m.cap([(x+1.94*cos(2*pi*j/n),y+1.94*sin(2*pi*j/n)) for j in range(n)],43.89,shade)


def build(m):
    m.prism(plan,0,35.4,clay,"a69d91")
    street(m)
    courtyard(m)
    roof(m)
