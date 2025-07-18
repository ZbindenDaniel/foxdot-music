print(SynthDefs)

Clock.bpm=120#60

b = [1/4,1/4,3/4,3/4,1,1]
a0 >> bass(amp=.1,dur=b, sus=1.5, room=4, mix=.3, echo=0, vib=.1)
a1 >> sawbass(amp=.1,dur=b, sus=1, room=4, mix=.3, echo=var([1,1.5],[12,4]), vib=.4)

a2 >> play(".|V1|.|V2|",amp=.1, rate=linvar([.4,1.6],16), echo=1/16, lpf=var([800,1400,1000,1200],24))
e3 >> play("n-",rate=[.9,-1.1], amp=.5)

a4 >> play("X.",amp=.4)
p5 >> play("[----]-", amp=.2, dur=2, delay=.5, room=2, mix=.3,pan=linvar([1,-1],128))#.every(7, 'stutter')

a6 >> play(".[nn]nn.nn[nn]", amp=.2, dur=.5)

a7 >> play(".(x[xx]).-",amp=.4,dur=1, room=2, lpf=600)
a8 >> play("(.c).c.", amp=.2, dur=2, room=2, lpf=400, sample=var([0,2,4,5,3,1],4))

md = [1,1/4,1/4,1/4,1/4,1,1/4,1/2,1/4,1/2,1,1/2,1/2,1/4,1/4,1,1,1/2,1/4,1/2,1/4]
print(md)
a9 >> keys([4,5,5,5,4,5,5,4],dur=md,amp=.4, vib=(0,.5,.25), echotime=1.5, chop=(var([0,(0,1)],[32,8])), slide=0,lpf=1400,amplify=linvar([0,.7],360))

p0 >> play("(..(jj.j).).(j(j.j.)jj).", amp=.1, dur=1/4, sample=0)

p2 >> play("n...",dur=[.5,1.5,.5], echo=.25,echotime=2, mix=.2, room=2,amplify=linvar([1,0],96))

p3 >> zap([4,5,5,4],dur=var([[.5,3.5],[.5,2.5,.5,.5]],[8,8]), oct=4, echo=[2.5,.5], echotime=4, room=1, mix=.4, delay=.0,amplify=linvar([1,0],32)).stop()
p4 >> zap([4,5],dur=var([[.5,3.5],[.5,2.5,.5,.5]],16), oct=4, echo=[2.5,.5], echotime=4, room=1, mix=.4, delay=2,amplify=linvar([1,0],40)).stop()

p5 >> play("X.(..X).....",amp=.1, dur=.25, mix=(0,.2,.4,.6,.8), room=2,lpf=1200, echo=0, sample=(2,3), pan=linvar([-1,1],54)).stop()

p2.solo()
