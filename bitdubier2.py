print(SynthDefs)

Clock.bpm=120#60


b = [1/4,1/4,3/4,3/4,1,1]
a1 >> bass(amp=.05,dur=b, sus=1.5, room=4, mix=.3, echo=0, vib=.1)
a1 >> sawbass(amp=.05,dur=b, sus=1, room=4, mix=.3, echo=1, vib=.4)

a2 >> play(".|V1|.|V2|",amp=.1, rate=linvar([.4,1.6],16), echo=1/16, lpf=var([800,1400,1000,1200],24))#.stop()

e3 >> play("n-",rate=[.9,-1.1], amp=.5)

########################

a4 >> play("X.",amp=.4)

p0 >> play("O",amp=.6,dur=16, echo=.25, echotime=16, room=2, mix=.1).after(1, 'stop')

p5 >> play("[----]-", amp=.2, dur=2, delay=.5, room=2, mix=.3,pan=linvar([1,-1],128))#.every(7, 'stutter')

p3 >> play(".[nn]nn.nn[nn]", amp=.2, dur=.5)

p1 >> play(".(x[xx]).-",amp=.4,dur=1, room=2, lpf=600)
p2 >> play("(.c).c.", amp=.2, dur=2, room=2, lpf=400, sample=var([0,2,4,5,3,1],4))

p4 >> play("o..(.o)", amp=.2, dur=1, delay=.5, room=2, mix=.3,pan=linvar([-1,1],54)).every(7, 'stutter')#.stop()

dd = [1,1,3/4,3/4,1/2,1/2,1,rest(2),1/2]
print(sum(dd))

p6 >> sawbass([4,4,5,5],amp=.4, amplify=linvar([1,0],64), dur=dd, echo=1,echotime=4, lpf=800,delay=.5, sus=[.25,.5], room=5, mix=.4, oct=4)
p7 >> dub([4,4,5,5],amp=.4, amplify=linvar([0,1],64), dur=dd, echo=1,echotime=4, lpf=800,delay=.5, sus=.25, room=5, mix=.4, oct=4)

p8 >> swell([4,4,5,5],amp=.5,amplify=linvar([0,1],88),pan=linvar([-1,1],32), dur=dd, sus=[1,2,2],chop=[4,2,4,[2,2,6]], lpf=1000, oct=4, echo=[0,2,4,0], echotime=4)

a1 >> play(".-.-",dur=.5).every(17, 'stutter',3)

a2 >> play("n...",dur=.5, echo=.25,echotime=2, mix=.2, room=2,amplify=linvar([1,0],96))

a3 >> zap([4,5,5,4],dur=var([[.5,3.5],[.5,2.5,.5,.5]],[8,8]), oct=4, echo=[2.5,.5], echotime=4, room=1, mix=.4, delay=.0,amplify=linvar([1,0],32))
a4 >> zap([4,5],dur=var([[.5,3.5],[.5,2.5,.5,.5]],16), oct=4, echo=[2.5,.5], echotime=4, room=1, mix=.4, delay=2,amplify=linvar([1,0],40))

a6 >> play("X.(..X).(X.).(X.).",amp=.1, dur=.25, mix=(0,.2,.4,.6,.8), room=2,lpf=1200, echo=0, sample=(2,3), pan=linvar([-1,1],54))

md = [1,1/4,1/4,1/4,1/4,1,1/4,1/2,1/4,1/2,1,1/2,1/2,1/4,1/4,1,1,1/2,1/4,1/2,1/4]
print(md)

a9 >> sitar([4,5,5,5,4,5,5,4],dur=md,amp=.4, vib=(0,.5,.25), echotime=1.5, chop=(var([0,(0,1)],[32,8])), slide=0,lpf=1400,amplify=linvar([0,.7],360))
e2 >> sitar(amp=.1, oct=7, dur=.25,amplify=linvar([0,1,0],760),pan=linvar([-1,1],12)).follow(a9)
e3 >> sitar(amp=.1, oct=4,delay=.5, dur=[.5,.25],amplify=linvar([0,1],360),pan=linvar([1,-1],8)).follow(a9)

###----
print(Clock.bpm)

Clock.bpm=60

e1 >> play("XX[XX]X[XX]X[XX].",amp=.1, bpm=60, sample=3, dur=.25)#.stop()

dd = [.5,.5,.5,1/8,1/8,1/4,1/4,1/2,1,1,1,1,1/4,1]
print(sum(dd))
e2 >> sawbass([4,4,5,5],amp=.1, amplify=linvar([1,0],64), dur=dd, echo=(1,2,4),echotime=8, lpf=800,delay=1, sus=2, room=1, mix=0, oct=4)#.stop()
e3 >> dub([4,4,5,5],amp=.1, amplify=linvar([0,1],64), dur=dd, echo=(1,2,4),echotime=8, lpf=800,delay=1, sus=2, room=1, mix=0, oct=4)#.stop()

q0 >> play(".....q..", room=1,lpf=800, echo=1, mix=.8 ,sample=1, dur=.25,amp=.2, amplify=var([1,0],[4,20,4,52]))#.stop()

#q4 >> play(".o..",amp=.2, room=.4,lpf=1600, echo=(.125,.25),echotime=2, mix=(.2,.3,.4,.5) ,sample=5, dur=.5,delay=.25).stop()
#q4 >> play(".u",rate=2,amp=.2, room=.4,lpf=1600, echo=(.125,.25),echotime=2, mix=(.2,.3,.4,.5) ,sample=2, dur=.5,delay=.25).stop()
#q4 >> play(".u",rate=2,amp=.2, room=.4,lpf=1600, echo=(1/16,1/8),vib=8,slidedelay=.5, slide=1,echotime=1, mix=(.2,.3,.4,.5) ,sample=2, dur=.5,delay=.25).stop()

q4 >> play("c.(c[cc])(.c)",rate=2,amp=.1, room=.4,lpf=1600, echo=(1/16,1/8,1/4,1/2),vib=8,slidedelay=.5, slide=1,echotime=2, mix=(.2,.3,.4,.5) ,sample=2, dur=.5,delay=.25).every(7, 'stutter',2)#.stop()

q1 >> play(".n-[nn]", dur=.25, mix=(0,.2,.4,.6,.8), room=1,lpf=800, echo=2)#.stop()

q5.stop()



