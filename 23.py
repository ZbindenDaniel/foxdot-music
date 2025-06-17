
Clock.bpm= 80

b = [.5,.25,.25,.25,.25, .5]
print(sum(b))
p1 >> pluck(dur=b, amp=.9, sus=.5, lpf=1200, room=3, mix=.4, coarse=2).every(12, 'stutter',2)

p2 >> play("..-[--]", amp=.3, echo=1/8, echotime=4, sample=var([0,1,2,3,4,5,6,7],4))

p3 >> play("(v[vvv])::(.[vv])", amp=.5, sample=3, room=3)

print(SynthDefs)

bb = [.75,.5,.75, 1.5,.5]

p4 >> sawbass(dur=bb,amp=.2, echo=1.5,echotime=4, oct=[5,6]).every(7, 'stutter',2)

p5 >> space([0,1,2], dur=.25, amp=.4, amplify=linvar([0,1],180)).every(5, 'reverse').every(2, 'stutter').every(1
    7, 'offadd',2)

p6 >> play("(.X[XX])X",amp=.4,delay=.5)



