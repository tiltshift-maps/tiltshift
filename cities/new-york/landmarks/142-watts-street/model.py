from art import brick, metal, glass, room_window

PLACE = dict(name="142 Watts Street", at=[-74.01005435, 40.72432462],
             angle=-7.65, group="building", replace=[[0, 0, 2, 2]],
             view=[-1, -1, 10.6, 20.22, 57, 59], frame=420)

RED = brick("b75a43")
RIB = brick("a94c38")
STONE = "eddbbf"
SAND = "d7aa80"
IRON = metal("302d32")
WOOD = "412e2c"
SLATE = "565867"


def build(m):
    ring = [(-3.1576, -8.7024), (3.1584, -8.7024),
            (3.1573, 8.7033), (-3.1586, 8.7033)]
    watts = m.wall(ring[0], ring[1])
    west = m.wall(ring[3], ring[0])
    m.prism(ring, 0, 16.49, RED, cap=False)
    upper = [(x + (.28 if x < 0 else 0), y + (.28 if y < 0 else 0))
             for x, y in ring]
    m.prism(ring, 16.49, 19.91, SLATE, roof=upper)
    m.prism(upper, 19.91, 20.1, STONE, cap="bca894")

    def bow(w, s, z, width, rise, thick, paint, out):
        # Shallow segmental brick heads, with individual voussoirs at the portals.
        n = 8 if m.detail else 4
        def point(i, top):
            t = 2*i/n-1
            return w.pt(s+t*(width/2+top*thick*.45),
                        z+rise*(1-t*t)+top*thick, out)
        for i in range(n):
            m.quad(point(i,0), point(i+1,0), point(i+1,1), point(i,1),
                   paint if i%2 or paint != STONE else "ddc9ad")

    def lunette(w, s, z, width, rise, tint, out, hood=False):
        n = 8 if m.detail else 4
        def edge(k, offset, extra=0):
            t = k*2/n-1
            return w.pt(s+t*(width/2+extra*.45),z+rise*(1-t*t)+extra,offset)
        for i in range(n):
            m.tri(w.pt(s,z,out),edge(i+1,out),edge(i,out),tint)
            if hood:
                m.quad(edge(i,.128,.13),edge(i+1,.128,.13),
                       edge(i+1,-.33,.13),edge(i,-.33,.13),WOOD)

    def opening(w, s, z, width, h, divisions=1, curved=False, dormer=False):
        assert width/divisions > .32 and h > .5
        rim = .105 if dormer else .075
        fill = room_window("426071" if dormer else "394953", *w.pt(s,z))
        if dormer:
            w.box(s,z-.06,width+.26,.43,h+.08,WOOD,-.145)
        else:
            w.panel(s,z-.05,width+.18,h+.1,"552e29",.035)
        w.panel(s,z,width,h,fill,.09)
        if curved:
            rise = .22 if width < 2 else .29
            bow(w,s,z+h,width,rise,.13,WOOD if dormer else RIB,.128)
            lunette(w,s,z+h,width,rise,fill,.09,dormer)
            if not dormer:
                for sign in (-1,1):
                    w.panel(s+sign*(width/2+.125),z+h+.01,.22,.21,SAND,.14)
        else:
            w.box(s,z+h+.025,width+.33,.21,.24,SAND,.027)
        w.box(s,z-.13,width+.29,.3,.13,STONE if curved else "947459",.048)
        for i in range(divisions+1):
            if m.detail or divisions > 1:
                w.panel(s+width*(i/divisions-.5),z,rim,h,"683633",.138)
        if m.detail:
            w.panel(s,z+h*.55,width,.064,WOOD,.166)
            if dormer or divisions > 1:
                for i in range(divisions):
                    w.panel(s+width*((i+.5)/divisions-.5),z,.032,h,IRON,.117)
            if dormer:
                w.panel(s,z+h*.8,width,.037,IRON,.16)

    def balcony(w,s,z,width):
        w.box(s,z-.18,width,.96,.18,IRON,.43)
        for height in (.17,.96):
            w.box(s,z+height,width,.074,.064,IRON,.865)
            for side in (-1,1):
                w.box(s+side*(width/2-.046),z+height,width*.027,.85,.058,IRON,.42)
        n = 16 if m.detail else 5
        for i in range(n+1):
            w.box(s+(width-.09)*(i/n-.5),z,.044,.045,.98,IRON,.865)
        for side in (-1,1):
            w.box(s+side*(width/2-.046),z,.06,.06,.98,IRON,.39)

    def portal(w,s,width,garage=False):
        w.box(s,0,width+1,.17,4.08,STONE,.026)
        w.panel(s,0,width,3.13,"251f21",.13)
        lunette(w,s,3.13,width,.38,WOOD,.15)
        bow(w,s,3.13,width,.38,.51,STONE,.162)
        bow(w,s,3.11,width,.38,.13,IRON,.186)
        w.panel(s,2.63,width,.47,WOOD,.17)
        w.box(s,2.62,width+.12,.26,.11,IRON,.092)
        count = 6 if garage else 3
        for i in range(count):
            x = s+width*((i+.5)/count-.5)
            w.panel(x,.06,width/count-.07,2.51,"433536",.16)
            if m.detail:
                for j in range(3):
                    w.panel(x,.16+j*.8,width/count-.19,.68,"2c2525",.192)
        if m.detail:
            for i in range(1,count):
                w.panel(s+width*(i/count-.5),2.74,.053,.39,IRON,.207)
            for side in (-1,1):
                x = s+side*(width/2+.25)
                for j in range(7):
                    w.box(x,.035+j*.447,.49,.14,.41,"ead8bf",.11)
                if not garage:
                    w.box(x,2.18,.15,.34,.31,IRON,.28)
                    m.column(*w.xy(x,.36),2.44,.153,.22,"fff5db",8,upper=.105)

    portal(watts,3.158,4.96,True)
    for s in (5.94,11.46):
        portal(west,s,2.95)
    for s in (1.14,16.26):
        opening(west,s,.93,1.03,2.17)

    for w, bays in ((watts,(1.09,3.158,5.226)), (west,(1.14,5.94,11.46,16.26))):
        for z,h,depth,tint in [(4.08,.16,.28,"85513d"),(7.18,.09,.12,SAND),
                               (10.21,.075,.13,SAND),(13.14,.075,.13,SAND),
                               (15.77,.105,.24,RIB),(16.28,.21,.38,RED)]:
            w.box(w.length/2,z,w.length,depth,h,tint)
        if m.detail:
            n = round(w.length/.32)
            for i in range(n):
                s = (i+.5)*w.length/n
                w.panel(s,16.15,.145,.119,"793d35",.064)
                if i%2:
                    w.panel(s,15.93,.19,.16,SAND,.048)
        for i,s in enumerate(bays):
            middle = w == west and i in (1,2)
            opening(w,s,4.54,2.91 if middle else (1.53 if w == watts else 1.01),
                    2.11,3 if middle else 1,w == watts)
            opening(w,s,7.51,2.44 if middle else 1.03,1.99,2 if middle else 1,True)
            if middle:
                balcony(w,s,7.41,2.98)
            for z in (10.49,13.42):
                opening(w,s,z,1.065,1.84)
            if w == west:
                opening(w,s,16.68,2.94 if middle else 1.22,2.65,3 if middle else 1,True,True)
    opening(watts,3.158,16.68,4.29,2.65,3,True,True)
    balcony(watts,3.158,16.56,1.95)

    for s in (3.19,8.7,14.21):
        # Fluted masonry piers carry the paired chimney pots through the slate.
        west.box(s,4.25,1.45,.23,11.82,RIB,.015)
        west.box(s,16.07,1.65,.48,.42,STONE)
        west.box(s,16.49,1.52,.87,3.76,RED,-.19)
        west.box(s,20.25,1.63,.98,.16,STONE,-.19)
        for dx in (-.36,.36):
            xy = west.xy(s+dx,-.18)
            m.column(*xy,20.41,.176,.42,"b96240",8)
            m.column(*xy,20.83,.219,.105,"da8b5e",8)
            west.panel(s+dx,16.69,.147,3.14,"7d3a32",.275)
        for dx in (-.46,0,.46):
            west.panel(s+dx,2.02,.25,1.54,"77362e",.061)
            if m.detail:
                bow(west,s+dx,3.56,.25,.125,.09,RIB,.082)
                for j in range(4):
                    west.panel(s+dx,1.57+j*.11,.27,.068,"85422e",.083)
        for dx in (-.59,-.2,.2,.59):
            west.box(s+dx,12.96,.185,.23,3.09,RED,.127)
            if m.detail:
                for z in (4.45,7.37):
                    west.panel(s+dx,z,.113,2.59,"80382f",.154)

    # Roof terrace, skylight curb, service room and small ventilation plant.
    m.box(.89,5.32,20.1,3.82,4.08,2.48,metal("645d59"))
    m.box(.89,5.32,22.58,3.99,4.23,.17,"918982")
    m.box(-1.86,5.73,20.1,1.34,2.34,1.02,"847f79")
    for y in (5.22,6.24):
        m.column(-1.86,y,21.12,.42,.09,IRON,10)
    m.box(-.1,-.26,20.1,2.47,3.62,.23,IRON)
    m.box(-.1,-.26,20.33,2.19,3.33,.1,glass("547780"))
    if m.detail:
        for y in (-1.1,-.26,.58):
            m.box(-.1,y,20.43,2.22,.065,.045,IRON)
        for i in range(12):
            m.box(-.83+i*.31,3.26,20.13,.044,.088,2.4,"504a49")
    for a,b in zip(upper,upper[1:]+upper[:1]):
        edge = m.wall(a,b)
        edge.box(edge.length/2,20.1,edge.length,.16,.19,IRON,-.09)
        edge.box(edge.length/2,20.94,edge.length,.066,.065,IRON,-.09)
        n = round(edge.length/(.36 if m.detail else 1.14))
        for i in range(n):
            edge.box((i+.5)*edge.length/n,20.29,.046,.05,.68,IRON,-.09)
