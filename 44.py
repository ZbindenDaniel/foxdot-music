Clock.bpm=180

p0 >> bass(amp=.5, dur=[.5,.5,2,2.5,rest(1),1.5], sus=2, echo=[.5,1,.5,1.5], formant=var([0,.6,.4],[6,2]), room=2)

p1 >> play("V", dur=4, delay=1.5, room=2)

p2 >> play("c", dur=4, delay=[[1,1,(.5,1.5)],([3,(3,2)],1.5),1,(1,.5)], sample=2, rate=sinvar([.8,1.4],[3]), mix=sinvar([0,.4],16))


p3 >> sawbass(dur=[3,5], delay=2.5, lpf=800,amp=.9, )

#p3 >> play("e", dur=PSum(7,10), echo=.5, coarse=var([2,4,6,3],[6,2,4,4,7,1,8]), amplify=sinvar([0,.4,.6,0],[128,16])).stop()

p4 >> play("f", dur=[.5,1.5], sample=1, bpm=90)


#p4 >> play("d", dur=[(7.5,8),([7,(6.5,7)],7.5,8)], delay=3.5, room=1)

p5 >> space([[0,0,0,4],2,[0,0,0,4],[0,0,0,4],2,2],dur=[2,4,3,3,4], bpm=90, sus=8, chop=16, delay=1, lpf=800)




p6 >> 

print(SynthDefs)
