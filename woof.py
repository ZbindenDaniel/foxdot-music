Clock.bpm = 118

b = [1/2,3/4,1/4,1/4,1/4,1,1/4,1/4,1/4,1,1/2,1/4, 1/2,1/4,3/4,1]
print(sum(b))

p1 >> pluck(amp=linvar([.2,.1],1), dur=b, bits=8, fmod=.2, formant=[.2,.4,.6], shape=1, slide=[0,[.5,1.5,1]], room=1, spin=0)#.stop()

p2 >> play("(...[YY])|x[23]|.x.x", amp=.3)

p3 >> bell([[2,0],4,7], dur=[2,1,5],amp=.5, bit=4, fmod=1, chop=320, coarse=0, rate=[1,4], lpf=1800)#.stop()

print(SynthDefs)

p4 >> pluck([0,1,[2,2,2,3],[3,3,3,2]], oct=4,dur=.25, amp=.3, echo=[0,1.5,0,0], echotime=4, vib=var([0,1],[14,2]), room=2).every(16, 'reverse').stop()

p5 >> play("Y.:.", rate=linvar([1,.1],8),delay=0 ,echo=0, echotime=4, room=2,mix=.1)#.stop()

p5 >> play("Y...", rate=.1, echo=2, echotime=1).stop()



