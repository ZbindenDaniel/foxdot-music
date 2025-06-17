
print(SynthDefs)

Clock.bpm=60

b = [.5,.25,.25,.25,.25,.5]

print(sum(b))
p1 >> nylon(amp=.2, dur=b, lpf=1000, oct=5, rate=[1,1.2], slide=[0,1,0], room=4, mix=var([0,.2,.4],8), pan=linvar([-1,1],72))

p2 >> play("(...PP).:.",amp=.2, echo=1/8, echotime=2, amplify=linvar([.4,1],88))

p3 >> play("OX", amp=.2, amplify=var([.5,1,.5,1,0],16))

p4 >> lazer(dur=[1,.5,.5,.5,1,.5], delay=0,amp=.15, oct=[5,6,7],lpf=2000, amplify=linvar([0,1],120)).every(8, 'stutter',2)

p5 >> bass(amp=.2, delay=.25, sus=[1.5,.5], dur=1, oct=(5,6), coarse=4, lpf=900, pan=[-1,1],amplify=linvar([.5,1],120))

p6 >> sawbass([0,1,1,2,2,3,3,0],amp=.4, dur=[.5,7.5], echo=0, echotime=2, delay=0, lpf=var([800,1000,1200],12))

p7 >> space(amp=.4, dur=var([1,[.125,.125,.25]],[6,2]),pan=linvar([-1,1],64),amplify=linvar([1,0],56)).follow(p6)

p8 >> dub(amp=.3, delay=1, coarse=var([2,4],[2,6]),amplify=linvar([0,1],40), lpf=800)


