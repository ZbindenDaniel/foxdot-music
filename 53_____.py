m=P[[rest(1),rest(1),1,.5,.5],.5,rest(.5),.5,.5,rest(1),.5,.5,.5,rest(.5)]
a0 >> bass(dur=m, oct=4, lpf=1200)

a1 >> play("o", dur=2, sample=3, lpf=[800,1200,1000], echo=.25, echotime=2, amp=var([1,0],[80,8,8,8]))

a2 >> play("x", dur=var([2,.5],[7,1]), sample=3, delay=1, pan=[-.5,.5,0], amp=.8)

n = P[.5,.5,[rest(3),1,rest(2)],[rest(1),2,1],.5,[rest(.5),rest(.5),.5]]
o3 >> play("w", dur=n, rate=.2, delay=.5, lpf=linvar([1500,1000],[4,2,10]),amp=linvar([.1,.9],[12,24]))

c = var([0,.5,1,2],[5,3,4])
a4 >> quin([1,2,3,0],dur=m/1, delay=4.5, oct=(4), amp=var([1,0],[11,5]), chop=c, lpf=1500)
o4 >> quin([1,2,3,0],dur=n/2, delay=4.5, oct=(4),formant=0, amp=var([0,1],[11,5]), chop=c, lpf=1500)

a6 >> charm(P[2,1,3,4]/2,dur=2, oct=4, sus=2, delay=[2,2,2.5,2,2,1.5])



print(SynthDefs)
