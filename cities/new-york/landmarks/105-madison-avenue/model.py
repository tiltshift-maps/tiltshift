"""Kaye Building, southeast corner of Madison and East 30th."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Kaye Building — 105 Madison Avenue",
             at=[-73.98468369, 40.74492297], angle=-28.98, group="building",
             replace=[[0, 0, 4, 4]], view=[0, 0, 46, 18.5, 52, -178], detail=70)

plan = [(-14.49,-19.40), (13.08,-19.39), (13.08,-1.24),
        (15.67,-1.25), (15.67,18.54), (-14.49,18.54)]
cream = ashlar("e4dac8")
rib = ashlar("d6c8b4")
edge = "f3e7cf"
shadow = "907e69"
iron = metal("38434b")
roof = "797776"


def arch(m, w, s, z, width, spring, rise, tint, out, trim):
    # Low segmental shop heads and taller moulded archivolts
    w.panel(s,z,width,spring-z,tint,out)
    mid = w.pt(s,spring,out)
    n = 10 if m.detail else 5
    def point(i, extra):
        a = i*pi/n
        return w.pt(s+(width/2+extra)*cos(a), spring+(rise+extra)*sin(a), out)
    for i in range(n):
        a,b = point(i,0),point(i+1,0)
        m.tri(mid,a,b,tint)
        m.quad(a,point(i,trim),point(i+1,trim),b,edge)


def street(m,w,n,avenue):
    step = (w.length-1.2)/n
    for z,h,d,c in [(13.3,.35,.54,rib),(17.25,.65,.8,rib),(67.6,.52,.68,cream),
                    (70.8,.66,.9,rib),(83.65,1.13,.76,cream)]:
        w.box(w.length/2,z,w.length,d,h,c)
        if m.detail:
            w.box(w.length/2,z+h-.07,w.length,d+.29,.16,edge)
            w.box(w.length/2,z-.14,w.length,d-.09,.14,shadow)
    for j in range(n+1):
        p = .6+j*step
        w.box(p,13.65,1.12,.55,70,cream)
        if m.detail:
            w.box(p,14,.51,.28,69,rib,.31)
            for offset in (-.33,.33):
                w.box(p+offset,17.94,.12,.17,49.5,edge,.32)
            for z in (17,67.1,70.55,83.5):
                w.box(p,z,1.2,1,.54,cream)
            w.box(p,84.77,.67,.7,.42,rib)
    for j in range(n):
        s = .6+(j+.5)*step
        b = step-1.26
        vent = not avenue and j==0
        entry = avenue and j==n-1
        arch(m,w,s,.14,b-.46,11.57,.86,iron,.09,.23)
        for i in range(3):
            z = [.24,5.12,9.12][i]
            h = [4.15,3.34,2.39][i]
            mat = room_window("537080",*w.pt(s,z))
            if vent:
                if m.detail:
                    for k in range(9):
                        w.panel(s,z+k*h/9,b-.69,.09,"657078",.14)
            else:
                w.panel(s,z,b-.7,h,mat,.13)
                if m.detail:
                    for sign in (-1,1):
                        w.panel(s+sign*b*.23,z,.12,h,iron,.18)
                    w.panel(s,z+h-.72,b-.68,.11,iron,.19)
        if entry or (avenue and j==1):
            w.box(s,3.76,b-.15,1.58,.23,iron,.68)
            w.panel(s,.11,2.5,3.6,iron,.22)
            for dx in (-.55,.55):
                w.panel(s+dx,.27,.94,3.16,glass("879696"),.25)
        if vent:
            w.panel(s,13.8,b,53.8,rib,.07)
            continue
        # Three small lights beneath the shaft, repeated in its attic.
        for k in (-1,0,1):
            x = s+k*b/3
            for z,h in [(13.8,2.51),(68.37,1.44)]:
                arch(m,w,x,z,b/3-.2,z+h,.54,room_window("445c69",*w.pt(x,z)),.13,.09)
        for i in range(12):
            z = 18.21+i*4.14
            for k in (-1,0,1):
                x = s+k*b/3
                a = b/3
                tint = room_window("577181",*w.pt(x,z))
                w.panel(x,z,a-.31,2.93,tint,.13)
                if m.detail:
                    w.panel(x,z+1.37,a-.28,.1,iron,.18)
                    w.panel(x,z+3.08,a-.12,.8,shadow,.12)
                    # Raised lozenge inside each recessed spandrel
                    w.model.quad(w.pt(x-a*.38,z+3.47,.16),w.pt(x,z+3.15,.16),
                                 w.pt(x+a*.38,z+3.47,.16),w.pt(x,z+3.79,.16),rib)
            if m.detail:
                w.box(s,z-.14,b,.23,.15,"ae997f",.12)
        arch(m,w,s,71.52,b,80.42,2.54,iron,.1,.39)
        for i in range(3):
            z = 71.83+i*3.23
            w.panel(s,z,b-.39,2.65,room_window("476273",*w.pt(s,z)),.16)
        for sign in (-1,1):
            w.panel(s+sign*b/6,71.61,.18,10.94,iron,.21)
        if m.detail:
            for k in range(5):
                w.box(s+(k-2)*.83,83.26,.35,.61,.43,rib)


def build(m):
    m.prism(plan,0,84.2,brick("b5957e"),cap=roof)
    for a,b,n in [(5,0,6),(4,5,5)]:
        w = m.wall(plan[a],plan[b])
        w.panel(w.length/2,0,w.length,13.5,cream)
        w.panel(w.length/2,13.5,w.length,70.5,"b7a58d")
        street(m,w,n,a==5)

    # Restrict punched openings to exposed portions above party walls.
    for j,count,start in [(0,11,14),(1,7,2),(3,7,10)]:
        w = m.wall(plan[j],plan[j+1])
        for i in range(start,20):
            z = 1.0+i*4.16
            for k in range(count):
                if k in (2,3) or (j==0 and k<5):
                    continue
                s = (k+.5)*w.length/count
                w.panel(s,z,1.24,2.49,room_window("52646c",*w.pt(s,z)))
                if m.detail:
                    w.panel(s,z-.16,1.52,.16,rib,.08)
    # Registered survey roof planes. Keep the low throat beside the south bulkhead.
    for outline,h in [
        ([(-14.49,-19.4),(6.82,-19.39),(6.82,-12.1),(-4.62,-12.1),
          (-4.62,-16.06),(-7.24,-16.06),(-7.24,-14.06),(-14.49,-14.06)],87.8),
        ([(9.96,7.44),(12.42,7.44),(12.42,3.81),(15.67,3.81),
          (15.67,16.1),(9.96,16.1)],87.7)]:
        m.prism(outline,84.2,h,"aa9786",cap="696564")
    m.box(10.61,-17.73,84.2,4.94,3.32,3.7,rib,top=roof)
    m.box(2.36,-3.58,84.2,11.62,11.74,4.3,"9f9081",top="686468")
    m.box(2.36,-3.58,88.5,7,6.48,3,"b5a99a",top="878584")
    for i in range(6):
        m.box(9.36,-11+i*1.61,84.2,1.59,1.38,1.1,"acb5b3")
        if m.detail:
            m.column(9.36,-11+i*1.61,85.3,.48,.1,iron,8)
    if m.detail:
        for i in range(5):
            m.box(2.36,-5.95+1.19*i,91.39,6.53,.84,.11,metal("676869"))
        for x in (-10,-8,8):
            m.box(x,7.6,84.2,1.32,4.61,.77,"a7babc")
