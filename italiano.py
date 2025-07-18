
Clock.bpm=100

p0 >> bass([0,0,0,1,0],amp=1, dur=[1/6,1/6,1/6,1/6,20/6], lpf=1600, formant=.2, rate=.8, room=3, delay=1/4, sus=[1/6,1/6,1/6,1/6,8/6])
p1 >> sitar(dur=4, delay=0)

a0 >> play("P(.f(..P))(.f)(f.)", dur=var([1/3,2/3],[9,3]), sample=[1,2,3,2,3])

a1 >> bell(dur=var([1,2/3],[3,9,6,6]))

a2 >> donk(dur=4/3)

a3 >> play("H", dur=[[1,1,5],1,1/3,5/3])

a4 >> space(var([0,1,0,2,[1,1,1,5],2,1],3), dur=[3,[1,1,1,5]], chop=[6,9,3,6])

a5 >> nylon(dur=[1.5,2.5])

a6 >> bass(var([0,3],[31,1]),amp=1,dur=[1/3,1/3,1/3,3])

a7 >> rave(var([0,3],12),dur=var([4,2],[28,4]), delay=3, oct=5, lpf=800).stop()

a8 >> play("b",dur=var([4,2],[12,4]), delay=3, echo=[0,0,1/3], echotime=4)

print(SynthDefs)
