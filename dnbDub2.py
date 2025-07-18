print(SynthDefs)

Clock.bpm=160

Clock.clear()
Clock.reset()

a0 >> play("(w..) (.w..) w (w.) w (..w) w (w.) ",amp=.1,sample=1,rate=var([3,3,5,5,3,3,5],[4,2,8,6]), echo=1,echotime=12, room=1, mix=.2,lpf=1000)

a1 >> play("...-")

a2 >> play("..(w.w)",amp=.2)

print(sum([26/2,1,4/3]))

a3 >> dirt(amp=.2,dur=var([1/2,1],[14,2]), room=1, echo=0, sus=2, mix=.01)

a1 >> play("-O-V",amp=.1, delay=0, sample=7, room=1, mix=.3, echo=0, echotime=4).stop()






d = PBeat("x  x  x  x  x   x         ")

p1 >> pulse([0,[1,2]],amb=.5,dur=d, room=2, echo=2.5, sus=1, mix=.2, oct=(4,5),hpf=100, lpf=800).every(24, 'stutter').stop()

g1 >> spark([0,[1,2]],amb=.5,dur=d, room=2, echo=2.5, sus=1, mix=.2, oct=(4,5),hpf=100, lpf=800).every(24, 'stutter').every([16,32], 'offadd',[2,3]).stop()

print(b)


a1 >> play("-V-O(.V)(V.)-O",amp=.3, delay=0, sample=3, rate=1, room=2, mix=.5, echo=.0, echotime=4)#.stop()

a1 >> play("-q-V",amp=.3, delay=0, sample=var([0,1,2,3],[4,2,6])).stop()

p7 >> play("..(..w)(.w)(.w(w.)).(.w).w..(..w..)w..",amp=.2,sample=2,rate=[2.5,1.5,2],sus=12, echo=1,echotime=12, room=1, mix=.2,lpf=1000).every(11, 'stutter')

p4 >> play("w.w",dur=2,amp=.3,sample=1,rate=1,sus=12, echo=1,echotime=12, room=1, mix=.2,lpf=1000)

p8 >> play("u.....V.",amp=.2,sample=1,rate=var([2,3],8),dur=.5,sus=12, echo=1,echotime=12, room=1, mix=.2,lpf=1000).stop()

p9 >> sitar(amp=.4,sample=1,rate=var([2,3],8),dur=[4,2,rest(1),1],delay=1,oct=(4,[6,5]),sus=12,coars=4, echo=1,echotime=12, room=1, mix=.2,lpf=1000).stop()

p >> pluck(amp=.8,sample=1,rate=var([2,3],8),dur=[3,2,rest(1),1,rest(1),3,1],delay=1,oct=(4,[6,5]),sus=12,coarse=4, echo=1,echotime=12, room=1, mix=.2,lpf=1000)




p5 >> klank(amp=.2)



p5 >> play(".w.(w.).w..",amp=.3)
