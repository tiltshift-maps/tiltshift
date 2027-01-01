"""Seventh Avenue at the midblock between West 29th and 30th."""
from art import ashlar, brick, glass, metal, room_window, lit

PLACE = dict(name="345 Seventh Avenue", at=[-73.99241005, 40.74805772],
             angle=-29, group="building", view=[0, 0, 51, 18.24, 60, 86],
             replace=[[0, 0, 5, 5]])

# Grid east is toward the service court. Roof breaks translated from tile
# coordinates to fit the newer photogrammetric walls.
south, north = -15.005, 15.55
rear = [(11.521,-15.002), (11.517,4.768), (9.611,4.767), (9.609,9.779),
        (11.515,9.78), (11.514,14.433), (4.466,14.431), (4.466,15.553)]
malt = brick("997567")
pier = brick("b09179")
side = brick("93705e")
trim = ashlar("dbc6a4")
frame = metal("39373a")
deck = "aca699"


def build(m):
    def pane(w, s, z, width, height):
        color = room_window("536574", *w.pt(s,z))
        if m.detail:
            w.panel(s,z-.08,width+.15,height+.16,frame,.046)
            w.panel(s,z+height*.49,width,.085,frame,.13)
        w.panel(s,z,width,height,color,.09)

    # The middle three triplets carry through each of the flanking setbacks.
    levels = [(0,62.15,-11.042,-11.042,-11.042,0,17),
              (62.15,69.1,-9.6,-11.042,-9.6,17,19),
              (69.1,76.7,-7.69,-9.6,-7.69,19,21),
              (76.7,83.8,-5.77,-7.69,-5.77,21,23),
              (83.8,90.8,-4.02,-5.77,-4.31,23,25)]
    for base, top, left, center, right, first, last in levels:
        ring = [(left,south)] + rear + [(right,north)]
        if first:
            ring += [(right,5.16),(center,5.16),(center,-5.38),(left,-5.38)]
        m.prism(ring,base,top,side,cap=deck)
        bounds = [base+(top-base)*i/2 for i in range(3)] if first else (
            [0,5.8,10.1]+[14+(top-14)*i/14 for i in range(15)])
        rows = list(zip(bounds,bounds[1:]))
        for x, hi, lo, count in [(right,north,5.16,2),(center,5.16,-5.38,3),
                                  (left,-5.38,south,2)]:
            w = m.wall((x,hi),(x,lo))
            span = hi-lo
            pitch = span/count
            w.panel(span/2,base,span,top-base,malt,.022)
            for b in range(count):
                c = pitch*(b+.5)
                for floor,(a,t) in enumerate(rows,first):
                    if floor == 0:
                        w.panel(c,.18,pitch-.23,5.2,glass("394c56"),.08)
                        w.panel(c,3.12,pitch-.2,.77,frame,.12)
                        if m.detail:
                            for k in (-1,0,1):
                                w.panel(c+k*pitch/4,.2,.085,5.15,frame,.16)
                        continue
                    for k in (-1,0,1):
                        pane(w,c+k*pitch*.267,a+.69,pitch*.219,t-a-1.28)
                    if m.detail and floor>2:
                        w.panel(c,a+.41,pitch*.81,.11,pier,.075)
                        for k in (-1,1):
                            w.panel(c+k*pitch*.136,a-.42,.115,.68,pier,.08)
                foot = base or 10.1
                for k in (-1,1):
                    s=c+k*(pitch/2-.14)
                    if not m.detail:
                        w.panel(s,foot,.274,top-foot,pier,.18)
                        w.panel(s,top-1.04,.28,1.29,trim,.22)
                        continue
                    w.box(s,foot,.274,.28,top-foot+.12,pier,.10)
                    w.box(s,top-1.04,.28,.34,1.29,trim,.13)
                    if m.detail:
                        w.panel(s,top-.9,.09,.79,"987762",.32)
                if m.detail:
                    for k in (-1,0,1):
                        w.panel(c+k*.42,top-.48,.19,.36,trim,.13)
            w.box(span/2,top-.16,span,.4,.23,trim,.09)
            if not first:
                for z,h,d in [(5.39,.43,.35),(9.52,.64,.43),(13.84,.31,.52)]:
                    w.box(span/2,z,span,d,h,trim,.13)
                    if m.detail:
                        w.box(span/2,z-.12,span,d+.07,.12,"806450",.15)
                if m.detail:
                    for b in range(count):
                        for k in (-1,1):
                            w.box((b+.5+k*.445)*pitch,5.8,.31,.38,3.84,trim,.11)
                        for k in range(9):
                            w.panel((b+(k+.5)/9)*pitch,9.62,.11,.39,"aa9177",.38)

        # Long lot walls have ranks of fours, thinning at the street edge.
        for sign,x,end,y in [(-1,left,11.52,south),(1,right,4.466,north),
                             (1,4.466,11.514,14.433)]:
            w = m.wall((x,y),(end,y)) if sign<0 else m.wall((end,y),(x,y))
            for b in range(12):
                pos=-10.04+1.77*b+(.55 if b>=4 else 0)+(.42 if b>=8 else 0)
                if x+.71<pos<end-.69:
                    for floor,(a,t) in enumerate(rows,first):
                        if floor>=4:
                            pane(w,abs(pos-w.a[0]),a+.72,1.36,t-a-1.34)
                            if m.detail and (floor*7+b*19+sign)%31==0:
                                w.box(abs(pos-w.a[0]),a+.74,.75,.45,.42,metal("b9b6aa"),.18)
            if m.detail:
                w.box(w.length/2,top-.15,w.length,.24,.2,trim)
            else:
                w.panel(w.length/2,top-.15,w.length,.2,trim,.13)
        for y0,y1 in [(-15,4.76),(9.78,14.43)]:
            w=m.wall((11.52,y0),(11.52,y1))
            for floor,(a,t) in enumerate(rows,first):
                if floor>=4:
                    for i in range(9 if y0<0 else 2):
                        pane(w,1.29+i*2.03,a+.76,1.13,t-a-1.46)

    # Projecting masonry at the division after the first four south sashes.
    m.box(-3.57,south-.16,13.9,.48,.38,77.25,pier,top=trim)
    m.box(-3.57,south-.16,90.9,.57,.47,.34,trim)

    entry=m.wall((-11.042,5.16),(-11.042,-5.38))
    c=5.27
    entry.box(c,0,3.61,.44,6.25,frame,.23)
    entry.panel(c,.04,3.39,6.15,metal("dacfc1"),.48)
    entry.panel(c,.06,2.22,4.46,glass("594738"),.53)
    entry.box(c,4.67,2.93,1.35,.12,frame,.99)
    for s in (-1,1):
        entry.panel(c+s*1.06,.08,.075,4.29,lit("ffd293"),.6)
        entry.panel(c+s*.48,.11,.89,2.42,glass("636e71"),.57)

    # Upper roof and its irregular raised service spine.
    m.prism([(-2.88,south),(9.61,south),(9.61,5),(9.609,9.779),
             (11.515,9.78),(11.514,14.433),(4.466,14.431),(4.466,north),
             (-2.88,north)],90.8,94.6,malt,cap=deck)
    attic=m.wall((-2.88,north),(-2.88,south))
    for i in range(16):
        attic.panel(1.22+1.87*i,91.62,1.18,1.66,glass("495960"),.08)
    attic.box(15.27,94.3,30.55,.32,.32,trim)
    spine=[(-.84,-8.66),(2.86,-8.66),(2.86,-5.32),(4.39,-5.32),
           (4.39,-2.7),(9.61,-2.7),(9.61,9.78),(11.51,9.78),
           (11.51,14.43),(4.46,14.43),(4.46,15.55),(.6,15.55),
           (.6,9.5),(6.11,9.5),(6.11,5.35),(3.4,5.35),(3.4,8.21),(-.84,8.21)]
    m.prism(spine,94.6,97.9,brick("92705e"),cap="c6bfb0")
    for x,y,r,h in [(7.8,-.75,1.45,3.85),(7.8,3,1.47,3.85),(1.25,-1,1.92,5.4)]:
        n=12 if m.detail else 8
        m.column(x,y,97.9,r*.73,.82,frame,n)
        m.column(x,y,98.72,r,h, "967050" if r<1.6 else "655c53",n)
        m.column(x,y,98.72+h,r+.13,.91,metal("bd9270" if r<1.6 else "656363"),n,upper=.11)
        if m.detail:
            for z in (.22,h*.39,h*.71,h-.17):
                m.column(x,y,98.72+z,r+.04,.085,frame,n,cap=False)
    for x,y,z in [(3,-12.7,94.6),(7,-12.7,94.6),(9.1,12,97.9)]:
        m.box(x,y,z,3.25,3.35,1.57,metal("93918a"),top="cac7bc")
        m.column(x,y,z+1.57,1.29,.19,frame,10)
        if m.detail:
            for i in range(3):
                m.box(x,y,z+1.78,2.32,.18,.07,"bab8af",i*1.047)
