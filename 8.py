Clock.bpm = 140

d1 >> play(".-X-.[-X].-")
d2 >> play("....x..x",delay=8).every(4, 'jump')
d3 >> play("G..G....", delay=16, sample=3, amp=[0.2], chop=[1,2,3,4])

p = P[(1,3,[4,5,7]), (0,2), (3,0), (0,9)]
m1 >> snick(p).every(6, "jump", cycle=12)

m = P([2,3,4,2])
m2 >> dab(m[0,2,4], amp=linvar([0.3,0,0.15],64), mix=.8, dur=[1/2,1/4,1/4,1/2], delay=19, bpm=70, lpf=1200)

m = var([0,1,0,2,0,0,3,4])
m1 >> space(m+ (P*(1,[1,2])), oct=4, sus=1, amp=linvar([0,0.8],32)).every(6, "stutter", cycle=8)

m3 >> play("r.rr.", sample=P[:8]).every(3, 'jump')

m4 >> gong(dur=[16,8,4], echo=.5, echotime=4, chop=[0,2,4]).follow(m2)

m5 >> gong(m, dur=[16,8,4], echo=.5, echotime=4, chop=[0,2,4])


m2 >> sawbass(amp=0.3, chop=2, room=1, ).follow(m1).every(32, 'reverse')

m3 >> donk(m + (P*(0,4)), amp=linvar([0.4,0.2,0.4],[2,4,8]), oct=4, echo=0)

print(SynthDefs)

