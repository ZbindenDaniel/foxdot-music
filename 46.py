p1 >> pluck(dur=[1,[rest(2),2],.5,.5],oct=5,echo=[.75], echotime=4,room=2,mix=.2 ,chop=4, sus=2, vib=.2)

p2 >> play("X", dur=4, sample=1, delay=2)

p3 >> play("V", dur=[2,(1.5,2)], sample=4, delay=1, echo=0.25, room=2, rate=.6,amplify=var([0,1],[8]))

a3 >> play("V", dur=[2,(1.5,2),(1.5,2),2], sample=4, delay=.25, echo=0, room=2, rate=.6,amplify=var([1,0],[8]))

p5 >> play("s", dur=var([1.5,.5],[[6.5,5.5],[1.5,2.5]]))

p6 >> play("X", dur=1, sample=3,)

p7 >> pulse(dur=var([.5,1,.5,(1.5,2)],[4]),chop=0, coarse=2,amplify=var([1,0,0,0],[12,4,4,4]))
a7 >> pulse(dur=(1.5,2),chop=0, coarse=2, amplify=var([0,1,0,0],[12,4,4,4]))
a8 >> pulse(dur=(1.5,1),chop=0, coarse=2, amplify=var([0,0,1,0],[12,4,4,4]))

p8 >> play("M",dur=1,delay=.5)

p9 >> play("-",dur=.5)

print(SynthDefs)
