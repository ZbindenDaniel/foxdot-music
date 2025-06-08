Clock.bpm = 180

print(Scale.names())

Scale.default = 'altered'

print(SynthDefs)

print(PlayerKey)

print(Samples)

Clock.bpm=180

#gallop
e1 >> play("v.-.v.-.")
e2 >> play("xx xx")

e4 >> play("W", dur= 180)

e = var(P[0,6,4,2,5,7,9],[1,2,1])
e3 >> space(e, sus=[1,.6,.3, 3], amp=linvar([0,1],360))

e5 >> pads(3.degree+1, hpf=900, echo=.0, chop=linvar([1,0,1],180), dur=e3.dur*2)


e1 >> play("xX xxx")

e = var([1,2,1,2],1/2)
e2 >> prophet(e, sus=linvar([0,0.1],64), amp=[1,1,0,1,1,1], lpf=3000)

e1 >> play("xX xXx", lpf=3400, sample=[2,2,1])

e3 >> play("*.u*(v*)v", dur=1/2, amp=0.4)

d1 >> play("q w e r t z u i ",sample=var([1,2,3,4,5,6,7,8],[8]), dur=1/4)

d1 >> play("w",sample=2, dur=[1000])
d2 >> play("T",sample=var([1,2,3,4,5,6,7,8,9,10,11],[8]), dur=[2/3], lpf=800)

d2 >> play("F")

d3 >> play("\\...", dur=32)

c= var([1,2,1,2,3,4,3,5],[1,1,1,1,1,1,1,2])
p1 >> arpy(c, dur=[1/4,1/2], lpf=1000, sus=1, echo=0.1, echotime=0.2)

p1.stop()


p3 >> pluck(c+2, dur=p1.dur*4)

p4 >> bass(p1.degree-2, dur=p1.dur*2)

a = var([8,6,5,7],[1,4.5])
p1 >> space(c, oct=3, amp=linvar([1,0], 180), chop=linvar([0,1],240))

p2 >> bass(c, oct=4).follow(p1) 

d = var([6,4,3,5],[16,32])
d4 >> prophet(c, amp=linvar([0,1,1],180), chop=linvar([1,2,4], 256))

p3 >>  play("? --",dur=180, amp=[1,0.5], echo=1, echotime=8, room=1)

d2 >> gong(a, echo=linvar([0,0.4],180), echotime=32, amp=0.2, lpf=2000)

p2.stop()

b1 >> play("--G--G - -",dur=60, room=linvar([0,1],180))

b1.stop()

b3 >> dub([1,3,3,2], amp=[1,0.5,1, 0], dur=[1/4,1/2,1/4], room=linvar([0,1],64))

b3.stop()

p3 >> play("G [GG]   vv ", lpf=4400, hpf=1500, amp=linvar([0,1.3,0], 128))

d1 >> prophet()

d = var(["gggg", "G"])
d2 >> play(d, dur=8)

d2.stop()

d1 >> play("G",dur=[1,1/2,1/4,1])



b = var([1,3],[1,2.5,3.5,2])
p2 >> pads(b, dur=[.5,1,2, .5])
