Clock.bpm=140

p0 >> pasha(var([0,2,3,0],[2.5,1,1,4.5]), dur=[.5,.5,rest(.5),.5,.5,1,3,.5,.5,rest(.5)], lpf=800, oct=4, room=3, chop=1, formant=[.4,.4,.4,.1])
a0 >> pasha(var([0,2,3,0],[2.5,1,1,4.5]), dur=[rest(4),4], lpf=800, oct=3, room=3,vib=.4,delay=0, echo=1, echotime=4)
p3 >> play("V", dur=1, delay=.5,amp=.3)

p1 >> play("x", delay=.5, dur=var([2,1],[8,4]), echo=[0,0,0,.5], echotime=4)

p2 >> play("y", rate=.2, coarse=var([0,1,2],[1,3,2,5,3,2]), lpf=var([800,1000,400],[3,5]), room=2)

p4 >> zap(echo=.5,delay=var([1],[12,4]), lpf=linvar([2000,1600,2200,4000],[8])).follow(a0)

a4 >> zap(echo=.5,delay=var([1,4],[12,4]), lpf=linvar([2000,1600,2200,4000],[4])).follow(p0)

#------
p5 >> sawbass(dur=([3,1, rest(1)],[rest(1),1]), delay=1.5,lpf=1000, amp=.5, formant=linvar([.1,.9],[12])).stop()

p6 >> soprano([3,4,5],dur=P[2,2,2,2,2,6,2,1,2,2,2,2,2,4,2],lpf=800,oct=3,delay=.5)

print(SynthDefs)
