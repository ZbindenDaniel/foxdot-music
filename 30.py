
Clock.bpm=80

b = P[1/3,1/3,1/3,rest(2/3)]
p0 >> play("(xX)xx", dur=b, amp=.3)

p1 >> play("...P", dur=[8,16], amp=.3, echo=1/4, echotime=4)

p2 >> klank(amp=.4, chop=var([0,2,4],12))

p3 >> play("xxxo", dur=var([1,8],4), amp=.4)

p4 >> space([0,2,4,2], dur=var([1/4,16],[4,1]),amp=.1, lpf=800, rate=.8).every(16, 'offadd',2)

o = var([0,1,3,5],[4])
od = var([1/2,1,1/4],[8,4,4])
p5 >> orient(o,amp=linvar([0,0.3],16), dur=od, room=4, coarse=2)

d3 >> play("(.v.v.v.{.q}.{.q})..(vay)", amp=linvar([0,0.6,.3,],64), lpf=600, slide=.1, shape=.02)#=var([2,1],1),)

p6 >> 

print(SynthDefs)
