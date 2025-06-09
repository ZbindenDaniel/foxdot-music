
print(SynthDefs)

Clock.bpm=160

Clock.clear()
d = PBeat("x  x  x  x  x   x         ")
b = PBeat("        o     o           ")
p1 >> pluck(amb=.1,dur=d, room=1, echo=[0,0,0], sus=1, mix=1)

print(b)
p2 >> dirt(amp=.5,dur=b, room=1, echo=[0,0,0], sus=1, mix=1)

p2 >> dirt(amb=.1,dur=b, room=1, echo=[0,0,0], sus=1, mix=1)

p4 >> play("(w..) (.w..) w (w.) w (..w) w (w.) ",amp=.2,sample=1,rate=var([3,3,5,5,3,3,5],[4,12,8,4,4,8]), echo=1,echotime=12, room=1, mix=.2,lpf=1000).stop()

a1 >> play("-a-V",amp=.3)

p4 >> play("..(..w)....(.w).w...w..",amp=.2,sample=1,rate=1,sus=12, echo=1,echotime=12, room=1, mix=.2,lpf=1000)

p4 >> play("w.w",dur=2,amp=.3,sample=1,rate=1,sus=12, echo=1,echotime=12, room=1, mix=.2,lpf=1000)

print(p4.dur)

p4 >> play("u.....V.",amp=.2,sample=1,rate=var([2,3],8),dur=.5,sus=12, echo=1,echotime=12, room=1, mix=.2,lpf=1000)

p4 >> sitar(amp=.2,sample=1,rate=var([2,3],8),dur=[4,2,rest(1),1],delay=1,oct=(4,[6,5]),sus=12,coarse=4, echo=1,echotime=12, room=1, mix=.2,lpf=1000)

p4 >> pluck(amp=.2,sample=1,rate=var([2,3],8),dur=[3,2,rest(1),1,rest(1),3,1],delay=1,oct=(4,[6,5]),sus=12,coarse=4, echo=1,echotime=12, room=1, mix=.2,lpf=1000)




p5 >> klank(amp=.2)



p5 >> play(".w.(w.).w..",amp=.3)


