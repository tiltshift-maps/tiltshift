"""Lipton Hall. Local +X faces Washington Square, +Y Washington Place."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Lipton Hall", at=[-73.99956118, 40.73158158],
             angle=-32.8146, group="building", view=[2, 3, 26, 19.06, 62, -100],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-24.54, -3.32), (-23.75, -3.32),
                           (-23.75, 5.66), (-24.54, 5.66)]])

red = brick("aa6047")
rib = brick("bc7456")
stone = "ebd9b7"
shade = "a69279"
roof = "bcb4a5"
iron = metal("302f30")
slate = metal("636664")
# Interlocking survey planes, aligned on the city's two street lines.
tower = [(-24.54,-6.64),(-23.28,-6.64),(-23.28,-5.15),(-18.02,-5.15),
         (-18.02,-.24),(-8.8,-.24),(-8.8,1.74),(5.78,1.74),(5.78,-.23),
         (20.85,-.23),(20.85,16.24),(-20.84,16.24),(-20.84,5.66),(-24.54,5.66)]
court = [(-18.02,-12.76),(-13.96,-12.76),(-13.96,-17.16),(5.78,-17.16),
         (5.78,1.74),(-8.8,1.74),(-8.8,-.24),(-18.02,-.24)]
attic = [(-14.17,5),(-10.46,5),(-10.46,3.2),(8.2,3.2),(8.2,1.18),
         (18.86,1.18),(18.86,14.35),(-12.4,14.35),(-12.4,7.42),(-14.17,7.42)]


def build(m):
    m.prism(tower, 0, 45.6, red, roof)
    m.prism(court, 0, 4.6, red, roof)
    m.box(13.315,-8.695,0,15.07,16.93,27.3,red,top=roof,bottom=False)
    m.prism(attic,45.6,49,rib,roof)
    for x,y,w,d,z,h in [(-11.67,-12.78,4.6,6.76,4.6,2.3),
                         (-14.09,-7.02,4.08,3.89,4.6,6.1),
                         (11.58,5.8,2.42,6.1,49,2.8),
                         (7.34,7.85,6.1,6.26,49,11.2)]:
        m.box(x,y,z,w,d,h,red,top=roof,bottom=False)

    def casement(wall,s,z,width,h=1.63,street=True):
        paint = room_window("405666", *wall.pt(s,z))
        if m.detail:
            wall.panel(s,z-.08,width+.16,h+.18,iron,.055)
        wall.panel(s,z,width,h,paint,.105)
        if m.detail and width>.85:
            wall.panel(s,z+h*.69,width,.069,iron,.15)
            for dx in ((-.25,0,.25) if width>1.8 else (0,)):
                wall.panel(s+width*dx,z,.065,h,iron,.15)
            if street:
                wall.panel(s,z-.1,width+.2,.088,shade,.14)

    def rows(wall,bays,start,end):
        for k in range(start,end):
            for s,width in bays:
                casement(wall,s,7.88+(k-2)*2.88,width,1.2 if width<.8 else 1.65,False)

    # Court-facing returns, lower wing, recessed top storey.
    for a,b,count,start,end in [
        ((-18.02,-.24),(-8.8,-.24),3,2,15),
        ((-8.8,1.74),(5.78,1.74),5,2,15),
        ((5.78,-.23),(20.85,-.23),5,9,15),
        ((5.78,-.23),(5.78,-17.16),5,2,9),
        ((-20.84,16.24),(-20.84,5.66),3,2,15),
        ((-24.54,5.66),(-24.54,-6.64),3,6,15),
        ((18.86,14.35),(-12.4,14.35),10,15,16),
        ((18.86,1.18),(18.86,14.35),4,15,16),
        ((-10.46,3.2),(8.2,3.2),6,15,16),
        ((8.2,1.18),(18.86,1.18),3,15,16),
        ((-12.4,14.35),(-12.4,7.42),2,15,16)]:
        wall=m.wall(a,b)
        rows(wall,[((i+.5)*wall.length/count,1.56) for i in range(count)],start,end)

    park=m.wall((20.85,-17.16),(20.85,16.24))
    place=m.wall((20.85,16.24),(-20.84,16.24))
    # Broad steel casements flank very narrow bathroom lights.
    slots=[6.2+i*5.12 for i in range(7)]
    long=[(1.66,1.23),(4.25,1.22),(39.6,1.45)]
    long += [(x,.55) for x in slots]+[(x+2.56,2.32) for x in slots[:-1]]
    short=[(1.62,1.43),(4.18,1.44),(6.62,1.48),(9.12,1.45),
           (11.73,1.56),(14.69,1.56),(18.7,1.55),(22.02,2.44),
           (24.67,.55),(27.32,2.44),(31.07,1.85)]
    door=11.32+2.56
    for wall,bays in [(place,long),(park,short)]:
        width=wall.length
        wall.box(width/2,0,width,.35,.57,shade)
        wall.box(width/2,6.61,width,.46,.59,stone)
        if m.detail:
            wall.box(width/2,7.14,width,.62,.11,shade)
            wall.box(width/2,.49,width,.44,.13,stone)
            for i in range(1,14):
                wall.panel(width/2,.56+i*.445,width,.041,"844734",.025)
        for s,w in bays:
            low=wall is park and s<17
            for k in range(9 if low else 15):
                if wall is park and s==9.12 and k<2:
                    continue
                if wall is place and abs(s-door)<.1 and k<3:
                    continue
                if k<2 and w<.8:
                    wall.panel(s,.64+k*2.98,.82,2.98,stone,.07)
                    continue
                z=(.98,4.14)[k] if k<2 else 7.88+(k-2)*2.88
                casement(wall,s,z,w,1.18 if w<.8 else (2.04 if k<2 else 1.66))
        # Rusticated brick corner piers and pale cornice returns.
        for s in ([.48,width-.48] if wall is place else [.49,5.39,13.16,17.45,width-.48]):
            high=wall is place or s>17
            stop=45.6 if high else 27.3
            wall.box(s,7.26,.8,.26,stop-7.26,rib)
            if m.detail:
                for n in range(int((stop-7.3)/.53)):
                    wall.panel(s,7.48+n*.53,.81,.059,"864737",.17)
        for s in (slots if wall is place else [24.67]):
            if wall is place and abs(s-door)<3:
                continue
            if not m.detail:
                wall.panel(s,7.25,1.38,2.68,stone,.19)
                wall.panel(s,7.56,.54,1.87,glass("384651"),.24)
                continue
            wall.arch(s,7.25,1.38,2.68,stone,.19)
            wall.arch(s,7.56,.54,1.87,glass("384651"),.24)
            if m.detail:
                wall.box(s,7.25,2.06,.56,.34,stone)
        # Paired brick fins around the limestone strips on the two upper floors.
        start=0 if wall is place else 16.93
        mid=(start+width)/2
        wall.box(mid,38.81,width-start,.46,.18,shade)
        wall.box(mid,45.34,width-start,.54,.26,stone)
        for s in (slots if wall is place else [24.67]):
            wall.panel(s,39.03,1.42,6.42,stone,.045)
            for side in [-1,1]:
                c=s+side*.86
                if m.detail:
                    wall.box(c,38.84,.59,.55,6.89,rib)
                else:
                    wall.panel(c,38.84,.59,6.89,rib,.26)
                if m.detail:
                    wall.box(c,45.62,.72,.68,.29,stone)
                else:
                    wall.panel(c,45.62,.72,.29,stone,.33)
                if m.detail:
                    wall.box(c,38.56,.45,.54,.39,stone)
                    wall.panel(c,39.04,.12,6.51,shade,.32)
            if m.detail:
                wall.box(s,45.44,1.23,.59,.54,stone)
                m.column(*wall.xy(s),45.98,.31,.48,stone,6,.11)
        if m.detail:
            for i in range(int((width-start)/.54)):
                wall.box(start+.28+i*.54,45.07,.21,.44,.28,stone)

    # Arched park entrance and projecting pale lintel.
    park.arch(9.12,.04,3.12,6.12,"7b4232",.13)
    park.arch(9.12,.08,2.65,5.76,"492e28",.18)
    park.box(9.12,3.76,2.86,.58,.32,stone,.12)
    for side in (-1,1):
        park.box(9.12+side*1.14,0,.28,.48,3.76,stone,.11)
        park.panel(9.12+side*.48,.14,.91,3.58,iron,.25)
        park.panel(9.12+side*.48,.55,.75,2.37,glass("576162"),.3)
    park.box(8.46,26.6,16.92,.72,.57,stone)
    park.box(8.46,27.12,16.92,.94,.18,shade)
    # Washington Place portal extends through the belt to the third floor.
    place.box(door,.04,5.34,.64,10.12,stone,.11)
    place.panel(door,.12,1.95,3.29,iron,.48)
    for sign in (-1,1):
        place.panel(door+sign*.43,.38,.76,2.81,glass("776349"),.54)
        c=door+sign*2.11
        place.box(c,.12,.67,.87,10.39,stone,.2)
        place.box(c,10.41,.95,.95,.33,shade,.2)
        m.column(*place.xy(c,.22),10.74,.32,.55,stone,8,.15)
    for z in (4.16,7.73):
        place.panel(door,z,2.39,1.95,glass("354550"),.49)
        if m.detail:
            for i in range(-3,4):
                place.panel(door+i*.3,z,.065,1.95,iron,.54)
    place.box(door,3.35,2.92,1.12,.25,stone,.26)
    place.box(door,6.7,5.7,1.27,.42,stone,.22)

    # Flat roofs, copings, service core with screened vents and smaller housings.
    for outline,z in (((tower,45.6),(attic,49)) if m.detail else ()):
        for wall in m.walls(outline):
            wall.box(wall.length/2,z-.16,wall.length,.31,.24,shade,-.14)
    for wall in m.walls([(4.29,4.72),(10.39,4.72),(10.39,10.98),(4.29,10.98)]):
        wall.box(wall.length/2,59.86,wall.length+.22,.4,.34,stone)
        for c in (1.62,wall.length-1.62):
            wall.panel(c,55.55,1.48,2.86,slate,.06)
            if m.detail:
                for k in range(8):
                    wall.panel(c,55.63+k*.36,1.5,.09,iron,.12)
    m.column(-6.85,9.3,49,.83,1.55,slate,12)
    m.column(-6.85,9.3,50.55,.97,.17,iron,12)
    if m.detail:
        for x,y,z in [(-16.6,10,45.6),(-16.6,7.8,45.6),(-20.3,2,45.6),
                      (-6,-6,4.6),(-6,-9,4.6),(1,-6,4.6),(1,-9,4.6)]:
            m.box(x,y,z,2.16,1.68,.76,slate,top="999890")
            m.column(x,y,z+.76,.62,.09,iron,10)
        for side in (-1,1):
            x=9.12+side*1.95
            m.beam(park.pt(x,6.48),park.pt(x,8.04,2.38),.045,iron)
            park.box(x,5.53,.055,1.34,1.84,"584178",1.64)
            park.box(9.12+side*3.17,.02,1.16,.87,.65,stone,.63)
            m.dome(*park.xy(9.12+side*3.17,.63),.67,.52,.67,"476345",8,3)
