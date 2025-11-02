Clock.bpm=80

p1 >> prophet([0,2],oct=3.5, chop=var([3,6],[4,2,1,1]))

p2 >> play("x", delay=1/3, dur=[1/3,1,1,[5,1]], sample=1)

p3 >> play("X",amp=.2,dur=2/3)

p4 >> sawbass([0,3,2],dur=[1,[1,2/3],[1/3,1]], delay=2/3, room=4, mix=.2, echo=[1/6,1/6,1/6,5/6])

print(SynthDefs)
