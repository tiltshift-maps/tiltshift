"""Kheel Tower, looking down Seventh from across West 28th."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Kheel Tower", at=[-73.99323139, 40.74697202], angle=-29,
             group="building", replace=[[0, 0, 4, 4]], view=[-2, 2, 48, 18.53, 47, 146])

stone = ashlar("dfd3bd")
clay = brick("865543")
rib = brick("ae7553")
buff = "d4ac7a"
slate = "595458"
sash = metal("423939")
lead = metal("817f76")


def portal(m, w, s):
    # Successive pointed archivolts and the door set deep in their shadow.
    for k, color in enumerate((buff, "f6e8d3", "a68b73", "ebdac0", "594039", "302d31")):
        r = 1.88 - k*.108
        out = .07 + k*.045
        w.panel(s, 0, 2*r, 2.55, color, out)
        for sign in (-1, 1):
            last = w.pt(s+sign*r, 2.55, out)
            for x, y in ((.93,.41),(.74,.75),(.38,1.04),(0,1.21)):
                pt = w.pt(s+sign*x*r, 2.55+y*r, out)
                a, b = (last, pt) if sign == 1 else (pt, last)
                m.tri(w.pt(s, 2.55, out), a, b, color)
                last = pt
    w.panel(s, .04, 1.94, 2.93, "b18b58", .34)
    for x in (-.45,.45):
        w.panel(s+x, .16, .83, 2.3, glass("665552"), .39)
    w.panel(s, 2.58, 1.8, .28, "e6bc77", .39)


def showroom(m, w, avenue):
    n = 5 if avenue else 3
    span = w.length/n
    for i in range(n):
        s = (i+.5)*span
        if avenue and i == 2:
            portal(m, w, s)
        else:
            w.panel(s, .19, span-.44, 4.22, sash)
            for j in (-1,0,1):
                w.panel(s+j*(span-.48)/3, .34, (span-.78)/3, 3,
                        room_window("52606a", *w.pt(s+j*1.4,.34)), .09)
            awning = "ad793a" if (avenue and i<2) or (not avenue and i==2) else "413b39"
            w.box(s, 3.44, span-.09, .58, 1.02, awning, .25)
        for z in (5.34,9.08,12.82):
            b = span-1
            w.panel(s,z,b,2.55,sash)
            w.panel(s,z+.1,b-.2,2.35,room_window("82929a", *w.pt(s,z)),.086)
            if m.detail:
                for side in (-1,1):
                    w.panel(s+side*b*.235,z,.094,2.53,sash,.14)
                    w.panel(s+side*b*.36,z+1.1,b*.24,.09,sash,.14)
                w.box(s,z-.09,b+.12,.26,.13,stone,.09)
    for z in (12.04,15.92):
        w.box(w.length/2,z,w.length,.44,.26,stone,.16)


def flutes(m, w, n, z, top, rows, group=3, crest=True):
    pitch = (w.length-.5)/n
    height = (top-z)/rows
    for j in range(n):
        s = .25+(j+.5)*pitch
        b = pitch*.705
        w.panel(s,z,b+.13,top-z,"603e35",.04)
        for i in range(rows):
            sill = z+height*i+.38
            h = height*.63
            pane = room_window(("81939c","758896","92a0a4")[(j*7+i*i)%3], *w.pt(s,sill))
            w.panel(s,sill,b,h,pane,.10)
            if m.detail:
                w.panel(s,sill+h*.48,b,.09,sash,.15)
                w.panel(s,sill-.1,b+.08,.12,"bd916f",.15)
                w.panel(s,sill+h,b+.08,.11,sash,.15)
                if (j*9+i*7)%19 == 1:
                    w.box(s,sill,.8,.47,.4,lead,.26)
        if crest:
            w.panel(s,top-.66,b,.56,buff,.13)
            if m.detail:
                for d in (-.26,0,.26):
                    w.panel(s+d*b,top-.59,.12,.38,"955d43",.19)
    for j in range(n+1):
        s = .25+j*pitch
        major = j%group==0 or j==n
        width = .49 if major else .265
        rise = (.96 if major else .36) if crest else 0
        # Folded brick arrises between the vertical window reveals.
        for a,b in ((-1,0),(0,1)):
            def p(t, level):
                return w.pt(s+t*width/2, level, .08 if t else (.44 if major else .29))
            m.quad(p(a,z),p(b,z),p(b,top+rise),p(a,top+rise),rib)
        if crest:
            if not m.detail and not major:
                w.panel(s,top-.12,width, rise+.24,buff,.32)
                continue
            w.box(s,top-.12,width,.39,rise+.14,clay,.12)
            w.box(s,top+rise,width+.055,.49,.16,buff,.15)
            if m.detail and major:
                w.box(s,top-.45,.16,.16,1.65,buff,.4)


def build(m):
    # The east and south edges follow the adjoining Fur Towers survey.
    west, north = -8.69, 11.98
    party = [(1.8,-12.74),(9.21,-12.71),(9.26,-9.32),(9.23,-3.47),
             (9.22,6.1),(9.2,7.3),(9.28,8.7),(9.25,10.68),(9.22,11.24)]
    plan = [(west,-12.74)] + party + [(9.22,north),(west,north)]
    m.prism(plan,0,16.18,stone,False)
    m.prism(plan,16.18,62.2,clay,slate)
    for avenue, a,b,n in ((True,plan[-1],plan[0],15),(False,plan[-2],plan[-1],12)):
        w = m.wall(a,b)
        showroom(m,w,avenue)
        flutes(m,w,n,16.18,62.2,13,3 if avenue else 4)

    # Two oblique returns on either side of the projecting centre stack.
    first = [(-6.51,-12.74)] + party[:7] + [(9.27,9.17),(8.08,9.17),
             (8.04,10.16),(-6.4,10.16),(-6.42,6.07),(west,3.71),
             (west,-4.8),(-6.53,-7.64)]
    second = [(-4.78,-12.74)] + party[:7] + [(9.27,9.17),(8.08,9.17),
              (8.04,10.16),(3.54,10.16),(3.5,7.78),(-4.78,7.78),
              (-4.78,5.7),(-7.65,1.46),(-7.63,-2.96),(-4.81,-6.75)]
    for ring,z,top,counts in ((first,62.2,68.4,[10,3,2,5,2,3]),
                              (second,68.4,76,[3,1,5,1,3,3,3,3])):
        m.prism(ring,z,top,clay,slate)
        for w,n in zip(list(m.walls(ring))[10:],counts):
            flutes(m,w,n,z,top,2)
    # Lower service roofs tucked behind the duplexes.
    m.box(.69,-7.75,76,7.4,5.2,2.4,clay,top=slate)
    m.box(6.8,-6.51,76,4.74,3.76,2.4,clay,top=slate)
    m.box(6.8,-2.03,76,4.74,5.2,5,clay,top=lead)
    m.box(6.8,3.94,76,4.74,6.71,6.1,clay,top=slate)
    for x,y,z in ((-1,-8.6,78.4),(6.9,-6.6,78.4),(6.9,4,82.1)):
        m.box(x,y,z,2.5,1.7,.78,lead)
        if m.detail:
            for dx in (-.58,.58):
                m.column(x+dx,y,z+.78,.47,.14,sash,8)
    tower = [(-5.04,-5.17),(4.44,-5.13),(4.61,3.97),(-5.1,3.95)]
    m.prism(tower,76,83.6,clay,False)
    for w in m.walls(tower):
        for i in range(3):
            s = (i+.5)*w.length/3
            w.arch(s,77,2.38,5.55,"5b3b36")
            w.arch(s,77.2,2.05,5.05,room_window("617581",*w.pt(s,77)),.12)
            w.panel(s,79.55,2.1,.2,sash,.2)
            if m.detail:
                w.panel(s,77.2,.11,4.95,sash,.2)
                w.box(s-1.39,76,.32,.38,7.56,rib,.12)
        w.box(w.length/2,83.02,w.length,.44,.46,buff,.16)
    eave = [(-5.34,-5.44),(4.83,-5.44),(4.83,4.26),(-5.34,4.26)]
    ridge = [(-2.04,-.96),(1.53,-.96),(1.53,-.22),(-2.04,-.22)]
    m.prism(eave,83.48,90.6,metal("657773"),lead,roof=ridge,bottom=True)
    m.box(-.255,-.59,90.6,3.78,.9,.2,lead)
    if m.detail:
        for u,v in zip(m.walls(eave),m.walls(ridge)):
            for j in range(8):
                m.beam(u.pt(u.length*j/8,83.5),v.pt(v.length*j/8,90.6),.045,lead,4)
