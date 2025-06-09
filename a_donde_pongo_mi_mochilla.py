
print(SynthDefs)

Clock.reset()

m = P[[1,1,7,7],3,5]
d = [PStretch(1,3)]

p1 >> spark(m,dur=.5, amp=.3)

p2 >> pluck(m,dur=[.5,1.5])#offadd

mm = [1,7,5,[3,9,5,9]]
p3 >> sawbass(mm, dur=[1,.5,.5,1], chop=[2,4], room=3, echo=[0,0,0,.5], echotime=2)

p4 >> play("---.[---]--.", dur=.25)

p5 >> play("..(w.w)w.(w.)..",amp=.2, dur=.25, sample=(1,[1,3]), echo=[0,var([0,.5],16),0,.25], echotime=2)#.stop()

p6 >> play("...(.w)",amp=.1 ,sample=(2),room=3,sus=5,lpf=1300,hpf=600,slide=0.1,vib=8,echo=.25,echotime=8, dur=.5)

