Clock.bpm=100

p0 >> play("x", sample=[0,1], dur=1)

m=P[rest(.5),.5,rest(.5),.5,rest(.5),.5,1,.5,rest(.5),.5,rest(.5),.5,rest(.5),1]
p1 >> bass(dur=m, delay=0, lpf=1200, coarse=1, echo=.75, echotime=var([0,1,2],[2,6,8,3]),amp=.5)

# 5*
p2 >> play("c", dur=[.5,[(1,.5),(.75,2),1,1,[1.25,1],[1,1.25],.5,(.75,1),]] ,rate=[.5,.6], lpf=linvar([800,1600],[2,4,8]))

p3 >> play("-.",rate=1.2,echo=.125, echotime=.5, dur=.5, delay=.5)

p4 >> bass([0,1,2,3],dur=[1,[.5,rest(.5)],.5,rest(.5)],sus=1,amp=.2)

## 5*
p5 >> play("w",dur=[rest(.5),.5,.75,.25, rest(.5),1,rest(.5)],amp=.2,delay=var([(0,.5),(0,1.5)],[4,4,8,6,3,10,4]),echo=[0,.75,1],rate=P[:8]/P[2,4])

print(SynthDefs)
