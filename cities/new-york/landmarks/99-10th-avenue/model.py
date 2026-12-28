"""Merchants Refrigerating Company, block 688. Local x follows W 16th."""
from art import brick, glass, metal, room_window

PLAN = [(-38.57,-30.11), (50.11,-30.11), (50.11,27.96), (-60.83,27.96)]
PLACE = dict(name="Merchants Refrigerating Company Warehouse", group="building",
             at=[-74.00768794,40.74406553], angle=-28.98638,
             replace=[[0,0,4,4]], view=[-3,0,21,18.05,52,104])

BUFF = brick("d6b28a")
PIER = brick("e2c19b")
STONE = "efdbb9"
REVEAL = "aa8262"
IRON = metal("454246")
VENT = "302e31"
ROOF = "59565a"
SILL, HEAD = 7.25, 10.98


def crossing(m):
    # Only the band alongside the live park deck loses the outer corner.
    a, b = (50.11,17.14), (43.53,27.96)
    m.prism(PLAN,.6,SILL,BUFF,False)
    m.cap([a,PLAN[2],b],SILL,ROOF)
    m.prism(PLAN[:2]+[a,b,PLAN[3]],SILL,HEAD,BUFF,False)
    m.tri((*b,HEAD),(*PLAN[2],HEAD),(*a,HEAD),IRON)
    m.prism(PLAN,HEAD,42.5,BUFF,ROOF)
    # Steel jambs and transfer girders beneath the continuous belt course.
    for x,y in [(49.83,16.99),(43.4,27.68)]:
        m.box(x,y,SILL,.51,.51,HEAD-SILL,IRON)
    m.box(49.84,22.44,10.63,.48,11,.35,IRON)
    m.box(46.5,27.69,10.63,6.2,.48,.35,IRON)
    back = m.wall(a,b)
    back.panel(back.length/2,7.45,back.length-.9,3.22,REVEAL)
    if m.detail:
        for i in range(5):
            back.box((i+.5)*back.length/5,SILL,.23,.24,HEAD-SILL,IRON)


def elevation(m, face, w, rhythm):
    # Read from left to right outside each wall. S = service riser,
    # L and N = deep air intakes with narrow flanking blades.
    pitch = (w.length-1.18)/len(rhythm)
    mid = w.length/2
    for z,d,h,material in [(11.65,.75,.36,IRON),(40.5,1.65,.54,IRON),
                            (41.04,1.82,.26,STONE),(42.44,.53,.19,STONE)]:
        w.box(mid,z,w.length+.35,d,h,material)
    if m.detail:
        for z,h,c in [(11.47,.18,STONE),(37.31,.24,"e1c19f"),(40.16,.34,REVEAL)]:
            w.panel(mid,z,w.length,h,c,.045)
        w.box(mid,41.34,w.length,.38,1.1,PIER,-.13)
    for j in range(len(rhythm)+1):
        s = .59+j*pitch
        spans = [(.1,SILL),(HEAD,40.5)] if (face==1 and j>=9 or face==2 and j<=1) else [(.1,40.5)]
        for lo,hi in spans:
            if m.detail:
                w.box(s,lo,1.14,.4,hi-lo,PIER)
            else:
                w.panel(s,lo,1.14,hi-lo,PIER,.09)
        if m.detail:
            w.box(s,12.01,1.26,.5,.57,"c5b198")
            w.panel(s,38.02,.88,1.59,REVEAL,.24)
            w.panel(s,38.11,.72,1.4,STONE,.28)
            m.quad(w.pt(s-.39,38.83,.32),w.pt(s,38.18,.32),
                   w.pt(s+.39,38.83,.32),w.pt(s,39.48,.32),"c29b74")
    for j,kind in enumerate(rhythm):
        s = .59+(j+.5)*pitch
        width = pitch-1.53
        if m.detail:
            w.panel(s,38,width,1.68,REVEAL,.08)
            w.panel(s,38,width-.21,1.55,BUFF,.12)
            end = SILL if (face==1 and j>=8 or face==2 and j<=1) else 10.02
            w.panel(s,5.62,width,end-5.62,REVEAL,.07)
            w.panel(s,5.76,width-.24,end-5.95,brick("cba686"),.1)
            w.panel(s,end-.21,width+.27,.21,PIER,.14)
        dock = face==2 and 13<=j<=16
        lobby = (face==1 and j==5) or (face==2 and j==17)
        if dock or lobby or face==2 and j>=10 or face==3:
            w.panel(s,.16,width,4.5,IRON,.11)
            w.panel(s,.24,width-.35,4.16,"ae9883" if dock else glass("4e696b"),.16)
            if m.detail:
                for k in range(1,8 if dock else 4):
                    w.panel(s,.24+k*(.5 if dock else 1),width-.24,.085,IRON,.21)
                if not dock:
                    for u in [-1,0,1]:
                        w.panel(s+u*width*.23,.22,.09,4.3,STONE,.24)
            if lobby:
                w.box(s,4.7,width+.7,2,.28,IRON,.93)
        elif m.detail:
            w.panel(s,.6,width,3.99,REVEAL,.09)
            w.panel(s,.64,width-.25,3.8,BUFF,.13)
        if kind=="S":
            for z in [30.4,34.3,38.2]:
                w.panel(s,z,1.15,.7,VENT,.09)
                if m.detail:
                    w.panel(s,z-.72,1.26,.72,PIER,.1)
        for row,z in enumerate([16.5,20.34,24.06,27.84]):
            if kind in "LN":
                for dx in [-1.05,1.05]:
                    x = s+dx
                    a = .68 if kind=="N" and dx<0 else 1.64
                    w.panel(x,z-.48,a,2.93,VENT,.12)
                    if m.detail:
                        for k in range(1,7):
                            w.panel(x,z-.48+.41*k,a,.065,"625f61",.17)
                continue
            if kind=="S" and row==2:
                w.panel(s,z,1.46,2.05,REVEAL,.09)
                w.panel(s,z+.04,1.28,1.84,PIER,.13)
                continue
            h = 1.52 if row>=2 and j in (2,3) and face==1 else 2.09
            for dx in ([0] if kind=="S" else [-1,1]):
                x = s+dx
                pane = room_window("45627a",*w.pt(x,z))
                if m.detail:
                    w.panel(x,z-.13,1.57,h+.26,"3d3330",.09)
                    w.panel(x,z+h+.13,1.77,.11,PIER,.14)
                    w.panel(x,z-.16,1.68,.1,IRON,.17)
                w.panel(x,z,1.31,h,pane,.15)
        if kind in "LN" or (face==1 and j==4):
            w.panel(s,12.58,width,2.7,VENT,.09)
    if face==2:
        w.box(.59+15*pitch,4.85,4.12*pitch,3.1,.32,IRON,1.42)
        if m.detail:
            for i in range(5):
                x=.59+(13+i)*pitch
                m.beam(w.pt(x,5.16,2.9),w.pt(x,7,.2),.07,IRON)


