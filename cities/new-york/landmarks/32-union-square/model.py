"""32 Union Square East. Station runs south along the square, depth toward Irving."""
from art import brick, glass, metal, room_window

PLACE = dict(name="32 Union Square East", at=[-73.98920536, 40.73553062],
             angle=-118.45076, group="building", view=[0, 0, 17, 18.81, 54, 81],
             detail=52, replace=[[0, 0, 4, 4]])

STONE, TRIM, SHADE = "d7bf99", "f4e1bc", "957c60"
SAGE, SILVER = "9eaea0", "c0bfb4"
INK, FRAME = metal("424247"), metal("857f73")
RUST, BUFF = brick("bf6943"), brick("ccaf88")
ROOF = "bbb9b1"


def pt(x, y):
    return x - 17.30, y - 22.58


def build(m):
    def wall(a, b):
        return m.wall(pt(*a), pt(*b))

    def solid(path, z, top, color, lid=ROOF):
        m.prism([pt(*p) for p in path], z, top, color, cap=lid)

    def block(x, y, z, w, d, h, color, lid=None):
        m.box(*pt(x, y), z, w, d, h, color, top=lid, bottom=False)

    # The high wing and the lower lofts share two seams along the open court.
    high = [(0,0),(7.47,0),(7.47,12.3),(6.8,12.3),(6.86,19.38),
            (6.99,34.54),(15.44,34.47),(15.44,34.2),(21.76,34.2),
            (21.76,48.74),(-4.81,48.74),(-4.81,42.38),(-6.58,41.2),
            (-6.58,34.88),(0,34.88)]
    low = [(7.47,0),(15.84,0),(15.84,1.58),(30.98,1.58),(30.98,-.63),
           (38.96,-.63),(38.96,34.2),(15.44,34.2),(15.44,34.47),
           (15.31,19.31),(6.86,19.38),(6.8,12.3),(7.47,12.3)]
    solid(high, 0, 40.2, RUST)
    solid(low, 0, 26.6, BUFF)
    solid([(6.8,12.3),(7.47,12.3),(7.47,5.3),(15.6,5.3),(15.6,2.45),
           (30.98,2.45),(30.98,16.85),(15.6,16.85),(15.6,14.05),
           (13,14.05),(13,19.32),(6.86,19.38)],26.6,29.9,SILVER)
    block(11.53,7.7,29.9,8.1,4.8,5.2,"c2bcae",ROOF)
    block(9.65,12.05,29.9,4.3,3.9,2.6,"a6a193",ROOF)
    block(1.56,7.4,40.2,3.08,3.82,4.1,"b7ad99",ROOF)

    def pane(w, s, z, width, h, arch=False, tint="456075", split=False):
        paint = room_window(tint,*w.pt(s,z))
        draw = w.arch if arch else w.panel
        if m.detail:
            draw(s,z-.10,width+.22,h+.22,SHADE,.095)
        if arch and not m.detail:
            w.arch(s,z,width,h,paint,.15,n=5)
        else:
            draw(s,z,width,h,paint,.15)
        if m.detail:
            w.panel(s,z+h*.51,width,.085,INK,.205)
            if split:
                w.panel(s,z,.09,h,INK,.21)
            w.box(s,z-.15,width+.32,.28,.12,TRIM,.14)

    def belt(w, z, color=TRIM, depth=.38):
        mid = w.length/2
        if not m.detail:
            w.panel(mid,z,w.length,.27,color,.31)
            return
        w.box(mid,z,w.length,depth,.21,color,depth*.45)
        if m.detail:
            w.box(mid,z-.18,w.length,.25,.17,SHADE,.12)
            w.box(mid,z+.21,w.length,.22,.09,color,.11)

    # Reliance front, two tiers of projecting faceted oriels beneath a dormer.
    tower = wall((0,0),(7.47,0))
    tower.panel(3.735,0,7.47,40.2,STONE)
    for s in (.53,6.94):
        tower.box(s,4,1.01,.44,30,STONE,.15)
        if m.detail:
            for j in range(20):
                tower.panel(s,5+j*.98,1,.048,SHADE,.39)
            for z in (24.6,33.7):
                tower.box(s,z,.87,.81,.67,TRIM,.31)
                tower.box(s,z-.8,.45,.63,.8,TRIM,.27)
    bay = [(1,0),(2.4,-.48),(5.07,-.48),(6.47,0)]
    for z, end, count in [(4,24.9,6),(25.45,33.9,2)]:
        solid(bay,z,end,FRAME,"9f9987")
        for a,b,n in zip(bay,bay[1:],(1,2,1)):
            face=wall(a,b)
            rise=(end-z)/count
            for k in range(count):
                bottom=z+k*rise
                face.panel(face.length/2,bottom,face.length,.78,"afa899",.04)
                for i in range(n):
                    pane(face,(i+.5)*face.length/n,bottom+.89,face.length/n-.19,rise-1.14)
                if m.detail:
                    face.box(face.length/2,bottom+.1,face.length,.24,.12,TRIM,.08)
    for z in (8.1,24.94,34,39.8):
        belt(tower,z,TRIM,.87)
    tower.panel(3.735,34.35,7.47,5.38,metal("838b87"),.07)
    tower.box(3.735,34.4,5.26,.53,3.83,STONE,.22)
    for s in (2.1,3.735,5.37):
        tower.panel(s,35.05,1.12,2.46,room_window("344758",*tower.pt(s,35.05)),.54)
    for s in (1.33,2.91,4.56,6.14):
        tower.box(s,34.6,.28,.57,3.38,TRIM,.34)
    for z,span in [(7.7,7.34),(38,5.92)]:
        tower.box(3.735,z,span,.76,.28,TRIM,.35)
        m.tri(tower.pt(3.735-span/2,z+.28,.72),tower.pt(3.735+span/2,z+.28,.72),
              tower.pt(3.735,z+1.22,.72),TRIM)
    tower.panel(3.73,.1,5.45,3.74,glass("293e48"),.14)
    for s in (1,2.63,4.83,6.46):
        tower.box(s,0,.23,.28,3.76,FRAME,.18)
    tower.box(3.73,3.68,6.86,2.42,.46,INK,1.13)

    # Three very different loft elevations above connected retail.
    green=wall((7.47,0),(15.84,0))
    iron=wall((15.84,1.58),(30.98,1.58))
    south=wall((30.98,-.63),(38.96,-.63))
    for w,color in [(green,SAGE),(iron,STONE),(south,"d3cabb")]:
        mid=w.length/2
        w.panel(mid,0,w.length,26.6,color,.04)
        belt(w,26.36,SILVER)
        for row in range(4):
            z=7.58+row*3.65
            n=8 if w is iron else (6 if w is green and row==3 else 4 if w is green else 3)
            step=(w.length-.56)/n
            for i in range(n):
                s=.28+step*(i+.5)
                pane(w,s,z,step-.36 if w is not south else 1.59,2.84,
                     w is not iron and row>=2,"395564" if w is iron else "526d79",w is south)
            if w is not south or row==3:
                belt(w,z+3.04,TRIM if w is iron else color)
            if m.detail and w is not south:
                for i in range(n+1):
                    s=.28+step*i
                    w.box(s,z-.19,.19,.33,3.2,color,.18)
                    w.box(s,z+2.61,.34,.44,.29,TRIM,.2)
        w.panel(mid,22.04,w.length,4.25,"b5b4a5" if w is not green else SAGE,.06)
        count=8 if w is iron else 3
        for i in range(count):
            s=(i+.5)*w.length/count
            pane(w,s,23.03,1.16 if count==8 else 1.59,2.12,split=True)
            if m.detail:
                w.box(s,25.62,.22,.2,.22,TRIM,.16)
        # Display glazing, inset door divisions and blank metal sign boards.
        bays=5 if w is iron else 3
        step=w.length/bays
        for i in range(bays):
            s=step*(i+.5)
            door=(w is green and i==2) or (w is south and i==2)
            w.panel(s,.12 if door else .53,step-.29,6.66 if door else 6.25,
                    room_window("344f59",*w.pt(s,.53)),.24)
            w.box(s,3.48,step,.38,.81,"574662" if w is not green else FRAME,.23)
            if m.detail:
                w.panel(s,.24,.1,6.45,FRAME,.3)
                w.box(s,7.18,.41,.22,.36,TRIM,.17)
            if door:
                w.box(s,3.21,step,1.72,.29,INK,.85)
        belt(w,7.08,SILVER,.48)
    attic=wall((15.6,2.45),(30.98,2.45))
    for i in range(8):
        pane(attic,(i+.5)*attic.length/8,27,1.03,1.71)
    belt(attic,29.67,SILVER)

    # Small return on East 16th and the markedly sparse orange party wall.
    side=wall((-6.58,41.2),(-6.58,34.88))
    side.panel(3.16,0,6.32,40.2,STONE)
    for j in range(11):
        for s in (1.38,3.16,4.94):
            pane(side,s,1+j*3.49,1.23,2.34,j==10)
    for z in (4.03,8,25.1,34.2,39.7):
        belt(side,z)
    north=wall((0,34.88),(0,0))
    for s,first in [(3.5,7),(12.8,7),(21.8,7),(30.7,9)]:
        for j in range(first,11):
            pane(north,s,1.02+j*3.49,.88,1.73,tint="343d42")
    # Court, rear and exposed upper party wall apertures.
    for a,b,n,start,end in [
        ((6.86,19.38),(6.99,34.54),6,1,11),
        ((6.99,34.54),(15.44,34.47),3,1,11),
        ((15.31,19.31),(6.86,19.38),3,1,7),
        ((15.44,34.47),(15.31,19.31),6,1,7),
        ((21.76,48.74),(-4.81,48.74),9,7,11),
        ((21.76,34.2),(21.76,48.74),5,3,11),
        ((38.96,34.2),(21.76,34.2),6,3,7),
        ((38.96,-.63),(38.96,34.2),6,6,7),
        ((7.47,0),(7.47,12.3),3,9,11)]:
        w=wall(a,b)
        for j in range(start,end):
            for i in range(n):
                s=w.length*(i+.5)/n
                z=1.06+j*3.51
                w.panel(s,z,1.12,1.95,room_window("43545b",*w.pt(s,z)),.085)
                if m.detail:
                    w.panel(s,z-.14,1.35,.14,"e0caa8",.11)

    # Roof parapets, service spine and the paired banks of air handlers.
    for ring,z in [(high,40.2),(low,26.6)]:
        for a,b in zip(ring,ring[1:]+ring[:1]):
            w=wall(a,b)
            if m.detail and w.length>1:
                w.box(w.length/2,z,.999*w.length,.19,.38,"d2c9b7",-.12)
    block(2.5,22.2,40.2,1.6,24.5,1.18,"aaa697","dbd8cb")
    block(23,9.6,29.9,5,1.92,1.18,FRAME,"dedace")
    for x in (-1.4,4.4,10.2,16):
        for y in (37.2,44):
            block(x,y,40.2,3.95,3.16,1.72,"979991","e2e0d9")
            if m.detail:
                for dx in (-.91,.91):
                    m.column(*pt(x+dx,y),41.92,.66,.12,INK,8)
    for x,y,z,r,h in [(4.97,9.5,40.2,2.13,5.45),(10.07,8.02,35.1,2.03,5.03),
                      (3.4,31.8,40.2,1.43,3.88)]:
        n=14 if m.detail else 8
        m.column(*pt(x,y),z,r*.82,.8,INK,n)
        m.column(*pt(x,y),z+.8,r,h-.8,"93755d",n,cap=False)
        m.column(*pt(x,y),z+h,r+.09,.66,"c0a07b",n,upper=.09)
        if m.detail:
            for k in range(5):
                m.column(*pt(x,y),z+.93+(h-1.25)*k/4,r+.045,.09,INK,n,cap=False)
