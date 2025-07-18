Clock.bpm = 60


p0 >> play("---[-x]", echo=1/8)

p1 >> bass(dur=[1,1,1,1/3,1/3,1/3, 1,1,1,1/6,1/6,1/6,1/6,1/6,1/6], amp=.6, formant=linvar([0,.5],32), room=2, mix=.5)


p2 >> pluck([0,2,[2,2,2,3],0],vib=1,delay=3/4,dur=[1/4,3/4],chop=0, coarse=0,lpf=1600,fmod=0, blur=1, shape=0,swell=.0,cut=[.5,2], sus=2 ,  amp=.2)


p3 >> ????

print(SynthDefs)

print(Player.get_attributes())