def build(m):
    m.prism(PLAN,0,.6,"967c69",False)
    crossing(m)
    for i,(wall,pattern) in enumerate(zip(m.walls(PLAN),(
            "PPSPPSPPSPPSPPP","PPPPPLNPPP","PSPPSPPSPPSLNPPPPLP","PPPPPPPLNP"))):
        elevation(m,i,wall,pattern)

    # Translate the older CityGML roof into the footprint frame.
    def house(x,y,w,d,top):
        x,y=x-.56,y+.76
        m.box(x,y,42.5,w,d,top-42.8,brick("9c826c"),top=False)
        m.box(x,y,top-.3,w+.24,d+.24,.3,metal("88817a"))
        if m.detail:
            m.box(x,y+d/2+.04,43,w*.67,.12,1.96,IRON)
    house(32.42,16.39,9.84,8.84,47)
    house(3.33,-1.66,18.72,11.36,47)
    house(-7.73,16.3,3.78,8.48,46)
    house(-2.8,16.3,6.06,8.48,52.8)
    m.prism([(-48,-3),(-26,-3),(-26,27.4),(-59.6,27.4)],42.5,42.56,"d8d2c7")
    m.box(-2,16.2,42.5,23,21,.07,"e0dcd3")
    m.box(-20,13,42.5,7,24,1.23,IRON)
    for i in range(6):
        y=3.45+3.86*i
        m.box(-20,y,43.73,5.9,3.55,1.62,"b5aca0")
        for x in (-21.32,-18.68):
            m.column(x,y,45.35,1.09,.24,IRON,8)
            if m.detail:
                m.column(x,y,45.59,.32,.15,"aaa299",6)
    m.column(2,1,47,1.92,2.75,metal("99938a"),12,cap="ddd8ca")
    for y in [-5,-3]:
        m.box(5,y,47,10,1.55,.95,"b6aea2")
    if m.detail:
        for x in [-30,-10,10,30]:
            for y in [-23,-12,4]:
                if y==4 and -25<x<20:
                    continue
                m.box(x,y,42.5,2.2,2.2,.32,IRON)
                m.box(x,y,42.82,.87,.87,.63,"b6aca1")
        for x in [-25,22,32]:
            m.box(x,-26,42.5,2,4,1.2,"988b7e")
            for dx in (-.65,.65):
                m.column(x+dx,-26,43.7,.12,3.2,IRON,6)
