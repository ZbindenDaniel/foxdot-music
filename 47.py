d = [[1,5],rest(1),.5,.5, rest(.5),.5]
dd = [[1,1,1,5],rest(1),.5,.25,.25,.5,rest(.5)]

a0 >> bass( dur=var([.5,8],[16]), lpf=600, room=4, formant=.8, chop=0, coarse=[2,1,2])

a1 >> play("a", dur=P[d,dd], sample=0, rate=var([1,1.1,1,1.2],[3,4,1]), room=2)

a2 >> jbass(dur=d*2, formant=linvar([1,.4],4), lpf=900,  blur=2, shape=linvar([0,.5],[32]))

a3 >> pluck([1,1,[3,10]],dur=d, echo=[1.5,1.5,(.5,1.5)], echotime=[2,4], drive=.3, lpf=900)

a4 >> play("--[--]-", amp=.3)

a5 >> play("x",dur=1, sample=4, room=4 )#.every(15, 'skip',1)

a6 >> sawbass(var([0,[1,1,1,.5]],[3,1]),dur=d*2, oct=var([5,4],[7,5,3,9,4,20]), room=4, amp=.4, formant=var([.5,1,1.5],[3])).stop()

print(Player.get_attributes())



p5 >> play("p",dur=dd, sample=2).stop()


print(SynthDefs)
