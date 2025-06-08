p1 >> pluck([0,1,[7,3,9],4], amp=[1,1,1,0], dur=[1/2, 1/4], mix=1)

p3 >> play("O", dur=4)

p3 >> play("G", du r=1, delay=[1/2,1,1/4], amp=0.5, echo=0.0, mix=.0, room=1, sus=1/2)

p4 >> play("x", dur=1, mix=0, room=1, sample=9, amp=[0.1,0.5,1], mix=1, echo=0.1, chop=[16,32,64])


p1 >> pluck(P[0,1,2,3] + (P(1,3)), echo=[0,0.25,0.5,.75], oct=3.5, dur=1/2).every(2, 'stutter')

p4 >> play(".XX.", dur=1/4, echo=.0, room=1.0, sus=1, lpf=1400,echotime=5, amp=linvar([1,5,1],64)).every(4, 'jump')
p5 >> play("as.E", sample=3, dur=2, echo=.1,  room=1.2, sus=1.9, lpf=3400, echotime=0).every(6, 'jump').every(4, 'rotate')

p7 >> bass(P[3,5,7]+(P*(2)), dur=2, mix=1, chop=linvar([0,2], 2),oct=4, sus=4, room=1)

p6 >> space(P[1,4,6, 3] + (P*(1,2)), lpf=linvar([400,1800],120), oct=[2,3,4], dur=[1/2,1], sus=2).every(2, 'stutter') # geilllll

p6 >> soprano(P[1,4,0] + (P*(1,2)), echo=.3, sus=1.5,lpf=linvar([400,1800],120)).every(2, 'stutter', oct=[2,1]) # geilllll

print(SynthDefs)

p6 >> play("---[---]").stop()

d1 >> pluck([0, 1, 2, 3, 4, 5, 6, 7]).every(8, "reverse").every(5, "reverse", ident=1).stop()

## Player methods that can be used with every effectively are reverse, rotate, shuffle, jump, and stutter.


