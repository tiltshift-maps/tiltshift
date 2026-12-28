"""Fleming Smith Warehouse. X runs east along Watts, Y north on Washington."""
from math import pi, sin, cos
from art import brick, metal, glass, room_window

PLACE = dict(name="Fleming Smith Warehouse", at=[-74.00997044, 40.72399384],
             angle=-7.71, group="building", replace=[[0, 0, 2, 2]],
             view=[-1, 1, 13, 19.65, 59, 133], detail=52)

plan = [(-14.949,-7.725), (12.358,-7.722), (12.352,-4.625),
        (15.541,-4.627), (15.539,7.462), (-14.946,7.462)]
buff = brick("e1b781")
trim = "a86248"
stone = "904d3e"
rust = brick("a25942")
iron = metal("302e35")
copper = metal("45847b")
slate = "505361"
shadow = "422e31"


def build(m):
    fine = m.detail
    m.prism(plan, 0, 1.45, "988878", cap=False)
    m.prism(plan, 1.45, 5.55, rust, cap=False)
    m.prism(plan, 5.55, 25.06, brick("aa7054"), cap=slate)
    watts = m.wall(plan[4], plan[5])
    west = m.wall(plan[5], plan[0])

    def fan(w, s, z, radius, rise, paint, out, spokes=False):
        n = 12 if fine else 6
        origin = w.pt(s,z,out)
        def rim(i):
            return w.pt(s+radius*cos(i*pi/n),z+rise*sin(i*pi/n),out)
        for i in range(n):
            m.tri(origin,rim(i),rim(i+1),paint)
        if fine and spokes:
            for i in range(1,n):
                m.beam(w.pt(s,z,out+.035),w.pt(s+radius*cos(i*pi/n),
                       z+rise*sin(i*pi/n),out+.035),.027,iron,4)

    def lancets(w,s,z,count,step,width,h,arched=False,depth=.09):
        pane = room_window("537282",*w.pt(s,z+1.0))
        for i in range(count):
            x = s+(i-(count-1)/2)*step
            if arched:
                fan(w,x,z+h,width*.5+.24,.98,trim,depth)
                fan(w,x,z+h,width*.5,.71,pane,depth+.055)
                if fine:
                    w.panel(x,z+h+.68,.22,.43,stone,depth+.1)
            if fine:
                w.panel(x,z-.07,width+.18,h+.14,shadow,depth+.021)
                w.panel(x,z+h*.56,width,.085,iron,depth+.115)
                if arched:
                    w.panel(x,z+h-.06,width,.08,iron,depth+.115)
                    w.panel(x,z,.055,h+.66,iron,depth+.115)
            w.panel(x,z,width,h,pane,depth+.065)

    def gable(w,s,large):
        # Corbie steps interrupt the sloping coping. The outer two have an oculus.
        r = 3.22 if large else 2.53
        peak = 29.25 if large else 28.35
        profile = [(1,24.96),(.65,peak-2.38),(.65,peak-1.95),
                   (.51,peak-1.95),(.23,peak-.72),(.23,peak),(0,peak)]
        for sign in [-1,1]:
            for (u,z),(v,h) in zip(profile,profile[1:]):
                x,y = s+sign*u*r,s+sign*v*r
                if x != y:
                    for d,c in [(.13,buff),(-.55,rust)]:
                        m.quad(w.pt(x,24.86,d),w.pt(y,24.86,d),w.pt(y,h,d),w.pt(x,z,d),c)
                m.quad(w.pt(x,z,.13),w.pt(y,h,.13),w.pt(y,h,-.55),w.pt(x,z,-.55),slate)
                if fine:
                    m.beam(w.pt(x,z,.15),w.pt(y,h,.15),.11,stone,4)
        lancets(w,s,22.34,3,1.34 if large else 1.13,1.02 if large else .86,2.46,False,.16)
        if large:
            fan(w,s,24.88,2.3,1.97,stone,.18)
            fan(w,s,24.88,2,1.64,glass("698998"),.23,True)
            w.box(s,peak,1.05,.64,.22,copper,-.17)
            w.box(s,peak+.22,.68,.45,.46,copper,-.17)
        else:
            for radius,col,d in [(.49,trim,.2),(.3,iron,.25)]:
                fan(w,s,26.13,radius,radius,col,d)
                fan(w,s,26.13,radius,-radius,col,d)

    def hood(w,s):
        w.box(s,22.03,1.71,1.32,2.54,slate,-.32)
        w.panel(s,22.34,1.34,1.96,glass("334456"),.38)
        for side in [-1,1]:
            w.panel(s+side*.76,22.18,.13,2.25,copper,.42)
            m.beam(w.pt(s+side*.91,24.22,.44),w.pt(s,25.32,.44),.1,copper,4)
        x,y = w.xy(s,-.32)
        m.column(x,y,24.46,1.22,1.8,metal("37464c"),6,.2)
        m.column(x,y,26.26,.13,.86,copper,5,.045)

    def balcony(w,s,z,width):
        w.box(s,z-.18,width,.93,.17,iron,.44)
        w.panel(s,z+.83,width,.1,iron,.89)
        if fine:
            w.panel(s,z+.29,width,.055,iron,.89)
            for j in range(21):
                x = s+width*(j/20-.5)
                w.panel(x,z,.045,.88,iron,.89)
                if j%5==0:
                    m.beam(w.pt(x,z-.58,.12),w.pt(x,z-.17,.86),.056,iron,4)
            for x in [s-width/2,s+width/2]:
                m.beam(w.pt(x,z+.88,.08),w.pt(x,z+.88,.91),.05,iron,4)
        else:
            # Keep the two ends and three intermediate supports at overview scale.
            for j in range(5):
                x = s+(width-.08)*(j/4-.5)
                w.box(x,z-.01,.08,.05,.84,iron,.89)

    for w in [west,watts]:
        long = w is watts
        L = w.length
        mid = L/2
        w.panel(mid,5.55,L,19.51,buff,.029)
        for z,h,d,c in [(1.32,.19,.22,"c4ae98"),(5.23,.41,.44,stone),
                        (17.97,.52,.39,stone),(21.86,.18,.26,trim),(24.86,.2,.25,stone)]:
            w.box(mid,z,L,d,h,c,.075)
        if fine:
            for j in range(1,8):
                w.panel(mid,1.47+j*.47,L,.04,stone,.055)
            for j in range(round(L/.86)):
                w.box(.43+j*.86,17.91,.18,.2,.61,trim,.22)
            for z in [5.58,18.37]:
                w.box(mid,z,L,.55,.1,trim,.08)
        # Alternating brownstone returns at the street corner and party lines.
        for edge in (0,L):
            sign = 1 if edge == 0 else -1
            w.panel(edge+sign*.17,5.69,.34,19.14,trim,.091)
            if fine:
                for j in range(23):
                    w.panel(edge+sign*.25,5.76+j*.83,.5,.38,trim,.122)
        gable(w,mid,True)
        for side in [-1,1]:
            hood(w,mid+side*(6 if long else 5.1))
            if long:
                gable(w,mid+side*10.52,False)
            w.panel(mid+side*(3.22 if long else 2.53),5.65,.24,16.2,trim,.07)
        bays = [mid+j*5 for j in ([-2,-1,1,2] if long else [-1,0,1])]
        for s in bays:
            for z,h in [(5.92,3.16),(10.44,2.95),(14.76,2.66)]:
                lancets(w,s,z,3,1.17,.91,h)
                w.panel(s,z-.22,3.68,.2,stone,.17)
                if fine:
                    for side in [-1,1]:
                        w.panel(s+side*1.78,z-.04,.17,h+.09,trim,.097)
                        w.panel(s+side*.59,z+h-.28,.22,.29,trim,.112)
            fan(w,s,13.46,1.93,.83,trim,.11)
            fan(w,s,13.46,1.68,.43,iron,.16)
            if fine:
                w.panel(s,13.89,.3,.48,stone,.18)
                w.panel(s,9.13,3.57,1.04,trim,.1)
                for i in range(-2,3):
                    w.arch(s+i*.65,9.27,.51,.73,buff,.15,5)
                for z in [7.7,12.1,16.2,20.1]:
                    if s+2.5 < L-.45:
                        w.panel(s+2.5,z,.33,.16,iron,.18)
                        w.panel(s+2.5,z-.09,.15,.35,iron,.19)
            if s!=mid:
                lancets(w,s,18.78,2,1.94,1.42,2.02,True)
            else:
                lancets(w,s,18.78,3,1.33,1,2.65)
        if long:
            for z,h in [(5.96,3.12),(10,2.81),(15.42,2.23),(18.88,2.34)]:
                lancets(w,mid,z,3,1.38,1.08,h)
                balcony(w,mid,z,4.66)
            fan(w,mid,12.92,2.56,2.38,trim,.13)
            fan(w,mid,12.92,2.23,2.02,glass("466479"),.18,True)
            for side in [-1,1]:
                w.box(mid+side*2.95,5.62,.62,.24,16.25,buff,.11)
                for z in [7.5,11.1,14.65]:
                    w.box(mid+side*2.95,z,.81,.49,.34,trim,.22)
            for s in [1.02,2.75,mid]:
                w.panel(s,0,1.46,4.39,shadow,.09)
                w.panel(s,.08,1.2,3.24,"623d32",.13)
                w.panel(s,3.47,1.18,.84,glass("364955"),.13)
            for s,count in [(6.87,3),(10.68,2),(mid-2,1),(mid+2,1),(20.12,3),(24.9,3),(28.68,2)]:
                lancets(w,s,2.03,count,1.04,.79,2.38)
        else:
            for s in bays:
                w.panel(s,.26,4.17,4.29,shadow,.11)
                lancets(w,s,.66,3,1.26,1.12,3.19,False,.13)
                if fine:
                    w.panel(s,3.96,3.65,.41,glass("485459"),.17)
            w.panel(L-1.65,0,1.53,3.59,"392c29",.3)
            w.box(mid,3.94,L,2.06,.16,metal("315851"),1.02)
            w.panel(mid,3.72,L,.23,copper,2.04)
            if fine:
                for j in range(8):
                    x = .6+j*2
                    m.beam(w.pt(x,5.98,.14),w.pt(x,4.08,2),.037,iron,4)

    # Dark membrane, light seams and low glazed monitors.
    m.box(.28,0,25.065,29.94,.11,.07,"a7a29b")
    for x,y,a,b in [(-4,5,2.6,3.6),(-.4,-6,4,1.47),(9,-2.3,1.56,1.48)]:
        m.box(x,y,25.06,a,b,.41,metal("828181"),top=glass("768998"))
        if fine:
            for j in range(1,5):
                m.box(x+a*(j/5-.5),y,25.47,.06,b,.055,"bab7ab")
    m.box(13.97,-2.65,25.06,2.21,2.98,1.62,rust,top="797676")
    for x in [-11,6]:
        m.box(x,-7.32,25.06,1.14,.67,1.39,trim,top=stone)
