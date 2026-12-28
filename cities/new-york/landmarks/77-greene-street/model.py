"""Fernbach loft house on the west side of Greene, looking up the lot."""
from math import cos, sin, pi
from art import brick, glass, metal, window

PLACE = dict(name="77 Greene Street", at=[-74.00084613, 40.72358234],
             angle=57.25278, group="building", view=[0, -12, 15.35, 21.18, 43, -60], frame=320,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(2.94, -12.666), (3.664, -12.666),
                           (3.669, 12.09), (2.94, 12.09)]])

ivory = "eee6d7"
shade = "b8aea1"
iron = metal("282a34")
edge = metal("484953")
sash = "ddd5c6"
oak = "40302b"
front = -12.667
levels = [(5.8, 9.6), (10.4, 13.93), (14.7, 17.85), (18.6, 21.42)]


def build(m):
    # Preserve the slight skew of the long boundaries. The infill sits
    # behind the street pilasters and the rounded reveals.
    outline = [(-3.671, front), (-3.14, front), (-3.14, -12.31),
               (3.14, -12.31), (3.14, front), (3.665, front), (3.67, 12.667), (-3.666, 12.667)]
    m.prism(outline, 0, 22.98, brick("a27b69"), cap="dad6ca")

    def band(x, z, w, d, h, paint, y=front):
        m.box(x, y, z, w, d, h, paint)

    def pane(x, y, z, w, h, paint):
        a, b = x-w/2, x+w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # A pair of radiused shoulders and flat crowns. Each moulding
    # follows the same two centres through a sequence of stepped reveals.
    def arch(x, head, finish):
        n = 5 if m.detail else 2
        last = None
        profiles = [(.17,-12.37,shade), (.23,-12.49,ivory), (.34,-12.67,shade),
                    (.39,-12.71,ivory)]
        if m.detail:
            profiles += [(.415,-12.675,shade), (.45,-12.70,ivory)]
        for r, y, paint in profiles:
            curve = []
            for side in (-1, 1):
                for j in range(n+1):
                    a = pi*(1 if side < 0 else .5) - pi*j/(2*n)
                    curve.append((x+side*.56+r*cos(a), y, head-.34+r*sin(a)))
            if last:
                for a,b,c,d in zip(last,last[1:],curve,curve[1:]):
                    m.quad(a,b,d,c,paint)
            last = curve
        for a,b in zip(last,last[1:]):
            m.quad(a,b,(b[0],front,finish),(a[0],front,finish),ivory)

    for side in (-1, 1):
        x = side*3.4
        band(x, 0, .52, .08, 22.28, shade)
        for lo, hi in [(0,5.45),(5.45,10.1),(10.1,14.4),(14.4,18.3),(18.3,22.28)]:
            count = round((hi-lo)/.49) if m.detail else 1
            for j in range(count):
                band(x, lo+j*(hi-lo)/count, .52, .15, (hi-lo)/count-.035, ivory)
        band(side*3.08, 0, .18, .44, 22.28, ivory, -12.51)

    # Two double doors, a single display case and three transoms.
    band(0, 0, 6.1, .08, 4.65, oak, -12.31)
    for x in (-2,0,2):
        paint = window("947c63") if x==2 else glass("514a46")
        pane(x,-12.38,.73,1.53,2.55,paint)
        pane(x,-12.38,3.56,1.5,.74,glass("675a50"))
        if x!=2:
            band(x,.08,.14,.1,3.31,oak,-12.41)
            if m.detail:
                for s in (-1,1):
                    band(x+s*.105,1.03,.03,.08,.39,metal("bf9f71"),-12.49)
        band(x,.02,1.65,.29,.12,shade,-12.5)
        band(x,.66,1.6,.13,.07,oak,-12.41)
    band(0,4.55,6.22,.38,.61,ivory,-12.49)

    pane(0,-12.335,5.15,6.25,17.15,ivory)
    for i,(sill,head) in enumerate(levels):
        belt = sill-.56
        band(0,belt,6.32,.57,.32,iron,-12.59)
        band(0,belt+.32,6.45,.68,.1,edge,-12.62)
        band(0,sill-.14,6.15,.39,.15,ivory,-12.5)
        if m.detail:
            band(0,belt-.06,6.28,.43,.08,edge,-12.57)
        for x in (-2,0,2):
            h = head-sill
            paint = (window if (i,x) in {(0,2),(2,-2),(3,0)} else glass)(
                ["5a6a70","53616b","72838a"][1+x//2])
            pane(x,-12.36,sill,1.48,h-.12,paint)
            arch(x,head,levels[i+1][0]-.55 if i<3 else 22.11)
            for sign in (-1,1):
                band(x+sign*.77,sill,.09,.12,h-.32,sash,-12.4)
            band(x,sill+h*.49,1.53,.085,.075,sash,-12.42)
            if m.detail:
                pane(x,-12.413,sill,.029,h-.16,sash)
                band(x,sill+h-.19,1.42,.085,.06,sash,-12.405)
        # Black half columns at the margins and free-standing inner shafts.
        for x in (-3,-1,1,3):
            height = head-.34-sill
            m.column(x,-12.55,sill,.139,height,iron,10 if m.detail else 6,upper=.116)
            band(x,sill,.36,.38,.22,iron,-12.54)
            band(x,head-.47,.36,.4,.14,iron,-12.55)
            if m.detail:
                for z,r in [(sill+.22,.17),(sill+height*.46,.15),(head-.57,.16)]:
                    m.column(x,-12.55,z,r,.08,edge,10)
                m.column(x,-12.55,head-.56,.13,.11,iron,10,upper=.21)
    for x in (-1,1):
        m.column(x,-12.55,.1,.18,4.45,ivory,12)
        for z in (0,4.36):
            band(x,z,.46,.46,.2,shade,-12.55)
        if m.detail:
            for j in range(7):
                a = pi*j/6
                m.column(x+.18*cos(a),-12.55-.18*sin(a),.24,.017,1.32,sash,5)
            m.column(x,-12.55,1.55,.2,.1,ivory)
    if m.detail:
        for j in range(16):
            band((j-7.5)*.39,4.96,.17,.35,.17,iron,-12.65)

    # The escape has one narrow landing per loft and a continuous
    # sloping run on the right, rising beyond the crown.
    for i,(sill,head) in enumerate(levels):
        z = sill+.08
        end = levels[i+1][0]+.08 if i<3 else 23.24
        band(0,z-.1,1.79,1.21,.105,iron,-13.02)
        band(0,z+.89,1.79,.062,.064,iron,-13.6)
        for s in (-1,1):
            band(.865*s,z,.055,.06,.91,iron,-13.6)
            band(.865*s,z+.89,.054,1.05,.06,edge,-13.1)
            if m.detail:
                for k in (0,.85):
                    m.beam((s*k,-13.6,z+.06),(s*(.85-k),-13.6,z+.88),.024,iron,4)
                band(s*.855,z+.09,.05,1.06,.055,iron,-13.08)
        band(0,z,.045,.06,.9,iron,-13.6)
        for x in (.26,.83):
            m.beam((x,-13.56,z),(x,-12.75,end),.049,iron,4)
        if m.detail:
            for j in range(1,14):
                band(.545,z+(end-z)*j/14,.58,.09,.039,edge,-13.56+.81*j/14)
    band(-.87,3.6,.058,.07,2.3,iron,-13.56)

    band(0,22.05,7.32,.48,.93,iron,-12.54)
    for z,d,h in [(22.01,.63,.13),(22.89,.81,.21),(23.1,1,.22)]:
        band(0,z,7.33,d,h,edge if z==22.89 else iron,-12.64)
    for j in range(-3,4):
        x=j*1.04
        band(x,22.11,.21,.48,.8,iron,-12.88)
        if m.detail:
            for z in (22.15,22.7):
                band(x,z,.26,.53,.13,edge,-12.92)

    # Pale membrane with edge flashings and small low service fittings.
    for s in (-1,1):
        band(s*3.58,22.98,.16,24.82,.34,shade,.25)
    band(0,22.98,7,.17,.34,shade,12.58)
    for x,y,w,d in [(-2.68,9.76,1.33,2.1),(-2.97,2.48,.63,1.04),(1.7,-6,.74,.79)]:
        band(x,22.98,w,d,.26,"938c80",y)
        band(x,23.24,w+.06,d+.06,.065,"bab7ad",y)
        if m.detail:
            for k in range(-2,3):
                band(x,23.305,w*.7,.053,.025,edge,y+k*d*.13)

    for i,(z,top) in enumerate([(.45,4.5)]+levels):
        for x in (-2,0,2):
            paint = (window if (i,x) in {(1,-2),(2,2),(4,0)} else glass)("53616a")
            pane(x,12.694,z, -1.26, top-z-.45,paint)
            band(x,z-.12,1.46,.21,.12,shade,12.7)
            if m.detail:
                band(x,(z+top)/2-.23,1.26,.11,.06,oak,12.72)
                band(x,top-.46,1.52,.18,.18,shade,12.68)
