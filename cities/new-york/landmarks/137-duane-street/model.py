"""Diamond Building, with local Y running from Duane to Thomas."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Diamond on Duane", at=[-74.00759151, 40.71661769],
             angle=-30.87432, group="building", replace=[[0, 0, 4, 6]],
             view=[0, -22, 12, 19.74, 42, 22], frame=380)

buff = brick("a98164")
base = "c8bca6"
edge = "ecdabd"
iron = "ded3bd"
sash = metal("3b3736")
slate = "555457"
west, front, rear = -10.81, -26.97, 26.70


def build(m):
    # CityGML terrace edges shifted back into the footprint frame.
    # The east court is only one storey high.
    body = [(west, front), (11.04, front), (11.04, -16.16), (10.94, -6.78),
            (3.07, -6.78), (3.07, .17), (11.03, .17), (11.03, rear),
            (west, rear), (west, .16), (-9.86, .16), (-9.86, -14.34), (west, -14.34)]
    m.prism(body, 0, 23.4, brick("987364"), "b7b1a7")
    m.prism([(3.07,-6.78),(10.94,-6.78),(10.92,-5.1),(11.03,.17),(3.07,.17)],
            0, 6, "86766b", "787674")
    m.prism([(west,front),(11.04,front),(11.04,-22.3),(5.34,-22.3),
             (5.34,-24.18),(2.6,-24.18),(2.6,-21.66),(-7.84,-21.66),
             (-7.84,-14.34),(west,-14.34)], 23.4, 25, buff, "ada398")
    high = [(-7.84,-21.66),(2.6,-21.66),(2.6,-24.18),(5.34,-24.18),
            (5.34,-22.3),(11.04,-22.3),(11.04,-16.16),(10.94,-6.78),
            (3.07,-6.78),(3.07,5.3),(-1.59,5.3),(-1.59,10.82),
            (-7.68,10.82),(-7.68,.16),(-9.86,.16),(-9.86,-14.34),(-7.84,-14.34)]
    m.prism(high, 23.4, 28.4, brick("856758"), "77675e")
    m.prism([(-7.68,10.82),(-1.59,10.82),(-1.59,15.76),(-6.74,15.76),
             (-6.74,14.52),(-7.68,14.52)],23.4,25.4,"91857b","a79d8c")
    m.box(-9.84,24.16,23.4,1.94,5.08,3.8,buff,top="988c7e")
    duane(m, m.wall((west,front),(11.04,front)))
    thomas(m, m.wall((11.03,rear),(west,rear)))
    # Setback loft and court windows.
    for a,b,n in [((-7.84,-21.66),(2.6,-21.66),5),
                  ((5.34,-22.3),(11.04,-22.3),3), ((3.07,-6.78),(3.07,5.3),5),
                  ((-1.59,10.82),(-7.68,10.82),3)]:
        w = m.wall(a,b)
        for i in range(n):
            x = (i+.5)*w.length/n
            w.panel(x,25.48,1.52,2.24,room_window("57717a", *w.pt(x,25.48)))
            if m.detail:
                w.panel(x,25.48,.08,2.24,sash,.07)
                w.box(x,25.36,1.68,.21,.12,base,.06)
    w = m.wall((3.07,-6.78),(3.07,.17))
    for z in (7,11.5,16,20.5):
        for x in (1.25,3.48,5.7):
            w.panel(x,z,1.4,2.3,room_window("506069",*w.pt(x,z)))
    roof(m)


def duane(m,w):
    mid = w.length/2
    w.box(mid,0,w.length,.18,10.85,base,.05)
    w.box(mid,10.85,w.length,.18,14.15,buff,.05)
    for z,d,h,c in [(10.52,.36,.23,edge),(10.8,.27,.25,base),
                    (23.45,.34,.14,base),(23.69,.42,.14,edge),(24.9,.38,.19,base)]:
        w.box(mid,z,w.length,d,h,c,.14)
    for j in range(3):
        x = mid + (j-1)*7.12
        for floor,z in enumerate([6.42,11.46,15.79,20.05]):
            h = [3.62,3.24,3.15,2.98][floor]
            w.panel(x,z-.07,6.59,h+.14,sash,.17)
            for k in range(3):
                s = x+(k-1)*2.15
                pane = room_window(["587485","617887","536979"][(j+k+floor)%3],*w.pt(s,z))
                w.panel(s,z,2.03,h,pane,.2)
                if m.detail:
                    w.panel(s,z+h*.64,2.04,.084,sash,.24)
                    w.panel(s+.13,z,.078,h*.64,sash,.24)
                    w.panel(s-.46,z+h*.36,1.1,.06,sash,.24)
                    w.box(s-1.07,z,.108,.16,h,sash,.18)
            w.box(x,z-.17,6.7,.34,.13,edge if not floor else "907359",.17)
            if m.detail and floor==0:
                for sign in [-1,1]:
                    u=x+sign*3.25
                    m.tri(w.pt(u,z+h,.26),w.pt(u-sign*.38,z+h,.26),
                          w.pt(u,z+h-.44,.26),base)
        for k in range(8):
            w.arch(x+(k-3.5)*.82,23.9,.62,.85,"705341",.17,8 if m.detail else 3)
        # Three recessed sign fields with no lettering.
        center = x + [.04,-.4,.42][j]
        width = [6.43,5.65,5.55][j]
        w.box(center,4.3,width,.2,1.38,edge,.15)
        w.panel(center,4.43,width-.26,1.12,"b8a991",.28)
        trim = [iron,sash,"e7e5de"][j]
        w.box(center,.08,width,.22,3.94,trim,.14)
        for i in range(4):
            u = center+(i-1.5)*width/4
            w.panel(u,.17 if i==1 else .52,width/4-.13,3.08 if i==1 else 2.73,
                    room_window("364950",*w.pt(u,.52)),.29)
            w.panel(u,3.39,width/4-.14,.46,glass("716c60"),.29)
            if m.detail:
                for offset in (-.36,0,.36):
                    w.panel(u+offset,3.39,.04,.46,trim,.33)
        if j:
            w.box(center,3.16,width,.83,.27,sash,.56)
            if j==1:
                m.tri(w.pt(center-1,3.43,.81),w.pt(center+1,3.43,.81),
                      w.pt(center,3.98,.81),base)
    door=mid+3.56
    w.box(door,0,1.87,.24,3.9,"786657",.18)
    w.panel(door,.16,1.52,3.48,glass("27353a"),.34)
    w.box(door,3.8,2.13,.78,.24,edge,.35)
    if m.detail:
        w.panel(door,.16,.08,3.48,sash,.38)
        for x in [.21,door-.92,door+.92,w.length-.21]:
            w.box(x,0,.35,.31,3.76,base,.24)
            for k in [-1,0,1]:
                w.panel(x+k*.096,.19,.038,3.42,"998b78",.42)
        for k in range(26):
            w.box(mid+(k-12.5)*.82,23.29,.19,.23,.16,base,.21)


def thomas(m,w):
    mid=w.length/2
    w.box(mid,0,w.length,.14,23.38,iron,.04)
    pitch=(w.length-.44)/9
    for j,(z,h) in enumerate([(0.32,5.68),(6.72,3.69),(11,3.84),(15.42,3.36),(19.35,3.36)]):
        w.box(mid,z+h+.06,w.length,.4,.23,base,.17)
        for k in range(9):
            x=.22+pitch*(k+.5)
            c=room_window("4c626d" if j else "30393c", *w.pt(x,z))
            if j%2==0:
                w.arch(x,z,2.06,h,sash,.14,8)
                for sign in (-1,1):
                    w.arch(x+sign*.49,z+.06,.9,h-.36,c,.18,6 if m.detail else 3)
                w.panel(x,z+h-1.08,2.03,.095,sash,.21)
            else:
                w.panel(x,z,2.03,h,c,.15)
                w.panel(x,z,.11,h,sash,.21)
            if m.detail:
                w.panel(x,z+h*.43,2,.09,sash,.23)
                if not j:
                    w.panel(x,z+2.28,2,.23,"242528",.25)
        for i in range(10):
            s=.22+pitch*i
            if m.detail:
                m.column(*w.pt(s,z-.19,.19),.19,h+.28,iron,8)
                w.box(s,z+h-.22,.46,.44,.22,edge,.2)
                w.box(s,z-.23,.43,.46,.35,base,.2)
            elif j==0:
                w.box(s,.1,.29,.32,22.9,iron,.17)
            if not j:
                w.box(s,.01,.44,.56,1.69,base,.19)
    for k in (2,7):
        w.box(.22+pitch*k,3.44,2.5,1.16,.34,"29272b",.63)


def roof(m):
    # Paving, access and mechanical clusters on the stepped roof.
    m.box(-2.93,-9,28.4,9.6,19,.1,"987a65")
    m.box(1.61,-11.1,28.5,2.52,4.65,.23,slate)
    m.box(1.61,-11.1,28.73,2.27,4.4,.12,glass("647980"))
    for x,y,z in [(-4.6,6,28.4),(-3.8,13,25.4),(7.6,-10,28.4),
                  (6.8,17,23.4),(7,11,23.4),(-4,18,23.4)]:
        m.box(x,y,z,2.3,3,.23,slate)
        m.box(x,y,z+.23,1.92,2.7,.76,"bcb8aa")
        for dy in (-.63,.63):
            m.column(x,y+dy,z+.99,.49,.08,"565658",10 if m.detail else 6)
    for i in range(3):
        m.box(-5+i*2,-2,28.5,1.34,1.82,.21,"665d54",top="928879")
    if m.detail:
        for i in range(5):
            m.box(1.61,-12.96+i*.93,28.85,2.36,.08,.08,sash)
        for i in range(12):
            m.box(-3,-18+i*.43,28.5,7.92,.06,.035,"705947")
        for y in (22,23.3):
            for x in (-1,1,3):
                m.box(x,y,23.4,1.7,.98,.21,"958b81",top="d6cebd")
