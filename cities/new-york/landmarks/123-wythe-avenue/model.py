"""Wythe row store and flats. X runs from 121 to 125, Y into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="123 Wythe Avenue · PopFuzz", at=[-73.95953413, 40.72012721],
             angle=-129.34531, group="building", view=[0, -5.8, 5.75, 21.18, 54, 163],
             frame=370, detail=102, replace=[[0, 0, 2, 2]])

IRON = metal("33333a")
SASH = "e3d4be"
SLATE = metal("596063")
STONE = "baaa94"
F = -7.458


def flats(m, front):
    y = F if front else -F
    side = m.wall((-3.724, y), (3.724, y)) if front else m.wall((3.724, y), (-3.724, y))
    for sill in ([4.35, 7.66] if front else [1, 4.35, 7.66]):
        for i, x in enumerate((-2.35, 0, 2.35)):
            s = x + 3.724
            h = 1.96 if front else 1.78
            tone = ("506674", "425567", "607785")[i]
            sample = sill + ((.3 if front else 1) if sill > 7 else 0)
            pane = room_window(tone, *side.pt(s, sample))
            side.panel(s, sill-.09, 1.21, h+.18, "573833", .026)
            side.panel(s, sill-.04, 1.09, h+.08, SASH, .047)
            side.panel(s, sill+.035, .95, h-.07, pane, .068)
            side.panel(s, sill+h*.51, .97, .072, SASH, .095)
            side.box(s, sill-.14, 1.32, .26, .13, STONE, .075)
            side.box(s, sill+h+.07, 1.34, .18, .14, "885044", .045)
            if m.detail:
                for dx in (-.53, .53):
                    side.box(s+dx, sill, .073, .145, h, SASH, .047)
                side.box(s, sill+h+.21, 1.43, .23, .055, "bb7860", .06)
                side.box(s, sill-.2, 1.16, .14, .06, "744539", .036)
                if (sill == 4.35 and i == 1) or (i == 0 and sill > 7):
                    side.panel(s, sill+h-.43, .94, .39, "aba599", .092)


def shop(m):
    w = m.wall((-3.724, F), (3.724, F))
    # Separate apartment door and glazed retail opening with a high transom.
    w.panel(.94, .15, 1.48, 3.09, "533b39")
    w.panel(.94, .21, 1.18, 2.51, "b99976", .066)
    w.panel(.94, 2.75, 1.19, .43, glass("405056"), .066)
    for s in (.27, 1.61):
        w.box(s, .16, .13, .18, 3.11, SASH, .065)
    for s in (.68, 1.2):
        for z,h in ((.36,.54),(1.14,1.41)):
            w.panel(s,z,.43,h,"785241",.09)
            w.panel(s,z+.055,.33,h-.11,"c9aa87",.112)
    w.box(.94, .95, 1.1, .17, .115, SASH, .06)
    w.box(.94, .01, 1.55, .62, .2, STONE, .29)

    cuts = (1.97, 3.59, 4.85, 7.18)
    w.panel(4.575, .14, 5.32, 3.12, IRON)
    for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
        center = (a+b)/2
        width = b-a-.088
        assert width > .2
        w.panel(center, 2.57, width, .61, glass("506775"), .063)
        w.panel(center, .27, width, 2.2, glass(("637983","344656","526878")[i]), .063)
        if m.detail and i != 1:
            for j in range(5):
                w.panel(a+.075+(j+.5)*(width-.06)/5, .32, (width-.08)/5-.025,
                        .49+.09*((j+i)%3), ("966448","ae8655","936257")[j%3], .095)
    for s in cuts:
        w.box(s,.15,.084,.19,3.12,IRON,.055)
    w.box(4.575,2.47,5.3,.17,.1,IRON,.04)
    w.box(4.575,.14,5.33,.21,.13,SLATE,.06)
    w.box(4.68,1,.048,.24,.58,STONE,.134)
    w.box(4.575,3.25,5.48,.44,.23,"dad5c8",.17)
    w.box(3.724,3.52,7.42,.27,.15,"703c36",.09)
    w.box(3.724,3.67,7.44,.38,.09,STONE,.135)
    # Low landing, sloping approach along the right window and tubular guard.
    w.box(4.22,0,1.46,1.21,.19,"bcb5a9",.58)
    for out in (.2,1.14):
        for s in (4.95,6.97):
            w.box(s,.02,.05,.05,1.01 if s<6 else .84,IRON,out)
        for z in (.61,1.03):
            m.beam(w.pt(4.95,z,out),w.pt(6.97,z-.17,out),.034,IRON,6)
    m.quad(w.pt(4.95,.19,.03),w.pt(4.95,.19,1.18),
           w.pt(7.08,.025,1.18),w.pt(7.08,.025,.03),"bcb5a9")
    if m.detail:
        w.box(2.62,.015,1.48,1.09,.05,SLATE,.54)
        for s in (1.94,3.29):
            w.box(s,.06,.04,1,.03,IRON,.54)


def escape(m):
    # Long low gallery, short upper landing, inclined ladder to the right bay.
    for left,right,z in ((-3.52,1.38,4.08),(1.62,3.13,7.39)):
        x = (left+right)/2
        span = right-left
        m.box(x,F-.5,z-.115,span,1.06,.115,IRON)
        for d in (0,.92):
            m.box(x,F-1,z+d,span,.066,.058,IRON)
        count = round(span/(.18 if m.detail else .49))
        for j in range(count+1):
            m.box(left+.03+j*(span-.06)/count,F-1,z,.038,.04,.95,IRON)
        for u in (left+.03,right-.03):
            m.box(u,F-.5,z+.92,.055,1.04,.058,IRON)
            m.beam((u,F,z-.72),(u,F-.95,z-.08),.046,IRON,4)
            if m.detail:
                for j in range(1,6):
                    m.box(u,F-j/6,z,.035,.035,.94,IRON)
    for d in (.23,.85):
        m.beam((.94,F-d,4.05),(2.14,F-d,7.4),.057,IRON,4)
    for j in range(1,13):
        m.box(.94+1.2*j/13,F-.54,4.05+3.35*j/13,.21,.65,.046,IRON)
    for x in (-3.28,-2.73):
        m.box(x,F-.29,4.03,.051,.058,7.49,IRON)
        m.box(x,F-.13,11.46,.055,.41,.06,IRON)
    for j in range(1,23):
        m.box(-3.005,F-.29,4.05+j*.33,.55,.046,.042,IRON)


def build(m):
    ring = [(-3.724,-7.457),(3.724,-7.459),(3.724,7.457),(-3.724,7.459)]
    m.prism(ring,0,11.35,brick("a44e42"),cap="ded7c4")
    for front in (True,False):
        flats(m,front)
    shop(m)
    escape(m)
    for z,depth,h,c in ((10.35,.25,.12,STONE),(10.47,.21,.46,SLATE),
                        (10.93,.43,.14,"928b7d"),(11.07,.58,.12,SLATE),
                        (11.19,.68,.16,"736f65")):
        m.box(0,F+.04-depth/2,z,7.44,depth,h,c)
    for x in (-3.49,-1.18,1.18,3.49):
        m.box(x,F-.194,10.38,.245,.44,.65,"aea798")
        m.box(x,F-.23,10.84,.32,.47,.12,SASH)
    if m.detail:
        for i in range(23):
            m.box((i-11)*.3,F-.2,10.78,.11,.14,.15,"d5cbb7")
    for x in (-3.63,3.63):
        m.box(x,0,11.35,.18,14.91,.19,"9a8978")
        m.box(x,0,11.54,.186,14.91,.052,"d3c8b5")
    m.box(0,7.37,11.35,7.06,.16,.15,STONE)
    m.box(-2.52,.75,11.35,1.09,1.23,.2,SLATE)
    m.box(-2.52,.75,11.55,.89,1.03,.08,glass("485157"))
    for y in (-3.9,3.6):
        m.box(3.29,y,11.35,.55,.77,.68,brick("985748"))
        m.box(3.29,y,12.03,.66,.88,.11,STONE)
        m.box(3.29,y,12.14,.39,.59,.05,IRON)
    if m.detail:
        m.box(-2.52,.75,11.63,.05,1.04,.04,SLATE)
        for y in (-4.7,-2.35,0,2.35,4.7):
            m.box(0,y,11.35,7,.031,.02,"c9c2b4")
