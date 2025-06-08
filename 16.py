Clock.bpm = 140

Scale.default = 'minor'
print(SynthDefs)

print(Samples)


m = [2,1,2,4,3,0]
d = [2,2,2,2,2,rest(6)]
p1 >> sinepad(m, dur=d, sus=3,delay=(0,0.02,0.04), bpm=70, chop=0, hpf=400, lpf=1200)

p1 >> marimba([1,2,4,0],dur=PDur(5,8),echo=.25,echotime=16, lpf=600)

d1 >> play("P.",dur=PDur([4,6],8),sample=(1,6,5),echo=.25,echotime=16)#.after(1, 'stop')

d2 >> play(".!")

m = [0,1,2,3]
d = [.5,.25,.25,rest(.5)]
p1 >> prophet(m, dur=d, oct=(5,4)).every(2, 'stutter',2).stop()

mm = [3,4,5,5,4,3,4,0]
dd = [.5,.5,.5,1,.5,.5,1,rest(.5)]
p3 >> sitar( dur=dd, sus=1.25, mix=.8,room=linvar([.4,.7],48), delay=(0,0.01), lpf=var([600,1200,1800],[5,5,5]), )

p5 >> prophet(dur=2, sus=1, oct=var([5,6],[32,32])).follow(p4)

p4.solo()

p4 >> sawbass(dur=4, lpf=400 ,lpr=2).follow(p3).every(2,'stutter', 3).every(1,'stutter', 2)

drum = PDur(5,8)
d1 >> play("X.",dur=var([.5,drum],[48,16]))

d2 >> play("1.2.3.4.", dur=1, amp=expvar([0,.4],120))#.every(18, 'stutter',2)

me = [7,5,3,1]
p6 >> star(me,dur=var([.25,.5],[16,64]),oct=4.5, delay=1, amp=[.4,.6,.8]).every(4, 'stutter',3)

p7 >> star(dur=.25,echo=16,oct=linvar([3,5],64),chop=0.2, amp=linvar([0,.3],64)).follow(p6)


ch = P[0,2] + var([1,3],[.5,1])
print(ch)
p1 >> space(ch, dur=PDur(3,8), oct=(3.5,4.5), amp=expvar([0.1,.7],180))


p3 >> marimba(amp=var([0,.8],[16,16])).follow(p1).every(3, 'offadd',3)
d1 >> play(".-..", sample=4, echo=0.25)
d2 >> play("..[xx].", sample=4, echo=0.5)
d3 >> play("..l", sample=7, echo=0.25, echotime=2)
p4 >> zap([0,1],dur=1,delay=0,sus=2,echo=2.5, amp=3, chop=linvar([0,6],120))

m = [0,1,2,3,2]
p5 >> saw(m, lpf=var([600,1200],[16,24]), mix=1, echo=.1, echotime=3).every(3, 'stutter',3).every(5, 'jump')


#p5 >> zap(p4.degree-2, dur=2,delay=0,sus=2,echo=2.5, amp=3).stop()
