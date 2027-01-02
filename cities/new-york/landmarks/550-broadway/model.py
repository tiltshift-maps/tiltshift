"""The former Tiffany premises on Broadway. Local +Y looks out to the street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="550 Broadway", at=[-73.99801472, 40.72356], angle=57.497963,
             group="building", replace=[[0, 0, 3, 3]],
             frame=420, view=[-0.15, 11.25, 14.2, 20.39, 36, 128])

cream, pale, sand = "e6d5b4", "fff0d3", "bba783"
wine, iron, tin = metal("623748"), metal("302e35"), metal("99a6a5")
front = 11.343


def build(m):
    # Intersections with the uncut 25.3 m wall of command 256.
    ring = [(-5.551,-11.343),(4.820,-11.343),(4.855,11.343),(-5.547,11.343)]
    m.prism(ring, 0, 21.55, brick("a07c68"), cap=False)
    m.prism(ring[:2]+[(4.854,10.59),(-5.547,10.59)],21.55,22.818,
            brick("a07c68"), cap="d1cbc0")
    wall = m.wall(ring[2], ring[3])

    # Fit the ironwork between party walls. Keep original bay coordinates
    # for occupancy so both meshes retain the same lit rooms.
    scale = wall.length / 11.098

    def across(x):
        return ring[2][0] - scale*(5.551-x)

    def face(x, z, w, h, tint, out):
        wall.panel(scale*(5.551-x), z, scale*w, h, tint, out)

    def trim(x, z, w, h, tint, reach, start=-.025):
        m.box(across(x), front+(reach+start)/2, z, scale*w, reach-start, h, tint)

    # The iron front has a projecting shop window on either side of the entry.
    face(0, 0, 11.08, 5.08, iron, .025)
    for x,w,door in [(4.08,1.63,True),(1.89,2.55,False),(-.37,1.78,True),(-3.18,3.54,False)]:
        d = .065 if door else .45
        if not door:
            trim(x, 0, w, 3.32, iron, .40)
            trim(x, .41, w+.06, .082, metal("716768"), .48)
        face(x, .1 if door else .52, w-.12, 3.13 if door else 2.7,
             glass("34414a" if door else "64818a"), d)
        if door:
            trim(x, 0, .075, 3.3, iron, .108)
            if m.detail:
                for side in (-1,1):
                    trim(x+side*.13, 1, .035, .7, sand, .157)
        if m.detail:
            for side in (-1,1):
                trim(x+side*(w/2-.02), .04, .065, 3.25, iron, d+.036)
    for x in (-5.24,5.24):
        trim(x, 0, .57, 5.07, iron, .275)
        trim(x, 0, .60, .6, metal("464146"), .346)
    for i in range(5):
        face((i-2)*1.987, 3.43, 1.88, .79, glass("85999a"), .09)
    for z,h,d in [(3.31,.1,.5),(4.28,.12,.235),(4.98,.14,.35)]:
        trim(0,z,10.99,h,iron,d)
    for x,w in [(0,5.35),(-4,1.85),(4,1.85)]:
        trim(x,4.48,w,.38,metal("454046"),.15)
        if m.detail:
            face(x,4.55,w-.15,.24,iron,.17)

    # Three tall transomed floors. Two engaged shafts frame a triplet.
    face(0, 5.12, 11.08, 16.4, cream, .023)
    for row,(z,h) in enumerate([(5.29,4.07),(9.97,3.71),(14.36,3.16),(18.54,2.67)]):
        for j in range(5):
            x = (j-2)*1.95
            w = 1.74 if j in (0,4) else 1.68
            pane = room_window(("526674","667884","425867")[(j+row)%3],x,front,z)
            face(x,z,w+.15,h,wine,.052)
            face(x,z+.09,w,h-.18,pane,.08)
            if row < 3:
                trim(x,z+h-.99,w+.1,.12,cream,.153)
                if m.detail:
                    trim(x,z+h-1.08,w,.078,wine,.125)
            if m.detail:
                for side in (-1,1):
                    trim(x+side*(w/2+.033),z,.06,h,wine,.122)
                    if j in (0,4):
                        trim(x+side*.53,z+.09,.044,h-.18,wine,.108)
        trim(0,z-.144,10,.127,pale,.208)
    for x in (-5.19,5.19):
        trim(x,5.12,.65,16.42,cream,.24)
        for z in (5.26,13.74,17.68,21.19):
            trim(x,z,.69,.26,pale,.33)
        if m.detail:
            for dx in (-.2,-.1,0,.1,.2):
                trim(x+dx,5.71,.055,7.91,pale,.275,.215)
            for z in (5.6,13.53,17.47):
                trim(x,z,.49,.18,sand,.29)
    for x in (-2.925,2.925):
        for z,top in [(5.14,13.96),(14.08,17.85)]:
            m.column(across(x),front+.12,z,.18,top-z,cream,12 if m.detail else 7,upper=.135)
            m.column(across(x),front+.12,top-.42,.15,.32,pale,10,upper=.29)
            trim(x,top-.1,.59,.11,sand,.421)
            trim(x,z,.49,.22,pale,.36)
            if m.detail:
                for dz in (.25,.34,.66):
                    m.column(across(x),front+.12,z+dz,.212,.062,pale,12)
                for dx in (-.17,0,.17):
                    trim(x+dx,top-.31,.078,.19,cream,.404,.26)
        trim(x,4.52,.31,.59,iron,.425)
    for z,h,d,c in [(13.96,.13,.46,pale),(14.09,.07,.33,sand),
                    (17.82,.19,.37,sand),(18.01,.15,.56,cream),(18.16,.1,.71,pale),
                    (21.25,.13,.29,sand),(21.38,.17,.47,pale)]:
        trim(0,z,11.06,h,c,d)

    # Guard surmounts the projecting fifth-floor sill.
    for z in (18.37,19.12):
        trim(0,z,9.72,.063,iron,.61,.53)
    count = 54 if m.detail else 18
    for i in range(count+1):
        trim(-4.83+i*9.66/count,18.25,.041 if i%3 else .071,.92,iron,.59,.55)

    # Standing seam metal brow, closing back onto the flat roof.
    m.prism([(-5.52,10),(4.824,10),(4.824,11.7),(-5.52,11.7)],21.55,22.99,tin,
            roof=[(-5.52,10),(4.824,10),(4.824,10.7),(-5.52,10.7)])
    for i in range(15):
        x=across((i-7)*.78)
        m.beam((x,11.72,21.53),(x,10.72,22.99),.036,metal("697675"),4)
    m.box(across(0),10.47,22.97,11.08*scale,.67,.09,pale)
    for x in (-5.42,4.69):
        m.box(x,-.64,22.818,.22,21.34,.33,sand,top=cream)
    m.box(-.36,-11.2,22.818,9.88,.24,.3,cream)

    # Two unequal roof lights, the smaller one transverse to the larger.
    for x,y,w,d,rise in [(0,5.55,4.36,1.82,.49),(-.24,-3.27,4.18,5.22,.86)]:
        m.box(x,y,22.818,w+.18,d+.18,.24,iron)
        for side in (-1,1):
            a,b = x-side*w/2,x+side*w/2
            e = y-side*d/2
            m.quad((a,e,23.058),(b,e,23.058),(b,y,23.058+rise),(a,y,23.058+rise),glass("50616b"))
            m.tri((b,e,23.058),(b,y+side*d/2,23.058),(b,y,23.058+rise),iron)
            for i in range(7 if m.detail else 3):
                u = x-w/2+i*w/(6 if m.detail else 2)
                m.beam((u,e,23.06),(u,y,23.06+rise),.045,tin,4)
        m.box(x,y,23.026+rise,w+.12,.12,.09,tin)
    m.box(3.73,6.32,22.818,1.57,2.15,.66,metal("7c8780"))
    m.box(3.73,6.32,23.478,1.65,2.21,.11,tin)
    if m.detail:
        for y in (5.88,6.76):
            m.column(3.73,y,23.588,.38,.06,iron,10)
    rear = m.wall(ring[0],ring[1])
    rear_scale = rear.length / 11.098
    for z in (1.1,5.92,10.51,14.91,18.89):
        for i in range(4):
            s=1.53+2.68*i
            rear.panel(s*rear_scale,z,1.56,2.66,iron)
            rear.panel(s*rear_scale,z+.13,1.32,2.39,room_window("51636a",*rear.pt(s,z)),.068)
            if m.detail:
                rear.box(s*rear_scale,z-.1,1.8,.36,.14,sand)
                rear.panel(s*rear_scale,z+1.3,1.39,.08,iron,.095)
