
Clock.bpm=120

Clock.reset()

Master().lpf(1800)

m = P[[1,1,1,1,1,1,7,7],3,5]
d = [PStretch(1,3)]
p1 >> spark((m,[0,0,1]),dur=.5, amp=.3, lpf=var([800,1200,1000],12), formant=linvar([0,1],24))

p2 >> pluck(m,dur=[1.5,2.5,.5,.5,1], lpf=1200, amp=.2)

mm = [1,7,5,[3,9,5,9]]
p3 >> sawbass(mm, amp=.3,dur=[1,.5,.5,1], chop=2, room=2, echo=[0,0,0,.5], echotime=2)

p4 >> play("---.([---]-)--.", dur=.25, amp=.2)#.stop()

p5 >> play("(....w).(..w.w)w.(..w.).(....w)",amp=.1, dur=var([.5,2],16), sample=(1,[1,3]), echo=[0,var([0,.5],16),0,.25], echotime=2)#.stop()

p6 >> play("...(.[ww])",amp=.6,rate=var([1,1.2],[25,1]),sample=2,room=3,sus=5,lpf=1300,hpf=600,slide=0.1,vib=8,echo=.5,echotime=8, dur=var([1,8],[16,2]))

p7 >> space([0,1],amp=.2, dur=var([1/2,3/2,1/2,1,1/2],[6,2,1,5,4]),echo=2).every(32, 'offadd',2)

p8 >> play("..|x[32]|.", amp=.3)

p9 >> nylon([3,0],delay=.5,dur=1, amp=.2, chop=[2,1,2], amplify=var([1,0],[5,2,16,32]))
