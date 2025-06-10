print(SynthDefs)

Clock.bpm=160

Clock.clear()

d = PBeat("x  x  x  x  x   x         ")
b = PBeat("        o     o           ")
p1 >> sinepad([0,[1,2]],amb=.01,dur=d, room=1, echo=[0,[0,0,.25],[0,.5]], sus=1, mix=.3, oct=(4,5,6)).every(7, 'stutter')

print(b)

p2 >> dirt(amp=.3,dur=b, room=1, echo=[0,0,0], sus=1, mix=1)


p4 >> play("(w..) (.w..) w (w.) w (..w) w (w.) ",amp=.6,sample=1,rate=var([3,3,5,5,3,3,5],[4,2,8,6]), echo=1,echotime=12, room=1, mix=.2,lpf=1000)#.stop()

a1 >> play("-O-V",amp=.3, delay=0, sample=3, rate=1, room=2, mix=.5, echo=2, echotime=4).stop()

a1 >> play("-V-O(.V)(V.)-O",amp=.3, delay=0, sample=3, rate=1, room=2, mix=.5, echo=.0, echotime=4)

a1 >> play("-q-V",amp=.3, delay=0, sample=var([0,1,2,3],[4,2,6]))

p7 >> play("..(..w)(.w)(.w(w.)).(.w).w..(..w..)w..",amp=.2,sample=2,rate=[2.5,1.5,2],sus=12, echo=1,echotime=12, room=1, mix=.2,lpf=1000).every(11, 'stutter')

p4 >> play("w.w",dur=2,amp=.3,sample=1,rate=1,sus=12, echo=1,echotime=12, room=1, mix=.2,lpf=1000)

print(p4.dur)

p8 >> play("u.....V.",amp=.2,sample=1,rate=var([2,3],8),dur=.5,sus=12, echo=1,echotime=12, room=1, mix=.2,lpf=1000)

p9 >> sitar(amp=.4,sample=1,rate=var([2,3],8),dur=[4,2,rest(1),1],delay=1,oct=(4,[6,5]),sus=12,coarse=4, echo=1,echotime=12, room=1, mix=.2,lpf=1000).stop()

p >> pluck(amp=.8,sample=1,rate=var([2,3],8),dur=[3,2,rest(1),1,rest(1),3,1],delay=1,oct=(4,[6,5]),sus=12,coarse=4, echo=1,echotime=12, room=1, mix=.2,lpf=1000)




p5 >> klank(amp=.2)



p5 >> play(".w.(w.).w..",amp=.3)
