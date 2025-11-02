p1 >> play("s", dur=2/3, delay=2/3, pan=linvar([1,-1],8))

p2 >> play("u", dur=var([2,4/3,1],[9,3,4]), echo=(2/3,1), rate=linvar([1,.6,1,1.2],[16,32,64]))

p3 >> play("V",dur=var([1,2,(2,1.5),1],[8,28,4,32]), room=2, sample=2)#var(P[:8],1))

p0 >> bass(dur=[1,[(1,2/3),1,1,[1,4/3]],(1,2/3),2/3,1/3], lpf=800, oct=4)

p4 >> pulse(amp=.4, chop=4/3, dur=1).stop()

p5 >> play("l", dur=PSum(4,5), echo=1, delay=1, sample=1).stop()

p6 >> spark( dur=[1,[(3,1,2),3,(3,2),3],1,2,1], vib=var([0,.1,0,.2],[3,5]), lpf=1400, room=2)

p7 >> squish(dur=[2,1,[1,1,4],[4,4,1]])

n = [1,1/2,1/2,[1,[4,3,2]]]*2
p7 >> jbass([2,3,3,4],dur=n,delay=1, room=3, sus=n, mix=.2, lpf=800, oct=4.5).stop()

print(SynthDefs)
