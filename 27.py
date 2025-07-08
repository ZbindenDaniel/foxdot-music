Clock.bpm = 60

p1 >> play("n.:-",am=.3, rate=[-.8,.8], dur=1/4, sus=1, sample=[1,2,3,4,5], lpf=800)

b = [1/4,1/4,1/4,1/4,1,3/4,5/4]
print(sum(b))

p2 >> bass(dur=b, bits=8, lpf=800, formant=(.6,.8,1), amp=.1, rate=[1,1,.8], mix=.4, room=2)

p3 >> play(".O.(.OOO)", amp=.3,sample=4)

p4 >> play("(w.ww.w).(....w)(.ww.w.)", amp=.4, echo=1/8, room=2, lpf=1200, mix=.2)

p5 >> space([0,1,0,2], amp=.3, dur=[3/2,1/2, 7/4, 1/4], slide=0, oct=var([4,4.5,5],16))

p6 >> sitar(amp=.3,dur=b,bpm=120, oct=var([5,6,5,4,6],[6,2,5,1,2,2,6]))

p7 >> saw([0,1,2],amp=.2, dur=3/4)
