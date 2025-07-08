Clock.bpm= 80

p1 >> pluck(var([0,[0,2],(4,2)],[8,4,4,3,2,2]),amp=.2,dur=var([1/2,1/4,3,1/4],[7,2,3,2]), echo=(1/4,1/8), room=4, mix=.5, lpf=900).stop()

p2 >> play("--l-", amp=.4, rate=var([1,-1,1],[4,1,3]))

p3 >> play("([Ooo][oOo][OOo]O).", amp=.1, dur=var([1/2,rest(32)],1), echo=1/4, mix=.8, echotime=16, rate=.7, sample=[0,0,1,1]).stop()
p4 >> pluck([1,2,4,0],amp=.2, vib=1, coarse=4, room=2).stop()

#geil
p5 >> play("[---](jo[jo])[---](j[jj]jj)", amp=.4, room=2, echo=1.5, sample=0, rate=[1,1,1,[.9,.9,.8]])

p6 >> play(":~:(~[~~])", amp=.5, dur=1/2)

p7 >> klank(amp=.3, coarse=4, delay=1/2).stop()

# eu geil
p8 >> play("(XXX[XX])|x(23)|", amp=.7)#.every(16,'stutter', 3)

p9 >> play("...([ff]f)", amp=.3, rate=-.3, dur=1/8)

a0 >> pads([var([1,0],[8,1]),2,var([3,5],[15,2])],oct=5,sus=.5,  amp=.2, dur=1/4).stop()

a1 >> snick(amp=.8, delay=.5, sus=1).stop()

print(SynthDefs)
