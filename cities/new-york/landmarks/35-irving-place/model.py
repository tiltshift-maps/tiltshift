"""109 East 16th Street, on the northwest corner of Irving Place."""
from art import brick, ashlar, metal, glass, room_window

PLACE = dict(name="109 East 16th Street", group="building",
             at=[-73.98809575, 40.73568344], angle=-29.06,
             replace=[[0, 0, 4, 4]], view=[0, 0, 24, 18.56, 51, -27], detail=64)

buff = brick("ddc498")
base = ashlar("b6ab95")
cream = "f0dbb3"
clay = brick("bd754e")
sill = "b19572"
trim = "d6c9b1"
socle = "876e60"
iron = metal("453e39")
zinc = metal("817f79")
deck = "c7c4b9"


def windows(m, w, s, z, width, height, divisions=3):
    tint = room_window("52626a", *w.pt(s, z))
    if not m.detail:
        w.panel(s, z, width, height, tint, .08)
        return
    w.panel(s, z-.09, width+.22, height+.23, iron, .06)
    for i in range(divisions):
        x = s + ((i+.5)/divisions-.5)*width
        w.panel(x, z, width/divisions-.095, height, tint, .103)
    w.panel(s, z+height*.58, width, .1, iron, .15)
    w.box(s, z-.19, width+.38, .29, .14, sill, .095)


def front(m, w, count):
    length = w.length
    mid = length/2
    pitch = (length-10.8)/count
    # Brown dado, stone impost and a projecting entablature above the second floor.
    for z, h, depth, paint in [(0, 1.16, .16, socle), (5.5,.53,.24,trim),
                                (9.12,.96,.36,base), (10.08,.3,.62,trim),
                                (10.38,.14,.66,zinc), (38.06,.68,.16,clay),
                                (45.77,1.73,.14,clay)]:
        w.box(mid,z,length,depth+.08,h,paint,(depth-.08)/2)
    if m.detail:
        for z in (37.9,38.8,45.6,47.26):
            w.box(mid,z,length,.34,.12,cream,.13)
    for end in (2.72,length-2.72):
        w.panel(end,45.04,5.42,2.46,clay,.29)
        if m.detail:
            w.panel(end,45.23,5.02,.14,cream,.34)
            for dx in (-2.44,2.44):
                w.panel(end+dx,45.37,.14,2.13,cream,.34)
    # The portico spans three of the broad openings.
    for i in range(count+2):
        narrow = i in (0,count+1)
        s = 2.76 if i == 0 else length-2.76 if narrow else 5.4+(i-.5)*pitch
        width = 1.26 if narrow else pitch*.67
        for j in range(10):
            windows(m,w,s,10.94+j*3.41+(j>=8)*.56,width,2.24,1 if narrow else 3)
        if not narrow and m.detail:
            for dx in (-.83,0,.83):
                w.panel(s+dx,46.24,.37,.69,cream,.21)
            w.panel(s-pitch/2,38.96,.44,8.16,cream,.235)
            w.panel(s-pitch/2,45.71,.77,1.5,sill,.28)
        windows(m,w,s,6.48,width,2.25,1 if narrow else 3)
        entry = abs(s-mid)<pitch*1.4
        if entry:
            w.panel(s,.15,width+.19,5.1,iron,.23)
            for dx in (-1,1):
                w.panel(s+dx*width*.24,.32,width*.44,3.31,glass("384952"),.28)
                if m.detail:
                    w.panel(s+dx*.19,1.06,.09,1.25,trim,.34)
            w.panel(s,3.86,width-.12,1.14,glass("4e5959"),.29)
        else:
            windows(m,w,s,1.54,width,3.58,1 if narrow else 3)
            if m.detail and not narrow:
                for dx in (-1,0,1):
                    w.panel(s+dx*width/3,1.54,width/3-.14,2.55,"988d79",.19)
    for i in range(count+1):
        s = 5.4+i*pitch
        if abs(s-mid)<pitch*1.6:
            x,y = w.xy(s,.64)
            w.box(s,0,1.42,1.44,1.39,socle,.64)
            w.box(s,1.39,1.45,1.47,.24,trim,.64)
            m.column(x,y,1.63,.61,7.22,base,12 if m.detail else 6,upper=.5)
            if m.detail:
                for z,r in [(1.63,.71),(1.87,.65),(8.52,.58),(8.72,.67)]:
                    m.column(x,y,z,r,.13,trim,12)
            w.box(s,8.85,1.46,1.56,.34,trim,.64)
        else:
            w.box(s,1.18,1.07,.48,7.94,base,.17)
            if m.detail:
                for z in (1.23,5.25,8.85):
                    w.box(s,z,1.34,.65,.21,trim,.22)
    w.box(mid,9.19,pitch*3+1.74,1.68,.83,base,.76)
    w.box(mid,10.02,pitch*3+2.3,1.93,.45,trim,.88)
    if m.detail:
        w.box(mid,10.47,pitch*3+2.46,2,.12,zinc,.92)
        w.box(mid,.01,3*pitch-1.62,1.56,.19,socle,.88)


