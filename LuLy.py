print(SynthDefs)

Clock.bpm=60

b = [.5,.25,.25,.25,.25,.5]
print(sum(b))

p2 >> play("(..PP[PP].).:.",amp=.2, echo=1/8, echotime=2, amplify=linvar([.4,1],88))

p3 >> play("(OOOOOO(O[LU][LY])O)(VVV.)", amp=.2, amplify=var([.5,1,.5,1,0],16), sample=1, lpf=1800, rate=[0.8,1])

p1 >> nylon(amp=.1, dur=b, lpf=1000, oct=5, rate=[1,1.2], slide=[0,1,0], room=4, mix=var([0,.2,.4],8), pan=linvar([-1,1],72), amplify=linvar([.4,1],32))

p5 >> bass(amp=.4, delay=.25, sus=[1.5,.5], dur=1, oct=(5,6), coarse=4, lpf=900, pan=[-1,1],amplify=linvar([.5,1],120))

p6 >> sawbass([0,1,1,2,2,3,3,0],amp=.3, sus=[.5,7.5],dur=[.5,7.5],coarse=var([0,2,4,8],[7,9]), echotime=2, delay=0, lpf=var([800,1000,1200],12))

p7 >> space(amp=.7, dur=var([1,[.125,.125,.25]],[6,2]),pan=linvar([-1,1],64),amplify=linvar([1,0],56), lpf=linvar([1200,2200],16)).follow(p6)
p9 >> space(amp=.8,oct=4, dur=var([1,[.125,.125,.25]],[5,3]),pan=linvar([-1,1],84),amplify=linvar([0,1],56)).follow(p6)#.stop()

p8 >> dub(amp=.3, delay=1, coarse=var([8,4],[2,2,4,2,2,8,4]),amplify=linvar([0.1,1],40), lpf=1000)

p1.stop()

#p6.stop()

a1 >> play("W", rate=linvar([-.1,-.5],2), amp=.4, dur=[b,P[8,7,6,5,4]], sus=b, echo=1, room=2, lpf=800)

p3.stop()

a1.stop()

p2.stop()

p5.stop()

p4.stop()

e0 >> play("[---]---",amp=.2,rate=linvar([.5,1.5],1))
e2 >> play("..Gg.", dur=.5)
e1 >> play(".lhh.h.h")

e3 >> 


p8.stop()

a1.stop()


print(SynthDefs)
