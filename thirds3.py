Clock.bpm= 100

p0 >> bass(dur=[1,[1,1,1,4/3],1,[1/3,1]], amp=1.5, sus=1/2, rate=.8, formant=2.5, lpf=1000)

p1 >> play("X",dur=2/3)

#p2 >> lazer([5,4],dur=3, sus=3,amp=.2).stop()

p3 >> arpy(amp=1.2, pan=linvar([-1,1],16))#.stop()

#p4 >> zap(amp=.8, delay=2/3).stop()

#p5 >> soft([0,1,1,0,1],amp=.7, dur=(1/2,1/3)).stop()

p6 >> gong([1,[2,2,3],[3,3,2]],amp=1.2,dur=(1/3,[1,3]),delay=2/3, chop=var([2,1,2/3,1/3],12), rate=1, formant=.9)

p7 >> blip(amp=.5,pan=[1,-1], sus=2, dur=(4/3,4,12,11), delay=[0,1/3,0])

p8 >> spark(amp=.3, room=3, chop=var([1,3],[2,12,6,16]))

p9 >> play("[PPP].[PPP].",dur=var([1/2,2,1.5],[[4,8],[1,1,4,1,4]]), amp=1.4, room=3)

a0 >> play("Y.c", amp=1.4, dur=[2/3,7/3,12], echo=1/3, echotime=4).stop()

print(SynthDefs)
