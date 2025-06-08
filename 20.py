print(SynthDefs)

p1 >> space([1,2], lpf=1200, hpf=2000)

s = [3,2,5]
d1 >> play("!", sample=s,echo=1,echotime=12,room=2, dur=PDur(2,128),amp=.4)

m =[0,0,0,5,4]#+var([1,3],16)
d =PDur(5,16)
m1 >> sawbass(m,dur=d,oct=4, lpf=800, bpm=Clock.bpm/2, sus=d+.5)

d2 >> play("[oo]", dur=.5, amp=.1)#.stop()

d2 >> play("X.[XX].")

d3 >> play(".[xxx]d.(d,.).", room=2).every(12, 'stutter')

d4 >> play("..{.Ll.P!.X.et}....", room=2, sample=[0,1,2,3,4]).stop()

m = P[5,4,3,2]
p1 >> sinepad(m, dur=.5,sus=2, amp=linvar([0.01,.8],48)).every(2, 'reverse')

b2 >> donk(amp=.2,dur=d, echo=[0,1], echotime=4)

b3 >> charm(amp=.4,delay=1, mix=.6, chop=2).follow(p1)

d3 >> play("-..[Px]", echo=3,echotime=8, room=1.5, )#.every(8, '')

m = P[2,3,1]+(P*(1,3))
p2 >> sawbass(m, amp=expvar([0,.3],48)).stop()

p3 >> space(dur=PDur(7,8), echo=.5, lpf=linvar([600,1300],64)).every(4, 'stutter')
