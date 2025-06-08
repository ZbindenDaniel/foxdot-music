Clock.bpm=120
Clock.reset()

print(SynthDefs)

var.chords = var([0,3,5],[8])

m1 >> klank(var.chords, lpf=800, amp=.4)
m2 >> sinepad(var.chords, amp=.2, dur=[0,0,2,2],delay=3, lpf=400)

d0 >> play("...m....")

d0 >> play("...m...s")

d0 >> play("...m..(...s)s")

d2 >> play("..(x.x.)...(V...).", rate=2, sample=5)

d3 >> play("-------[--]")

f1 >> play("f", dur=1, rate=[1,3,2,0],sus=linvar([0,3],32),room=3, pan=[-1,1],echo=.25,delay=.5 )

d1 >> play(".(r.(g.)(...[gg]))", amp=var([.2,.4],8), rate=1, bits=8, room=4)

b3 >> sawbass(amp=.4,delay=5 ).follow(m2).every(4, 'offadd',2)

p2 >> jbass(var.chords, amp=.2, dur=PDur(2,4),echo=.25, chop=0)#.stop()

b4 >> space(amp=.2,lpf=linvar([1200,800],32), pan=linvar([[-1,1],[1,-1]],16)).follow(b3).every(8, 'stutter',3)

k1 >> keys(var.chords ,amp=.3, vib=.5, echo=.125, rate=4, dur=PSum(4,7), pan=[-1,1])

s1 >> space(amp=.1, delay=2, pan=[1,-1])

f2 >> play("r",amp=.2, rate=1, dur=PSum(7,4), lpf=3200, bend=var([0,3],16))

d4 >> play("(.X)(...X)(.[XX]..)[XX]", amp=1)#.stop()

#p5 >> sinepad(dur=.5, rate=1, chop=2, echo=.4, echotime=6, lpf=2200, bend=.4, ).follow(b4)#.solo()
