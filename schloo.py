print(SynthDefs)

Clock.bpm=120

m = [1,3,5,5,5,3,5]
b = [1/4,1/4,1/4,1/4,1/2,2.5]
print(len(m), len(b), sum(b))
p1 >> sawbass(m,dur=b, amp=.5, room=2, mix=linvar([.5,.1],32), lpf=linvar([800,1400],32),amplify=linvar([.4,1],128))

p4 >> play(".V", amp=.3, amplify=var([1,0],[28,4,28,8,28,12]))#.stop()

p0 >> play("(c...).c.....",amp=.5, dur=var([1/2,1/4,1/8],32))

p5 >> play("...([--][--][--][--])", amp=.3, rate=var([1/4,0.3, .4,.3,1/4],[2,2,4]))#.stop()

p6 >> bell(amp=.1, delay=1.5, dur=var([2,1,1],[22,1,1]), pan=var([-1,1],[4,2,2,2]))

p7 >> pulse(amp=.1, coarse=[4,2,1,1,4,2,1,1,4,2,1,1,4,2,[1,1,1,4],[1,1,1,2]])#.stop()

p8 >> donk(amp=.4, dur=[1,2,1/2,1/2])

p9 >> blip([3,3,5,5,5,1,5],amp=.4, dur=var([1,1,1/2,1.5],[4,2,2,4,1,1,2,1,1,2]),echo=[0,0,[0,[.25,0]],0], amplify=linvar([.4,1],48), lpf=1200, rate=var([0.01,0.1,1],16),room=4, slide=var([0.9,0,1.2,0],[4,76,2,118]))


