Clock.bpm=140


b=var([1,2,[3,1]],[1,2])
c=var([2,3],[[3,3,1],1])
p0 >> dub((c,0),dur=b, delay=(0,[2/3,1/3,2/3,1/3,(1/3,2/3)]), sus=1/3,oct=[(4.5)], formant=[.8,.6,.4])#.stop()

p1 >> keys((c,P[0,4]),dur=b, delay=(0,[2/3,1/3,2/3,1/3,(1/3,2/3)]), sus=1/3,oct=[(4.5)], formant=[.8,.6,.4])

p2 >> play("v", dur=b, delay=2, sample=4)

p3 >> play("P",dur=b/4,delay=0,echo=1, rate=.8)

d=var([1,3,4],[4,1,1,2,4,4,4])

p4 >> play("x",dur=(d/3,1),echo=0, rate=.9, formant=linvar([1,.2],[32]), lpf=1000, sample=[0,2])

p5 >> pulse([0,0,0,1],dur=(d/2,2),echo=2, rate=.9, formant=linvar([1,.2],[32]), lpf=1000, oct=4, coarse=2, chop=0)

p7 >> play("w",dur=(d/3,2),echo=0, rate=[[.3,.5,.3],.4,.4], formant=0, lpf=1000, coarse=0, chop=0)

p8 >> blip(([1,3,4],[0,2]),dur=(d/3,2),echo=0, rate=[[.3,.5,.3],.4,.4], formant=0, lpf=1000, oct=4)

p6 >> play("V", dur=[2,1,1,2,2])

p4 >> space(b,dur=1,sus=1)

print(SynthDefs)
