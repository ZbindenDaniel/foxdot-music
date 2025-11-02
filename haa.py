p0 >> play("m", pan=[1,-1], rate=[1,.9,.8], room=1, echo=[0,0,.5,0,[0,.5]])

p1 >> play("P", dur=[3.5,.5,1,3,1,1,1,5], sample=[1,1,2,1,2], echo=[.25,3.5], echotime=4, lpf=800,delay=24)

p2 >> play("s", dur=[1,1.5,1.5,4])

p3 >> play("^", dur=var([2,[1,1.5]],[[4,28],4]), delay=3.5)

p4 >> dub(amp=.4, dur=var([4,2],[4,2,4,4]), coarse=2, lpf=1200, delay=0)

p5 >> jbass(amp=.3, dur=[7,1], chop=4, lpf=1200, vib=.4, pan=[1,-1]).stop()

p6 >> pasha([1,1,2,3,3,1,1,2], amp=.1, dur=var([.5,1,1.5],[1,1,1,1,1,4]), coarse=1, bend=0, formant=linvar([0,-.3],128)).stop()

a6 >> karp([1,1,2,3,3,1,1,2], amp=1, dur=var([.5,1,1.5],[1,1,1,1,1,4]), coarse=1,chop=1, echo=[0,0,0,.5,0,.5],lpf=900, formant=linvar([.4,.8],128))

print(SynthDefs)

p7 >> play("q", sample=1, dur=32, rate=.2, amp=.2, delay=16)

p0.solo()

w0 >> play("x", rate=linvar([0,20],[2,64]), dur=var([.25,1],[64,128]))

w1 >> play("X", dur=2)

print(SynthDefs)
