print(SynthDefs)

Clock.reset()

Clock.bpm=60

b = [.5,.25,.25,.25,.25,.5]
print(sum(b))

p2 >> play("(..PP[PP].).:.",amp=.4, echo=1/8, echotime=2, amplify=linvar([.4,1],88))

p3 >> play("(OOOOOO(O[LU][LY]).O)(VVV.)", amp=.2, amplify=var([.5,1,.5,1,0],16), sample=1, lpf=1800, rate=[0.8,1])

p1 >> nylon(amp=.3, dur=b, lpf=1000, oct=5, rate=[1,1.2], slide=[0,1,0], room=4, mix=var([0,.2,.4],8), pan=linvar([-1,1],72), amplify=linvar([.4,1],8))

cc = var([1,2,4,3],[12,4])
p1 >> dub(cc,amp=.2, dur=b, lpf=1000, oct=5, rate=[1,1.2], slide=[0,1,0], room=4, mix=var([0,.2,.4],8), pan=linvar([-1,1],72), amplify=linvar([.1,1],8))

p5 >> bass(amp=.3, delay=.25, sus=[1.5,.5], dur=1, oct=(5,6), coarse=4, lpf=900, pan=[-1,1],amplify=linvar([.5,1],120))

p6 >> sawbass([0,1,1,2,2,3,3,0],amp=.3, dur=[.5,7.5],sus=[.5,7.5],coarse=var([0,2,4,8],3), echotime=2, delay=0, lpf=var([800,1000,1200],12))

p7 >> space(amp=.4, dur=var([1,[.125,.125,.25]],[6,2]),pan=linvar([-1,1],64),amplify=linvar([1,0],56), lpf=linvar([1200,2200],16)).follow(p6)

p8 >> dub(cc,amp=.2, delay=1, coarse=var([8,4],[2,2,4,2,2,8,4]),amplify=linvar([0.1,1],40), lpf=1000)

a1 >> play("W", rate=linvar([-.1,-.5],2), amp=.4, dur=b, sus=b, echo=0, room=2, lpf=800).after(8, 'stop')


p3.stop()

print(Player.get_attributes())

p7.stop()

rr = [4,2,4,3,1,1,4,2]
e1 >> space(var([4,1],rr),amp=.2, dur=var([1,.5,1],rr))

p2.stop()

e2 >> orient([[1,1,1,6],4],amp=.1, sus=4, dur=var([.5,2,4],rr), lpf=2200)

p5.stop()

e3 >> donk(amp=.5)

e5 >> donk(amp=.5, dur=[.5,[rest(6.5),rest(2.5)]], delay=.25, echo=.125, echotime=4)

p8.stop()

##############################

e6 >> play("(---.)[--]", amp=.5)

e7 >> play("(F[FF]FF).(.F.F).", amp=.5, sample=3)

e7 >> play("(G.GG).(.G.G).", amp=.5, sample=3)

e7 >> play("(F[FF]FF).(.F.F).", amp=.5, sample=4)

print(SynthDefs)
