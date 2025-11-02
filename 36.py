Clock.bpm=140

p0 >> sawbass(var([0,[1,1,1,.5]],[3,1]),dur=[1,7/5,1,3/5], oct=var([5,5.25,5.5],[18,[4,2],[2,4]]), room=4, amp=.4, formant=var([.5,1,1.5],[3]))

#p1 >> play(".p.w", dur=3/5).stop()

p2 >> play("x", amp=1, dur=2, delay=1)

#p3 >> glass([0,1,2,3,4],dur=2/3, chop=2, amp=.3).stop()

#p4 >> pulse([1,0],dur=4,amp=.8,lpf=800, slide=[0,var([0,.1,.2],[4,2,1])]).stop()

p5 >> play("(....-)(...-)-.-...",dur=1/4)

p6 >> play("D",amp=.2,dur=var([1/3,1,1/3,[4,2]],[3,[1,5,11,3,1,7],[4,3],[4,5]]), sample=3)#.every(24, 'stutter',2)

p = P[2,2,2,[2,6],4,[6,4],[4,2]]
p7 >> bell(amp=.8, lpf=1200, dur=(p,4/5))#.stop()

print(sum(p))

p8 >> bell(5,amp=.4,lpf=1200, dur=[[2,4,2],2,2,[2,[4,6]]])#.stop()

p9 >> bell([3,2], amp=.2, lpf=1200, dur=[5.5,14.5], delay=14, echo=1/5)#.stop()

#a0 >> play(":", dur=[3/8,5/8], delay=1/2).stop()

#a1 >> play(".x.(x.)", dur=1/5).stop()

#########

p0.stop()

#a2 >> bell(amp=.8, lpf=1200, dur=(5,4/5)).stop()

a3 >> bell(amp=.8, lpf=1200, dur=([2,2,4,4,2,4],4/5))

a4 >> jbass(amp=.4, formant=linvar([0,2],[2,4,24]), pan=linvar([1,-1],12), coarse=2/5)

a5 >> play("V", dur=var([6/5,4/5],[[10,16],2]))

a6 >> orient(amp=.2, dur=var([2/5,1/5,4/5],[12,4,2]), echo=var([1/5,0],[4,6,2,3,3]))

a5.stop()

print(Clock.bpm)

a6.bpm=120*4/5
a5.bpm=120*4/5

q1 >> play(".-.-")

a1.stop()
a6.stop()

print(SynthDefs)
