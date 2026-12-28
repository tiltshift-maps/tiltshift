"""Century Bank, with local x running down East 20th from Fifth."""
from art import ashlar, brick, metal, room_window, glass, standing_seam

X, Y = 15.2294, 4.2043
PLACE = dict(name="135 Fifth Avenue (Century Bank Building)", group="building",
             at=[-73.9905548921, 40.7396498083], angle=-29.46974,
             replace=[[0, .7043, 2, 2]],
             view=[-1, -1, 20, 19.48, 38, 84])

stone, bright, shade = ashlar("dac6a8"), "f4e2c6", "a78b72"
iron, sash = metal("393536"), "473c37"
buff, red = brick("dfb99f"), brick("95594b")


def pane(w, s, z, width, h, split=False):
    w.panel(s, z, width, h, sash, .055)
    color = room_window("517080", *w.pt(s, z))
    w.panel(s, z+.1, width-.19, h-.2, color, .095)
    if w.model.detail:
        w.panel(s, z+h*.58, width, .075, iron, .14)
        if split:
            w.panel(s, z, .095, h, iron, .15)
        w.box(s, z-.11, width+.23, .23, .13, stone, .085)


def surround(w, s, z, curved):
    for sign in (-1, 1):
        w.box(s+sign*.87, z, .18, .25, 2.45, stone, .12)
        w.box(s+sign*.87, z+2.22, .3, .4, .23, bright, .18)
    w.box(s, z+2.45, 2.25, .54, .16, bright, .18)
    if curved:
        for i in range(-4, 4):
            def p(k, rise):
                return w.pt(s+k*.27, z+2.61+rise+.42*(1-(k/4)**2), .38)
            w.model.quad(p(i, 0), p(i+1, 0), p(i+1, .15), p(i, .15), bright)
            w.model.quad(w.pt(s+i*.27,z+2.61,.31), w.pt(s+(i+1)*.27,z+2.61,.31),
                         p(i+1, 0), p(i, 0), stone)


def pier(w, s):
    w.box(s, 0, 1.06, .46, 7.91, stone)
    w.box(s, 0, 1.17, .59, .86, shade)
    w.box(s, .86, 1.22, .65, .18, bright)
    w.box(s, 7.53, 1.34, .68, .38, bright)
    if w.model.detail:
        for i in range(15):
            w.panel(s, 1.14+i*.43, 1.07, .054, shade, .26)
        for sign in (-1, 1):
            w.box(s+sign*.28, 7.36, .23, .37, .57, stone, .26)


def street(w, long):
    # One wide black iron shopfront on each side of the corner.
    wide = 2*Y
    w.box(4.2, 0, 6.67, .24, 7.87, iron)
    for j in range(2 if long else 3):
        s = 2.65+j*3.1 if long else 2.13+j*2.07
        span = 2.91 if long else 1.89
        w.panel(s, 5.15, 1.89, 2.35, glass("53616a"), .16)
        w.panel(s, .25, 1.9, 3.33, room_window("72868a", *w.pt(s,.25)), .17)
        if not long and j == 1:
            w.box(s, .12, .1, .13, 3.45, iron, .25)
            if w.model.detail:
                for d in (-.18,.18):
                    w.box(s+d, 1.05, .045, .09, .83, bright, .29)
    for z in (3.62,4.73,4.96):
        w.box(4.2, z, 6.7, .47, .15, iron)
    pier(w, .49 if long else .67)
    pier(w,wide-.49)
    if not long:
        return
    for j in range(5):
        s = 10.2+j*4.26
        pier(w,s+2.13)
        w.arch(s,.12,3.08,4.32,iron,.07)
        pane(w,s,5.27,2.93,2.12,True)
        if j == 4:
            w.panel(s,.17,1.92,3.66,iron,.18)
            for d in (-1.19,1.19):
                w.panel(s+d,.3,.38,3.41,glass("485661"),.19)
            w.box(s,3.84,2.32,.43,.22,shade,.16)
        else:
            w.panel(s,.26,2.91,3.08,room_window("6c858d", *w.pt(s,.26)),.14)
            awning = "b6beaa"
            w.model.quad(w.pt(s-1.51,2.97,1.21),w.pt(s+1.51,2.97,1.21),
                         w.pt(s+1.51,3.55,.17),w.pt(s-1.51,3.55,.17),awning)
            w.panel(s,2.81,3.02,.16,awning,1.21)
        w.box(s,4.21,.38,.36,.74,bright,.15)


