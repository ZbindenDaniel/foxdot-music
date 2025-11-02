
Clock.bpm=140

a0 >> pluck(dur=[.5,.5,1,1,1,1,1,1,1,1,1,.5,.5],sus=2, coarse=4, oct=4, lpf=1200)

a1 >> play("x", dur=1)

a2 >> play("l(-[--])(lll[ll])(-[--])l-l-", sample=1, vib=.4)

a3 >> play("X", dur=(2,3,5),delay=0)

#a4 >> keys([0,0,0,0],amp=1, dur=.5).every(11,'offadd',2).stop()

n= P[rest(3),1,1,1,[1,2],.5]
nn=[1,1,1,1,1,1]
a5 >> dub(amp=.2, dur=nn,)

print(SynthDefs)
