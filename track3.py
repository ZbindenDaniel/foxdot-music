
Clock.bpm =140

print(SynthDefs)



p4 >> play(".XX.", dur=1/4, echo=.0, room=1.0, sus=1, lpf=1400,echotime=5, amp=linvar([1,5,1],64)).every(4, 'jump')
p5 >> play("as.E", sample=3, dur=2, echo=.1,  room=1.2, sus=1.9, lpf=3400, echotime=0).every(6, 'jump').every(4, 'rotate')
p6 >> space(P[1,4,6, 3] + (P*(1,2)), lpf=linvar([400,1800],120), oct=[2,3,4], dur=[1/2,1], sus=2).every(2, 'stutter') # geilllll
d1 >> dirt([0,4,2,1], dur=1/2, hpf=linvar([0,4000],8), hpr=P[1,1,0.3].stretch(8))


d1 >> play("-------[--]")
d2 >> play("X...").every(4, 'stutter',2)
d3 >> play("..O.")