def crown(m,x,y,dx,dy,h):
    m.box(x,y,47.5,dx,dy,h-47.98,clay,top=deck,bottom=False)
    for a,b in [((x-dx/2,y-dy/2),(x+dx/2,y-dy/2)),
                ((x+dx/2,y-dy/2),(x+dx/2,y+dy/2))]:
        w=m.wall(a,b)
        s=w.length/2
        w.panel(s,47.58,w.length-.58,h-48.22,cream,.064)
        w.panel(s,47.77,w.length-.94,h-48.6,clay,.12)
        if m.detail:
            w.panel(s,h-3,.86,.86,cream,.17)
            w.panel(s,h-2.84,.54,.54,sill,.23)
    for i in range(3):
        m.box(x,y,h-.48+i*.16,dx+.22-i*.6,dy+.22-i*.6,.16,
              zinc if i==0 else deck,bottom=False)


def build(m):
    # Local x follows 16th. Preserve the small return at the west party line.
    west=[(-38.69,10.59),(-38.69,-16.81),(-38.59,-16.81),
          (-38.59,-17.44),(-38.69,-17.44)]
    street=[(-38.69,-17.91),(31.12,-17.91),(31.12,26.37),
            (29.82,26.37),(29.82,27.58),(11.56,27.58)]
    rear=[(11.56,21.17),(8.03,21.17),(8.03,14.35),(-.26,14.35),
          (-.26,10.59)]
    m.prism(street+rear+west,0,5.8,base,cap="908b82")
    core=street+[(11.56,10.59),(-7.82,10.59),(-7.82,6.45),(-38.69,6.45)]+west[1:]
    m.prism(core,5.8,10.52,base,cap=False)
    m.prism(core,10.52,47.5,buff,cap=deck)
    front(m,m.wall(*street[:2]),13)
    front(m,m.wall(*street[1:3]),7)
    # Less ornamented light court elevations.
    for a,b,n,start in [((29.82,27.58),(11.56,27.58),5,3),
                        ((11.56,27.58),(11.56,10.59),4,2),
                        ((11.56,10.59),(-7.82,10.59),5,1),
                        ((-7.82,6.45),(-38.69,6.45),9,1)]:
        w=m.wall(a,b)
        for j in range(start,10):
            for i in range(n):
                s=w.length*(i+.5)/n
                z=11+j*3.41
                w.panel(s,z,1.93,2.14,room_window("596568",*w.pt(s,z)),.08)
                if m.detail:
                    w.panel(s,z,.105,2.14,iron,.15)
                    w.panel(s,z-.15,2.19,.15,sill,.13)
    # Shallow upper roof set back on both streets, with a raised plant room.
    upper=[(-35.8,-12.13),(24.15,-12.13),(24.15,10.59),
           (-7.82,10.59),(-7.82,2.17),(-38.69,2.17),(-38.69,-8.75),(-35.8,-8.75)]
    m.prism(upper,47.5,50.6,brick("c9b598"),cap="dcd9cb")
    for a,b,n in [(upper[0],upper[1],15),(upper[1],upper[2],6)]:
        w=m.wall(a,b)
        for i in range(n):
            w.panel(w.length*(i+.5)/n,48.27,2.45,1.29,glass("596368"),.08)
    crown(m,-35.96,-15.02,5.46,5.78,52.4)
    crown(m,26.99,-14.36,5.68,4.46,52.5)
    crown(m,25.61,23.68,8.42,7.8,52.6)
    m.box(-37.24,-10.44,47.5,2.9,3.38,6.8,base,top=zinc,bottom=False)
    plant=[(-7.82,-5.27),(2,-5.27),(2,5.76),(-.26,5.76),(-.26,10.59),(-7.82,10.59)]
    m.prism(plant,50.6,54.8,base,cap=deck)
    m.box(-4.04,6.46,54.8,6.86,7.14,.29,zinc,bottom=False)
    m.box(-4.1,-1.05,54.8,6.88,5.04,.72,iron,bottom=False)
    for i in range(3):
        for j in range(2):
            x,y=-6.26+i*2.16,-2.19+j*2.28
            m.column(x,y,55.52,.92,.28,zinc,10 if m.detail else 6,cap="424846")
            m.column(x,y,55.8,.26,.12,deck,8 if m.detail else 5)
    m.box(-24,-4,50.6,6.2,1.7,.89,trim,top=deck,bottom=False)
    for x,y in [(-27,-9),(-19,-1),(-14,-2),(1,-10),(20,-10),(18,8),(9,7)]:
        m.box(x,y,50.6,1.06,.98,1.14,zinc,top=iron,bottom=False)
        if m.detail:
            m.box(x,y,51.74,1.26,1.18,.12,deck,bottom=False)
