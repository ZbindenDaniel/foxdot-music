print(SynthDefs)

Clock.reset()

Clock.bpm=60

b = [.5,.25,.25,.25,.25,.5]

print(sum(b))

p1 >> nylon(4,formant=linvar([0,.8],12),amp=.6, dur=b, lpf=1400, oct=4, rate=[1,1.2], slide=[0,1,0],sus=2/3, room=4, mix=var([0,.2,.4],8), pan=linvar([-1,1],72), amplify=linvar([.4,1],32))

p2 >> play("(...PP).:.",amp=.2, echo=1/8, echotime=2, amplify=linvar([.4,1],88))

p3 >> play("OV", amp=.2, amplify=var([.5,1,.5,1,0],16), sample=1)

p4 >> lazer(dur=[1,.5,.5,.5,1,.5], delay=0,amp=.15, oct=[4,5,6],lpf=2000, amplify=linvar([0,1],120)).every(8, 'stutter',2)#.stop()

p5 >> bass(amp=.2, delay=.25, sus=[1.5,.5], dur=1, oct=(5,6), coarse=4, lpf=900, pan=[-1,1],amplify=linvar([.5,1],120))

p6 >> sawbass([0,1,1,2,2,3,[3,5],0],amp=.4, dur=[.5,7.5], echotime=2, delay=0, lpf=var([800,1000,1200],12))

p7 >> space(amp=.7, dur=var([1,[.125,.125,.25]],[6,2]),pan=linvar([-1,1],64),amplify=linvar([1,0],56)).follow(p6)
p9 >> space(amp=.8,oct=4, dur=var([1,[.125,.125,.25]],[5,3]),pan=linvar([-1,1],84),amplify=linvar([0,1],56)).follow(p6)

p8 >> dub(amp=.4, delay=1, coarse=var([8,4],[2,2,4,2,2,8,4]),amplify=linvar([0,1],40), lpf=1000)

a1 >> play("W", rate=linvar([-.1,-.5],2), amp=.4, dur=b, sus=b, echo=0, room=2, lpf=800)

#a2 >> play("13", dur=8, rate=2/3, delay=1).stop()

#a3 >> play("B1", dur=8, echo=.5, echotime=6, rate=.7, delay=1, sample=2)
a3 >> play("B",amp=.3, dur=[1,[3,3,3,[7,63]]], echo=.25, echotime=1.5, rate=[.6,.8,.9,.6], delay=1, sample=2)

a1.stop()
