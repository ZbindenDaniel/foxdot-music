Clock.bpm = 60

p1 >> play(":-", rate=[.8,-.8], dur=1, sus=1)

b = [1/4,1/4,3/4,3/4,1,1]
p1 >> bass(amp=.4,dur=b, sus=1.5, room=4, mix=.3, echo=0, vib=.1)
p4 >> sawbass(amp=.8,dur=b, sus=1, room=4, mix=.3, echo=1, vib=.4)

a1 >> play(".|V1|.|V2|",amp=.2, rate=.6, echo=1/16, sample=5)#.stop()

a2 >> play("(..-.)[---](-...)[---]", rate=[-.5,.5], echo=0, room=1, sample=6, delay=1/8)

a3 >> play("[---].")

p2 >> play("......ss", rate=[.5,-.5], dur=1/8, sample=6).stop()

p2 >> play("..k...kk", rate=[.5,-.5,.5], dur=1/8, sample=5, room=1, amp=.6).stop()

p3 >> play("..sss...", rate=[-1,1,-1], dur=1/8, sample=4)

p2 >> play(".[~~]..", rate=[-.5,.5], dur=1/4, sample=0).stop()

p4 >> pluck(rate=[1,-1)
