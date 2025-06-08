Clock.bpm = 120

print(SynthDefs)

p = var([1,2],[1,2,1])
d = [1,0.25.25,.5]
p1 >> pluck(p, dur=d, sus=2, chop=4)

d1 >> play("W", dur=1, echo=linvar([1, 0], 8), echotime=6).after(1, "stop")

p1 >> lazer([0, 2, 4, [3,1]],oct=[4,4.5], cutoff=linvar([400,  4000], 24), chop=2, echo=.0, sus=1.5,)

p2 >> razz(sus=1.5, dur=[3,1], chop=4).follow(p1).every(3, 'jump')

m = var([0,1,2,3,4,5,3,6,4,7],[.25,.25,.25,.25,.25,.25,1,1.,5])

m = var([0,1,2,3],[.25,1])

m =[4,4,3,2,1,2,3]
d=[1,.25,.25,.25,1,.25,1]
e=[0,0,0,0,0,0,0]
p1 >> spark(m, dur=d, room=[0,0,5,1],oct=3.5, mix=.2, echo=d, echotime=1.5, sus=d, chop=1, lpf=linvar([600,1600],120), amp=linvar([0.1,2],60))

d1 >> play(".L--.-.l", echo=[0,0,0.1,0],echotime=2, room=1,)
d2 >> play("..xX", sample=2,echo=3, amp=linvar([0,1],180), delay=8)
d3 >> play("X.X." ).every([2,4,6], 'jump', amp=2, delay=16)
d4 >> play(".PpP[pp].[PP].", delay=24)

p1 >> 


p1 >> sawbass([[0, 2, 4], (0,2,4)], dur=3,oct=5.5, sus=2, amp=0.8, echo=0.2, echotime=.6, room=.1,mix=0.2)

d1 >> pads([(0, 4, 7),[3,7,9]],oct=4, dur=0.5, sus=0.6, amp=0.8,echo=0.05,echotime=.6,room=.1,mix=0.1)



d1 >> play(".-X-.[-X].-")
d2 >> play("....x..x",delay=8).every(4, 'jump')
d3 >> play("G..G....", delay=16, sample=3, amp=[0.2], chop=[1,2,3,4])
d4 >> play("w...ww..", delay=32, amp=linvar([0.3,1],2))

d5 >> play(".Z", delay=0, amp=[0.5,0.3,0.1]).after(4, 'stop')

d5 >> play("pP",echo=3.5,delay=32, amp=[0.5,0.3,0.1], lpf=linvar([800,2000],24))#.after(3, 'stop')

p = P[([1,2,5,6],[4,5,7,8])]
m1 >> bass(p, oct=4.5, lpf=1200, chop=2)

#.every(16, "jump", cycle=16)

m = P([2,3,4,2])
m2 >> dab(m[0,2,4], amp=linvar([0.3,0,0.15],64), mix=.8, dur=[1/2,1/4,1/4,1/2], delay=19, bpm=70, lpf=1200)

m = var([0,1,0,2,0,0,3,4])
m1 >> space(m+ (P*(1,[1,2])), oct=4, sus=1, amp=linvar([0,0.8],32)).every(6, "stutter", cycle=8)
m2 >> sawbass(amp=0.3, chop=2, room=1, ).follow(m1).every(32, 'reverse')
m3 >> donk(m + (P*(0,4)), amp=linvar([0.4,0.2,0.4],[2,4,8]), oct=4, echo=0).stop()
m4 >> gong(dur=[16,8,4], echo=.5, echotime=4, chop=[0,2,4]).follow(m1)
m5 >> gong(m, dur=[16,8,4], echo=.5, echotime=4, chop=[0,2,4])




print(SynthDefs)

