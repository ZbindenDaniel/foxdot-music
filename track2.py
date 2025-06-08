var.chords = var([5,3,1,7],[8,4])

print(SynthDefs)

p1 >> sinepad(var.chords, dur=2,chop=0, amp=.5, pan=[-1,1])
d1 >> play("-....v..").every(6, 'stutter',2)
d2 >> play("-...[-V]...").every(6, 'stutter',2)
d3 >> play("v.")

d4 >> play("...P..P.", sample=1,amp=var([1,0],7, delay=var([0,0],3)), echo=var([0,.125],5), echotime=2)#var(P[:8],8))

s1 >> bell(var.chords + (0,2), amp=.1, dur=.5, lpf=1200).every(4, 'offadd',[1,-1,2]).every(6, 'stutter',3)

g1 >> scatter(dur=1, pan=linvar([[-1,1],[1,-1]],16)).follow(s1)

c1 >> charm(degree=s1.degree, chop=0, rate=4, amp=.4)
d5 >> play("..jj..j..[jj]", sample=6,echo=var([0.25,0,.25],7)).every(2, 'stutter',2).stop()
d6 >> play("..ss..s..[ss]", sample=6,echo=var([0.25,0,.25],7),echotime=linvar([1,4,0],32), pan=linvar([[1,-1],[-1,1]],64)).every(2, 'stutter',2)#.stop()

