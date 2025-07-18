Clock.reset()
Clock.bpm=60

p0 >> bass(dur=var([1/2,1/8],[2,2,2,3,1,2]),pan=linvar([1,-1],120), amp=var([.5,.8,[.6,.6,0]],[4,2]))

p1 >> play(".x")

p2 >> ambi(amp=linvar([1,.3],56), chop=8, coarse=var([2,4,2],[4,1,3]))

p3 >> play("--.-....", sample=var([1,6],12))

p = PBeat(" x xx  x")
p4 >> swell(dur=p, slide=.2, chop=var([2,8,2],[4,4,4,2]), amplify=var([1,0],[4,12,6,42]))

p5 >> dirt(dur=4,amp=var([0,.8],[56,8]))

p6 >> dbass(amp=var([.6,0],[2,6,4,12,2,14]), dur=var([1,1/2,1/4],[8,4,2,4]))

#md = [1,1/4,1/4,1/4,1/4,1,1/4,1/2,1/4,1/2,1,1/2,1/2,1/4,1/4,1,1,1/2,1/4,1/2,1/4]
md = [1,1/4,1/4,1/8,1/4,1,1/4,1/8,1,1,1/4,1/2]
print(md)
p8 >> blip([4,5,5,5,4,5,5,4],dur=md,amp=.4, vib=(0,.5,.25),lpf=1400,amplify=linvar([0,.7],360))
p9 >> play(".:")
a0 >> blip(var([0,1,2,3,4,5],[2,[2,2,2,1],[2,2,2,3]]),dur=var([(1/4,1/6),1/4],[8,2,6,1,3]),amplify=var([.7,0],[[22,20],[2,4]]))

a1 >> gong([2,3], pan=[1,-1]).every(3,'offadd',7).every(6,'stutter')

a2 >> play(".|x1|.|x2|",amp=linvar([.8,1.4],2), rate=linvar([.4,1.6],16), echo=1/16, lpf=var([800,1400,1000,1200],24))#.stop()

print(SynthDefs)

p0.stop()

p1.stop()

p2.stop()

p3.stop()

p4.stop()

p5.stop()

p6.stop()

p8.stop()

p9.stop()

a0.stop()

p8.stop()

a0 >> blip(var([0,1,2,3,4,5],[2,[2,2,2,1],[2,2,2,3]]),dur=var([(1/2,1/3),1/2],[8,2,6,1,3]),amplify=var([.7,0],[[22,20],[2,4]]))

a1 >> gong([2,3], pan=[1,-1]).every(7,'offadd',7).every(6,'stutter')

a1.stop()
a0.stop()

a2.bpm= 60

a2.bpm= linvar([60,40],24)

a2.bpm= linvar([40,120],12)

print(a2.bpm)

a2.bpm=120

Clock.bpm=100

e1 >> play(":((p.p)p(ppp.)[pp])")

e2 >> play(":(P.P.)")

a2 >> play("q",amp=1,dur=var([1,1/2,1,1.5,1],[2,3,1,4]), rate=linvar([.7,1.6],[12,4,2,8]), echo=1/16, lpf=var([800,1400,1000,1200],24)).stop()


print(SynthDefs)