def facade(w, long):
    L = w.length
    street(w,long)
    # Fifth starts at the common wall. Return bands only around the street corner.
    def band(z, extra, depth, height, color, out):
        start = -extra if long else 0
        stop = L + extra
        w.box((start+stop)/2, z, stop-start, depth, height, color, out)

    for z,h,d in [(7.91,.42,.52),(11.4,.23,.29),(18.6,.35,.44),
                  (29.22,.6,.62),(36.97,.31,.45),(38.63,.17,.32)]:
        band(z,d/2,d+.08,h,stone,d/2-.04)
        if w.model.detail:
            band(z+h-.06,(d+.15)/2,d+.2,.09,bright,d/2)
            band(z-.12,.1,.27,.12,shade,.09)
    for s in ([.48,7.93,L-.5] if long else [.48,L-.48]):
        w.box(s,11.63,.92,.22,17.59,stone)
        w.box(s,29.82,.93,.18,7.15,stone)
        if w.model.detail:
            for i in range(39):
                w.panel(s,11.73+i*.445,.92,.057,shade,.14)
    for j in range(8 if long else 3):
        pair = 3 <= j <= 6
        s = 1.98+j*2.22 if j<3 else 10.2+(j-3)*4.26
        for f in range(8):
            z = [8.77,12.26,15.82,19.58,23.13,26.6,30.48,33.99][f]
            if pair and f == 4:
                w.panel(s,22.69,2.98,6.49,iron,.025)
                w.box(s,25.67,3.09,.35,.22,iron,.13)
            if pair:
                for d in (-.71,.71):
                    pane(w,s+d,z,1.28,2.24)
            else:
                pane(w,s,z,1.5 if j==1 else 1.29,2.24,j==1 and f==2)
            if w.model.detail and j==1 and f in (1,3):
                surround(w,s,z,f==1)
            if w.model.detail and not pair and f in (0,3,4,5):
                w.panel(s,z+2.25,1.61,.26,stone,.08)
        if w.model.detail:
            for d in (-.22,.22):
                w.box(s+d,28.92,.24,.56,.43,bright,.19)
    if w.model.detail:
        # Divide each face into equal bays with matching margins at both ends.
        teeth = round(L/.43)
        for j in range(teeth):
            w.box((j+.5)*L/teeth,36.72,.19,.38,.25,stone,.12)
        panels = round(L/1.46)
        for j in range(panels):
            center = (j+.5)*L/panels
            w.panel(center,37.57,1.16,.84,shade,.06)
            for k in range(4):
                w.panel(center+(k-1.5)*.28,37.56,.126,.87,bright,.1)


def roof(m):
    m.box(0,0,38.32,2*X,2*Y,.05,"87847e")
    for x,y,b,d in [(0,-Y+.12,2*X,.24),(-X+.12,0,.24,2*Y),
                    (X-.12,0,.24,2*Y),(0,Y-.12,2*X,.24)]:
        m.box(x,y,38.37,b,d,.43,stone)
    # Align the stepped CityGML housing to the footprint's north edge.
    m.prism([(-6.82,2.08),(-2.78,2.08),(-2.78,1.59),(1.96,1.59),
             (1.96,4.19),(-6.82,4.19)],38.37,41.3,red,cap="bab5a9")
    m.box(13.78,2.45,38.37,2.8,3.43,1.93,red)
    m.box(-2.4,-1.31,38.37,6.9,2.48,.76,standing_seam("ae6856"))
    for x,y in [(2.46,-1.76),(11.64,-1.98),(9.08,2.5)]:
        m.box(x,y,38.37,2.13,1.76,1.21,metal("b3b5ad"))
        if m.detail:
            m.column(x,y,39.58,.63,.09,iron,10)
    m.column(7,-.22,38.37,1.33,.91,iron,12)
    m.column(7,-.22,39.28,1.28,2.94,"806450",12)
    m.column(7,-.22,42.22,1.44,.75,metal("817d75"),12,upper=.09)
    if m.detail:
        for z in (39.6,40.72,41.86):
            m.column(7,-.22,z,1.31,.08,iron,12)


def build(m):
    for z,h,t in [(0,11.64,stone),(11.64,25.63,buff),(37.27,1.05,stone)]:
        m.box(0,0,z,2*X,2*Y,h,t,top=False,bottom=False)
    facade(m.wall((-X,-Y),(X,-Y)),True)
    facade(m.wall((-X,Y),(-X,-Y)),False)
    end = m.wall((X,-Y),(X,Y))
    end.panel(Y+.34,0,2*Y-.68,38.31,red,.025)
    for i in range(9):
        z = 4.86+i*3.59
        pane(end,1.91,z+.56,1.19,2.11)
        pane(end,4.54,z+.12,1.28,2.64)
        pane(end,6.8,z+.56,1.18,2.11)
        end.box(4.54,z,3.52,1.13,.14,iron,.59)
        # Keep load-bearing posts and both wall returns at overview scale.
        end.box(4.54,z+1.03,3.52,.09,.09,iron,1.11)
        for s in (2.86,6.22):
            end.box(s,z+1.03,.09,1.09,.09,iron,.525)
        for j in range(13):
            s = 2.86+j*.28
            if j % 4 == 0:
                end.box(s,z+.14,.08,.08,.89,iron,1.11)
            elif m.detail:
                end.panel(s,z+.14,.05,.89,iron,1.11)
        if m.detail and i < 8:
            m.beam(end.pt(3.06,z,1),end.pt(6,z+3.59,1),.1,iron,4)
    roof(m)
