

Clock.bpm = 90

p0 >> play("-", dur=1/2)

p1 >> play("x", dur=1, delay=1)

p2 >> play("P", dur=4, delay=1/3)

p3 >> play("s", dur=2, delay=1/2)

p4 >> play("[ddd]...(d.d)(..d)..", dur=.5)

p5 >> jbass([0,1,2], dur=2)

p6 >> star([[1,1,1,6],2,4,[2,2,2,7],4,4,[3,3,3, [8,6]],2],dur=1/4).every(3, 'stutter', 2, start=3)

print(SynthDefs)
