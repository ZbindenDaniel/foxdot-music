Clock.bpm = 140
Scale.default = 'minor'

print(SynthDefs)

print(PDur(5,8))

print(FxList)

print(Attributes)

print(PatternMethods)

m = [0,2,[3,5],4]
p1 >> blip(m, dur=PDur(3,8), sus=2, amp=linvar([0.02,1],[32,120])).every(1, 'offadd', 2).every(5, 'stutter', 4, dur=3, oct=6)

p2 >> klank(m,oct=6, chop=var([0,2],[32,8]), amp=var([1,0,2],[16,4,12]))

p3 >> space(dur=1,oct=4, sus=1.5, echo=0.25, amp=linvar([.75,.25],[4,4])).follow(p1)#.stop()

d1 >> play(".-.-")

d2 >> play(".xX.[XX].xX", echo=.25)

p4 >> prophet(var([2,4,6])+(0,3), dur=1,amp=linvar([0,.7],[180,320]), chop=2)

.every(4, 'stutter', 3,dur=4)



p1.stop()








Clock.bpm = 120

# amp=1, sus=1, pan=0, freq=0, vib=0, fmod=0, rate=1.0, bus=0, blur=1, beat_dur=1, atk=0.01, decay=0.01, rel=0.01, peak=1, level=0.8, buf=0, pos=0, room=0.1, sample=0, beat_stretch=0|
p1 >> loop("12s", dur = 16, freq=1,fmod=1,rate=[0.5,1],bus=1 ,amp=.3, vib=(.5,1,.25),room=1, )

h1 >> loop("blazin-horn", pos=0).after(1, 'stop')

d1 >> play("- - - - - - [---] - ")
d2 >> play("o.......o....... ", sample=P[:8])
d3 >> play("....x.........x.")


d1 >> play("X[XX][XX]")

d2 >> play("-n-n")

d1 >> play(".-X-.[-X].-")
d2 >> play("....x..x",delay=8).every(4, 'jump')
d3 >> play("G..G....", delay=16, sample=3, amp=[0.2], chop=[1,2,3,4])
d4 >> play("w...ww..", delay=32, amp=linvar([0.3,1],2))

d1 >> play(".L--.-.l", echo=[0,0,0.1,0],echotime=2, room=1,)
d2 >> play("..xX", sample=2,echo=3, amp=linvar([0,1],180), delay=8)
d3 >> play("X.X." ).every([2,4,6], 'jump', amp=2, delay=16)
d4 >> play(".PpP[pp].[PP].", delay=24)















m = [0,2,[3,5],4]
ry=[1,1,0,0,0]
p1 >> pluck(m, dur=PDur([3,[5,7]],8),amp=linvar([0.1,0.6],64)).after(16, 'stop')

p2 >> gong(amp=ry).follow(p1).after(16, 'stop')

d1 >> play("-.-.",delay=8, amp=linvar([.8,.8],16)).after(16, 'stop')
d1 >> play("----",delay=16, amp=linvar([.8,.8],16))

d2 >> play(".xX.",delay=16, amp=linvar([0.8,0],16))

d3 >> play("G...", amp=0.1, delay=[0,0.25],echo=0.5, room=1, sus=2).stop()




d1 >> play(".-X-.[-X].-", amp=linvar([1,0],16)).stop()

d0 >> play("X-X-X[-X]X-",  amp=linvar([0,1],16))

d2 >> play("....x..x",delay=8).every(4, 'jump')#.stop()

d3 >> play("G..G....", delay=16, sample=3, amp=[0.2], chop=[1,2,3,4]).after(32,'stop')#.stop()

d4 >> play("", delay=24, amp=linvar([0.3,1],2))

d4 >> play("?", dur=4, amp=5).after(1, 'stop')

d6 >> play("ereR", amp=var([1,0],[[4,2,4],2])).after(1, 'stop')
#d5 >> play(".Z", delay=0, amp=[0.5,0.3,0.1]).after(4, 'stop')

d5 >> play("pP",echo=3.5,delay=32, amp=0.5, lpf=linvar([800,2000],24)).after(3, 'stop')

p = [0,1,2,3,2,2,3,4] #[5,4,5,3]
m1 >> bass(p,amp=linvar([1,0],[16,180]),delay=16, dur=PDur(3,[4,6,8]), oct=(4.5,[5,5.5]),hpf=600, lpf=linvar([600,1000],60), chop=0)
p1 >> pads(p, amp=.2, delay=(16,0.25,0.5), dur=4, echo=1)
p2 >> space(amp=linvar([0.2,2],120), chop=var([2,4],[2,2])).follow(p1)#.stop()

p3 >> sinepad(amp=var([1,.5,2,0],[2,8,16,2])).stop()





print(SynthDefs)

Clock.bpm=120

m = [7,5,7,4,7,3]
r = PDur(3,6)

p1 >> marimba(m, dur=r)

p2 >> gong(dur=r+[1,1.5,2]).follow(p1)

d1 >> play("[---]---[---][---]", amp=var([1,0],[4,2]))#.every(8, 'jump')

d2 >> play("[xx]", amp=var([1,0,2],[2,8,2]))

d3 >> play("d.", amp=.2, echo=.25, echotime=1, room=.5)

d4 >> play("X.")

d4 >> play("[Xw]..l",dur=2, amp=linvar([0.1,1.2],4), delay=16, echo=0.25).after(16, 'stop')

m1 >> space(m + (P*(1,3)), amp=[0,[.2,.8,.2]],chop=[1,1,1,2], ).after(16, 'stop')

m2 >> fuzz(m + (P*(3)),oct=(3,6), amp=[0,.2],chop=0, echo=0.2,echotime=4, lpf=[1200,800]).after(16, 'stop')

p3 >> prophet(m, chop=.5, amp=[.4,.6,.4,.0]).every(4,'jump').after(16, 'stop')
