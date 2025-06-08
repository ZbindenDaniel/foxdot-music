
print(SynthDefs)

print(Player.get_attributes())

#b4 >> dirt(2,dur=[1,rest(1)], sus=1, blur=3, lpf=2200, fmod=2, spin=3, pan=[.5,-.5],shape=.5, amp=.0)
m = [0,1,2,3]

m1 >> ripple(m, dur=4, sus=3.5, rate=1, blur=2, room=3,lpf=2000, cut=1.5, formant=1)
# oder ?
m2 >> blip(m, dur=4, sus=3.5, rate=1, blur=2, room=3,lpf=2000, cut=1.5, formant=1)

d1 >> play("-.",dur=.5)

d2 >> play("..rV",amp=.4,lpf=2400, pan=[-1,1])#.stop()

d5 >>play("s.s.")# play("s.[ss].")

d3 >> play(".X", sample=2)#.stop()

b2 >> dab([1,2,3,[4,4,5]],coarse=2, lpf=2400, dur=[.5,rest(1),.5], sus=1, blur=2, amp=.3)

p1 >> zap(m, amp=.4, dur=[rest(1),1],delay=.5, blur=4, echo=.5, pan=[1,-1], chop=[0,0,2]).every(8, 'jump')

p2 >> gong(m,amp=.8, dur=.5, pshift=[0,0,0,[0,0,2]], pan=linvar([[-1,1],[1,-1]],16)).every(8, 'reverse')

b3 >> blip(amp=linvar([0,0.6],16), dur=.25, vib=.5).follow(p2).every(8, 'offadd',2)

d4 >> play("-[---]..")




b3.solo()

