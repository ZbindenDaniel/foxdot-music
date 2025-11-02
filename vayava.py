var.chords = var([5,3,1,7],[8,4,[4,16]])

print(SynthDefs)

print(Player.get_attributes())

Clock.reset()

Clock.bpm=120

g2 >> donk(var.chords,dur=PSum(7,4),amp=linvar([0,.4,.8,.4],128),lpf=1200,formant=.7, echo=0, echotime=.125).every(17, 'offadd',1)

d1 >> play("-....v..").every(12, 'stutter',2)

d2 >> play("-...[-V]...",amp=1).every(6, 'stutter',2)

d3 >> play("(.qq)(.q.)(q..)(vayava)", amp=1 ,amplify=linvar([1,0,1,.3,],64), lpf=800, slide=0, shape=0, rate=.3)

d4 >> play("...P..P.", sample=var([[6,4]],21),amp=var([.5,0],7), delay=var([0,0],3), echo=var([0,.125],5), echotime=2)#.stop()#var(P[:8],8))

g3 >> glass(amp=.2).follow(g2)

p1 >> sinepad(var.chords, dur=2,chop=0, amp=.7, pan=0)#.stop()

s1 >> bell(var.chords + (0,2), amp=.05, dur=.5, lpf=1200).every(4, 'offadd',[1,-1,2]).every(6, 'stutter',3)#.stop()

d6 >> play("..ss..s..[ss]",amp=.4, sample=6,echo=var([0.25,0,.25],7),echotime=linvar([1,4,0],32), pan=linvar([[1,-1],[-1,1]],64)).every(2, 'stutter',2)

d7 >> gong([0,[1,1,1,3]], dur=[3/4,6/4,1],oct=var([5,4],[10.5,5.5,5,3]), amp=.7, echo=[1/2,1/4,[1/2,1/8]]).every(11, 'offadd',2)

d8 >> sawbass(amp=.5, dur=[1,3,2,1,4,1], coarse=8, sus=2, lpf=800)

#d8 >> sawbass(dur=var([7/4,1/4],[12,4]), amp=.3, echo=1.5, vib=.2).every(11, 'stutter').every(9, 'offadd',1).stop()

print(SynthDefs)


def fadeout(p, dur=8):
    p.amplify = linvar([1, 0], dur)
    Clock.future(dur, lambda: p.stop())
fadeout(s1,18)
fadeout(d4,20)
fadeout(d6,40)
fadeout(g3,60)
fadeout(d2,70)
fadeout(d3,80)
fadeout(p1,100)
fadeout(g2,140)
fadeout(d1,155)

var.chords = var([5,3,[7,1],[1,7]],[8,4,[4,16]])

y1 >> sinepad(var.chords, dur=2,chop=0, amp=.5, pan=[-1,1])

a1 >> play("e.-.", dur=PSum(3,4), amp=.4)

s1 >> pasha(var.chords + (0,2), amp=.5, dur=[.25,.5,.25,.5,.5,[1,1,2]], lpf=1200).every(4, 'offadd',[-2,-1]).every(13, 'stutter',2)#.stop()

w1 >> scatter(dur=1, pan=linvar([[-1,1],[1,-1]],16)).follow(s1).stop()

q1 >> charm(degree=w1.degree, chop=0, rate=4, amp=.4).stop()

a2 >> play("     X X  X X  X X  ",delay=0).stop()

p1 >> bass([1,1,1,1,[1,2],[2,1]], sus=2, amp = 0.4, dur=PBeat("     X X  X X  X X  "),lpf=2200, ).stop()
